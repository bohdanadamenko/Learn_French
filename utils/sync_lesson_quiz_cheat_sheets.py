"""Idempotent script to ensure every lesson contains all facts/phrases tested in its quiz.

For every lesson where one or more quiz questions test a rule, phrase, or fact not yet
explicitly present in the lesson HTML, this script appends a clean, localized
'Key Rules & Phrases to Remember' summary box (data-quiz-prep="v1") across all 4 languages
(ru, uk, en, fr).
"""
import html as html_lib
import os
import re
import sys
import unicodedata
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from django.utils.html import strip_tags
from apps.lessons.models import Lesson

BOX_RE = re.compile(r'\s*<div[^>]*data-quiz-prep="v1"[^>]*>.*?</div>\s*$', re.S | re.I)

BOX_TITLES = {
    'ru': '📌 Ключевые правила и фразы к уроку',
    'uk': '📌 Ключові правила та фрази уроку',
    'en': '📌 Key Rules & Phrases to Remember',
    'fr': '📌 Points clés et expressions à retenir',
}

STOP = {
    'le', 'la', 'les', 'un', 'une', 'des', 'du', 'de', 'd', 'l', 'au', 'aux', 'a',
    'je', 'tu', 'il', 'elle', 'on', 'nous', 'vous', 'ils', 'elles',
    'ce', 'cet', 'cette', 'ces', 'mon', 'ma', 'mes', 'ton', 'ta', 'tes', 'son', 'sa', 'ses',
    'et', 'ou', 'en', 'dans', 'sur', 'pour', 'par', 'avec', 'sans', 'ne', 'pas', 'plus',
    'est', 'sont', 'etre', 'avoir', 'faire', 'aller', 'que', 'qui', 'quoi', 'comment',
    's', 'il', 'plait', 'svp', 'oui', 'non', 'c', 'j', 'n', 'm', 't',
    'в', 'на', 'и', 'с', 'по', 'для', 'от', 'из', 'к', 'не', 'это', 'что', 'как', 'или',
}


def norm(s: str) -> str:
    s = strip_tags(s or '')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii').lower()
    s = re.sub(r'[^a-z0-9\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def norm_raw(s: str) -> str:
    s = strip_tags(s or '').lower()
    s = re.sub(r'[^\w\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def is_question_covered(lesson_body_ru: str, lesson_body_fr: str, q) -> bool:
    correct = [c for c in q.choices.all() if c.is_correct]
    if not correct:
        return True
    ans_fr = (correct[0].text_fr or correct[0].text or '').strip()
    ans_ru = (correct[0].text_ru or correct[0].text or '').strip()

    ans_norm = norm(ans_fr)
    tokens = [t for t in ans_norm.split() if len(t) >= 3 and t not in STOP]
    if ans_norm and ans_norm in lesson_body_fr:
        return True
    if tokens:
        hits = sum(1 for t in tokens if re.search(rf'\b{re.escape(t)}\b', lesson_body_fr))
        if hits >= max(1, (len(tokens) + 1) // 2):
            return True
    elif ans_norm:
        if re.search(rf'\b{re.escape(ans_norm)}\b', lesson_body_fr):
            return True

    ru_tokens = [t for t in norm_raw(ans_ru).split() if len(t) >= 4 and t not in STOP]
    if ru_tokens:
        hits_ru = sum(1 for t in ru_tokens if t in lesson_body_ru)
        if hits_ru >= max(1, (len(ru_tokens) + 1) // 2):
            return True

    return False


def build_prep_box(lang: str, items: list[tuple[str, str]]) -> str:
    title = BOX_TITLES[lang]
    li_html = []
    for q_text, ans_text in items:
        q_esc = html_lib.escape(q_text)
        a_esc = html_lib.escape(ans_text)
        li_html.append(
            f'<li style="margin-bottom:8px; line-height:1.5;">'
            f'<span>{q_esc}</span> — <strong style="color:var(--accent-blue, #007AFF);">{a_esc}</strong>'
            f'</li>'
        )
    return (
        '\n<div data-quiz-prep="v1" style="margin-top:28px; padding:18px 20px; border-radius:16px; '
        'border:1px solid rgba(0, 122, 255, 0.25); background:rgba(0, 122, 255, 0.05);">'
        f'<h3 style="margin:0 0 12px; font-size:1.05rem;">{html_lib.escape(title)}</h3>'
        f'<ul style="margin:0; padding-left:20px;">{"".join(li_html)}</ul>'
        '</div>'
    )


def main():
    updated_lessons = 0
    total_added_items = 0

    for lesson in Lesson.objects.prefetch_related('questions__choices').order_by('order'):
        # Strip any previous v1 prep box before auditing base content
        base_html = {}
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            base_html[lang] = BOX_RE.sub('', raw).rstrip()

        body_ru = norm_raw(base_html['ru'] or lesson.content_html or '')
        body_fr = norm(base_html['ru'] or '') + ' ' + norm(base_html['fr'] or '')

        missing_qs = []
        for q in lesson.questions.all():
            if not is_question_covered(body_ru, body_fr, q):
                missing_qs.append(q)

        if not missing_qs:
            continue

        for lang in ('ru', 'uk', 'en', 'fr'):
            items = []
            for q in missing_qs:
                correct = [c for c in q.choices.all() if c.is_correct]
                if not correct:
                    continue
                q_txt = (getattr(q, f'text_{lang}', None) or q.text or '').strip()
                a_txt = (getattr(correct[0], f'text_{lang}', None) or correct[0].text or '').strip()
                if q_txt and a_txt:
                    items.append((q_txt, a_txt))
            if items and base_html[lang]:
                setattr(lesson, f'content_html_{lang}', base_html[lang] + build_prep_box(lang, items))

        # Keep default content_html aligned with ru
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html',
            'content_html_ru',
            'content_html_uk',
            'content_html_en',
            'content_html_fr',
        ])
        updated_lessons += 1
        total_added_items += len(missing_qs)

    print(f'Enriched {updated_lessons} lessons with {total_added_items} localized quiz recap items.')


if __name__ == '__main__':
    main()
