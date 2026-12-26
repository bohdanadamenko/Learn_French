"""Email notifications for classroom homework, custom lessons, and teacher reviews."""
import logging
from django.conf import settings
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.translation import gettext as _

from apps.lessons.templatetags.lesson_filters import localized

logger = logging.getLogger(__name__)


def _student_emails_for_classroom(classroom) -> list[str]:
    return [
        email.strip()
        for email in classroom.memberships.select_related('student')
        .exclude(student__email='')
        .values_list('student__email', flat=True)
        if email and email.strip()
    ]


def _safe_send(subject: str, body: str, recipients: list[str]) -> int:
    if not recipients:
        return 0
    try:
        return send_mail(
            subject=subject,
            message=body,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@learn-french.be'),
            recipient_list=recipients,
            fail_silently=True,
        )
    except Exception:
        logger.exception("Failed to send classroom notification email")
        return 0


def notify_new_homework(request, classroom, assignment) -> int:
    """Notify enrolled students with email when a teacher assigns a new lesson."""
    recipients = _student_emails_for_classroom(classroom)
    if not recipients:
        return 0

    lesson_title = localized(assignment.lesson, 'title')
    classroom_url = request.build_absolute_uri(
        reverse('classrooms:detail', kwargs={'pk': classroom.pk})
    )
    lesson_url = request.build_absolute_uri(
        reverse('core:lesson_detail', kwargs={'lesson_slug': assignment.lesson.data_lesson_id})
    )

    lines = [
        _('Здравствуйте!'),
        '',
        _('Учитель назначил новое домашнее задание в классе «%(classroom)s»:') % {
            'classroom': classroom.name,
        },
        f"• {lesson_title}",
    ]
    if assignment.due_date:
        lines.append(_('Срок сдачи: %(date)s') % {'date': assignment.due_date.strftime('%d.%m.%Y')})
    if assignment.note:
        lines.append(_('Комментарий учителя: %(note)s') % {'note': assignment.note})

    lines.extend([
        '',
        _('Открыть урок: %(url)s') % {'url': lesson_url},
        _('Перейти в класс: %(url)s') % {'url': classroom_url},
        '',
        '— FrenchLessons (learn-french.be)',
    ])

    subject = _('[%(classroom)s] Новое домашнее задание: %(lesson)s') % {
        'classroom': classroom.name,
        'lesson': lesson_title,
    }
    return _safe_send(subject, '\n'.join(lines), recipients)


def notify_new_custom_lesson(request, classroom, custom_lesson) -> int:
    """Notify enrolled students when a teacher publishes a custom lesson/assignment."""
    recipients = _student_emails_for_classroom(classroom)
    if not recipients:
        return 0

    detail_url = request.build_absolute_uri(
        reverse('classrooms:custom_lesson_detail', kwargs={
            'pk': classroom.pk,
            'custom_id': custom_lesson.pk,
        })
    )

    lines = [
        _('Здравствуйте!'),
        '',
        _('В классе «%(classroom)s» опубликован новый авторский урок:') % {
            'classroom': classroom.name,
        },
        f"• {custom_lesson.title}",
    ]
    if custom_lesson.due_date:
        lines.append(_('Срок сдачи: %(date)s') % {'date': custom_lesson.due_date.strftime('%d.%m.%Y')})

    lines.extend([
        '',
        _('Открыть задание: %(url)s') % {'url': detail_url},
        '',
        '— FrenchLessons (learn-french.be)',
    ])

    subject = _('[%(classroom)s] Новый авторский урок: %(title)s') % {
        'classroom': classroom.name,
        'title': custom_lesson.title,
    }
    return _safe_send(subject, '\n'.join(lines), recipients)


def notify_submission_reviewed(request, submission) -> int:
    """Notify the student when their teacher grades or comments on a written submission."""
    student_email = (submission.student.email or '').strip()
    if not student_email:
        return 0

    custom_lesson = submission.custom_lesson
    classroom = custom_lesson.classroom
    detail_url = request.build_absolute_uri(
        reverse('classrooms:custom_lesson_detail', kwargs={
            'pk': classroom.pk,
            'custom_id': custom_lesson.pk,
        })
    )

    lines = [
        _('Здравствуйте!'),
        '',
        _('Учитель проверил вашу работу по уроку «%(title)s» в классе «%(classroom)s».') % {
            'title': custom_lesson.title,
            'classroom': classroom.name,
        },
    ]
    if submission.grade:
        lines.append(_('Оценка: %(grade)s') % {'grade': submission.grade})
    if submission.teacher_feedback:
        lines.append(_('Комментарий учителя: %(note)s') % {'note': submission.teacher_feedback})

    lines.extend([
        '',
        _('Посмотреть результат: %(url)s') % {'url': detail_url},
        '',
        '— FrenchLessons (learn-french.be)',
    ])

    subject = _('[%(classroom)s] Работа проверена: %(title)s') % {
        'classroom': classroom.name,
        'title': custom_lesson.title,
    }
    return _safe_send(subject, '\n'.join(lines), [student_email])
