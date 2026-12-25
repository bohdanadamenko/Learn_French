from datetime import timedelta
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from .validators import validate_username_custom, CustomUsernameValidator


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

    @property
    def is_teacher(self) -> bool:
        return self.role == self.Role.TEACHER or self.is_staff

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
