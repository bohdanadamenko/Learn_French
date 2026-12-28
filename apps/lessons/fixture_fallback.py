"""In-memory read-only fallback loader from initial_lessons.json when PostgreSQL is unavailable."""
import json
from functools import lru_cache
from pathlib import Path
from django.conf import settings
from django.utils.text import slugify


class _RelatedList:
    """Mimics a Django RelatedManager (.all(), .count(), iteration) for templates."""
    def __init__(self, items):
        self._items = list(items)

    def all(self):
        return self._items

    def count(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __len__(self):
        return len(self._items)


class FallbackChoice:
    def __init__(self, pk, fields):
        self.pk = pk
        self.id = pk
        self.text = fields.get('text', '')
        self.text_ru = fields.get('text_ru') or self.text
        self.text_uk = fields.get('text_uk') or self.text
        self.text_en = fields.get('text_en') or self.text
        self.text_fr = fields.get('text_fr') or self.text
        self.is_correct = bool(fields.get('is_correct', False))


class FallbackQuestion:
    def __init__(self, pk, fields, choices):
        self.pk = pk
        self.id = pk
        self.order = fields.get('order', 0)
        self.text = fields.get('text', '')
        self.text_ru = fields.get('text_ru') or self.text
        self.text_uk = fields.get('text_uk') or self.text
        self.text_en = fields.get('text_en') or self.text
        self.text_fr = fields.get('text_fr') or self.text
        self.choices = _RelatedList(choices)
        self.lesson = None


class FallbackLesson:
    def __init__(self, pk, fields, topic, questions):
        self.pk = pk
        self.id = pk
        self.data_lesson_id = fields.get('data_lesson_id', '')
        self.order = fields.get('order', 0)
        self.title = fields.get('title', '')
        self.title_ru = fields.get('title_ru') or self.title
        self.title_uk = fields.get('title_uk') or self.title
        self.title_en = fields.get('title_en') or self.title
        self.title_fr = fields.get('title_fr') or self.title
        self.content_html = fields.get('content_html', '')
        self.content_html_ru = fields.get('content_html_ru') or self.content_html
        self.content_html_uk = fields.get('content_html_uk') or self.content_html
        self.content_html_en = fields.get('content_html_en') or self.content_html
        self.content_html_fr = fields.get('content_html_fr') or self.content_html
        self.topic = topic
        self.topic_id = topic.id if topic else None
        for q in questions:
            q.lesson = self
        self.questions = _RelatedList(questions)


class FallbackTopic:
    def __init__(self, pk, fields):
        self.pk = pk
        self.id = pk
        self.title = fields.get('title', '')
        self.title_ru = fields.get('title_ru') or self.title
        self.title_uk = fields.get('title_uk') or self.title
        self.title_en = fields.get('title_en') or self.title
        self.title_fr = fields.get('title_fr') or self.title
        self.emoji = fields.get('emoji', '📁')
        self.order = fields.get('order', 0)
        self.lessons = _RelatedList([])

    @property
    def slug(self) -> str:
        combined = " ".join(filter(None, [self.title_en, self.title_fr, self.title])).lower()
        keyword_slugs = [
            (("noël", "noel", "різдв", "рождеств", "christmas"), "noel"),
            (("basics", "premiers pas"), "basics"),
            (("grammar", "grammaire"), "grammar"),
            (("verbs", "verbes"), "verbs"),
            (("vocabulary", "vocabulaire"), "vocabulary"),
            (("belgian french", "life in belgium", "français belge"), "belgium"),
            (("conversation", "dialogues"), "conversation"),
            (("culture", "patrimoine"), "culture"),
            (("b1", "intermédiaire", "intermediate"), "b1"),
        ]
        for keywords, target_slug in keyword_slugs:
            if any(kw in combined for kw in keywords):
                return target_slug
        return slugify(self.title_en or self.title_fr or self.title) or f"topic-{self.order or self.pk}"


@lru_cache(maxsize=1)
def _load_fixture_cache():
    fixture_path = Path(settings.BASE_DIR) / 'apps' / 'lessons' / 'fixtures' / 'initial_lessons.json'
    raw = json.loads(fixture_path.read_text(encoding='utf-8'))

    topics_by_pk = {}
    choices_by_q = {}
    questions_by_lesson = {}
    raw_lessons = []

    for obj in raw:
        model = obj.get('model')
        pk = obj.get('pk')
        fields = obj.get('fields', {})
        if model == 'lessons_app.topic':
            topics_by_pk[pk] = FallbackTopic(pk, fields)
        elif model == 'quizzes.choice':
            choices_by_q.setdefault(fields.get('question'), []).append(FallbackChoice(pk, fields))
        elif model == 'quizzes.question':
            questions_by_lesson.setdefault(fields.get('lesson'), []).append((pk, fields))
        elif model == 'lessons_app.lesson':
            raw_lessons.append((pk, fields))

    lessons_list = []
    lessons_by_slug = {}
    lessons_by_topic = {}
    all_questions = []

    for pk, fields in raw_lessons:
        topic = topics_by_pk.get(fields.get('topic'))
        q_objs = []
        for q_pk, q_fields in sorted(questions_by_lesson.get(pk, []), key=lambda x: x[1].get('order', 0)):
            q_obj = FallbackQuestion(q_pk, q_fields, choices_by_q.get(q_pk, []))
            q_objs.append(q_obj)
            all_questions.append(q_obj)
        lesson = FallbackLesson(pk, fields, topic, q_objs)
        lessons_list.append(lesson)
        lessons_by_slug[lesson.data_lesson_id] = lesson
        if topic:
            lessons_by_topic.setdefault(topic.id, []).append(lesson)

    lessons_list.sort(key=lambda l: l.order)
    topics_list = sorted(topics_by_pk.values(), key=lambda t: t.order)
    for t in topics_list:
        t_lessons = sorted(lessons_by_topic.get(t.id, []), key=lambda l: l.order)
        t.lessons = _RelatedList(t_lessons)

    return topics_list, lessons_list, lessons_by_slug, all_questions


def get_fallback_topics():
    return _load_fixture_cache()[0]


def get_fallback_lessons():
    return _load_fixture_cache()[1]


def get_fallback_lesson(slug: str | None = None):
    _, lessons_list, lessons_by_slug, _ = _load_fixture_cache()
    if slug:
        return lessons_by_slug.get(slug)
    return lessons_list[0] if lessons_list else None


def get_fallback_questions():
    return _load_fixture_cache()[3]
