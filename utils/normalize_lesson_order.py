"""
Normalize lesson `order` values across all 8 topics into a clean, duplicate-free
pedagogical progression (A1 -> A2) numbered sequentially from 1 to N.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learn_french.settings")
django.setup()

from apps.lessons.models import Topic, Lesson


PEDAGOGICAL_ORDER = {
    1: [
        "lesson1",
        "lesson2",
        "lesson-numbers-100",
        "lesson-time",
        "lesson-days-months-dates",
    ],
    2: [
        "lesson-articles-basic",
        "lesson3",
        "lesson-avoir",
        "lesson-cest-il-y-a",
        "lesson4",
        "lesson-negation",
        "lesson-partitive",
        "lesson-possessives",
        "lesson-demonstratives",
        "lesson-pronouns-toniques",
        "lesson-complex-negation",
        "lesson-pronouns-cod-coi",
        "lesson-pronouns-y-en",
        "lesson-comparatif-superlatif",
        "lesson-relatifs-qui-que-ou",
        "lesson-time-markers",
        "lesson-adverbs-quantity",
        "lesson-indefinites-tout-chaque",
        "lesson-connectors-si-clauses",
    ],
    3: [
        "lesson-er-verbs",
        "lesson-ir-verbs",
        "lesson-aller",
        "lesson-faire",
        "lesson-modals",
        "lesson-key-irregular-verbs",
        "lesson-savoir-connaitre-3rd-group",
        "lesson-questions",
        "lesson-question-words",
        "lesson-reflexive",
        "lesson-imperatif",
        "lesson-futur-proche",
        "lesson-passe-recent-present-continu",
        "lesson-passe-compose",
        "lesson-imparfait",
        "lesson-futur-simple",
        "lesson-conditionnel",
        "lesson-reported-speech-a2",
    ],
    4: [
        "lesson-adjectives",
        "lesson-colors-antonyms",
        "lesson-prepositions",
        "lesson-family-appearance",
        "lesson-professions-studies",
        "lesson-body-health",
        "lesson-daily-routine",
        "lesson-countries-nationalities",
        "lesson-weather",
        "lesson-house-rooms",
        "lesson-clothes",
        "lesson-food-tastes",
        "lesson-market-bakery",
        "lesson-cafe",
        "lesson-shopping",
        "lesson-directions",
        "lesson-transport",
        "lesson-hobbies-sport",
        "lesson-movies",
        "lesson-holidays-hotel",
        "lesson-tech-internet",
        "lesson-video",
    ],
}


def normalize_order():
    seq = 1
    updated = 0
    for topic in Topic.objects.all().order_by("order", "id"):
        if topic.order in PEDAGOGICAL_ORDER:
            desired_ids = PEDAGOGICAL_ORDER[topic.order]
            seen = set()
            for lid in desired_ids:
                lesson = Lesson.objects.filter(topic=topic, data_lesson_id=lid).first()
                if lesson:
                    if lesson.order != seq:
                        lesson.order = seq
                        lesson.save(update_fields=["order"])
                        updated += 1
                    seen.add(lesson.id)
                    seq += 1
            # Any extra lessons in this topic not listed above
            for lesson in topic.lessons.exclude(id__in=seen).order_by("order", "id"):
                if lesson.order != seq:
                    lesson.order = seq
                    lesson.save(update_fields=["order"])
                    updated += 1
                seq += 1
        else:
            for lesson in topic.lessons.all().order_by("order", "id"):
                if lesson.order != seq:
                    lesson.order = seq
                    lesson.save(update_fields=["order"])
                    updated += 1
                seq += 1

    print(f"Normalized order for {seq - 1} lessons ({updated} updated).")


if __name__ == "__main__":
    normalize_order()
