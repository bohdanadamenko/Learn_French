"""Idempotent script adding crisp responsive SVG conjugation ending diagrams to core verb lessons."""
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

DIAGRAM_RE = re.compile(r'<div[^>]*data-verb-diagram="v1"[^>]*>.*?</div>\s*', re.S | re.I)


def _svg_card(title: str, subtitle: str, stem_label: str, rows: list[tuple[str, str, str, bool]], footer_note: str) -> str:
    """Build a crisp dark-glass responsive SVG infographic highlighting stem + colored endings."""
    # 2 columns x 3 rows of pronoun cards inside viewBox 0 0 680 286
    boxes = []
    for idx, (pron, stem, ending, is_silent) in enumerate(rows):
        col = idx // 3
        row = idx % 3
        x = 24 + col * 322
        y = 92 + row * 48
        badge = '<text x="{bx}" y="{by}" fill="#FBBF24" font-size="11" font-weight="700" font-family="system-ui,sans-serif">🔇</text>'.format(
            bx=x + 280, by=y + 25
        ) if is_silent else ''
        boxes.append(
            f'<rect x="{x}" y="{y}" width="306" height="38" rx="10" fill="#1E293B" stroke="rgba(148,163,184,0.22)" stroke-width="1"/>'
            f'<text x="{x + 14}" y="{y + 24}" fill="#94A3B8" font-size="13.5" font-weight="700" font-family="system-ui,sans-serif">{pron}</text>'
            f'<text x="{x + 112}" y="{y + 24}" fill="#E2E8F0" font-size="15" font-weight="700" font-family="system-ui,sans-serif">{stem}<tspan fill="#34D399" font-weight="800">{ending}</tspan></text>'
            f'<rect x="{x + 216}" y="{y + 7}" width="58" height="24" rx="7" fill="rgba(16,185,129,0.18)" stroke="rgba(52,211,153,0.45)" stroke-width="1"/>'
            f'<text x="{x + 245}" y="{y + 23}" text-anchor="middle" fill="#34D399" font-size="12.5" font-weight="800" font-family="ui-monospace,monospace">-{ending.strip()}</text>'
            f'{badge}'
        )

    svg = (
        '<svg viewBox="0 0 680 282" xmlns="http://www.w3.org/2000/svg" '
        'style="width:100%; max-width:680px; height:auto; display:block; margin:0 auto; border-radius:18px; '
        'box-shadow:0 12px 30px rgba(15,23,42,0.22);">'
        '<defs><linearGradient id="vgBg" x1="0%" y1="0%" x2="100%" y2="100%">'
        '<stop offset="0%" stop-color="#0F172A"/><stop offset="100%" stop-color="#1E1B4B"/>'
        '</linearGradient></defs>'
        '<rect width="680" height="282" rx="18" fill="url(#vgBg)"/>'
        '<rect x="0" y="0" width="680" height="5" fill="#3B82F6"/>'
        f'<text x="24" y="34" fill="#F8FAFC" font-size="17" font-weight="800" font-family="system-ui,sans-serif">{title}</text>'
        f'<text x="24" y="55" fill="#94A3B8" font-size="12.5" font-weight="600" font-family="system-ui,sans-serif">{subtitle}</text>'
        f'<rect x="24" y="64" width="632" height="20" rx="6" fill="rgba(59,130,246,0.15)"/>'
        f'<text x="340" y="78" text-anchor="middle" fill="#93C5FD" font-size="12" font-weight="700" font-family="system-ui,sans-serif">{stem_label}</text>'
        + ''.join(boxes) +
        f'<text x="24" y="264" fill="#CBD5E1" font-size="12" font-weight="600" font-family="system-ui,sans-serif">💡 {footer_note}</text>'
        '</svg>'
    )
    return f'<div data-verb-diagram="v1" style="margin:18px 0 24px;">{svg}</div>\n'


DIAGRAMS = {
    'lesson-er-verbs': {
        'title': {
            'ru': 'Схема окончаний: 1-я группа (-ER) · Présent',
            'uk': 'Схема закінчень: 1-ша група (-ER) · Présent',
            'en': 'Endings Chart: 1st Group (-ER) · Présent',
            'fr': 'Schéma des terminaisons : 1er groupe (-ER) · Présent',
        },
        'subtitle': {
            'ru': 'Пример: PARLER → убираем -er, остаётся основа PARL- + окончание',
            'uk': 'Приклад: PARLER → прибираємо -er, залишається основа PARL- + закінчення',
            'en': 'Example: PARLER → drop -er, keep stem PARL- + personal ending',
            'fr': 'Exemple : PARLER → on retire -er, radical PARL- + terminaison',
        },
        'stem_label': 'PARLER  →  PARL-  +  [-e, -es, -e, -ons, -ez, -ent]',
        'rows': [
            ('Je', 'parl', 'e', True),
            ('Tu', 'parl', 'es', True),
            ('Il / Elle', 'parl', 'e', True),
            ('Nous', 'parl', 'ons', False),
            ('Vous', 'parl', 'ez', False),
            ('Ils / Elles', 'parl', 'ent', True),
        ],
        'footer': {
            'ru': '🔇 Окончания -e, -es, -ent НЕ читаются! Je/Tu/Il/Ils звучат одинаково: [парль].',
            'uk': '🔇 Закінчення -e, -es, -ent НЕ читаються! Je/Tu/Il/Ils звучать однаково: [парль].',
            'en': '🔇 -e, -es, -ent are SILENT! Je / Tu / Il / Ils all sound identical: [parl].',
            'fr': '🔇 -e, -es, -ent sont MUETS ! Je / Tu / Il / Ils se prononcent [parl].',
        },
    },
    'lesson-ir-verbs': {
        'title': {
            'ru': 'Схема окончаний: 2-я группа (-IR) · Présent',
            'uk': 'Схема закінчень: 2-га група (-IR) · Présent',
            'en': 'Endings Chart: 2nd Group (-IR) · Présent',
            'fr': 'Schéma des terminaisons : 2e groupe (-IR) · Présent',
        },
        'subtitle': {
            'ru': 'Пример: FINIR → основа FIN- + суффикс -iss- во множественном числе',
            'uk': 'Приклад: FINIR → основа FIN- + суфікс -iss- у множині',
            'en': 'Example: FINIR → stem FIN- + plural infix -iss-',
            'fr': 'Exemple : FINIR → radical FIN- + suffixe -iss- au pluriel',
        },
        'stem_label': 'FINIR  →  FIN-  +  [-is, -is, -it, -issons, -issez, -issent]',
        'rows': [
            ('Je', 'fin', 'is', False),
            ('Tu', 'fin', 'is', False),
            ('Il / Elle', 'fin', 'it', False),
            ('Nous', 'fin', 'issons', False),
            ('Vous', 'fin', 'issez', False),
            ('Ils / Elles', 'fin', 'issent', True),
        ],
        'footer': {
            'ru': 'Единственное число звучит одинаково [фини], а во мн. ч. всегда добавляется -iss-.',
            'uk': 'Однина звучить однаково [фіні], а у множині завжди додається -iss-.',
            'en': 'Singular forms sound identical [fini]; plural forms always add -iss-.',
            'fr': 'Le singulier se prononce [fini] ; le pluriel ajoute toujours -iss-.',
        },
    },
    'lesson-passe-compose': {
        'title': {
            'ru': 'Схема Passé Composé: AVOIR / ÊTRE + причастие',
            'uk': 'Схема Passé Composé: AVOIR / ÊTRE + дієприкметник',
            'en': 'Passé Composé Formula: AVOIR / ÊTRE + Past Participle',
            'fr': 'Schéma du Passé Composé : AVOIR / ÊTRE + Participe Passé',
        },
        'subtitle': {
            'ru': 'Окончания причастий: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu)',
            'uk': 'Закінчення дієприкметників: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu)',
            'en': 'Participle endings: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu)',
            'fr': 'Terminaisons : -er → -é (parlé), -ir → -i (fini), -re → -u (vendu)',
        },
        'stem_label': '[AVOIR / ÊTRE au présent]  +  [Participe Passé]',
        'rows': [
            ('J’', 'ai parl', 'é', False),
            ('Tu', 'as parl', 'é', False),
            ('Il / Elle', 'a parl', 'é', False),
            ('Nous', 'avons parl', 'é', False),
            ('Vous', 'avez parl', 'é', False),
            ('Ils / Elles', 'ont parl', 'é', False),
        ],
        'footer': {
            'ru': 'С глаголами движения (aller, venir, partir, arriver) нужен ÊTRE + согласование (+e/+s).',
            'uk': 'Із дієсловами руху (aller, venir, partir, arriver) потрібен ÊTRE + узгодження (+e/+s).',
            'en': 'Movement verbs (aller, venir, partir, arriver) use ÊTRE + gender/plural agreement.',
            'fr': 'Avec les verbes de mouvement (aller, venir, partir...), on utilise ÊTRE + accord.',
        },
    },
    'lesson-imparfait': {
        'title': {
            'ru': 'Схема окончаний: L’Imparfait (Прошедшее описания)',
            'uk': 'Схема закінчень: L’Imparfait (Минулий опису)',
            'en': 'Endings Chart: L’Imparfait (Past Habits & Descriptions)',
            'fr': 'Schéma des terminaisons : L’Imparfait',
        },
        'subtitle': {
            'ru': 'Берём форму NOUS в Présent (parlons → parl-) + единые окончания для ВСЕХ глаголов!',
            'uk': 'Беремо форму NOUS у Présent (parlons → parl-) + єдині закінчення для ВСІХ дієслів!',
            'en': 'Take the NOUS present stem (parlons → parl-) + same endings for EVERY verb!',
            'fr': 'Radical de NOUS au présent (parlons → parl-) + terminaisons uniques !',
        },
        'stem_label': 'NOUS PARLONS → PARL-  +  [-ais, -ais, -ait, -ions, -iez, -aient]',
        'rows': [
            ('Je', 'parl', 'ais', False),
            ('Tu', 'parl', 'ais', False),
            ('Il / Elle', 'parl', 'ait', False),
            ('Nous', 'parl', 'ions', False),
            ('Vous', 'parl', 'iez', False),
            ('Ils / Elles', 'parl', 'aient', False),
        ],
        'footer': {
            'ru': 'Единственное исключение во всём языке: ÊTRE → основа ét- (j’étais, nous étions).',
            'uk': 'Єдиний виняток у всій мові: ÊTRE → основа ét- (j’étais, nous étions).',
            'en': 'Only irregular stem in French: ÊTRE → ét- (j’étais, nous étions).',
            'fr': 'Seule exception : ÊTRE → radical ét- (j’étais, nous étions).',
        },
    },
    'lesson-futur-simple': {
        'title': {
            'ru': 'Схема окончаний: Le Futur Simple (Будущее время)',
            'uk': 'Схема закінчень: Le Futur Simple (Майбутній час)',
            'en': 'Endings Chart: Le Futur Simple (Future Tense)',
            'fr': 'Schéma des terminaisons : Le Futur Simple',
        },
        'subtitle': {
            'ru': 'Берём целый ИНФИНИТИВ (parler) + окончания глагола AVOIR!',
            'uk': 'Беремо цілий ІНФІНІТИВ (parler) + закінчення дієслова AVOIR!',
            'en': 'Take the full INFINITIVE (parler) + AVOIR endings!',
            'fr': 'Infinitif complet (parler) + terminaisons du verbe AVOIR !',
        },
        'stem_label': 'INFINITIF (PARLER)  +  [-ai, -as, -a, -ons, -ez, -ont]',
        'rows': [
            ('Je', 'parler', 'ai', False),
            ('Tu', 'parler', 'as', False),
            ('Il / Elle', 'parler', 'a', False),
            ('Nous', 'parler', 'ons', False),
            ('Vous', 'parler', 'ez', False),
            ('Ils / Elles', 'parler', 'ont', False),
        ],
        'footer': {
            'ru': 'Главные основы: être → ser-, avoir → aur-, aller → ir-, faire → fer- (всегда с R!).',
            'uk': 'Головні основи: être → ser-, avoir → aur-, aller → ir-, faire → fer- (завжди з R!).',
            'en': 'Key irregular stems: être → ser-, avoir → aur-, aller → ir-, faire → fer- (always R!).',
            'fr': 'Radicaux clés : être → ser-, avoir → aur-, aller → ir-, faire → fer- (toujours R !).',
        },
    },
}


def main():
    updated = 0
    for slug, cfg in DIAGRAMS.items():
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            print(f'[WARN] Missing {slug}')
            continue
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            cleaned = DIAGRAM_RE.sub('', raw).lstrip()
            diagram_html = _svg_card(
                cfg['title'][lang],
                cfg['subtitle'][lang],
                cfg['stem_label'],
                cfg['rows'],
                cfg['footer'][lang],
            )
            setattr(lesson, f'content_html_{lang}', diagram_html + cleaned)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        updated += 1
    print(f'Injected responsive SVG verb ending diagrams into {updated} core verb lessons (x4 languages).')


if __name__ == '__main__':
    main()
