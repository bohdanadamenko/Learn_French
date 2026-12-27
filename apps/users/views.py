import json
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.contrib import messages
from django.views import generic, View
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django import forms
from django.utils.translation import gettext_lazy as _
from apps.lessons.models import Lesson
from apps.lessons.selectors import get_topics_with_lessons
from apps.lessons.templatetags.lesson_filters import localized
from .models import User, UserFlashcardSRS, UserLearningStats, UserLessonProgress
from .srs import build_srs_deck_for_user
from .validators import validate_username_custom


class SignUpForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=User.Role.choices,
        initial=User.Role.STUDENT,
        widget=forms.RadioSelect(attrs={'class': 'role-radio-group'}),
        label=_('Я регистрируюсь как'),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "role")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ""
        self.fields['username'].widget.attrs.setdefault('placeholder', _('От 4 символов'))
        self.fields['email'].help_text = ""
        self.fields['email'].widget.attrs.setdefault('placeholder', 'name@example.com')
        if 'password1' in self.fields:
            self.fields['password1'].help_text = _("Минимум 8 символов.")
            self.fields['password1'].widget.attrs.setdefault('placeholder', '••••••••')
        if 'password2' in self.fields:
            self.fields['password2'].help_text = ""
            self.fields['password2'].widget.attrs.setdefault('placeholder', '••••••••')

    def clean_username(self):
        username = super().clean_username()
        if username:
            validate_username_custom(username)
        return username


class ProfileUpdateForm(forms.ModelForm):
    """Form for updating user profile information."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ""  # Remove colon from all labels

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'email': '',
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if username:
            validate_username_custom(username)
        return username


class SignUpView(generic.CreateView):
    form_class = SignUpForm
    success_url = reverse_lazy("users:login")
    template_name = "users/signup.html"

    def get(self, request, *args, **kwargs):
        ref = (request.GET.get('ref') or '').strip().upper()
        if ref:
            request.session['ref_code'] = ref
        return super().get(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        new_user = self.object
        new_user.ensure_referral_code()
        ref_code = (self.request.session.pop('ref_code', '') or '').strip().upper()
        if ref_code:
            inviter = User.objects.filter(referral_code__iexact=ref_code).exclude(pk=new_user.pk).first()
            if inviter:
                new_user.referred_by = inviter
                new_user.save(update_fields=['referred_by'])
                new_user.grant_pro_bonus_days(14)
                inviter.grant_pro_bonus_days(14)
                messages.success(
                    self.request,
                    _('По приглашению друга вам начислено 14 дней Pro бесплатно!'),
                )
        from apps.core.retention_views import send_welcome_email
        send_welcome_email(new_user, self.request)
        return response


class ProfileView(LoginRequiredMixin, generic.TemplateView):
    """Display user profile information and learning statistics."""
    template_name = "users/profile.html"
    login_url = reverse_lazy("users:login")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        is_google_user = (
            user.socialaccount_set.filter(provider='google').exists()
            if hasattr(user, 'socialaccount_set')
            else False
        )
        stats, _created = UserLearningStats.objects.get_or_create(user=user)
        completed_ids = set(
            UserLessonProgress.objects.filter(user=user, is_completed=True)
            .values_list('lesson_id', flat=True)
        )
        total_lessons = Lesson.objects.count()
        completed_count = len(completed_ids)
        overall_percent = round((completed_count / total_lessons) * 100) if total_lessons else 0

        topic_progress = []
        for topic in get_topics_with_lessons():
            t_lessons = list(topic.lessons.all())
            t_total = len(t_lessons)
            t_done = sum(1 for l in t_lessons if l.id in completed_ids)
            t_pct = round((t_done / t_total) * 100) if t_total else 0
            topic_progress.append({
                'emoji': topic.emoji,
                'title': localized(topic, 'title'),
                'slug': topic.slug,
                'done': t_done,
                'total': t_total,
                'percent': t_pct,
            })

        achievements = [
            {
                'id': 'first_lesson',
                'title': _('Первый шаг'),
                'desc': _('Пройдите первый урок'),
                'unlocked': completed_count >= 1,
            },
            {
                'id': 'ten_lessons',
                'title': _('10 уроков'),
                'desc': _('Завершите 10 уроков курса'),
                'unlocked': completed_count >= 10,
            },
            {
                'id': 'streak_7',
                'title': _('7 дней подряд'),
                'desc': _('Занимайтесь 7 дней без перерыва'),
                'unlocked': stats.streak >= 7,
            },
            {
                'id': 'quiz_master',
                'title': _('Мастер квизов'),
                'desc': _('Пройдите 10 квизов'),
                'unlocked': stats.quizzes_completed >= 10,
            },
            {
                'id': 'xp_500',
                'title': _('500 XP'),
                'desc': _('Наберите 500 очков опыта'),
                'unlocked': stats.xp >= 500,
            },
            {
                'id': 'delf_ready',
                'title': _('DELF сдан'),
                'desc': _('Пройдите пробный экзамен DELF'),
                'unlocked': bool(stats.delf_a1_passed or stats.delf_a2_passed),
            },
        ]

        ref_code = user.ensure_referral_code()
        context.update({
            'referral_url': self.request.build_absolute_uri(f"{reverse_lazy('users:signup')}?ref={ref_code}"),
            'referrals_count': user.referrals.count(),
            'pro_bonus_until': user.pro_bonus_until,
            'is_google_user': is_google_user,
            'initials': self._get_initials(user),
            'stats': stats,
            'completed_count': completed_count,
            'total_lessons': total_lessons,
            'overall_percent': overall_percent,
            'topic_progress': topic_progress,
            'achievements': achievements,
            'achievements_unlocked': sum(1 for a in achievements if a['unlocked']),
            'taught_classrooms_count': user.taught_classrooms.count(),
            'enrolled_classrooms_count': user.classroom_memberships.count(),
        })
        return context

    def _get_initials(self, user):
        """Generate user initials for avatar."""
        if user.first_name and user.last_name:
            return f"{user.first_name[0]}{user.last_name[0]}".upper()
        elif user.first_name:
            return user.first_name[:2].upper()
        elif user.username:
            return user.username[:2].upper()
        return "U"


class ProfileUpdateView(LoginRequiredMixin, generic.UpdateView):
    """Allow users to update their profile information."""
    model = User
    form_class = ProfileUpdateForm
    template_name = "users/profile_edit.html"
    success_url = reverse_lazy("users:profile")
    login_url = reverse_lazy("users:login")

    def get_object(self, queryset=None):
        return self.request.user


class BecomeTeacherView(LoginRequiredMixin, View):
    """Allows any authenticated user to enable teacher mode in one click."""
    login_url = reverse_lazy("users:login")

    def post(self, request, *args, **kwargs):
        user = request.user
        if user.role != User.Role.TEACHER:
            user.role = User.Role.TEACHER
            user.save(update_fields=['role'])
            messages.success(request, _('Режим учителя активирован! Теперь вы можете создавать классы.'))
        next_url = request.POST.get('next') or 'classrooms:hub'
        return redirect(next_url)


class FlashcardTrainerView(LoginRequiredMixin, View):
    """Interactive Spaced Repetition (SRS) flashcard trainer page."""
    login_url = reverse_lazy("users:login")

    def get(self, request):
        user = request.user
        stats, _ = UserLearningStats.objects.get_or_create(user=user)
        today = timezone.localdate()
        deck = build_srs_deck_for_user(user, limit=12)
        due_count = UserFlashcardSRS.objects.filter(user=user, next_review_date__lte=today).count()
        mastered_count = UserFlashcardSRS.objects.filter(user=user, interval_days__gte=7).count()
        total_cards = UserFlashcardSRS.objects.filter(user=user).count()

        return render(request, 'users/flashcards_srs.html', {
            'deck_json': json.dumps(deck, ensure_ascii=False),
            'deck_count': len(deck),
            'due_count': due_count,
            'mastered_count': mastered_count,
            'total_cards': total_cards,
            'stats': stats,
        })


class FlashcardReviewAPIView(LoginRequiredMixin, View):
    """JSON endpoint recording a single SRS card review rating (again / good / easy)."""
    login_url = reverse_lazy("users:login")

    def post(self, request):
        try:
            payload = json.loads(request.body.decode('utf-8') or '{}')
        except (ValueError, UnicodeDecodeError):
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        rating = payload.get('rating', 'good')
        if rating not in ('again', 'good', 'easy'):
            return JsonResponse({'error': 'Invalid rating'}, status=400)

        lesson_slug = (payload.get('lesson_id') or '').strip()
        card_key = (payload.get('card_key') or '').strip()[:64]
        front_text = (payload.get('front_text') or '').strip()[:255]
        back_fr = (payload.get('back_fr') or '').strip()[:255]
        back_note = (payload.get('back_note') or '').strip()[:255]

        lesson = Lesson.objects.filter(data_lesson_id=lesson_slug).first()
        if not lesson or not card_key or not front_text or not back_fr:
            return JsonResponse({'error': 'Missing card data'}, status=400)

        today = timezone.localdate()
        card, created = UserFlashcardSRS.objects.get_or_create(
            user=request.user,
            card_key=card_key,
            defaults={
                'lesson': lesson,
                'front_text': front_text,
                'back_fr': back_fr,
                'back_note': back_note,
                'next_review_date': today,
            },
        )
        if not created:
            card.front_text = front_text
            card.back_fr = back_fr
            card.back_note = back_note
        card.apply_review(rating)

        stats, _ = UserLearningStats.objects.get_or_create(user=request.user)
        stats.record_activity(xp_gain=5)

        return JsonResponse({
            'ok': True,
            'interval_days': card.interval_days,
            'next_review_date': card.next_review_date.isoformat(),
            'xp': stats.xp,
            'streak': stats.streak,
        })


class ProgressSyncView(View):
    """JSON endpoint to sync localStorage progress, toggle lessons, and record quiz XP."""

    def get(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'authenticated': False})
        return JsonResponse(self._serialize_user_progress(request.user))

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'authenticated': False})

        try:
            payload = json.loads(request.body.decode('utf-8') or '{}')
        except (ValueError, UnicodeDecodeError):
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        user = request.user
        stats, _ = UserLearningStats.objects.get_or_create(user=user)
        action = payload.get('action', 'sync')

        if action == 'sync':
            local_lessons = payload.get('completed_lessons') or []
            local_xp = max(int(payload.get('local_xp') or 0), 0)
            if isinstance(local_lessons, list) and local_lessons:
                lessons = list(Lesson.objects.filter(data_lesson_id__in=local_lessons))
                existing = set(
                    UserLessonProgress.objects.filter(user=user, lesson__in=lessons)
                    .values_list('lesson_id', flat=True)
                )
                newly_added = 0
                for lesson in lessons:
                    if lesson.id not in existing:
                        UserLessonProgress.objects.create(
                            user=user, lesson=lesson, is_completed=True
                        )
                        newly_added += 1
                    else:
                        UserLessonProgress.objects.filter(
                            user=user, lesson=lesson
                        ).update(is_completed=True)
                if newly_added > 0:
                    stats.record_activity(xp_gain=newly_added * 15)
            if stats.xp == 0 and local_xp > 0:
                stats.record_activity(xp_gain=local_xp)

        elif action == 'toggle':
            lesson_slug = payload.get('lesson_id')
            is_completed = bool(payload.get('completed', True))
            lesson = Lesson.objects.filter(data_lesson_id=lesson_slug).first()
            if lesson:
                prog, created = UserLessonProgress.objects.get_or_create(
                    user=user,
                    lesson=lesson,
                    defaults={'is_completed': is_completed},
                )
                if created and is_completed:
                    stats.record_activity(xp_gain=15)
                elif prog.is_completed != is_completed:
                    prog.is_completed = is_completed
                    prog.save(update_fields=['is_completed', 'updated_at'])
                    if is_completed:
                        stats.record_activity(xp_gain=0)

        elif action == 'quiz_complete':
            lesson_slug = payload.get('lesson_id')
            score = max(int(payload.get('score') or 0), 0)
            total = max(int(payload.get('total') or 0), 0)
            xp_earned = min(max(int(payload.get('xp_earned') or 25), 0), 500)
            lesson = Lesson.objects.filter(data_lesson_id=lesson_slug).first()
            if lesson:
                prog, _ = UserLessonProgress.objects.get_or_create(
                    user=user,
                    lesson=lesson,
                    defaults={
                        'is_completed': True,
                        'best_score': score,
                        'total_questions': total,
                    },
                )
                prog.is_completed = True
                if score >= prog.best_score:
                    prog.best_score = score
                if total > 0:
                    prog.total_questions = total
                prog.save()
                stats.record_activity(xp_gain=xp_earned, quiz_completed=True)

        return JsonResponse(self._serialize_user_progress(user))

    @staticmethod
    def _serialize_user_progress(user):
        stats, _ = UserLearningStats.objects.get_or_create(user=user)
        completed = list(
            UserLessonProgress.objects.filter(user=user, is_completed=True)
            .select_related('lesson')
            .values_list('lesson__data_lesson_id', flat=True)
        )
        return {
            'authenticated': True,
            'completed_lessons': completed,
            'xp': stats.xp,
            'streak': stats.streak,
            'quizzes_completed': stats.quizzes_completed,
        }
