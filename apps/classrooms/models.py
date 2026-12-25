import secrets
from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

INVITE_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'


def generate_invite_code() -> str:
    """Generate a short, human-friendly invite code like 'FR-7K2M'."""
    suffix = ''.join(secrets.choice(INVITE_ALPHABET) for _ in range(4))
    return f"FR-{suffix}"


class Classroom(models.Model):
    """A teacher-owned class where students join via invite code/link."""

    class Level(models.TextChoices):
        A1 = 'A1', 'A1 (Débutant)'
        A2 = 'A2', 'A2 (Élémentaire)'
        A1_A2 = 'A1-A2', 'A1–A2'
        B1 = 'B1', 'B1 (Intermédiaire)'

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='taught_classrooms',
        verbose_name=_('Учитель'),
    )
    name = models.CharField(
        max_length=150,
        verbose_name=_('Название класса'),
    )
    description = models.TextField(
        blank=True,
        verbose_name=_('Описание'),
    )
    level = models.CharField(
        max_length=20,
        choices=Level.choices,
        default=Level.A1,
        verbose_name=_('Уровень'),
    )
    invite_code = models.CharField(
        max_length=12,
        unique=True,
        db_index=True,
        editable=False,
        verbose_name=_('Код приглашения'),
    )
    is_active = models.BooleanField(default=True, verbose_name=_('Активен'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Создан'))

    class Meta:
        verbose_name = _('Класс')
        verbose_name_plural = _('Классы')
        ordering = ['-created_at']

    def _assign_unique_invite_code(self):
        for _ in range(20):
            code = generate_invite_code()
            if not Classroom.objects.filter(invite_code=code).exists():
                self.invite_code = code
                return
        self.invite_code = f"FR-{secrets.token_hex(3).upper()}"

    def regenerate_invite_code(self):
        self._assign_unique_invite_code()
        self.save(update_fields=['invite_code'])

    def save(self, *args, **kwargs):
        if not self.invite_code:
            self._assign_unique_invite_code()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.invite_code})"


class ClassroomMembership(models.Model):
    """Links a student to a classroom."""

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE,
        related_name='memberships',
        verbose_name=_('Класс'),
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='classroom_memberships',
        verbose_name=_('Ученик'),
    )
    joined_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Присоединился'))

    class Meta:
        verbose_name = _('Участник класса')
        verbose_name_plural = _('Участники классов')
        unique_together = ('classroom', 'student')
        ordering = ['joined_at']

    def __str__(self):
        return f"{self.student.username} -> {self.classroom.name}"


class ClassroomAssignment(models.Model):
    """A lesson assigned as homework by a teacher to a classroom."""

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE,
        related_name='assignments',
        verbose_name=_('Класс'),
    )
    lesson = models.ForeignKey(
        'lessons_app.Lesson',
        on_delete=models.CASCADE,
        related_name='classroom_assignments',
        verbose_name=_('Урок'),
    )
    note = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_('Комментарий учителя'),
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        verbose_name=_('Срок сдачи'),
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Назначено'))

    class Meta:
        verbose_name = _('Домашнее задание')
        verbose_name_plural = _('Домашние задания')
        unique_together = ('classroom', 'lesson')
        ordering = ['due_date', '-created_at']

    def __str__(self):
        return f"{self.classroom.name}: {self.lesson.data_lesson_id}"
