"""Idempotent script adding crisp commercial '.vc-card' visual summary cards to all remaining lessons (x4 languages)."""
import html as html_lib
import os
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson

AUTO_CARD_RE = re.compile(r'<!--VC_AUTO_START-->.*?<!--VC_AUTO_END-->\s*', re.S)
QUIZ_PREP_RE = re.compile(r'<div[^>]*data-quiz-prep="v1"[^>]*>.*?</div>\s*(?:</div>\s*)?', re.S | re.I)
TAG_RE = re.compile(r'<[^>]+>')
SPACE_RE = re.compile(r'\s+')
EMOJI_PREFIX_RE = re.compile(r'^[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\s]+')

CARD_TITLES = {
    'ru': 'Ключевое в уроке',
    'uk': 'Ключове в уроці',
    'en': 'Lesson Cheat-Sheet',
    'fr': 'L’essentiel de la leçon',
}

READING_RULES_CARD = {
    'title': {
        'ru': 'Главные правила чтения (буквосочетания)',
        'uk': 'Головні правила читання (буквосполучення)',
        'en': 'Core Reading Rules (Letter Combinations)',
        'fr': 'Règles de lecture essentielles',
    },
    'subtitle': {
        'ru': '6 комбинаций, которые встречаются почти в каждом французском слове.',
        'uk': '6 комбінацій, що зустрічаються майже в кожному французькому слові.',
        'en': '6 combinations that appear in almost every French word.',
        'fr': '6 combinaisons présentes dans presque chaque mot français.',
    },
    'items': {
        'ru': [
            ('OU → [у]', 'bonjour, vous, rouge'),
            ('AU / EAU → [о]', 'château, beaucoup, eau'),
            ('OI → [уа]', 'moi, trois, bonsoir'),
            ('AI / EI → [э]', 'français, maison, treize'),
            ('CH → [ш]', 'chat, chocolat, chaud'),
            ('GN → [нь]', 'champagne, montagne'),
        ],
        'uk': [
            ('OU → [у]', 'bonjour, vous, rouge'),
            ('AU / EAU → [о]', 'château, beaucoup, eau'),
            ('OI → [уа]', 'moi, trois, bonsoir'),
            ('AI / EI → [е]', 'français, maison, treize'),
            ('CH → [ш]', 'chat, chocolat, chaud'),
            ('GN → [нь]', 'champagne, montagne'),
        ],
        'en': [
            ('OU → [u]', 'bonjour, vous, rouge'),
            ('AU / EAU → [o]', 'château, beaucoup, eau'),
            ('OI → [wa]', 'moi, trois, bonsoir'),
            ('AI / EI → [ɛ]', 'français, maison, treize'),
            ('CH → [ʃ]', 'chat, chocolat, chaud'),
            ('GN → [ɲ]', 'champagne, montagne'),
        ],
        'fr': [
            ('OU → [u]', 'bonjour, vous, rouge'),
            ('AU / EAU → [o]', 'château, beaucoup, eau'),
            ('OI → [wa]', 'moi, trois, bonsoir'),
            ('AI / EI → [ɛ]', 'français, maison, treize'),
            ('CH → [ʃ]', 'chat, chocolat, chaud'),
            ('GN → [ɲ]', 'champagne, montagne'),
        ],
    },
}


VIDEO_CARD = {
    'title': {
        'ru': 'Как смотреть видео для максимального прогресса',
        'uk': 'Як дивитися відео для максимального прогресу',
        'en': 'How to Watch for Maximum Listening Progress',
        'fr': 'Comment regarder pour progresser vite',
    },
    'subtitle': {
        'ru': 'Короткая 4-шаговая методика активного погружения в живой французский.',
        'uk': 'Коротка 4-крокова методика активного занурення в живу французьку.',
        'en': 'A simple 4-step active immersion routine for real spoken French.',
        'fr': 'Méthode active en 4 étapes pour apprivoiser le français parlé.',
    },
    'items': {
        'ru': [
            ('1. Первый просмотр без пауз', 'Улавливайте общий смысл и интонацию, не переводя каждое слово.'),
            ('2. Включите французские субтитры', 'Связывайте звучание живой речи с написанием фраз.'),
            ('3. Техника Shadowing', 'Повторяйте короткие реплики вслух вслед за диктором.'),
            ('4. Запишите 3 живые фразы', 'Используйте их в тренажёре диалогов сразу после урока.'),
        ],
        'uk': [
            ('1. Перший перегляд без пауз', 'Уловлюйте загальний зміст та інтонацію, не перекладаючи кожне слово.'),
            ('2. Увімкніть французькі субтитри', 'Поєднуйте звучання живої мови з написанням фраз.'),
            ('3. Техніка Shadowing', 'Повторюйте короткі репліки вголос одразу за диктором.'),
            ('4. Запишіть 3 живі фрази', 'Використайте їх у тренажері діалогів одразу після уроку.'),
        ],
        'en': [
            ('1. Watch once without pausing', 'Focus on rhythm, tone, and general meaning first.'),
            ('2. Turn on French subtitles', 'Connect spoken pronunciation with written spelling.'),
            ('3. Shadowing technique', 'Repeat short lines out loud right after the speaker.'),
            ('4. Save 3 everyday phrases', 'Practice them in the Dialogue Trainer right after.'),
        ],
        'fr': [
            ('1. Premier visionnage sans pause', 'Captez le rythme, l’intonation et le sens global.'),
            ('2. Sous-titres en français', 'Reliez la prononciation naturelle à l’orthographe.'),
            ('3. Technique du Shadowing', 'Répétez de courtes phrases à voix haute après le locuteur.'),
            ('4. Notez 3 expressions clés', 'Réutilisez-les tout de suite dans le simulateur de dialogue.'),
        ],
    },
}


def _clean_text(s: str) -> str:
    s = html_lib.unescape(TAG_RE.sub(' ', s or ''))
    s = SPACE_RE.sub(' ', s).strip()
    return s


def _strip_leading_emoji(s: str) -> str:
    return EMOJI_PREFIX_RE.sub('', s or '').strip()


DECORATIVE_EMOJI_RE = re.compile(
    r'[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]+'
)
HEADING_OR_CALLOUT_RE = re.compile(
    r'(<(?:h2|h3)[^>]*>|<div[^>]*class="callout-title"[^>]*>)(.*?)(</(?:h2|h3)>|</div>)',
    re.S | re.I,
)

SHORT_TOPIC = {
    'ru': {1: 'Основы A1', 2: 'Грамматика A1–A2', 3: 'Глаголы и времена', 4: 'Лексика A1–A2', 5: 'Жизнь в Бельгии', 6: 'Живое общение', 7: 'Культура Бельгии', 8: 'Noël', 9: 'Уровень B1'},
    'uk': {1: 'Основи A1', 2: 'Граматика A1–A2', 3: 'Дієслова та часи', 4: 'Лексика A1–A2', 5: 'Життя в Бельгії', 6: 'Живе спілкування', 7: 'Культура Бельгії', 8: 'Noël', 9: 'Рівень B1'},
    'en': {1: 'Basics A1', 2: 'Grammar A1–A2', 3: 'Verbs & Tenses', 4: 'Vocabulary A1–A2', 5: 'Life in Belgium', 6: 'Real Dialogues', 7: 'Belgian Culture', 8: 'Noël', 9: 'Level B1'},
    'fr': {1: 'Bases A1', 2: 'Grammaire A1–A2', 3: 'Verbes et temps', 4: 'Vocabulaire A1–A2', 5: 'Vie en Belgique', 6: 'Dialogues réels', 7: 'Culture belge', 8: 'Noël', 9: 'Niveau B1'},
}


def _clean_sentence(txt: str, max_len: int) -> str:
    """Trim cleanly to a complete sentence or clause without awkward mid-word ellipsis."""
    txt = SPACE_RE.sub(' ', (txt or '')).strip()
    if len(txt) <= max_len:
        return txt
    # Prefer ending at a full sentence boundary
    for sep in ('. ', '! ', '? '):
        idx = txt.find(sep, 35, max_len)
        if idx != -1:
            return txt[:idx + 1].strip()
    # Otherwise cut at semicolon, em-dash, or comma cleanly
    for sep in ('; ', ' — ', ', '):
        idx = txt.rfind(sep, 25, max_len)
        if idx != -1:
            return txt[:idx].strip(' ,;—–-')
    return txt[:max_len].rsplit(' ', 1)[0].strip(' ,;—–-:')


def _polish_headings_and_callouts(html_str: str) -> str:
    """Remove cluttered decorative emojis from h2/h3/callout-title while keeping Belgian flag if present."""
    def _repl(m):
        open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
        # Keep Belgian flag 🇧🇪 if explicitly used in callout-belgium, strip other decorative clutter
        cleaned_inner = DECORATIVE_EMOJI_RE.sub('', inner)
        cleaned_inner = re.sub(r'^\s+', '', cleaned_inner)
        return f'{open_tag}{cleaned_inner}{close_tag}'
    return HEADING_OR_CALLOUT_RE.sub(_repl, html_str)


def _extract_subtitle(body_html: str) -> str:
    """Extract the first clean explanatory sentence without awkward truncation."""
    for m in re.finditer(r'<p[^>]*>(.*?)</p>', body_html, re.S | re.I):
        txt = _strip_leading_emoji(_clean_text(m.group(1)))
        if len(txt) < 28 or txt.startswith(('Нажимайте', 'Натискайте', 'Click', 'Cliquez')):
            continue
        return _clean_sentence(txt, 155)
    return ''


def _extract_key_pairs(body_html: str) -> list[tuple[str, str]]:
    """Extract up to 6 clean (head, detail) pairs from lesson HTML (excluding quiz-prep blocks)."""
    # Remove quiz-prep block so quiz questions never leak into the visual card
    clean_html = QUIZ_PREP_RE.sub('', body_html)
    pairs: list[tuple[str, str]] = []
    seen: set[str] = set()

    def _add(head: str, detail: str):
        head = _strip_leading_emoji(_clean_text(head)).strip(' :—–-•')
        detail = _strip_leading_emoji(_clean_text(detail)).strip(' :—–-•')
        if not head or len(head) < 2 or len(head) > 68:
            return
        if '?' in head and len(head) > 38:
            return
        # Skip meta headings
        low = head.lower()
        if any(low.startswith(x) for x in ('внимание', 'увага', 'note', 'astuce', 'совет', 'порада', 'tip', 'важно')):
            return
        key = low[:28]
        if key in seen:
            return
        if len(detail) > 90:
            detail = _clean_sentence(detail, 90)
        seen.add(key)
        pairs.append((head, detail))

    # Pattern 1: <li><strong>HEAD</strong> — detail</li> or <li><strong>HEAD</strong> (detail)</li>
    for m in re.finditer(r'<li[^>]*>(.*?)</li>', clean_html, re.S | re.I):
        li = m.group(1)
        sm = re.search(r'<strong[^>]*>(.*?)</strong>(.*)', li, re.S | re.I)
        if sm:
            head = sm.group(1)
            rest = sm.group(2)
            _add(head, rest)
            if len(pairs) >= 6:
                return pairs

    # Pattern 1b: <div><strong>HEAD</strong><br>detail</div> (used in conjugation-grid / vocab blocks)
    if len(pairs) < 6:
        for m in re.finditer(r'<div[^>]*>\s*<strong[^>]*>(.*?)</strong>\s*(?:<br\s*/?>|=|:|—|–|-)\s*(.*?)</div>', clean_html, re.S | re.I):
            _add(m.group(1), m.group(2))
            if len(pairs) >= 6:
                return pairs

    # Pattern 2: <div class="phrase-card"> or <div class="example-box"> or <div class="conjugation-grid">
    if len(pairs) < 6:
        for m in re.finditer(r'<div[^>]*class="[^"]*(?:phrase-card|conjugation-grid|vocab-card|dialogue-line|example-box)[^"]*"[^>]*>(.*?)</div>', clean_html, re.S | re.I):
            block = m.group(1)
            for sm in re.finditer(r'<strong[^>]*>(.*?)</strong>([^<]{3,140})', block, re.S | re.I):
                _add(sm.group(1), sm.group(2))
                if len(pairs) >= 6:
                    return pairs

    # Pattern 3: <strong>HEAD</strong> — detail anywhere in <p> or <div>
    if len(pairs) < 6:
        for m in re.finditer(r'<strong[^>]*>(.*?)</strong>\s*(?:—|–|-|:|➔|→|\()\s*([^<\n]{3,120})', clean_html, re.S | re.I):
            _add(m.group(1), m.group(2).rstrip(')'))
            if len(pairs) >= 6:
                return pairs

    # Pattern 4: plain <li> with em-dash or colon separator
    if len(pairs) < 6:
        for m in re.finditer(r'<li[^>]*>(.*?)</li>', clean_html, re.S | re.I):
            txt = _clean_text(m.group(1))
            for sep in (' — ', ' – ', ' : ', ': ', ' - '):
                if sep in txt:
                    h, d = txt.split(sep, 1)
                    _add(h, d)
                    break
            if len(pairs) >= 6:
                return pairs

    # Pattern 5: Fallback to clean <h3> headings in the lesson so every card has rich structure
    if len(pairs) < 4:
        for m in re.finditer(r'<h3[^>]*>(.*?)</h3>', clean_html, re.S | re.I):
            txt = _strip_leading_emoji(_clean_text(m.group(1)))
            txt = re.sub(r'^\d+\.\s*', '', txt)
            if txt and len(txt) <= 65:
                _add(txt, '')
            if len(pairs) >= 6:
                return pairs

    return pairs[:6]


def _render_summary_card(title: str, subtitle: str, items: list[tuple[str, str]], badge: str) -> str:
    tiles = []
    for head, detail in items:
        detail_html = f'<div class="vc-tile-sub">{html_lib.escape(detail)}</div>' if detail else ''
        tiles.append(
            '<div class="vc-tile">'
            f'<div class="vc-tile-head">{html_lib.escape(head)}</div>'
            f'{detail_html}'
            '</div>'
        )
    sub_html = f'<p class="vc-subtitle">{html_lib.escape(subtitle)}</p>' if subtitle else ''
    return (
        '<!--VC_AUTO_START-->'
        '<section class="vc-card vc-card-summary" data-lesson-card="v3">'
        '<div class="vc-head">'
        '<div>'
        f'<h3 class="vc-title">{html_lib.escape(title)}</h3>'
        f'{sub_html}'
        '</div>'
        f'<span class="vc-topic-badge">{html_lib.escape(badge)}</span>'
        '</div>'
        '<div class="vc-grid">'
        + ''.join(tiles) +
        '</div>'
        '</section>'
        '<!--VC_AUTO_END-->\n'
    )


def main():
    lessons = list(Lesson.objects.select_related('topic').order_by('topic__order', 'order'))
    updated = 0
    skipped_bespoke = 0
    low_items = []

    for lesson in lessons:
        # Polish headings & callout titles in ALL 102 lessons (including the 20 bespoke verb lessons)
        is_bespoke = 'data-verb-diagram="v3"' in (lesson.content_html_ru or '')
        if is_bespoke:
            for lang in ('ru', 'uk', 'en', 'fr'):
                raw = getattr(lesson, f'content_html_{lang}', None) or ''
                setattr(lesson, f'content_html_{lang}', _polish_headings_and_callouts(raw))
            lesson.content_html = lesson.content_html_ru
            lesson.save(update_fields=[
                'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
            ])
            skipped_bespoke += 1
            continue

        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            cleaned = _polish_headings_and_callouts(AUTO_CARD_RE.sub('', raw).lstrip())
            topic_title = SHORT_TOPIC.get(lang, SHORT_TOPIC['ru']).get(
                lesson.topic.order,
                _strip_leading_emoji(getattr(lesson.topic, f'title_{lang}', None) or lesson.topic.title_ru)
            )

            if lesson.data_lesson_id == 'lesson1':
                card = _render_summary_card(
                    READING_RULES_CARD['title'][lang],
                    READING_RULES_CARD['subtitle'][lang],
                    READING_RULES_CARD['items'][lang],
                    topic_title,
                )
            elif lesson.data_lesson_id == 'lesson-video':
                card = _render_summary_card(
                    VIDEO_CARD['title'][lang],
                    VIDEO_CARD['subtitle'][lang],
                    VIDEO_CARD['items'][lang],
                    topic_title,
                )
            else:
                subtitle = _extract_subtitle(cleaned)
                items = _extract_key_pairs(cleaned)
                if lang == 'ru' and len(items) < 4:
                    low_items.append((lesson.data_lesson_id, len(items)))
                card = _render_summary_card(
                    CARD_TITLES[lang],
                    subtitle,
                    items,
                    topic_title,
                )
            setattr(lesson, f'content_html_{lang}', card + cleaned)

        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        updated += 1

    print(f'Skipped bespoke verb/tense cards: {skipped_bespoke}')
    print(f'Injected commercial summary cards into: {updated} lessons (total covered: {skipped_bespoke + updated}/{len(lessons)})')
    if low_items:
        print(f'Lessons with <4 extracted items ({len(low_items)}):', low_items)
    else:
        print('All 82 lessons have 4-6 crisp visual items!')


if __name__ == '__main__':
    main()
