"""Idempotent script unifying all verb lessons (être, avoir, -ER, -IR, etc.) into Topic 3."""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson, Topic


def main():
    topic_verbs = Topic.objects.filter(order=3).first()
    if not topic_verbs:
        print('[ERROR] Topic 3 not found')
        return

    # Move être (lesson3) and avoir (lesson-avoir) to the very top of Topic 3
    moved = []
    for slug in ('lesson3', 'lesson-avoir'):
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if lesson and lesson.topic_id != topic_verbs.id:
            lesson.topic = topic_verbs
            lesson.save(update_fields=['topic'])
            moved.append(slug)

    # Re-sequence Topic 3 so être & avoir come first, followed by the rest in their original order
    priority = {'lesson3': 0, 'lesson-avoir': 1}
    t3_lessons = list(Lesson.objects.filter(topic=topic_verbs).order_by('order', 'id'))
    t3_lessons.sort(key=lambda x: (priority.get(x.data_lesson_id, 100), x.order, x.id))

    # Re-sequence all lessons globally by topic.order so global order stays monotonic
    global_order = 1
    for topic in Topic.objects.order_by('order'):
        if topic.id == topic_verbs.id:
            ordered = t3_lessons
        else:
            ordered = list(Lesson.objects.filter(topic=topic).order_by('order', 'id'))
        for lesson in ordered:
            if lesson.order != global_order:
                lesson.order = global_order
                lesson.save(update_fields=['order'])
            global_order += 1

    print(f'Moved into Topic 3: {moved}. Topic 3 now has {len(t3_lessons)} unified verb lessons:')
    for l in t3_lessons[:6]:
        print(f'  [{l.order}] {l.data_lesson_id} — {l.title_ru}')


if __name__ == '__main__':
    main()
