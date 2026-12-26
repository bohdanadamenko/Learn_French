import csv
from datetime import timedelta
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.views import View

from apps.lessons.models import Lesson
from apps.lessons.selectors import get_topics_with_lessons
from apps.lessons.templatetags.lesson_filters import localized
from apps.users.models import UserLearningStats, UserLessonProgress
from .forms import (
    ClassroomAssignmentForm,
    ClassroomCreateForm,
    CustomClassroomLessonForm,
    CustomLessonSubmissionForm,
    JoinClassroomForm,
    SubmissionReviewForm,
)
from .models import (
    Classroom,
    ClassroomAssignment,
    ClassroomMembership,
    CustomClassroomLesson,
    CustomLessonSubmission,
)
from .notifications import (
    notify_new_custom_lesson,
    notify_new_homework,
    notify_submission_reviewed,
)

User = get_user_model()


def _get_student_display_name(user) -> str:
    full = f"{user.first_name} {user.last_name}".strip()
    return full or user.username


def _get_initials(user) -> str:
    if user.first_name and user.last_name:
        return f"{user.first_name[0]}{user.last_name[0]}".upper()
    if user.first_name:
        return user.first_name[:2].upper()
    return (user.username[:2] if user.username else 'U').upper()


class ClassroomHubView(LoginRequiredMixin, View):
    """Unified dashboard showing teacher's classes, student's joined classes, and upcoming homework."""
    login_url = reverse_lazy('users:login')

    def get(self, request):
        user = request.user
        taught_classrooms = list(
            Classroom.objects.filter(teacher=user)
            .annotate(
                students_count=Count('memberships', distinct=True),
                assignments_count=Count('assignments', distinct=True),
            )
            .order_by('-created_at')
        )

        memberships = list(
            ClassroomMembership.objects.filter(student=user)
            .select_related('classroom', 'classroom__teacher')
            .order_by('-joined_at')
        )
        enrolled_classroom_ids = [m.classroom_id for m in memberships]

        # Build student's upcoming / active homework list across all enrolled classes
        progress_by_lesson = {
            p.lesson_id: p
            for p in UserLessonProgress.objects.filter(user=user)
        }
        today = timezone.localdate()
        student_assignments = []
        if enrolled_classroom_ids:
            raw_assignments = (
                ClassroomAssignment.objects.filter(classroom_id__in=enrolled_classroom_ids)
                .select_related('classroom', 'lesson', 'lesson__topic')
                .order_by('due_date', '-created_at')
            )
            for a in raw_assignments:
                prog = progress_by_lesson.get(a.lesson_id)
                is_done = bool(prog and prog.is_completed)
                is_overdue = bool(a.due_date and a.due_date < today and not is_done)
                student_assignments.append({
                    'assignment': a,
                    'classroom': a.classroom,
                    'lesson': a.lesson,
                    'lesson_title': localized(a.lesson, 'title'),
                    'is_done': is_done,
                    'is_overdue': is_overdue,
                    'best_score': prog.best_score if prog else 0,
                    'total_questions': prog.total_questions if prog else 0,
                })

        return render(request, 'classrooms/hub.html', {
            'taught_classrooms': taught_classrooms,
            'memberships': memberships,
            'student_assignments': student_assignments,
            'join_form': JoinClassroomForm(),
            'create_form': ClassroomCreateForm(),
        })


class ClassroomCreateView(LoginRequiredMixin, View):
    """Create a new classroom (auto-enables teacher role if needed)."""
    login_url = reverse_lazy('users:login')

    def post(self, request):
        if not request.user.is_teacher:
            request.user.role = User.Role.TEACHER
            request.user.save(update_fields=['role'])

        # Enforce Free plan limit: 1 classroom; Teacher Pro unlocks unlimited classrooms
        if not getattr(request.user, 'is_teacher_pro', False) and Classroom.objects.filter(teacher=request.user).count() >= 1:
            messages.info(
                request,
                _('На бесплатном плане доступен 1 класс. Подключите Teacher Pro для безлимитного числа классов.'),
            )
            return redirect('core:pricing')

        form = ClassroomCreateForm(request.POST)
        if form.is_valid():
            classroom = form.save(commit=False)
            classroom.teacher = request.user
            classroom.save()
            messages.success(
                request,
                _('Класс «%(name)s» создан! Код приглашения: %(code)s') % {
                    'name': classroom.name,
                    'code': classroom.invite_code,
                },
            )
            return redirect('classrooms:detail', pk=classroom.pk)

        messages.error(request, _('Проверьте корректность названия класса.'))
        return redirect('classrooms:hub')


class ClassroomJoinByCodeView(LoginRequiredMixin, View):
    """Join a classroom by submitting an invite code from the hub."""
    login_url = reverse_lazy('users:login')

    def post(self, request):
        form = JoinClassroomForm(request.POST)
        if not form.is_valid():
            messages.error(request, _('Введите корректный код класса.'))
            return redirect('classrooms:hub')

        code = form.cleaned_data['invite_code']
        return _join_classroom_by_code(request, code)


class ClassroomJoinByLinkView(LoginRequiredMixin, View):
    """Join a classroom directly via shareable link /classrooms/join/FR-XXXX/."""
    login_url = reverse_lazy('users:login')

    def get(self, request, invite_code):
        code = (invite_code or '').strip().upper()
        classroom = Classroom.objects.filter(invite_code=code, is_active=True).select_related('teacher').first()
        if not classroom:
            messages.error(request, _('Класс с таким кодом приглашения не найден.'))
            return redirect('classrooms:hub')

        if classroom.teacher_id == request.user.id:
            return redirect('classrooms:detail', pk=classroom.pk)

        if ClassroomMembership.objects.filter(classroom=classroom, student=request.user).exists():
            return redirect('classrooms:detail', pk=classroom.pk)

        return render(request, 'classrooms/join_confirm.html', {
            'classroom': classroom,
        })

    def post(self, request, invite_code):
        return _join_classroom_by_code(request, (invite_code or '').strip().upper())


def _join_classroom_by_code(request, code: str):
    classroom = Classroom.objects.filter(invite_code=code, is_active=True).first()
    if not classroom:
        messages.error(request, _('Класс с кодом «%(code)s» не найден.') % {'code': code})
        return redirect('classrooms:hub')

    if classroom.teacher_id == request.user.id:
        messages.info(request, _('Вы уже являетесь учителем этого класса.'))
        return redirect('classrooms:detail', pk=classroom.pk)

    already_member = ClassroomMembership.objects.filter(classroom=classroom, student=request.user).exists()
    if not already_member and not getattr(classroom.teacher, 'is_teacher_pro', False):
        if classroom.memberships.count() >= 10:
            messages.error(
                request,
                _('В этом классе достигнут лимит бесплатного плана (10 учеников). Учитель может расширить его с Teacher Pro.'),
            )
            return redirect('classrooms:hub')

    membership, created = ClassroomMembership.objects.get_or_create(
        classroom=classroom,
        student=request.user,
    )
    if created:
        messages.success(
            request,
            _('Вы присоединились к классу «%(name)s»!') % {'name': classroom.name},
        )
    else:
        messages.info(request, _('Вы уже состоите в этом классе.'))
    return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomDetailView(LoginRequiredMixin, View):
    """Teacher analytics dashboard OR student classroom view depending on user role."""
    login_url = reverse_lazy('users:login')

    def get(self, request, pk):
        classroom = get_object_or_404(Classroom.objects.select_related('teacher'), pk=pk)
        is_teacher_owner = classroom.teacher_id == request.user.id
        is_member = ClassroomMembership.objects.filter(classroom=classroom, student=request.user).exists()

        if not is_teacher_owner and not is_member:
            raise Http404("Classroom not found")

        assignments = list(
            classroom.assignments.select_related('lesson', 'lesson__topic').order_by('due_date', '-created_at')
        )
        today = timezone.localdate()

        if is_teacher_owner:
            return self._render_teacher_view(request, classroom, assignments, today)
        return self._render_student_view(request, classroom, assignments, today)

    def _render_teacher_view(self, request, classroom, assignments, today):
        memberships = list(
            classroom.memberships.select_related('student').order_by('joined_at')
        )
        student_ids = [m.student_id for m in memberships]
        total_lessons = Lesson.objects.count()
        assignment_lesson_ids = [a.lesson_id for a in assignments]

        # Prefetch stats and progress in 2 flat queries (zero N+1)
        stats_map = {
            s.user_id: s
            for s in UserLearningStats.objects.filter(user_id__in=student_ids)
        }
        progress_by_student = {sid: [] for sid in student_ids}
        completed_lessons_by_student = {sid: set() for sid in student_ids}
        for p in UserLessonProgress.objects.filter(user_id__in=student_ids):
            progress_by_student[p.user_id].append(p)
            if p.is_completed:
                completed_lessons_by_student[p.user_id].add(p.lesson_id)

        week_ago = today - timedelta(days=7)
        active_last_7d = 0
        total_progress_pct_sum = 0
        total_hw_done_count = 0

        student_rows = []
        for m in memberships:
            student = m.student
            st = stats_map.get(student.id)
            completed_set = completed_lessons_by_student[student.id]
            completed_count = len(completed_set)
            course_pct = round((completed_count / total_lessons) * 100) if total_lessons else 0
            total_progress_pct_sum += course_pct

            # Quiz accuracy across attempted quizzes
            quiz_attempts = [p for p in progress_by_student[student.id] if p.total_questions > 0]
            if quiz_attempts:
                avg_quiz_pct = round(
                    sum((p.best_score / p.total_questions) * 100 for p in quiz_attempts) / len(quiz_attempts)
                )
            else:
                avg_quiz_pct = None

            # Homework completion for this class
            hw_done = sum(1 for lid in assignment_lesson_ids if lid in completed_set)
            total_hw_done_count += hw_done

            last_active = st.last_activity_date if st else None
            if last_active and last_active >= week_ago:
                active_last_7d += 1

            student_rows.append({
                'student': student,
                'display_name': _get_student_display_name(student),
                'initials': _get_initials(student),
                'joined_at': m.joined_at,
                'xp': st.xp if st else 0,
                'streak': st.streak if st else 0,
                'quizzes_completed': st.quizzes_completed if st else 0,
                'last_active': last_active,
                'completed_count': completed_count,
                'total_lessons': total_lessons,
                'course_pct': course_pct,
                'avg_quiz_pct': avg_quiz_pct,
                'hw_done': hw_done,
                'hw_total': len(assignment_lesson_ids),
            })

        # Sort students by XP descending
        student_rows.sort(key=lambda r: (r['xp'], r['completed_count']), reverse=True)

        # Homework summary rows
        students_count = len(memberships)
        assignment_rows = []
        for a in assignments:
            done_students = sum(
                1 for sid in student_ids if a.lesson_id in completed_lessons_by_student[sid]
            )
            done_pct = round((done_students / students_count) * 100) if students_count else 0
            assignment_rows.append({
                'assignment': a,
                'lesson_title': localized(a.lesson, 'title'),
                'done_students': done_students,
                'students_count': students_count,
                'done_pct': done_pct,
                'is_overdue': bool(a.due_date and a.due_date < today),
            })

        avg_class_progress = round(total_progress_pct_sum / students_count) if students_count else 0
        total_possible_hw = students_count * len(assignment_lesson_ids)
        avg_hw_completion = round((total_hw_done_count / total_possible_hw) * 100) if total_possible_hw else 0

        invite_url = request.build_absolute_uri(
            reverse('classrooms:join_link', kwargs={'invite_code': classroom.invite_code})
        )

        # Build grouped lessons list for the assignment dropdown
        topics_with_lessons = []
        already_assigned_ids = set(assignment_lesson_ids)
        for topic in get_topics_with_lessons():
            t_lessons = [
                {
                    'id': l.id,
                    'title': localized(l, 'title'),
                    'assigned': l.id in already_assigned_ids,
                }
                for l in topic.lessons.all()
            ]
            if t_lessons:
                topics_with_lessons.append({
                    'label': f"{topic.emoji} {localized(topic, 'title')}",
                    'lessons': t_lessons,
                })

        custom_lessons = list(
            classroom.custom_lessons.annotate(submissions_count=Count('submissions', distinct=True))
            .order_by('-created_at')
        )

        return render(request, 'classrooms/teacher_detail.html', {
            'classroom': classroom,
            'invite_url': invite_url,
            'student_rows': student_rows,
            'assignment_rows': assignment_rows,
            'topics_with_lessons': topics_with_lessons,
            'assignment_form': ClassroomAssignmentForm(),
            'custom_lessons': custom_lessons,
            'custom_lesson_form': CustomClassroomLessonForm(),
            'students_count': students_count,
            'active_last_7d': active_last_7d,
            'avg_class_progress': avg_class_progress,
            'avg_hw_completion': avg_hw_completion,
            'total_lessons': total_lessons,
        })

    def _render_student_view(self, request, classroom, assignments, today):
        user = request.user
        progress_map = {
            p.lesson_id: p
            for p in UserLessonProgress.objects.filter(user=user)
        }
        assignment_rows = []
        done_count = 0
        for a in assignments:
            prog = progress_map.get(a.lesson_id)
            is_done = bool(prog and prog.is_completed)
            if is_done:
                done_count += 1
            assignment_rows.append({
                'assignment': a,
                'lesson': a.lesson,
                'lesson_title': localized(a.lesson, 'title'),
                'is_done': is_done,
                'is_overdue': bool(a.due_date and a.due_date < today and not is_done),
                'best_score': prog.best_score if prog else 0,
                'total_questions': prog.total_questions if prog else 0,
            })

        total_hw = len(assignments)
        hw_percent = round((done_count / total_hw) * 100) if total_hw else 0

        submissions_map = {
            s.custom_lesson_id: s
            for s in CustomLessonSubmission.objects.filter(
                student=user,
                custom_lesson__classroom=classroom,
            )
        }
        custom_lesson_rows = []
        for cl in classroom.custom_lessons.all().order_by('-created_at'):
            sub = submissions_map.get(cl.id)
            custom_lesson_rows.append({
                'custom_lesson': cl,
                'submission': sub,
                'is_overdue': bool(cl.due_date and cl.due_date < today and not sub),
            })

        # Build class activity leaderboard (top 10 by XP)
        class_members = list(classroom.memberships.select_related('student'))
        member_ids = [m.student_id for m in class_members]
        member_stats = {
            s.user_id: s
            for s in UserLearningStats.objects.filter(user_id__in=member_ids)
        }
        leaderboard = []
        for m in class_members:
            st = member_stats.get(m.student_id)
            leaderboard.append({
                'display_name': _get_student_display_name(m.student),
                'initials': _get_initials(m.student),
                'xp': st.xp if st else 0,
                'streak': st.streak if st else 0,
                'is_me': m.student_id == user.id,
            })
        leaderboard.sort(key=lambda r: (r['xp'], r['streak']), reverse=True)
        leaderboard = leaderboard[:10]

        return render(request, 'classrooms/student_detail.html', {
            'classroom': classroom,
            'teacher_name': _get_student_display_name(classroom.teacher),
            'assignment_rows': assignment_rows,
            'custom_lesson_rows': custom_lesson_rows,
            'done_count': done_count,
            'total_hw': total_hw,
            'hw_percent': hw_percent,
            'leaderboard': leaderboard,
        })


class TeacherStudentDetailView(LoginRequiredMixin, View):
    """Detailed progress & quiz report for a single student inside a teacher's classroom."""
    login_url = reverse_lazy('users:login')

    def get(self, request, pk, student_id):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        membership = get_object_or_404(
            ClassroomMembership.objects.select_related('student'),
            classroom=classroom,
            student_id=student_id,
        )
        student = membership.student
        stats, _ = UserLearningStats.objects.get_or_create(user=student)

        progress_qs = list(
            UserLessonProgress.objects.filter(user=student)
            .select_related('lesson', 'lesson__topic')
            .order_by('-updated_at')
        )
        progress_map = {p.lesson_id: p for p in progress_qs}
        completed_ids = {p.lesson_id for p in progress_qs if p.is_completed}

        total_lessons = Lesson.objects.count()
        completed_count = len(completed_ids)
        overall_percent = round((completed_count / total_lessons) * 100) if total_lessons else 0

        topic_progress = []
        for topic in get_topics_with_lessons():
            t_lessons = list(topic.lessons.all())
            t_total = len(t_lessons)
            t_done = sum(1 for l in t_lessons if l.id in completed_ids)
            topic_progress.append({
                'emoji': topic.emoji,
                'title': localized(topic, 'title'),
                'done': t_done,
                'total': t_total,
                'percent': round((t_done / t_total) * 100) if t_total else 0,
            })

        today = timezone.localdate()
        hw_rows = []
        for a in classroom.assignments.select_related('lesson').order_by('due_date', '-created_at'):
            prog = progress_map.get(a.lesson_id)
            is_done = bool(prog and prog.is_completed)
            hw_rows.append({
                'assignment': a,
                'lesson_title': localized(a.lesson, 'title'),
                'is_done': is_done,
                'is_overdue': bool(a.due_date and a.due_date < today and not is_done),
                'best_score': prog.best_score if prog else 0,
                'total_questions': prog.total_questions if prog else 0,
                'updated_at': prog.updated_at if prog else None,
            })

        recent_lessons = [
            {
                'lesson': p.lesson,
                'title': localized(p.lesson, 'title'),
                'is_completed': p.is_completed,
                'best_score': p.best_score,
                'total_questions': p.total_questions,
                'updated_at': p.updated_at,
            }
            for p in progress_qs[:25]
        ]

        return render(request, 'classrooms/student_report.html', {
            'classroom': classroom,
            'student': student,
            'display_name': _get_student_display_name(student),
            'initials': _get_initials(student),
            'membership': membership,
            'stats': stats,
            'completed_count': completed_count,
            'total_lessons': total_lessons,
            'overall_percent': overall_percent,
            'topic_progress': topic_progress,
            'hw_rows': hw_rows,
            'recent_lessons': recent_lessons,
        })


class ClassroomAddAssignmentView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        form = ClassroomAssignmentForm(request.POST)
        if form.is_valid():
            lesson = form.cleaned_data['lesson']
            due_date = form.cleaned_data.get('due_date')
            note = form.cleaned_data.get('note', '').strip()
            assignment, created = ClassroomAssignment.objects.update_or_create(
                classroom=classroom,
                lesson=lesson,
                defaults={'due_date': due_date, 'note': note},
            )
            if created:
                notify_new_homework(request, classroom, assignment)
                messages.success(request, _('Домашнее задание назначено!'))
            else:
                messages.info(request, _('Домашнее задание обновлено.'))
        else:
            messages.error(request, _('Выберите урок для домашнего задания.'))
        return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomDeleteAssignmentView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk, assignment_id):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        ClassroomAssignment.objects.filter(classroom=classroom, pk=assignment_id).delete()
        messages.info(request, _('Домашнее задание удалено.'))
        return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomRemoveStudentView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk, student_id):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        ClassroomMembership.objects.filter(classroom=classroom, student_id=student_id).delete()
        messages.info(request, _('Ученик удалён из класса.'))
        return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomLeaveView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk):
        ClassroomMembership.objects.filter(classroom_id=pk, student=request.user).delete()
        messages.info(request, _('Вы покинули класс.'))
        return redirect('classrooms:hub')


class ClassroomRegenerateCodeView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        classroom.regenerate_invite_code()
        messages.success(
            request,
            _('Новый код приглашения: %(code)s') % {'code': classroom.invite_code},
        )
        return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomDeleteView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        name = classroom.name
        classroom.delete()
        messages.info(request, _('Класс «%(name)s» удалён.') % {'name': name})
        return redirect('classrooms:hub')


class CustomLessonCreateView(LoginRequiredMixin, View):
    """Teacher creates a custom lesson or written assignment for a classroom."""
    login_url = reverse_lazy('users:login')

    def post(self, request, pk):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        form = CustomClassroomLessonForm(request.POST)
        if form.is_valid():
            custom_lesson = form.save(commit=False)
            custom_lesson.classroom = classroom
            custom_lesson.save()
            notify_new_custom_lesson(request, classroom, custom_lesson)
            messages.success(request, _('Авторский урок опубликован для класса!'))
            return redirect('classrooms:custom_lesson_detail', pk=classroom.pk, custom_id=custom_lesson.pk)
        messages.error(request, _('Заполните заголовок и текст материала.'))
        return redirect('classrooms:detail', pk=classroom.pk)


class CustomLessonDetailView(LoginRequiredMixin, View):
    """View custom lesson: teacher reviews all student submissions; student reads & submits answer."""
    login_url = reverse_lazy('users:login')

    def get(self, request, pk, custom_id):
        classroom = get_object_or_404(Classroom.objects.select_related('teacher'), pk=pk)
        custom_lesson = get_object_or_404(CustomClassroomLesson, pk=custom_id, classroom=classroom)
        is_teacher_owner = classroom.teacher_id == request.user.id
        is_member = ClassroomMembership.objects.filter(classroom=classroom, student=request.user).exists()

        if not is_teacher_owner and not is_member:
            raise Http404("Custom lesson not found")

        if is_teacher_owner:
            submissions = list(
                custom_lesson.submissions.select_related('student').order_by('-submitted_at')
            )
            submitted_ids = {s.student_id for s in submissions}
            pending_students = list(
                classroom.memberships.exclude(student_id__in=submitted_ids)
                .select_related('student')
                .order_by('joined_at')
            )
            return render(request, 'classrooms/custom_lesson_detail.html', {
                'classroom': classroom,
                'custom_lesson': custom_lesson,
                'is_teacher_owner': True,
                'submissions': submissions,
                'pending_students': pending_students,
            })

        existing_sub = CustomLessonSubmission.objects.filter(
            custom_lesson=custom_lesson,
            student=request.user,
        ).first()
        form = CustomLessonSubmissionForm(instance=existing_sub)
        return render(request, 'classrooms/custom_lesson_detail.html', {
            'classroom': classroom,
            'custom_lesson': custom_lesson,
            'is_teacher_owner': False,
            'submission': existing_sub,
            'submission_form': form,
        })

    def post(self, request, pk, custom_id):
        """Student submits or updates their written answer."""
        classroom = get_object_or_404(Classroom, pk=pk)
        custom_lesson = get_object_or_404(CustomClassroomLesson, pk=custom_id, classroom=classroom)
        if not ClassroomMembership.objects.filter(classroom=classroom, student=request.user).exists():
            raise Http404("Custom lesson not found")

        existing_sub = CustomLessonSubmission.objects.filter(
            custom_lesson=custom_lesson,
            student=request.user,
        ).first()
        form = CustomLessonSubmissionForm(request.POST, instance=existing_sub)
        if form.is_valid():
            sub = form.save(commit=False)
            sub.custom_lesson = custom_lesson
            sub.student = request.user
            sub.save()
            stats, _created = UserLearningStats.objects.get_or_create(user=request.user)
            stats.record_activity(xp_gain=20 if not existing_sub else 0)
            messages.success(request, _('Ваш ответ отправлен учителю!'))
        else:
            messages.error(request, _('Напишите текст ответа перед отправкой.'))
        return redirect('classrooms:custom_lesson_detail', pk=classroom.pk, custom_id=custom_lesson.pk)


class CustomLessonReviewView(LoginRequiredMixin, View):
    """Teacher grades and leaves feedback on a student's submission."""
    login_url = reverse_lazy('users:login')

    def post(self, request, pk, custom_id, submission_id):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        custom_lesson = get_object_or_404(CustomClassroomLesson, pk=custom_id, classroom=classroom)
        submission = get_object_or_404(CustomLessonSubmission, pk=submission_id, custom_lesson=custom_lesson)
        form = SubmissionReviewForm(request.POST, instance=submission)
        if form.is_valid():
            sub = form.save(commit=False)
            sub.reviewed_at = timezone.now()
            sub.save()
            notify_submission_reviewed(request, sub)
            messages.success(request, _('Оценка и комментарий сохранены!'))
        return redirect('classrooms:custom_lesson_detail', pk=classroom.pk, custom_id=custom_lesson.pk)


class CustomLessonDeleteView(LoginRequiredMixin, View):
    login_url = reverse_lazy('users:login')

    def post(self, request, pk, custom_id):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        CustomClassroomLesson.objects.filter(classroom=classroom, pk=custom_id).delete()
        messages.info(request, _('Авторский урок удалён.'))
        return redirect('classrooms:detail', pk=classroom.pk)


class ClassroomExportCSVView(LoginRequiredMixin, View):
    """Export classroom student progress report as UTF-8 BOM CSV (Excel/Sheets ready)."""
    login_url = reverse_lazy('users:login')

    def get(self, request, pk):
        classroom = get_object_or_404(Classroom, pk=pk, teacher=request.user)
        if not getattr(request.user, 'is_teacher_pro', False):
            messages.info(
                request,
                _('Экспорт отчётов класса в CSV доступен с подпиской Teacher Pro.'),
            )
            return redirect('core:pricing')
        memberships = list(classroom.memberships.select_related('student').order_by('joined_at'))
        student_ids = [m.student_id for m in memberships]
        total_lessons = Lesson.objects.count()
        assignment_lesson_ids = list(classroom.assignments.values_list('lesson_id', flat=True))

        stats_map = {s.user_id: s for s in UserLearningStats.objects.filter(user_id__in=student_ids)}
        progress_by_student = {sid: [] for sid in student_ids}
        completed_by_student = {sid: set() for sid in student_ids}
        for p in UserLessonProgress.objects.filter(user_id__in=student_ids):
            progress_by_student[p.user_id].append(p)
            if p.is_completed:
                completed_by_student[p.user_id].add(p.lesson_id)

        response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
        safe_code = classroom.invite_code.replace('-', '_')
        response['Content-Disposition'] = f'attachment; filename="class_{safe_code}_report.csv"'
        writer = csv.writer(response)
        writer.writerow([
            'Student', 'Username', 'Email', 'XP', 'Streak (days)',
            'Completed Lessons', 'Total Lessons', 'Course %',
            'Avg Quiz %', 'Homework Done', 'Homework Total', 'Last Active',
        ])

        for m in memberships:
            st = stats_map.get(m.student_id)
            comp = len(completed_by_student[m.student_id])
            pct = round((comp / total_lessons) * 100) if total_lessons else 0
            attempts = [p for p in progress_by_student[m.student_id] if p.total_questions > 0]
            avg_q = round(sum((p.best_score / p.total_questions) * 100 for p in attempts) / len(attempts)) if attempts else ''
            hw_done = sum(1 for lid in assignment_lesson_ids if lid in completed_by_student[m.student_id])
            writer.writerow([
                _get_student_display_name(m.student),
                m.student.username,
                m.student.email,
                st.xp if st else 0,
                st.streak if st else 0,
                comp,
                total_lessons,
                f'{pct}%',
                f'{avg_q}%' if avg_q != '' else '',
                hw_done,
                len(assignment_lesson_ids),
                st.last_activity_date.isoformat() if (st and st.last_activity_date) else '',
            ])

        return response
