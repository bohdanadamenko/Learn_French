"""Idempotent script adding crisp, native responsive HTML/CSS conjugation ending cards to core verb lessons."""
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

DIAGRAM_RE = re.compile(r'<div[^>]*data-verb-diagram="v[12]"[^>]*>.*?</div>\s*(?:</div>\s*)?', re.S | re.I)
# Safer balanced remover for our top-level wrapper
TOP_RE = re.compile(r'<!--VC_START-->.*?<!--VC_END-->\s*', re.S)
OLD_SVG_RE = re.compile(r'<div[^>]*data-verb-diagram="v1"[^>]*>.*?</svg></div>\s*', re.S | re.I)

SILENT_LABEL = {
    'ru': 'немой',
    'uk': 'німий',
    'en': 'silent',
    'fr': 'muet',
}

INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<line x1="12" y1="16" x2="12" y2="12"></line>'
    '<line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
)


def _visual_card(
    title: str,
    subtitle: str,
    formula_left: str,
    formula_right: str,
    rows: list[tuple[str, str, str, bool]],
    footer_note: str,
    lang: str,
) -> str:
    """Build a crisp, large-type, light/dark-adaptive HTML/CSS conjugation card."""
    silent_txt = SILENT_LABEL[lang]
    row_items = []
    for pron, stem, ending, is_silent in rows:
        silent_badge = f'<span class="vc-silent">{silent_txt}</span>' if is_silent else ''
        row_items.append(
            '<div class="vc-row">'
            '<div class="vc-row-left">'
            f'<span class="vc-pron">{pron}</span>'
            f'<span class="vc-word">{stem}<span class="vc-word-end">{ending}</span></span>'
            '</div>'
            '<div class="vc-row-right">'
            f'{silent_badge}'
            f'<span class="vc-end-badge">-{ending.strip()}</span>'
            '</div>'
            '</div>'
        )

    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v2">'
        '<div class="vc-head">'
        '<div>'
        f'<h3 class="vc-title">{title}</h3>'
        f'<p class="vc-subtitle">{subtitle}</p>'
        '</div>'
        '</div>'
        '<div class="vc-formula">'
        f'<span class="vc-chip-stem">{formula_left}</span>'
        '<span class="vc-plus">+</span>'
        f'<span class="vc-chip-end">{formula_right}</span>'
        '</div>'
        '<div class="vc-grid">'
        + ''.join(row_items) +
        '</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{footer_note}</span></div>'
        '</section>'
        '<!--VC_END-->\n'
    )


DIAGRAMS = {
    'lesson-er-verbs': {
        'title': {
            'ru': 'Схема окончаний: 1-я группа (-ER) · Présent',
            'uk': 'Схема закінчень: 1-ша група (-ER) · Présent',
            'en': 'Endings Chart: 1st Group (-ER) · Présent',
            'fr': 'Schéma des terminaisons : 1er groupe (-ER) · Présent',
        },
        'subtitle': {
            'ru': 'Убираем -er от инфинитива (PARLER → PARL-) и добавляем окончание лица.',
            'uk': 'Прибираємо -er від інфінітива (PARLER → PARL-) і додаємо закінчення особи.',
            'en': 'Drop -er from the infinitive (PARLER → PARL-) and add the personal ending.',
            'fr': 'Retirez -er de l’infinitif (PARLER → PARL-) et ajoutez la terminaison.',
        },
        'formula_left': {
            'ru': 'Основа: PARL-',
            'uk': 'Основа: PARL-',
            'en': 'Stem: PARL-',
            'fr': 'Radical : PARL-',
        },
        'formula_right': '-e / -es / -e / -ons / -ez / -ent',
        'rows': [
            ('Je', 'parl', 'e', True),
            ('Tu', 'parl', 'es', True),
            ('Il / Elle', 'parl', 'e', True),
            ('Nous', 'parl', 'ons', False),
            ('Vous', 'parl', 'ez', False),
            ('Ils / Elles', 'parl', 'ent', True),
        ],
        'footer': {
            'ru': 'Окончания -e, -es, -ent не читаются: формы Je, Tu, Il/Elle и Ils/Elles звучат одинаково — [парль].',
            'uk': 'Закінчення -e, -es, -ent не читаються: форми Je, Tu, Il/Elle та Ils/Elles звучать однаково — [парль].',
            'en': 'The endings -e, -es, -ent are silent: Je, Tu, Il/Elle, and Ils/Elles all sound identical — [parl].',
            'fr': 'Les terminaisons -e, -es, -ent sont muettes : Je, Tu, Il/Elle et Ils/Elles se prononcent [parl].',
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
            'ru': 'Убираем -ir (FINIR → FIN-) и во множественном числе всегда добавляем суффикс -iss-.',
            'uk': 'Прибираємо -ir (FINIR → FIN-) і у множині завжди додаємо суфікс -iss-.',
            'en': 'Drop -ir (FINIR → FIN-) and always insert -iss- in plural forms.',
            'fr': 'Retirez -ir (FINIR → FIN-) et ajoutez toujours -iss- au pluriel.',
        },
        'formula_left': {
            'ru': 'Основа: FIN-',
            'uk': 'Основа: FIN-',
            'en': 'Stem: FIN-',
            'fr': 'Radical : FIN-',
        },
        'formula_right': '-is / -is / -it / -issons / -issez / -issent',
        'rows': [
            ('Je', 'fin', 'is', False),
            ('Tu', 'fin', 'is', False),
            ('Il / Elle', 'fin', 'it', False),
            ('Nous', 'fin', 'issons', False),
            ('Vous', 'fin', 'issez', False),
            ('Ils / Elles', 'fin', 'issent', True),
        ],
        'footer': {
            'ru': 'Единственное число звучит одинаково [фини], а во множественном числе всегда появляется -iss-.',
            'uk': 'Однина звучить однаково [фіні], а у множині завжди з’являється -iss-.',
            'en': 'Singular forms all sound identical [fini]; plural forms always include -iss-.',
            'fr': 'Le singulier se prononce [fini] ; le pluriel comporte toujours -iss-.',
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
            'ru': 'Окончания причастий: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu).',
            'uk': 'Закінчення дієприкметників: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu).',
            'en': 'Participle endings: -er → -é (parlé), -ir → -i (fini), -re → -u (vendu).',
            'fr': 'Terminaisons : -er → -é (parlé), -ir → -i (fini), -re → -u (vendu).',
        },
        'formula_left': {
            'ru': 'AVOIR / ÊTRE (Présent)',
            'uk': 'AVOIR / ÊTRE (Présent)',
            'en': 'AVOIR / ÊTRE (Présent)',
            'fr': 'AVOIR / ÊTRE (Présent)',
        },
        'formula_right': 'Participe passé (-é / -i / -u)',
        'rows': [
            ('J’', 'ai parl', 'é', False),
            ('Tu', 'as parl', 'é', False),
            ('Il / Elle', 'a parl', 'é', False),
            ('Nous', 'avons parl', 'é', False),
            ('Vous', 'avez parl', 'é', False),
            ('Ils / Elles', 'ont parl', 'é', False),
        ],
        'footer': {
            'ru': 'С глаголами движения (aller, venir, partir, arriver) используется ÊTRE + согласование по роду и числу (+e / +s).',
            'uk': 'Із дієсловами руху (aller, venir, partir, arriver) використовується ÊTRE + узгодження за родом і числом (+e / +s).',
            'en': 'Movement verbs (aller, venir, partir, arriver) take ÊTRE + gender and plural agreement (+e / +s).',
            'fr': 'Avec les verbes de mouvement (aller, venir, partir, arriver), on utilise ÊTRE + accord (+e / +s).',
        },
    },
    'lesson-imparfait': {
        'title': {
            'ru': 'Схема окончаний: L’Imparfait',
            'uk': 'Схема закінчень: L’Imparfait',
            'en': 'Endings Chart: L’Imparfait',
            'fr': 'Schéma des terminaisons : L’Imparfait',
        },
        'subtitle': {
            'ru': 'Берём форму NOUS в Présent (nous parlons → parl-) и добавляем единые окончания для всех глаголов.',
            'uk': 'Беремо форму NOUS у Présent (nous parlons → parl-) і додаємо єдині закінчення для всіх дієслів.',
            'en': 'Take the NOUS present stem (nous parlons → parl-) and add the same endings for every verb.',
            'fr': 'Prenez le radical de NOUS au présent (parlons → parl-) et ajoutez ces terminaisons uniques.',
        },
        'formula_left': {
            'ru': 'Основа от NOUS: PARL-',
            'uk': 'Основа від NOUS: PARL-',
            'en': 'NOUS Stem: PARL-',
            'fr': 'Radical de NOUS : PARL-',
        },
        'formula_right': '-ais / -ais / -ait / -ions / -iez / -aient',
        'rows': [
            ('Je', 'parl', 'ais', False),
            ('Tu', 'parl', 'ais', False),
            ('Il / Elle', 'parl', 'ait', False),
            ('Nous', 'parl', 'ions', False),
            ('Vous', 'parl', 'iez', False),
            ('Ils / Elles', 'parl', 'aient', False),
        ],
        'footer': {
            'ru': 'Единственное исключение по основе во всём языке: ÊTRE → ét- (j’étais, nous étions).',
            'uk': 'Єдиний виняток за основою у всій мові: ÊTRE → ét- (j’étais, nous étions).',
            'en': 'The only irregular stem in French: ÊTRE → ét- (j’étais, nous étions).',
            'fr': 'Seule exception de radical : ÊTRE → ét- (j’étais, nous étions).',
        },
    },
    'lesson-futur-simple': {
        'title': {
            'ru': 'Схема окончаний: Le Futur Simple',
            'uk': 'Схема закінчень: Le Futur Simple',
            'en': 'Endings Chart: Le Futur Simple',
            'fr': 'Schéma des terminaisons : Le Futur Simple',
        },
        'subtitle': {
            'ru': 'Берём целый инфинитив (parler) и добавляем окончания глагола AVOIR.',
            'uk': 'Беремо цілий інфінітив (parler) і додаємо закінчення дієслова AVOIR.',
            'en': 'Take the full infinitive (parler) and add the AVOIR endings.',
            'fr': 'Prenez l’infinitif complet (parler) et ajoutez les terminaisons de AVOIR.',
        },
        'formula_left': {
            'ru': 'Инфинитив: PARLER',
            'uk': 'Інфінітив: PARLER',
            'en': 'Infinitive: PARLER',
            'fr': 'Infinitif : PARLER',
        },
        'formula_right': '-ai / -as / -a / -ons / -ez / -ont',
        'rows': [
            ('Je', 'parler', 'ai', False),
            ('Tu', 'parler', 'as', False),
            ('Il / Elle', 'parler', 'a', False),
            ('Nous', 'parler', 'ons', False),
            ('Vous', 'parler', 'ez', False),
            ('Ils / Elles', 'parler', 'ont', False),
        ],
        'footer': {
            'ru': 'Ключевые особые основы: être → ser-, avoir → aur-, aller → ir-, faire → fer- (всегда заканчиваются на R).',
            'uk': 'Ключові особливі основи: être → ser-, avoir → aur-, aller → ir-, faire → fer- (завжди закінчуються на R).',
            'en': 'Key irregular stems: être → ser-, avoir → aur-, aller → ir-, faire → fer- (always end in R).',
            'fr': 'Radicaux clés : être → ser-, avoir → aur-, aller → ir-, faire → fer- (toujours terminés par R).',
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
            cleaned = TOP_RE.sub('', raw)
            cleaned = OLD_SVG_RE.sub('', cleaned).lstrip()
            card_html = _visual_card(
                cfg['title'][lang],
                cfg['subtitle'][lang],
                cfg['formula_left'][lang],
                cfg['formula_right'],
                cfg['rows'],
                cfg['footer'][lang],
                lang,
            )
            setattr(lesson, f'content_html_{lang}', card_html + cleaned)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        updated += 1
    print(f'Injected native responsive HTML/CSS conjugation cards into {updated} core verb lessons (x4 languages).')


if __name__ == '__main__':
    main()
