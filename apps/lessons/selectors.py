from django.db.models import QuerySet, Prefetch
from apps.quizzes.models import Question
from .models import Lesson, Topic


def get_lessons_list() -> QuerySet[Lesson]:
    """
    Returns all lessons ordered by their display order, with topic, questions,
    and choices preloaded to avoid N+1 database queries.
    """
    return (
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


def get_lesson_with_quiz(lesson_slug: str | None = None) -> Lesson | None:
    """
    Returns a single lesson (by slug, or the first ordered lesson) with its topic,
    questions, and choices preloaded.
    """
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


def get_topics_with_lessons() -> QuerySet[Topic]:
    """
    Returns all topics with preloaded ordered lessons (deferring heavy HTML bodies for sidebar).
    """
    sidebar_lessons = Lesson.objects.defer(
        'content_html',
        'content_html_uk',
        'content_html_ru',
        'content_html_en',
        'content_html_fr',
    ).order_by('order')
    return Topic.objects.all().prefetch_related(
        Prefetch('lessons', queryset=sidebar_lessons)
    ).order_by('order')


