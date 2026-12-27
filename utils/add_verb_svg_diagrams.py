"""Idempotent script adding crisp, native responsive HTML/CSS conjugation & formula cards to 20 core verb/tense lessons."""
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
        badge_txt = ending.strip()
        badge_html = ''
        if stem and badge_txt:
            badge_display = badge_txt if badge_txt.startswith('-') or len(badge_txt) > 8 else f'-{badge_txt}'
            badge_html = f'<span class="vc-end-badge">{badge_display}</span>'
        right_html = f'<div class="vc-row-right">{silent_badge}{badge_html}</div>' if (silent_badge or badge_html) else ''
        row_items.append(
            '<div class="vc-row">'
            '<div class="vc-row-left">'
            f'<span class="vc-pron">{pron}</span>'
            f'<span class="vc-word">{stem}<span class="vc-word-end">{ending}</span></span>'
            '</div>'
            f'{right_html}'
            '</div>'
        )

    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v3">'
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
    'lesson3': {
        'title': {
            'ru': 'Схема спряжения: ÊTRE (Быть) · Présent',
            'uk': 'Схема дієвідмінювання: ÊTRE (Бути) · Présent',
            'en': 'Conjugation Chart: ÊTRE (To be) · Présent',
            'fr': 'Schéma de conjugaison : ÊTRE · Présent',
        },
        'subtitle': {
            'ru': 'Неправильный базовый глагол — обязателен в каждом предложении («Я студент» → Je suis étudiant).',
            'uk': 'Неправильне базове дієслово — обов’язкове в кожному реченні («Я студент» → Je suis étudiant).',
            'en': 'Core irregular verb — never omitted in French (“I am a student” → Je suis étudiant).',
            'fr': 'Verbe irrégulier essentiel — toujours présent pour l’identité, la profession et le lieu.',
        },
        'formula_left': {'ru': 'Местоимение', 'uk': 'Займенник', 'en': 'Pronoun', 'fr': 'Pronom'},
        'formula_right': 'suis / es / est / sommes / êtes / sont',
        'rows': [
            ('Je', '', 'suis', False),
            ('Tu', '', 'es', False),
            ('Il / Elle', '', 'est', False),
            ('Nous', '', 'sommes', False),
            ('Vous', '', 'êtes', False),
            ('Ils / Elles', '', 'sont', False),
        ],
        'footer': {
            'ru': 'Запомните связывание (liaison): vous êtes [ву-зэт], nous sommes [ну-сом].',
            'uk': 'Запам’ятайте зв’язування (liaison): vous êtes [ву-зет], nous sommes [ну-сом].',
            'en': 'Watch the liaison: vous êtes [vu-zɛt] and ils sont [il sɔ̃].',
            'fr': 'Faites la liaison obligatoire : vous êtes [vu-zɛt].',
        },
    },
    'lesson-avoir': {
        'title': {
            'ru': 'Схема спряжения: AVOIR (Иметь) · Présent',
            'uk': 'Схема дієвідмінювання: AVOIR (Мати) · Présent',
            'en': 'Conjugation Chart: AVOIR (To have) · Présent',
            'fr': 'Schéma de conjugaison : AVOIR · Présent',
        },
        'subtitle': {
            'ru': 'Используется для владения, возраста (J’ai 25 ans) и образования Passé Composé.',
            'uk': 'Використовується для володіння, віку (J’ai 25 ans) та утворення Passé Composé.',
            'en': 'Used for possession, age (J’ai 25 ans), feelings (avoir faim/froid) and Passé Composé.',
            'fr': 'Indispensable pour la possession, l’âge (J’ai 25 ans) et le Passé Composé.',
        },
        'formula_left': {'ru': 'Местоимение', 'uk': 'Займенник', 'en': 'Pronoun', 'fr': 'Pronom'},
        'formula_right': 'ai / as / a / avons / avez / ont',
        'rows': [
            ('J’', '', 'ai', False),
            ('Tu', '', 'as', False),
            ('Il / Elle', '', 'a', False),
            ('Nous', '', 'avons', False),
            ('Vous', '', 'avez', False),
            ('Ils / Elles', '', 'ont', False),
        ],
        'footer': {
            'ru': 'Je + ai всегда сокращается до J’ai. Во мн. ч. слышно [з]: nous avons, vous avez, ils ont.',
            'uk': 'Je + ai завжди скорочується до J’ai. У множині чути [з]: nous avons, vous avez, ils ont.',
            'en': 'Je + ai always contracts to J’ai. Pronounce the [z] liaison in nous avons, vous avez, ils ont.',
            'fr': 'Élision obligatoire : J’ai. Liaison [z] : nous avons, vous avez, ils ont.',
        },
    },
    'lesson-aller': {
        'title': {
            'ru': 'Схема спряжения: ALLER (Идти / Ехать) · Présent',
            'uk': 'Схема дієвідмінювання: ALLER (Іти / Їхати) · Présent',
            'en': 'Conjugation Chart: ALLER (To go) · Présent',
            'fr': 'Schéma de conjugaison : ALLER · Présent',
        },
        'subtitle': {
            'ru': 'Несмотря на окончание -er, это глагол-исключение. Также строит Futur Proche (aller + инфинитив).',
            'uk': 'Попри закінчення -er, це дієслово-виняток. Також будує Futur Proche (aller + інфінітив).',
            'en': 'Despite ending in -er, aller is irregular. Also forms Futur Proche (aller + infinitive).',
            'fr': 'Malgré -er, aller est irrégulier. Il sert aussi au Futur Proche (aller + infinitif).',
        },
        'formula_left': {'ru': 'ALLER (Présent)', 'uk': 'ALLER (Présent)', 'en': 'ALLER (Présent)', 'fr': 'ALLER (Présent)'},
        'formula_right': 'vais / vas / va / allons / allez / vont',
        'rows': [
            ('Je', '', 'vais', False),
            ('Tu', '', 'vas', False),
            ('Il / Elle', '', 'va', False),
            ('Nous', '', 'allons', False),
            ('Vous', '', 'allez', False),
            ('Ils / Elles', '', 'vont', False),
        ],
        'footer': {
            'ru': 'Запомните: Comment allez-vous ? / Ça va ! — для самочувствия тоже используется ALLER.',
            'uk': 'Запам’ятайте: Comment allez-vous ? / Ça va ! — для самопочуття теж використовується ALLER.',
            'en': 'Remember: Comment allez-vous ? / Ça va ! — ALLER is also used to ask how someone is doing.',
            'fr': 'Astuce : Comment allez-vous ? / Ça va ! utilisent aussi le verbe ALLER.',
        },
    },
    'lesson-faire': {
        'title': {
            'ru': 'Схема спряжения: FAIRE (Делать) · Présent',
            'uk': 'Схема дієвідмінювання: FAIRE (Робити) · Présent',
            'en': 'Conjugation Chart: FAIRE (To do / make) · Présent',
            'fr': 'Schéma de conjugaison : FAIRE · Présent',
        },
        'subtitle': {
            'ru': 'Универсальный глагол для спорта (faire du sport), погоды (il fait beau) и повседневных дел.',
            'uk': 'Універсальне дієслово для спорту (faire du sport), погоди (il fait beau) та щоденних справ.',
            'en': 'All-purpose verb for sports (faire du sport), weather (il fait beau) and daily activities.',
            'fr': 'Verbe clé pour le sport (faire du sport), la météo (il fait beau) et les activités.',
        },
        'formula_left': {'ru': 'Основа: FAIS- / F-', 'uk': 'Основа: FAIS- / F-', 'en': 'Stem: FAIS- / F-', 'fr': 'Radical : FAIS- / F-'},
        'formula_right': 'fais / fais / fait / faisons / faites / font',
        'rows': [
            ('Je', 'fai', 's', False),
            ('Tu', 'fai', 's', False),
            ('Il / Elle', 'fai', 't', False),
            ('Nous', 'fais', 'ons', False),
            ('Vous', '', 'faites', False),
            ('Ils / Elles', '', 'font', False),
        ],
        'footer': {
            'ru': 'Внимание на Vous faites (НЕ faisez!) и произношение nous faisons [ну фёзон].',
            'uk': 'Зверніть увагу на Vous faites (НЕ faisez!) та вимову nous faisons [ну фьозон].',
            'en': 'Watch out for Vous faites (never “faisez”!) and Ils font.',
            'fr': 'Attention : Vous faites (jamais « faisez ») et Ils font.',
        },
    },
    'lesson-modals': {
        'custom_modals': True,
        'title': {
            'ru': 'Схема модальных глаголов: POUVOIR · VOULOIR · DEVOIR',
            'uk': 'Схема модальних дієслів: POUVOIR · VOULOIR · DEVOIR',
            'en': 'Modal Verbs Chart: POUVOIR · VOULOIR · DEVOIR',
            'fr': 'Schéma des verbes modaux : POUVOIR · VOULOIR · DEVOIR',
        },
        'subtitle': {
            'ru': 'Спрягается только первый (модальный) глагол, а второй всегда остаётся в инфинитиве (Je veux parler).',
            'uk': 'Відмінюється лише перше (модальне) дієслово, а друге завжди залишається в інфінітиві (Je veux parler).',
            'en': 'Conjugate only the modal verb; the second verb always stays in the infinitive (Je veux parler).',
            'fr': 'On conjugue seulement le verbe modal ; le second reste toujours à l’infinitif (Je veux parler).',
        },
        'formula_left': {'ru': 'Модальный (Présent)', 'uk': 'Модальне (Présent)', 'en': 'Modal (Présent)', 'fr': 'Modal (Présent)'},
        'formula_right': 'Infinitif (parler, venir...)',
        'columns': [
            {
                'head': {'ru': 'POUVOIR (мочь)', 'uk': 'POUVOIR (могти)', 'en': 'POUVOIR (can)', 'fr': 'POUVOIR'},
                'forms': [('Je', 'peu', 'x'), ('Tu', 'peu', 'x'), ('Il / Elle', 'peu', 't'), ('Nous', 'pouv', 'ons'), ('Vous', 'pouv', 'ez'), ('Ils / Elles', 'peuv', 'ent')],
            },
            {
                'head': {'ru': 'VOULOIR (хотеть)', 'uk': 'VOULOIR (хотіти)', 'en': 'VOULOIR (want)', 'fr': 'VOULOIR'},
                'forms': [('Je', 'veu', 'x'), ('Tu', 'veu', 'x'), ('Il / Elle', 'veu', 't'), ('Nous', 'voul', 'ons'), ('Vous', 'voul', 'ez'), ('Ils / Elles', 'veul', 'ent')],
            },
            {
                'head': {'ru': 'DEVOIR (должен)', 'uk': 'DEVOIR (мусити)', 'en': 'DEVOIR (must)', 'fr': 'DEVOIR'},
                'forms': [('Je', 'doi', 's'), ('Tu', 'doi', 's'), ('Il / Elle', 'doi', 't'), ('Nous', 'dev', 'ons'), ('Vous', 'dev', 'ez'), ('Ils / Elles', 'doiv', 'ent')],
            },
        ],
        'footer': {
            'ru': 'Обратите внимание на окончания в единственном числе: pouvoir / vouloir → -x, -x, -t; devoir → -s, -s, -t.',
            'uk': 'Зверніть увагу на закінчення в однині: pouvoir / vouloir → -x, -x, -t; devoir → -s, -s, -t.',
            'en': 'Notice singular endings: pouvoir & vouloir take -x, -x, -t; devoir takes -s, -s, -t.',
            'fr': 'Au singulier : -x, -x, -t pour pouvoir et vouloir ; -s, -s, -t pour devoir.',
        },
    },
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
        'formula_left': {'ru': 'Основа: PARL-', 'uk': 'Основа: PARL-', 'en': 'Stem: PARL-', 'fr': 'Radical : PARL-'},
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
        'formula_left': {'ru': 'Основа: FIN-', 'uk': 'Основа: FIN-', 'en': 'Stem: FIN-', 'fr': 'Radical : FIN-'},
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
    'lesson-reflexive': {
        'title': {
            'ru': 'Схема возвратных глаголов: SE + глагол (SE LEVER)',
            'uk': 'Схема зворотних дієслів: SE + дієслово (SE LEVER)',
            'en': 'Reflexive Verbs Formula: SE + Verb (SE LEVER)',
            'fr': 'Schéma des verbes pronominaux : SE + Verbe',
        },
        'subtitle': {
            'ru': 'Перед глаголом всегда ставится возвратная частица, соответствующая лицу.',
            'uk': 'Перед дієсловом завжди ставиться зворотна частка, що відповідає особі.',
            'en': 'Always place the matching reflexive pronoun right before the verb.',
            'fr': 'Placez toujours le pronom réfléchi correspondant juste avant le verbe.',
        },
        'formula_left': {'ru': 'Частица: me/te/se/nous/vous/se', 'uk': 'Частка: me/te/se/nous/vous/se', 'en': 'Pronoun: me/te/se/nous/vous/se', 'fr': 'Pronom : me/te/se/nous/vous/se'},
        'formula_right': 'Глагол (parle / lève...)',
        'rows': [
            ('Je', 'me lèv', 'e', True),
            ('Tu', 'te lèv', 'es', True),
            ('Il / Elle', 'se lèv', 'e', True),
            ('Nous', 'nous lev', 'ons', False),
            ('Vous', 'vous lev', 'ez', False),
            ('Ils / Elles', 'se lèv', 'ent', True),
        ],
        'footer': {
            'ru': 'Перед гласной или h: me → m’, te → t’, se → s’ (je m’appelle). В Passé Composé всегда используется ÊTRE!',
            'uk': 'Перед голосною або h: me → m’, te → t’, se → s’ (je m’appelle). У Passé Composé завжди потрібен ÊTRE!',
            'en': 'Before a vowel/h: me → m’, te → t’, se → s’ (je m’appelle). Always use ÊTRE in Passé Composé!',
            'fr': 'Élision devant voyelle : je m’appelle. Au Passé Composé, on utilise toujours ÊTRE !',
        },
    },
    'lesson-imperatif': {
        'title': {
            'ru': 'Схема повелительного наклонения: L’Impératif',
            'uk': 'Схема наказового способу: L’Impératif',
            'en': 'Imperative Mood Formula: L’Impératif',
            'fr': 'Schéma de l’Impératif',
        },
        'subtitle': {
            'ru': 'Только 3 формы (Tu, Nous, Vous) и БЕЗ местоимений! У глаголов на -ER в форме Tu исчезает -s.',
            'uk': 'Лише 3 форми (Tu, Nous, Vous) і БЕЗ займенників! У дієслів на -ER у формі Tu зникає -s.',
            'en': 'Only 3 forms (Tu, Nous, Vous) with NO subject pronouns! Drop -s on Tu for -ER verbs.',
            'fr': 'Seulement 3 personnes (Tu, Nous, Vous), SANS pronom ! On retire le -s de Tu pour -ER.',
        },
        'formula_left': {'ru': 'Форма Présent (без Tu/Nous/Vous)', 'uk': 'Форма Présent (без Tu/Nous/Vous)', 'en': 'Présent form (no subject)', 'fr': 'Présent (sans sujet)'},
        'formula_right': '-e / -ons / -ez',
        'rows': [
            ('Tu (-ER)', 'Parl', 'e', True),
            ('Nous (-ER)', 'Parl', 'ons', False),
            ('Vous (-ER)', 'Parl', 'ez', False),
            ('Être (Tu)', '', 'Sois', False),
            ('Avoir (Tu)', '', 'Aie', False),
            ('Aller (Tu)', 'V', 'a', False),
        ],
        'footer': {
            'ru': 'Главное правило экзаменов: Tu parles → Parle ! (без -s), Tu vas → Va ! (без -s).',
            'uk': 'Головне правило іспитів: Tu parles → Parle ! (без -s), Tu vas → Va ! (без -s).',
            'en': 'Top exam rule: Tu parles → Parle ! (no -s), Tu vas → Va ! (no -s).',
            'fr': 'Règle d’or : Tu parles → Parle ! (sans -s), Tu vas → Va ! (sans -s).',
        },
    },
    'lesson-futur-proche': {
        'title': {
            'ru': 'Схема ближайшего будущего: Le Futur Proche',
            'uk': 'Схема найближчого майбутнього: Le Futur Proche',
            'en': 'Near Future Formula: Le Futur Proche',
            'fr': 'Schéma du Futur Proche',
        },
        'subtitle': {
            'ru': 'Самый популярный способ говорить о планах: ALLER в настоящем времени + любой инфинитив.',
            'uk': 'Найпопулярніший спосіб говорити про плани: ALLER у теперішньому часі + будь-який інфінітив.',
            'en': 'The everyday way to express plans: ALLER in present tense + any infinitive.',
            'fr': 'La forme la plus courante pour les projets : ALLER au présent + infinitif.',
        },
        'formula_left': {'ru': 'ALLER (Présent)', 'uk': 'ALLER (Présent)', 'en': 'ALLER (Présent)', 'fr': 'ALLER (Présent)'},
        'formula_right': 'Infinitif (manger, partir...)',
        'rows': [
            ('Je', 'vais ', 'parler', False),
            ('Tu', 'vas ', 'parler', False),
            ('Il / Elle', 'va ', 'parler', False),
            ('Nous', 'allons ', 'parler', False),
            ('Vous', 'allez ', 'parler', False),
            ('Ils / Elles', 'vont ', 'parler', False),
        ],
        'footer': {
            'ru': 'В отрицании ne... pas окружает только глагол ALLER: Je ne vais pas partir.',
            'uk': 'У запереченні ne... pas оточує лише дієслово ALLER: Je ne vais pas partir.',
            'en': 'In negation, ne... pas wraps only ALLER: Je ne vais pas partir.',
            'fr': 'À la négation, ne... pas encadre uniquement ALLER : Je ne vais pas partir.',
        },
    },
    'lesson-passe-recent-present-continu': {
        'title': {
            'ru': 'Схемы: Passé Récent и Présent Continu',
            'uk': 'Схеми: Passé Récent та Présent Continu',
            'en': 'Formulas: Recent Past & Present Continuous',
            'fr': 'Schémas : Passé Récent & Présent Continu',
        },
        'subtitle': {
            'ru': 'Две супер-конструкции для живой речи: «только что сделал» и «прямо сейчас делаю».',
            'uk': 'Дві супер-конструкції для живої мови: «щойно зробив» та «прямо зараз роблю».',
            'en': 'Two essential spoken formulas: “just did” and “currently doing right now”.',
            'fr': 'Deux structures clés de l’oral : action très récente et action en cours.',
        },
        'formula_left': {'ru': 'VENIR DE / ÊTRE EN TRAIN DE', 'uk': 'VENIR DE / ÊTRE EN TRAIN DE', 'en': 'VENIR DE / ÊTRE EN TRAIN DE', 'fr': 'VENIR DE / ÊTRE EN TRAIN DE'},
        'formula_right': 'Infinitif',
        'rows': [
            ('Je (только что)', 'viens de ', 'finir', False),
            ('Tu (только что)', 'viens d’', 'arriver', False),
            ('Nous (только что)', 'venons de ', 'manger', False),
            ('Je (прямо сейчас)', 'suis en train de ', 'lire', False),
            ('Il (прямо сейчас)', 'est en train de ', 'travailler', False),
            ('Ils (прямо сейчас)', 'sont en train de ', 'parler', False),
        ],
        'footer': {
            'ru': 'Перед гласной de сокращается до d’: Je viens d’arriver / Je suis en train d’étudier.',
            'uk': 'Перед голосною de скорочується до d’: Je viens d’arriver / Je suis en train d’étudier.',
            'en': 'Before a vowel, de contracts to d’: Je viens d’arriver / Je suis en train d’étudier.',
            'fr': 'Élision devant voyelle : de → d’ (Je viens d’arriver).',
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
        'formula_left': {'ru': 'AVOIR / ÊTRE (Présent)', 'uk': 'AVOIR / ÊTRE (Présent)', 'en': 'AVOIR / ÊTRE (Présent)', 'fr': 'AVOIR / ÊTRE (Présent)'},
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
        'formula_left': {'ru': 'Основа от NOUS: PARL-', 'uk': 'Основа від NOUS: PARL-', 'en': 'NOUS Stem: PARL-', 'fr': 'Radical de NOUS : PARL-'},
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
        'formula_left': {'ru': 'Инфинитив: PARLER', 'uk': 'Інфінітив: PARLER', 'en': 'Infinitive: PARLER', 'fr': 'Infinitif : PARLER'},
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
    'lesson-conditionnel': {
        'title': {
            'ru': 'Схема окончаний: Le Conditionnel Présent',
            'uk': 'Схема закінчень: Le Conditionnel Présent',
            'en': 'Endings Chart: Le Conditionnel Présent',
            'fr': 'Schéma des terminaisons : Le Conditionnel Présent',
        },
        'subtitle': {
            'ru': 'Вежливые просьбы (Je voudrais...) и мечты: основа Futur Simple + окончания Imparfait!',
            'uk': 'Ввічливі прохання (Je voudrais...) і мрії: основа Futur Simple + закінчення Imparfait!',
            'en': 'Polite requests (Je voudrais...) & wishes: Futur Simple stem + Imparfait endings!',
            'fr': 'Politesse (Je voudrais...) et hypothèses : radical du Futur + terminaisons de l’Imparfait !',
        },
        'formula_left': {'ru': 'Основа Futur (PARLER-)', 'uk': 'Основа Futur (PARLER-)', 'en': 'Futur Stem (PARLER-)', 'fr': 'Radical du Futur (PARLER-)'},
        'formula_right': '-ais / -ais / -ait / -ions / -iez / -aient',
        'rows': [
            ('Je', 'parler', 'ais', False),
            ('Tu', 'parler', 'ais', False),
            ('Il / Elle', 'parler', 'ait', False),
            ('Nous', 'parler', 'ions', False),
            ('Vous', 'parler', 'iez', False),
            ('Ils / Elles', 'parler', 'aient', False),
        ],
        'footer': {
            'ru': 'Топ-3 формы для жизни: Je voudrais (я бы хотел), Je pourrais (я бы мог), Tu devrais (тебе бы следовало).',
            'uk': 'Топ-3 форми для життя: Je voudrais (я б хотів), Je pourrais (я б міг), Tu devrais (тобі слід).',
            'en': 'Top 3 daily forms: Je voudrais (I would like), Je pourrais (I could), Tu devrais (you should).',
            'fr': 'Top 3 : Je voudrais, Je pourrais, Tu devrais.',
        },
    },
    'lesson-b1-subjonctif': {
        'title': {
            'ru': 'Схема окончаний: Le Subjonctif Présent (B1)',
            'uk': 'Схема закінчень: Le Subjonctif Présent (B1)',
            'en': 'Endings Chart: Le Subjonctif Présent (B1)',
            'fr': 'Schéma des terminaisons : Le Subjonctif Présent (B1)',
        },
        'subtitle': {
            'ru': 'После il faut que / je veux que: берём основу от ILS (ils parlent → parl-) + окончания ниже.',
            'uk': 'Після il faut que / je veux que: беремо основу від ILS (ils parlent → parl-) + закінчення нижче.',
            'en': 'After il faut que / je veux que: take the ILS stem (ils parlent → parl-) + endings below.',
            'fr': 'Après il faut que / je veux que : radical de ILS (ils parlent → parl-) + terminaisons.',
        },
        'formula_left': {'ru': 'QUE + основа ILS', 'uk': 'QUE + основа ILS', 'en': 'QUE + ILS stem', 'fr': 'QUE + radical ILS'},
        'formula_right': '-e / -es / -e / -ions / -iez / -ent',
        'rows': [
            ('que je', 'parl', 'e', True),
            ('que tu', 'parl', 'es', True),
            ('qu’il / elle', 'parl', 'e', True),
            ('que nous', 'parl', 'ions', False),
            ('que vous', 'parl', 'iez', False),
            ('qu’ils / elles', 'parl', 'ent', True),
        ],
        'footer': {
            'ru': 'Главные исключения (учить наизусть): être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse.',
            'uk': 'Головні винятки (вчити напам’ять): être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse.',
            'en': 'Must-know irregulars: être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse.',
            'fr': 'Irréguliers clés : être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse.',
        },
    },
    'lesson-b1-plus-que-parfait': {
        'title': {
            'ru': 'Схема: Le Plus-que-parfait (Предпрошедшее, B1)',
            'uk': 'Схема: Le Plus-que-parfait (Давноминулий час, B1)',
            'en': 'Formula: Le Plus-que-parfait (Pluperfect, B1)',
            'fr': 'Schéma du Plus-que-parfait (B1)',
        },
        'subtitle': {
            'ru': 'Действие, которое произошло РАНЬШЕ другого прошлого события: AVOIR/ÊTRE в Imparfait + причастие.',
            'uk': 'Дія, яка відбулася РАНІШЕ іншої минулої події: AVOIR/ÊTRE в Imparfait + дієприкметник.',
            'en': 'An action completed BEFORE another past event: AVOIR/ÊTRE in Imparfait + past participle.',
            'fr': 'Action antérieure à une autre action passée : AVOIR/ÊTRE à l’Imparfait + participe passé.',
        },
        'formula_left': {'ru': 'AVOIR / ÊTRE (Imparfait)', 'uk': 'AVOIR / ÊTRE (Imparfait)', 'en': 'AVOIR / ÊTRE (Imparfait)', 'fr': 'AVOIR / ÊTRE (Imparfait)'},
        'formula_right': 'Participe passé',
        'rows': [
            ('J’', 'avais parl', 'é', False),
            ('Tu', 'avais fin', 'i', False),
            ('Il / Elle', 'était part', 'i(e)', False),
            ('Nous', 'avions v', 'u', False),
            ('Vous', 'aviez fai', 't', False),
            ('Ils / Elles', 'étaient ven', 'u(e)s', False),
        ],
        'footer': {
            'ru': 'Выбор avoir или être и согласование с être работают точно так же, как в Passé Composé.',
            'uk': 'Вибір avoir чи être та узгодження з être працюють точно так само, як у Passé Composé.',
            'en': 'Auxiliary choice (avoir vs être) and agreement rules are identical to Passé Composé.',
            'fr': 'Le choix de l’auxiliaire et l’accord suivent exactement les mêmes règles qu’au Passé Composé.',
        },
    },
    'lesson-b1-conditionnel-passe': {
        'title': {
            'ru': 'Схема: Le Conditionnel Passé (Сожаления, B1)',
            'uk': 'Схема: Le Conditionnel Passé (Жаль і гіпотези, B1)',
            'en': 'Formula: Le Conditionnel Passé (Regrets, B1)',
            'fr': 'Schéma du Conditionnel Passé (B1)',
        },
        'subtitle': {
            'ru': 'Сожаления («Я бы сделал…») и нереальные условия в прошлом: AVOIR/ÊTRE в Conditionnel + причастие.',
            'uk': 'Жаль («Я б зробив…») та нереальні умови в минулому: AVOIR/ÊTRE у Conditionnel + дієприкметник.',
            'en': 'Regrets (“I would have done…”) & past hypotheticals: AVOIR/ÊTRE in Conditionnel + past participle.',
            'fr': 'Regrets et reproches dans le passé : AVOIR/ÊTRE au Conditionnel + participe passé.',
        },
        'formula_left': {'ru': 'AVOIR / ÊTRE (Conditionnel)', 'uk': 'AVOIR / ÊTRE (Conditionnel)', 'en': 'AVOIR / ÊTRE (Conditionnel)', 'fr': 'AVOIR / ÊTRE (Conditionnel)'},
        'formula_right': 'Participe passé',
        'rows': [
            ('J’', 'aurais aim', 'é', False),
            ('Tu', 'aurais d', 'û', False),
            ('Il / Elle', 'serait ven', 'u(e)', False),
            ('Nous', 'aurions p', 'u', False),
            ('Vous', 'auriez fai', 't', False),
            ('Ils / Elles', 'seraient part', 'i(e)s', False),
        ],
        'footer': {
            'ru': 'Связка с SI: Si + Plus-que-parfait → Conditionnel Passé (Si j’avais su, je serais venu).',
            'uk': 'Зв’язка з SI: Si + Plus-que-parfait → Conditionnel Passé (Si j’avais su, je serais venu).',
            'en': 'SI-clause rule: Si + Plus-que-parfait → Conditionnel Passé (Si j’avais su, je serais venu).',
            'fr': 'Hypothèse passée : Si + Plus-que-parfait → Conditionnel Passé.',
        },
    },
    'lesson-b1-gerondif': {
        'title': {
            'ru': 'Схема: Le Gérondif (Деепричастие, B1)',
            'uk': 'Схема: Le Gérondif (Дієприслівник, B1)',
            'en': 'Formula: Le Gérondif (By / While doing, B1)',
            'fr': 'Schéma du Gérondif (B1)',
        },
        'subtitle': {
            'ru': 'Одновременность или способ действия («слушая музыку»): EN + основа NOUS в Présent + -ANT.',
            'uk': 'Одночасність або спосіб дії («слухаючи музику»): EN + основа NOUS у Présent + -ANT.',
            'en': 'Simultaneous action or method (“while listening”): EN + NOUS present stem + -ANT.',
            'fr': 'Simultanéité ou manière : EN + radical de NOUS au présent + -ANT.',
        },
        'formula_left': {'ru': 'EN + основа NOUS', 'uk': 'EN + основа NOUS', 'en': 'EN + NOUS stem', 'fr': 'EN + radical NOUS'},
        'formula_right': '-ant',
        'rows': [
            ('parler (nous parlons)', 'en parl', 'ant', False),
            ('finir (nous finissons)', 'en finiss', 'ant', False),
            ('faire (nous faisons)', 'en fais', 'ant', False),
            ('être (исключ.)', 'en ét', 'ant', False),
            ('avoir (исключ.)', 'en ay', 'ant', False),
            ('savoir (исключ.)', 'en sach', 'ant', False),
        ],
        'footer': {
            'ru': 'Во всём языке всего 3 исключения: en étant (être), en ayant (avoir), en sachant (savoir).',
            'uk': 'У всій мові лише 3 винятки: en étant (être), en ayant (avoir), en sachant (savoir).',
            'en': 'Only 3 irregular forms in the entire language: en étant, en ayant, en sachant.',
            'fr': 'Seulement 3 irréguliers : en étant, en ayant, en sachant.',
        },
    },
    'lesson-b1-voix-passive': {
        'title': {
            'ru': 'Схема: La Voix Passive (Пассивный залог, B1)',
            'uk': 'Схема: La Voix Passive (Пасивний стан, B1)',
            'en': 'Formula: La Voix Passive (Passive Voice, B1)',
            'fr': 'Schéma de la Voix Passive (B1)',
        },
        'subtitle': {
            'ru': 'Глагол ÊTRE ставится в нужное время + Participe Passé (всегда согласуется с подлежащим!).',
            'uk': 'Дієслово ÊTRE ставиться в потрібний час + Participe Passé (завжди узгоджується з підметом!).',
            'en': 'Conjugate ÊTRE in the target tense + Participe Passé (always agrees with the subject!).',
            'fr': 'ÊTRE au temps voulu + Participe Passé (toujours accordé avec le sujet !).',
        },
        'formula_left': {'ru': 'ÊTRE (нужное время)', 'uk': 'ÊTRE (потрібний час)', 'en': 'ÊTRE (target tense)', 'fr': 'ÊTRE (temps voulu)'},
        'formula_right': 'Participe passé (+e / +s) + par',
        'rows': [
            ('Présent', 'est sign', 'é(e)', False),
            ('Passé Composé', 'a été sign', 'é(e)', False),
            ('Imparfait', 'était sign', 'é(e)', False),
            ('Futur Simple', 'sera sign', 'é(e)', False),
            ('Conditionnel', 'serait sign', 'é(e)', False),
            ('Мн. ч. (жен. р.)', 'sont sign', 'ées', False),
        ],
        'footer': {
            'ru': 'В деловой речи часто заменяют пассив на ON: «On a signé le contrat» вместо «Le contrat a été signé».',
            'uk': 'У діловому мовленні пасив часто замінюють на ON: «On a signé le contrat».',
            'en': 'In spoken French, passive is often replaced with ON: “On a signé le contrat”.',
            'fr': 'À l’oral, on remplace souvent le passif par ON : « On a signé le contrat ».',
        },
    },
}


def _modals_card(cfg: dict, lang: str) -> str:
    cols_html = []
    for col in cfg['columns']:
        rows_html = ''.join(
            '<div class="vc-modal-row">'
            f'<span class="vc-modal-pron">{pron}</span>'
            f'<span class="vc-modal-word">{stem}<span class="vc-word-end">{end}</span></span>'
            '</div>'
            for pron, stem, end in col['forms']
        )
        cols_html.append(
            '<div class="vc-modal-col">'
            f'<div class="vc-modal-head">{col["head"][lang]}</div>'
            f'{rows_html}'
            '</div>'
        )
    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v3">'
        '<div class="vc-head"><div>'
        f'<h3 class="vc-title">{cfg["title"][lang]}</h3>'
        f'<p class="vc-subtitle">{cfg["subtitle"][lang]}</p>'
        '</div></div>'
        '<div class="vc-formula">'
        f'<span class="vc-chip-stem">{cfg["formula_left"][lang]}</span>'
        '<span class="vc-plus">+</span>'
        f'<span class="vc-chip-end">{cfg["formula_right"]}</span>'
        '</div>'
        '<div class="vc-modals-grid">'
        + ''.join(cols_html) +
        '</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{cfg["footer"][lang]}</span></div>'
        '</section>'
        '<!--VC_END-->\n'
    )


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
            if cfg.get('custom_modals'):
                card_html = _modals_card(cfg, lang)
            else:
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
    print(f'Injected bespoke commercial HTML/CSS cards into {updated} core verb/tense lessons (x4 languages).')


if __name__ == '__main__':
    main()
