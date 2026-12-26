"""Idempotent script to audit & expand quiz question pools across all 96 lessons.

1. Imports curated 4-language (ru, uk, en, fr) questions from quiz_bank_part1 & quiz_bank_part2
   for all 52 core lessons that previously had 1-3 questions.
2. For all other lessons with < 8 questions and >= 4 aligned 4-language flashcards,
   generates authentic 4-language vocabulary/phrase questions from their flashcards
   (so every lesson has a rich 6-10 question pool for random drawing!).
"""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson
from apps.quizzes.models import Question, Choice
from apps.users.srs import extract_flashcards_from_html
from utils.quiz_bank_part1 import QUIZ_BANK_PART1
from utils.quiz_bank_part2 import QUIZ_BANK_PART2


def _norm(s: str) -> str:
    return ' '.join((s or '').strip().lower().split())


def _create_question(lesson, q_dict: dict, choices: list, order: int) -> bool:
    existing_norms = {
        _norm(q.text_ru or q.text or '')
        for q in lesson.questions.all()
    }
    if _norm(q_dict['ru']) in existing_norms:
        return False

    q = Question.objects.create(
        lesson=lesson,
        text=q_dict['ru'],
        text_ru=q_dict['ru'],
        text_uk=q_dict['uk'],
        text_en=q_dict['en'],
        text_fr=q_dict['fr'],
        order=order,
    )
    for choice_val, is_correct in choices:
        if isinstance(choice_val, dict):
            Choice.objects.create(
                question=q,
                text=choice_val['ru'],
                text_ru=choice_val['ru'],
                text_uk=choice_val['uk'],
                text_en=choice_val['en'],
                text_fr=choice_val['fr'],
                is_correct=is_correct,
            )
        else:
            Choice.objects.create(
                question=q,
                text=choice_val,
                text_ru=choice_val,
                text_uk=choice_val,
                text_en=choice_val,
                text_fr=choice_val,
                is_correct=is_correct,
            )
    return True


def expand_from_curated_banks() -> int:
    combined = {}
    combined.update(QUIZ_BANK_PART1)
    combined.update(QUIZ_BANK_PART2)

    added = 0
    for slug, q_list in combined.items():
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            print(f'[WARN] Lesson not found: {slug}')
            continue
        next_order = lesson.questions.count() + 1
        for q_dict, choices in q_list:
            if _create_question(lesson, q_dict, choices, next_order):
                added += 1
                next_order += 1
    return added


def expand_from_flashcards(target_min_questions: int = 8) -> int:
    added = 0
    for lesson in Lesson.objects.prefetch_related('questions').order_by('order'):
        current_count = lesson.questions.count()
        if current_count >= target_min_questions:
            continue

        cards_ru = extract_flashcards_from_html(lesson.content_html_ru or lesson.content_html or '')
        cards_uk = extract_flashcards_from_html(lesson.content_html_uk or '')
        cards_en = extract_flashcards_from_html(lesson.content_html_en or '')
        cards_fr = extract_flashcards_from_html(lesson.content_html_fr or '')

        n = min(len(cards_ru), len(cards_uk), len(cards_en), len(cards_fr))
        if n < 4:
            continue

        # Build aligned card tuples with unique French answers
        aligned = []
        seen_fr = set()
        for i in range(n):
            fr_ans = cards_ru[i]['back_fr'].strip()
            key = _norm(fr_ans)
            if not fr_ans or key in seen_fr or len(fr_ans) > 120:
                continue
            seen_fr.add(key)
            aligned.append({
                'fr': fr_ans,
                'ru': cards_ru[i]['front_text'].strip(),
                'uk': cards_uk[i]['front_text'].strip(),
                'en': cards_en[i]['front_text'].strip(),
                'fr_hint': cards_fr[i]['front_text'].strip(),
            })

        if len(aligned) < 4:
            continue

        next_order = current_count + 1
        for idx, item in enumerate(aligned):
            if current_count >= target_min_questions:
                break
            distractors = [c['fr'] for j, c in enumerate(aligned) if j != idx][:3]
            if len(distractors) < 3:
                continue

            q_dict = {
                'ru': f"Как сказать по-французски: «{item['ru']}»?",
                'uk': f"Як сказати французькою: «{item['uk']}»?",
                'en': f"How do you say in French: “{item['en']}”?",
                'fr': f"Quelle expression correspond à : « {item['fr_hint']} » ?",
            }
            choices = [(item['fr'], True)] + [(d, False) for d in distractors]
            if _create_question(lesson, q_dict, choices, next_order):
                added += 1
                current_count += 1
                next_order += 1

    return added


def main():
    c1 = expand_from_curated_banks()
    c2 = expand_from_flashcards(target_min_questions=8)
    print(f'Added curated questions: {c1}')
    print(f'Added flashcard-derived questions: {c2}')
    print(f'Total questions in DB now: {Question.objects.count()}')

    # Final integrity audit
    low = []
    broken = 0
    missing_tr = 0
    for l in Lesson.objects.prefetch_related('questions__choices').order_by('order'):
        qs = list(l.questions.all())
        if len(qs) < 6:
            low.append((l.order, l.data_lesson_id, len(qs)))
        for q in qs:
            ch = list(q.choices.all())
            if len([c for c in ch if c.is_correct]) != 1 or len(ch) < 2:
                broken += 1
            for lang in ('uk', 'en', 'fr', 'ru'):
                if not getattr(q, f'text_{lang}', ''):
                    missing_tr += 1
                for c in ch:
                    if not getattr(c, f'text_{lang}', ''):
                        missing_tr += 1
    print(f'Lessons with < 6 questions: {len(low)} {low}')
    print(f'Broken questions: {broken}, Missing translations: {missing_tr}')


if __name__ == '__main__':
    main()
