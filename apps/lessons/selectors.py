from django.db import DatabaseError
from django.db.models import Prefetch
from apps.quizzes.models import Question
from .fixture_fallback import (
    get_fallback_lesson,
    get_fallback_lessons,
    get_fallback_topics,
)
from .models import Lesson, Topic


def get_lessons_list():
    """Returns all lessons ordered by display order; falls back to in-memory fixture if DB is down."""
    try:
        return list(
            Lesson.objects.all()
            .select_related('topic')
            .prefetch_related(
                Prefetch(
                    'questions',
                    queryset=Question.objects.order_by('order').prefetch_related('choices'),
                )
            )
            .order_by('order')
        )
    except DatabaseError:
        return get_fallback_lessons()


def get_lesson_with_quiz(lesson_slug: str | None = None):
    """Returns a single lesson (by slug or first ordered) with quiz; falls back to fixture if DB is down."""
    try:
        qs = (
            Lesson.objects.all()
            .select_related('topic')
            .prefetch_related(
                Prefetch(
                    'questions',
                    queryset=Question.objects.order_by('order').prefetch_related('choices'),
                )
            )
        )
        if lesson_slug:
            return qs.filter(data_lesson_id=lesson_slug).first()
        return qs.order_by('order').first()
    except DatabaseError:
        return get_fallback_lesson(lesson_slug)


def get_topics_with_lessons():
    """Returns all topics with preloaded ordered lessons; falls back to fixture if DB is down."""
    try:
        sidebar_lessons = Lesson.objects.defer(
            'content_html',
            'content_html_uk',
            'content_html_ru',
            'content_html_en',
            'content_html_fr',
        ).order_by('order')
        return list(
            Topic.objects.all().prefetch_related(
                Prefetch('lessons', queryset=sidebar_lessons)
            ).order_by('order')
        )
    except DatabaseError:
        return get_fallback_topics()


def get_lessons_count() -> int:
    try:
        return Lesson.objects.count()
    except DatabaseError:
        return len(get_fallback_lessons())
