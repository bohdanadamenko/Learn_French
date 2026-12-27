import secrets
from datetime import timedelta
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from .validators import validate_username_custom, CustomUsernameValidator

REF_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'


def _gen_ref_code() -> str:
    return 'FR-' + ''.join(secrets.choice(REF_ALPHABET) for _ in range(5))


class User(AbstractUser):
    """
    Custom User model for FrenchLessons project.
    Allows for future extensions like profile pictures, bio, etc.
    """
    username_validator = CustomUsernameValidator()

    username = models.CharField(
        _('username'),
        max_length=150,
        unique=True,
        help_text=_('Не менее 4 символов (буквы, цифры и знаки !, _, -).'),
        validators=[username_validator, validate_username_custom],
        error_messages={
            'unique': _("A user with that username already exists."),
        },
    )
    email = models.EmailField(_('email address'), unique=True)

    class Role(models.TextChoices):
        STUDENT = 'student', _('Ученик')
        TEACHER = 'teacher', _('Учитель')

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
        verbose_name=_('Роль'),
    )

    class Plan(models.TextChoices):
        FREE = 'free', _('Бесплатный')
        STUDENT_PRO = 'student_pro', 'Student Pro'
        TEACHER_PRO = 'teacher_pro', 'Teacher Pro'

    plan = models.CharField(
        max_length=20,
        choices=Plan.choices,
        default=Plan.FREE,
        verbose_name=_('Тариф'),
    )
    stripe_customer_id = models.CharField(
        max_length=120,
        blank=True,
        verbose_name='Stripe Customer ID',
    )
    referral_code = models.CharField(
        max_length=16,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
        verbose_name=_('Реферальный код'),
    )
    referred_by = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='referrals',
        verbose_name=_('Приглашён пользователем'),
    )
    pro_bonus_until = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_('Бонусный Pro до'),
    )

    def ensure_referral_code(self) -> str:
        if self.referral_code:
            return self.referral_code
        for _ in range(20):
            code = _gen_ref_code()
            if not User.objects.filter(referral_code=code).exists():
                self.referral_code = code
                self.save(update_fields=['referral_code'])
                return code
        self.referral_code = f'FR-{self.pk or secrets.token_hex(3).upper()}'
        self.save(update_fields=['referral_code'])
        return self.referral_code

    def grant_pro_bonus_days(self, days: int = 14):
        now = timezone.now()
        base = self.pro_bonus_until if (self.pro_bonus_until and self.pro_bonus_until > now) else now
        self.pro_bonus_until = base + timedelta(days=days)
        self.save(update_fields=['pro_bonus_until'])

    @property
    def is_teacher(self) -> bool:
        return self.role == self.Role.TEACHER or self.is_staff

    @property
    def is_pro(self) -> bool:
        has_bonus = bool(self.pro_bonus_until and self.pro_bonus_until > timezone.now())
        return self.plan in (self.Plan.STUDENT_PRO, self.Plan.TEACHER_PRO) or has_bonus or self.is_staff

    @property
    def is_teacher_pro(self) -> bool:
        return self.plan == self.Plan.TEACHER_PRO or self.is_staff

    def __str__(self):
        return self.username


class UserLearningStats(models.Model):
    """Gamification and daily activity stats bound to a User account."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='learning_stats',
        verbose_name=_('Пользователь'),
    )
    xp = models.PositiveIntegerField(default=0, verbose_name=_('Опыт (XP)'))
    streak = models.PositiveIntegerField(default=0, verbose_name=_('Ударный режим (дни)'))
    last_activity_date = models.DateField(null=True, blank=True, verbose_name=_('Дата последней активности'))
    quizzes_completed = models.PositiveIntegerField(default=0, verbose_name=_('Пройдено квизов'))
    delf_a1_passed = models.BooleanField(default=False, verbose_name='DELF A1')
    delf_a2_passed = models.BooleanField(default=False, verbose_name='DELF A2')
    delf_b1_passed = models.BooleanField(default=False, verbose_name='DELF B1')

    class Meta:
        verbose_name = _('Статистика обучения')
        verbose_name_plural = _('Статистика обучения')

    def record_activity(self, xp_gain: int = 0, quiz_completed: bool = False):
        today = timezone.localdate()
        if self.last_activity_date != today:
            if self.last_activity_date == today - timedelta(days=1):
                self.streak += 1
            else:
                self.streak = 1
            self.last_activity_date = today

        if xp_gain > 0:
            self.xp += xp_gain
        if quiz_completed:
            self.quizzes_completed += 1
        self.save()

    def __str__(self):
        return f"{self.user.username}: {self.xp} XP ({self.streak}d)"


class UserLessonProgress(models.Model):
    """Tracks per-lesson completion and best quiz score for authenticated users."""
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='lesson_progress',
        verbose_name=_('Пользователь'),
    )
    lesson = models.ForeignKey(
        'lessons_app.Lesson',
        on_delete=models.CASCADE,
        related_name='user_progress',
        verbose_name=_('Урок'),
    )
    is_completed = models.BooleanField(default=True, verbose_name=_('Завершён'))
    best_score = models.PositiveIntegerField(default=0, verbose_name=_('Лучший результат квиза'))
    total_questions = models.PositiveIntegerField(default=0, verbose_name=_('Всего вопросов'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('Обновлено'))

    class Meta:
        verbose_name = _('Прогресс по уроку')
        verbose_name_plural = _('Прогресс по урокам')
        unique_together = ('user', 'lesson')

    def __str__(self):
        return f"{self.user.username} -> {self.lesson.data_lesson_id}"


class UserFlashcardSRS(models.Model):
    """Spaced Repetition (SM-2 light) state for a single flashcard per user."""
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='srs_cards',
        verbose_name=_('Пользователь'),
    )
    lesson = models.ForeignKey(
        'lessons_app.Lesson',
        on_delete=models.CASCADE,
        related_name='srs_reviews',
        verbose_name=_('Урок'),
    )
    card_key = models.CharField(max_length=64, verbose_name=_('Ключ карточки'))
    front_text = models.CharField(max_length=255, verbose_name=_('Лицевая сторона'))
    back_fr = models.CharField(max_length=255, verbose_name=_('Французский перевод'))
    back_note = models.CharField(max_length=255, blank=True, verbose_name=_('Подсказка'))
    interval_days = models.PositiveIntegerField(default=1, verbose_name=_('Интервал (дни)'))
    ease_factor = models.FloatField(default=2.5, verbose_name=_('Коэффициент лёгкости'))
    repetitions = models.PositiveIntegerField(default=0, verbose_name=_('Повторений подряд'))
    next_review_date = models.DateField(db_index=True, verbose_name=_('Следующее повторение'))
    last_reviewed_at = models.DateTimeField(auto_now=True, verbose_name=_('Последнее повторение'))

    class Meta:
        verbose_name = _('Карточка SRS')
        verbose_name_plural = _('Карточки SRS')
        unique_together = ('user', 'card_key')
        ordering = ['next_review_date', 'id']

    def apply_review(self, rating: str):
        today = timezone.localdate()
        if rating == 'again':
            self.repetitions = 0
            self.interval_days = 1
            self.ease_factor = max(1.3, round(self.ease_factor - 0.2, 2))
        elif rating == 'easy':
            self.repetitions += 1
            self.ease_factor = min(3.0, round(self.ease_factor + 0.15, 2))
            if self.repetitions == 1:
                self.interval_days = 4
            else:
                self.interval_days = max(4, round(self.interval_days * self.ease_factor * 1.3))
        else:  # 'good'
            self.repetitions += 1
            if self.repetitions == 1:
                self.interval_days = 1
            elif self.repetitions == 2:
                self.interval_days = 4
            else:
                self.interval_days = max(2, round(self.interval_days * self.ease_factor))

        self.next_review_date = today + timedelta(days=self.interval_days)
        self.save()

    def __str__(self):
        return f"{self.user.username}: {self.back_fr} ({self.next_review_date})"
