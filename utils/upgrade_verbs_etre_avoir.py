"""Idempotent script giving être (lesson3), avoir (lesson-avoir), irregular verbs, savoir/connaître,
and all verb/tense lessons deep commercial visual cards with phonetics, examples, ÊTRE vs AVOIR guide, and 5-second warmups."""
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
AUTO_RE = re.compile(r'<!--VC_AUTO_START-->.*?<!--VC_AUTO_END-->\s*', re.S)
WARMUP_RE = re.compile(r'<div class="vc-warmup">.*?</div>\s*</div>\s*', re.S)

INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<line x1="12" y1="16" x2="12" y2="12"></line>'
    '<line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
)

WARMUP_LABEL = {
    'ru': 'Быстрая проверка за 5 секунд',
    'uk': 'Швидка перевірка за 5 секунд',
    'en': '5-Second Warm-Up',
    'fr': 'Échauffement express (5 sec)',
}

TRAINER_CTA = {
    'ru': 'Закрепить в тренажёре глаголов →',
    'uk': 'Закріпити в тренажері дієслів →',
    'en': 'Practice in the Verb Trainer →',
    'fr': 'S’entraîner dans le simulateur de verbes →',
}


def _warmup_html(lang: str, q_map: dict, options: list[tuple[str, bool]], trainer_tense: str = 'present') -> str:
    btns = ''.join(
        f'<button type="button" class="vc-wu-btn" data-ok="{"1" if ok else "0"}" onclick="checkLessonWarmup(this)">{opt}</button>'
        for opt, ok in options
    )
    return (
        '<div class="vc-warmup">'
        '<div style="display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; margin-bottom:4px;">'
        f'<div class="vc-wu-label" style="margin:0;">{WARMUP_LABEL[lang]}</div>'
        f'<a href="/verbs-trainer/?tense={trainer_tense}" style="font-size:0.84rem; font-weight:700; color:var(--accent-blue); text-decoration:none;">{TRAINER_CTA[lang]}</a>'
        '</div>'
        f'<div class="vc-wu-q">{q_map[lang]}</div>'
        f'<div class="vc-wu-opts">{btns}</div>'
        '<div class="vc-wu-msg" aria-live="polite"></div>'
        '</div>'
    )


def _deep_etre_avoir_card(cfg: dict, lang: str) -> str:
    """Rich 6-row conjugation + phonetics + live example + ÊTRE vs AVOIR comparison + 5-sec warmup."""
    rows_html = []
    for pron, form, phonetic, ex_fr, ex_tr in cfg['rows'][lang]:
        speak = f"{pron} {form}".replace("’ ", "’").replace("' ", "'")
        rows_html.append(
            f'<div class="vc-tile vc-tile-audio" data-speak="{speak}. {ex_fr}">'
            '<div class="vc-tile-top">'
            f'<div class="vc-tile-head"><span style="color:var(--text-secondary); font-weight:700;">{pron}</span> '
            f'<span class="vc-word-end">{form}</span> '
            f'<span style="font-size:0.84rem; font-weight:600; color:var(--text-tertiary);">{phonetic}</span></div>'
            '</div>'
            f'<div class="vc-tile-sub"><strong>{ex_fr}</strong> — {ex_tr}</div>'
            '</div>'
        )

    vs_items = ''.join(
        f'<div class="vc-modal-row"><span class="vc-modal-pron">{left}</span><span class="vc-modal-word" style="font-size:0.95rem;">{right}</span></div>'
        for left, right in cfg['vs_rows'][lang]
    )

    wu = _warmup_html(lang, cfg['warmup']['q'], cfg['warmup']['options'], 'present')

    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v4" data-first5-card="v1">'
        '<div class="vc-head"><div>'
        f'<h3 class="vc-title">{cfg["title"][lang]}</h3>'
        f'<p class="vc-subtitle">{cfg["subtitle"][lang]}</p>'
        '</div></div>'
        '<div class="vc-formula">'
        f'<span class="vc-chip-stem">{cfg["formula_left"][lang]}</span>'
        '<span class="vc-plus">→</span>'
        f'<span class="vc-chip-end">{cfg["formula_right"]}</span>'
        '</div>'
        f'<div class="vc-grid">{"".join(rows_html)}</div>'
        '<div class="vc-modal-col" style="margin-top:14px;">'
        f'<div class="vc-modal-head">{cfg["vs_title"][lang]}</div>'
        f'{vs_items}'
        '</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{cfg["note"][lang]}</span></div>'
        f'{wu}'
        '</section>'
        '<!--VC_END-->\n'
    )


def _three_col_verb_card(cfg: dict, lang: str) -> str:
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
    wu = _warmup_html(lang, cfg['warmup']['q'], cfg['warmup']['options'], 'present')
    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v4">'
        '<div class="vc-head"><div>'
        f'<h3 class="vc-title">{cfg["title"][lang]}</h3>'
        f'<p class="vc-subtitle">{cfg["subtitle"][lang]}</p>'
        '</div></div>'
        f'<div class="vc-modals-grid">{"".join(cols_html)}</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{cfg["note"][lang]}</span></div>'
        f'{wu}'
        '</section>'
        '<!--VC_END-->\n'
    )


ETRE_CFG = {
    'title': {
        'ru': 'ÊTRE (быть) — главный глагол французского языка',
        'uk': 'ÊTRE (бути) — головне дієслово французької мови',
        'en': 'ÊTRE (to be) — The #1 French Verb',
        'fr': 'ÊTRE — Le verbe fondamental au Présent',
    },
    'subtitle': {
        'ru': 'Нажмите на любую карточку, чтобы услышать форму и живой пример. Используется для имени, профессии, чувств и места.',
        'uk': 'Натисніть на будь-яку картку, щоб почути форму та живий приклад. Для імені, професії, почуттів і місця.',
        'en': 'Tap any card to hear the form and a real sentence. Used for identity, profession, feelings, and location.',
        'fr': 'Cliquez sur une carte pour écouter la forme et l’exemple. Identité, profession, état et lieu.',
    },
    'formula_left': {'ru': 'ÊTRE · Présent', 'uk': 'ÊTRE · Présent', 'en': 'ÊTRE · Présent', 'fr': 'ÊTRE · Présent'},
    'formula_right': 'suis / es / est / sommes / êtes / sont',
    'rows': {
        'ru': [
            ('Je', 'suis', '[жё сюи]', 'Je suis à Bruxelles.', 'Я в Брюсселе.'),
            ('Tu', 'es', '[тю э]', 'Tu es prêt ?', 'Ты готов?'),
            ('Il / Elle', 'est', '[иль / эль э]', 'Elle est médecin.', 'Она врач.'),
            ('Nous', 'sommes', '[ну сом]', 'Nous sommes amis.', 'Мы друзья.'),
            ('Vous', 'êtes', '[ву зэт]', 'Vous êtes très gentil.', 'Вы очень добры.'),
            ('Ils / Elles', 'sont', '[иль / эль сон]', 'Ils sont contents.', 'Они довольны.'),
        ],
        'uk': [
            ('Je', 'suis', '[жьо сюї]', 'Je suis à Bruxelles.', 'Я в Брюсселі.'),
            ('Tu', 'es', '[тю е]', 'Tu es prêt ?', 'Ти готовий?'),
            ('Il / Elle', 'est', '[іль / ель е]', 'Elle est médecin.', 'Вона лікар.'),
            ('Nous', 'sommes', '[ну сом]', 'Nous sommes amis.', 'Ми друзі.'),
            ('Vous', 'êtes', '[ву зет]', 'Vous êtes très gentil.', 'Ви дуже добрі.'),
            ('Ils / Elles', 'sont', '[іль / ель сон]', 'Ils sont contents.', 'Вони задоволені.'),
        ],
        'en': [
            ('Je', 'suis', '[ʒə sɥi]', 'Je suis à Bruxelles.', 'I am in Brussels.'),
            ('Tu', 'es', '[ty ɛ]', 'Tu es prêt ?', 'Are you ready?'),
            ('Il / Elle', 'est', '[il / ɛl ɛ]', 'Elle est médecin.', 'She is a doctor.'),
            ('Nous', 'sommes', '[nu sɔm]', 'Nous sommes amis.', 'We are friends.'),
            ('Vous', 'êtes', '[vu zɛt]', 'Vous êtes très gentil.', 'You are very kind.'),
            ('Ils / Elles', 'sont', '[il / ɛl sɔ̃]', 'Ils sont contents.', 'They are happy.'),
        ],
        'fr': [
            ('Je', 'suis', '[ʒə sɥi]', 'Je suis à Bruxelles.', 'Lieu / présence'),
            ('Tu', 'es', '[ty ɛ]', 'Tu es prêt ?', 'État / adjectif'),
            ('Il / Elle', 'est', '[il ɛ]', 'Elle est médecin.', 'Profession (sans article)'),
            ('Nous', 'sommes', '[nu sɔm]', 'Nous sommes amis.', 'Lien / identité'),
            ('Vous', 'êtes', '[vu zɛt]', 'Vous êtes très gentil.', 'Liaison [z] obligatoire'),
            ('Ils / Elles', 'sont', '[il sɔ̃]', 'Ils sont contents.', 'Pluriel'),
        ],
    },
    'vs_title': {
        'ru': 'Когда нужен ÊTRE, а когда AVOIR? (главное отличие)',
        'uk': 'Коли потрібен ÊTRE, а коли AVOIR? (головна різниця)',
        'en': 'When to use ÊTRE vs AVOIR? (Key difference)',
        'fr': 'ÊTRE ou AVOIR ? La différence essentielle',
    },
    'vs_rows': {
        'ru': [
            ('Имя / Профессия / Место', 'ÊTRE → Je suis étudiant / Je suis ici'),
            ('Настроение / Состояние', 'ÊTRE → Je suis fatigué(e) / content(e)'),
            ('Возраст (Сколько лет)', 'AVOIR → J’ai 28 ans (НЕ suis!)'),
            ('Голод / Холод / Потребность', 'AVOIR → J’ai faim / froid / besoin de'),
        ],
        'uk': [
            ('Ім’я / Професія / Місце', 'ÊTRE → Je suis étudiant / Je suis ici'),
            ('Настрій / Стан', 'ÊTRE → Je suis fatigué(e) / content(e)'),
            ('Вік (Скільки років)', 'AVOIR → J’ai 28 ans (НЕ suis!)'),
            ('Голод / Холод / Потреба', 'AVOIR → J’ai faim / froid / besoin de'),
        ],
        'en': [
            ('Identity / Job / Location', 'ÊTRE → Je suis étudiant / Je suis ici'),
            ('Feelings / Adjectives', 'ÊTRE → Je suis fatigué(e) / content(e)'),
            ('Age (Years old)', 'AVOIR → J’ai 28 ans (NOT suis!)'),
            ('Hunger / Cold / Need', 'AVOIR → J’ai faim / froid / besoin de'),
        ],
        'fr': [
            ('Identité / Métier / Lieu', 'ÊTRE → Je suis étudiant / ici'),
            ('État / Adjectif', 'ÊTRE → Je suis fatigué(e) / content(e)'),
            ('Âge', 'AVOIR → J’ai 28 ans (jamais suis)'),
            ('Faim / Froid / Besoin', 'AVOIR → J’ai faim / froid / besoin de'),
        ],
    },
    'note': {
        'ru': 'В отличие от русского/украинского, глагол être во французском НИКОГДА не пропускается: «Я дома» = «Je suis à la maison».',
        'uk': 'На відміну від української, дієслово être у французькій НІКОЛИ не пропускається: «Я вдома» = «Je suis à la maison».',
        'en': 'Watch the mandatory [z] liaison in «vous êtes» [vu-zɛt] and never drop être in French sentences.',
        'fr': 'Faites toujours la liaison [z] dans « vous êtes » et ne confondez pas « ils sont » (être) avec « ils ont » (avoir).',
    },
    'warmup': {
        'q': {
            'ru': 'Заполните пропуск: «Nous ___ à Bruxelles.»',
            'uk': 'Заповніть пропуск: «Nous ___ à Bruxelles.»',
            'en': 'Fill in the blank: “Nous ___ à Bruxelles.”',
            'fr': 'Complétez : « Nous ___ à Bruxelles. »',
        },
        'options': [('sommes', True), ('êtes', False), ('sont', False)],
    },
}

AVOIR_CFG = {
    'title': {
        'ru': 'AVOIR (иметь) — владение, возраст, ощущения и Passé Composé',
        'uk': 'AVOIR (мати) — володіння, вік, відчуття та Passé Composé',
        'en': 'AVOIR (to have) — Possession, Age, Sensations & Passé Composé',
        'fr': 'AVOIR — Possession, âge, sensations et Passé Composé',
    },
    'subtitle': {
        'ru': 'Нажмите на карточку, чтобы услышать форму и фразу. Внимание на J’ai (сокращение перед гласной) и связку [з] во мн. ч.',
        'uk': 'Натисніть на картку, щоб почути форму та фразу. Увага на J’ai (скорочення перед голосною) та зв’язування [з] у множині.',
        'en': 'Tap any card to hear the form and phrase. Notice J’ai (elision) and the [z] liaison in plural forms.',
        'fr': 'Cliquez pour écouter. Élision obligatoire sur J’ai et liaison [z] au pluriel.',
    },
    'formula_left': {'ru': 'AVOIR · Présent', 'uk': 'AVOIR · Présent', 'en': 'AVOIR · Présent', 'fr': 'AVOIR · Présent'},
    'formula_right': 'ai / as / a / avons / avez / ont',
    'rows': {
        'ru': [
            ('J’', 'ai', '[жэ]', 'J’ai trente ans.', 'Мне тридцать лет.'),
            ('Tu', 'as', '[тю а]', 'Tu as faim ?', 'Ты голоден?'),
            ('Il / Elle', 'a', '[иль / эль а]', 'Il a une question.', 'У него есть вопрос.'),
            ('Nous', 'avons', '[ну завон]', 'Nous avons le temps.', 'У нас есть время.'),
            ('Vous', 'avez', '[ву завэ]', 'Vous avez raison.', 'Вы правы.'),
            ('Ils / Elles', 'ont', '[иль / эль зон]', 'Ils ont un appartement.', 'У них есть квартира.'),
        ],
        'uk': [
            ('J’', 'ai', '[же]', 'J’ai trente ans.', 'Мені тридцять років.'),
            ('Tu', 'as', '[тю а]', 'Tu as faim ?', 'Ти голодний?'),
            ('Il / Elle', 'a', '[іль / ель а]', 'Il a une question.', 'У нього є питання.'),
            ('Nous', 'avons', '[ну завон]', 'Nous avons le temps.', 'У нас є час.'),
            ('Vous', 'avez', '[ву заве]', 'Vous avez raison.', 'Ви маєте рацію.'),
            ('Ils / Elles', 'ont', '[іль / ель зон]', 'Ils ont un appartement.', 'У них є квартира.'),
        ],
        'en': [
            ('J’', 'ai', '[ʒe]', 'J’ai trente ans.', 'I am thirty years old.'),
            ('Tu', 'as', '[ty a]', 'Tu as faim ?', 'Are you hungry?'),
            ('Il / Elle', 'a', '[il / ɛl a]', 'Il a une question.', 'He has a question.'),
            ('Nous', 'avons', '[nu zavɔ̃]', 'Nous avons le temps.', 'We have time.'),
            ('Vous', 'avez', '[vu zave]', 'Vous avez raison.', 'You are right.'),
            ('Ils / Elles', 'ont', '[il / ɛl zɔ̃]', 'Ils ont un appartement.', 'They have an apartment.'),
        ],
        'fr': [
            ('J’', 'ai', '[ʒe]', 'J’ai trente ans.', 'Âge avec avoir'),
            ('Tu', 'as', '[ty a]', 'Tu as faim ?', 'Sensation (avoir faim)'),
            ('Il / Elle', 'a', '[il a]', 'Il a une question.', 'Possession'),
            ('Nous', 'avons', '[nu zavɔ̃]', 'Nous avons le temps.', 'Liaison [z]'),
            ('Vous', 'avez', '[vu zave]', 'Vous avez raison.', 'Expression avoir raison'),
            ('Ils / Elles', 'ont', '[il zɔ̃]', 'Ils ont un appartement.', 'Liaison [z] : ils ont ≠ ils sont'),
        ],
    },
    'vs_title': {
        'ru': 'Топ-4 выражения с AVOIR (где в русском говорят «мне / я»)',
        'uk': 'Топ-4 вирази з AVOIR (де в українській кажуть «мені / я»)',
        'en': 'Top 4 Expressions Using AVOIR (Where English Uses “to be”)',
        'fr': 'Top 4 expressions indispensables avec AVOIR',
    },
    'vs_rows': {
        'ru': [
            ('Возраст', 'J’ai 25 ans (Мне 25 лет)'),
            ('Голод / Жажда', 'J’ai faim / J’ai soif (Я хочу есть / пить)'),
            ('Холод / Жара / Страх', 'J’ai froid / chaud / peur (Мне холодно / жарко / страшно)'),
            ('Нуждаться / Быть правым', 'J’ai besoin de… / Vous avez raison'),
        ],
        'uk': [
            ('Вік', 'J’ai 25 ans (Мені 25 років)'),
            ('Голод / Спрага', 'J’ai faim / J’ai soif (Я хочу їсти / пити)'),
            ('Холод / Спека / Страх', 'J’ai froid / chaud / peur (Мені холодно / спекотно)'),
            ('Потребувати / Мати рацію', 'J’ai besoin de… / Vous avez raison'),
        ],
        'en': [
            ('Age', 'J’ai 25 ans (I am 25 years old)'),
            ('Hunger / Thirst', 'J’ai faim / J’ai soif (I am hungry / thirsty)'),
            ('Cold / Hot / Afraid', 'J’ai froid / chaud / peur (I am cold / hot / scared)'),
            ('Need / Right', 'J’ai besoin de… / Vous avez raison (I need / You are right)'),
        ],
        'fr': [
            ('Âge', 'J’ai 25 ans'),
            ('Faim / Soif', 'J’ai faim / J’ai soif'),
            ('Froid / Chaud / Peur', 'J’ai froid / chaud / peur'),
            ('Besoin / Raison', 'J’ai besoin de… / Vous avez raison'),
        ],
    },
    'note': {
        'ru': 'Различайте на слух: «ils sont» [иль сон] (они есть, звук С) и «ils ont» [иль зон] (у них есть, звонкий звук З)!',
        'uk': 'Розрізняйте на слух: «ils sont» [іль сон] (вони є, звук С) та «ils ont» [іль зон] (у них є, дзвінкий звук З)!',
        'en': 'Listen closely: «ils sont» [il sɔ̃] (they are, sharp S) vs «ils ont» [il zɔ̃] (they have, buzzing Z)!',
        'fr': 'Différence clé à l’oral : « ils sont » [s] ≠ « ils ont » [z] !',
    },
    'warmup': {
        'q': {
            'ru': 'Как сказать «Мне 30 лет» по-французски?',
            'uk': 'Як сказати «Мені 30 років» французькою?',
            'en': 'How do you say “I am 30 years old” in French?',
            'fr': 'Comment dit-on son âge en français ?',
        },
        'options': [("J'ai trente ans", True), ('Je suis trente ans', False), ('Je ai trente ans', False)],
    },
}

IRREGULAR_CFG = {
    'title': {
        'ru': '3 главных неправильных глагола: PRENDRE · VENIR · VOIR',
        'uk': '3 головні неправильні дієслова: PRENDRE · VENIR · VOIR',
        'en': '3 Essential Irregular Verbs: PRENDRE · VENIR · VOIR',
        'fr': '3 verbes irréguliers clés : PRENDRE · VENIR · VOIR',
    },
    'subtitle': {
        'ru': 'Эти глаголы звучат в каждом втором разговоре (транспорт, встречи, заказы). Запомните смену основы во мн. ч.',
        'uk': 'Ці дієслова звучать у кожній другій розмові (транспорт, зустрічі, замовлення). Запам’ятайте зміну основи у множині.',
        'en': 'Used in everyday transport, orders, and plans. Notice how the stem shifts in plural forms.',
        'fr': 'Indispensables au quotidien. Remarquez le changement de radical au pluriel.',
    },
    'columns': [
        {
            'head': {'ru': 'PRENDRE (брать / ехать)', 'uk': 'PRENDRE (брати / їхати)', 'en': 'PRENDRE (to take)', 'fr': 'PRENDRE'},
            'forms': [('Je', 'prend', 's'), ('Tu', 'prend', 's'), ('Il / Elle', 'pren', 'd'), ('Nous', 'pren', 'ons'), ('Vous', 'pren', 'ez'), ('Ils / Elles', 'prenn', 'ent')],
        },
        {
            'head': {'ru': 'VENIR (приходить)', 'uk': 'VENIR (приходити)', 'en': 'VENIR (to come)', 'fr': 'VENIR'},
            'forms': [('Je', 'vien', 's'), ('Tu', 'vien', 's'), ('Il / Elle', 'vien', 't'), ('Nous', 'ven', 'ons'), ('Vous', 'ven', 'ez'), ('Ils / Elles', 'vienn', 'ent')],
        },
        {
            'head': {'ru': 'VOIR (видеть)', 'uk': 'VOIR (бачити)', 'en': 'VOIR (to see)', 'fr': 'VOIR'},
            'forms': [('Je', 'voi', 's'), ('Tu', 'voi', 's'), ('Il / Elle', 'voi', 't'), ('Nous', 'voy', 'ons'), ('Vous', 'voy', 'ez'), ('Ils / Elles', 'voi', 'ent')],
        },
    ],
    'note': {
        'ru': 'По модели prendre спрягаются comprendre (понимать) и apprendre (учить); по модели venir — devenir и revenir!',
        'uk': 'За моделлю prendre відмінюються comprendre (розуміти) та apprendre (вчити); за моделлю venir — devenir і revenir!',
        'en': 'Comprendre & apprendre follow prendre exactly; devenir & revenir follow venir!',
        'fr': 'Comprendre/apprendre suivent prendre ; devenir/revenir suivent venir.',
    },
    'warmup': {
        'q': {
            'ru': 'Выберите правильную форму: «Ils ___ le train à 8h.» (prendre)',
            'uk': 'Оберіть правильну форму: «Ils ___ le train à 8h.» (prendre)',
            'en': 'Choose the right form: “Ils ___ le train à 8h.” (prendre)',
            'fr': 'Forme correcte : « Ils ___ le train à 8h. »',
        },
        'options': [('prennent', True), ('prendent', False), ('prenons', False)],
    },
}

SAVOIR_CFG = {
    'title': {
        'ru': 'SAVOIR vs CONNAÎTRE + ключевые глаголы 3-й группы',
        'uk': 'SAVOIR vs CONNAÎTRE + ключові дієслова 3-ї групи',
        'en': 'SAVOIR vs CONNAÎTRE + Key 3rd-Group Verbs',
        'fr': 'SAVOIR vs CONNAÎTRE + verbes clés du 3e groupe',
    },
    'subtitle': {
        'ru': 'Savoir = знать факт / уметь (+ инфинитив или que). Connaître = знать человека, город или место (+ существительное).',
        'uk': 'Savoir = знати факт / вміти (+ інфінітив або que). Connaître = знати людину, місто чи місце (+ іменник).',
        'en': 'Savoir = know a fact or how to do (+ infinitive / que). Connaître = know a person or place (+ noun).',
        'fr': 'Savoir + verbe / fait ; Connaître + personne / lieu / œuvre.',
    },
    'columns': [
        {
            'head': {'ru': 'SAVOIR (знать факт / уметь)', 'uk': 'SAVOIR (знати факт / вміти)', 'en': 'SAVOIR (know how / fact)', 'fr': 'SAVOIR'},
            'forms': [('Je', 'sai', 's'), ('Tu', 'sai', 's'), ('Il / Elle', 'sai', 't'), ('Nous', 'sav', 'ons'), ('Vous', 'sav', 'ez'), ('Ils / Elles', 'sav', 'ent')],
        },
        {
            'head': {'ru': 'CONNAÎTRE (знать людей/места)', 'uk': 'CONNAÎTRE (знати людей/місця)', 'en': 'CONNAÎTRE (know people/places)', 'fr': 'CONNAÎTRE'},
            'forms': [('Je', 'connai', 's'), ('Tu', 'connai', 's'), ('Il / Elle', 'connaî', 't'), ('Nous', 'connaiss', 'ons'), ('Vous', 'connaiss', 'ez'), ('Ils / Elles', 'connaiss', 'ent')],
        },
        {
            'head': {'ru': 'LIRE / ÉCRIRE (читать/писать)', 'uk': 'LIRE / ÉCRIRE (читати/писати)', 'en': 'LIRE / ÉCRIRE (read/write)', 'fr': 'LIRE / ÉCRIRE'},
            'forms': [('Je (lire)', 'li', 's'), ('Nous (lire)', 'lis', 'ons'), ('Ils (lire)', 'lis', 'ent'), ('J’ (écrire)', 'écri', 's'), ('Nous (écrire)', 'écriv', 'ons'), ('Ils (écrire)', 'écriv', 'ent')],
        },
    ],
    'note': {
        'ru': 'Простой тест: если дальше идёт глагол («я умею плавать» → Je sais nager) — это SAVOIR; если человек/город («я знаю Брюссель» → Je connais Bruxelles) — это CONNAÎTRE.',
        'uk': 'Простий тест: якщо далі йде дієслово (Je sais nager) — це SAVOIR; якщо людина/місто (Je connais Bruxelles) — це CONNAÎTRE.',
        'en': 'Quick test: followed by a verb (Je sais nager) → SAVOIR; followed by a person/city (Je connais Bruxelles) → CONNAÎTRE.',
        'fr': 'Test rapide : + verbe → SAVOIR (Je sais nager) ; + lieu/personne → CONNAÎTRE (Je connais Bruxelles).',
    },
    'warmup': {
        'q': {
            'ru': 'Заполните пропуск: «Je ___ bien Bruxelles.»',
            'uk': 'Заповніть пропуск: «Je ___ bien Bruxelles.»',
            'en': 'Fill in the blank: “Je ___ bien Bruxelles.”',
            'fr': 'Complétez : « Je ___ bien Bruxelles. »',
        },
        'options': [('connais', True), ('sais', False), ('savons', False)],
    },
}

# Warmups to inject into the remaining core verb/tense lessons that already have bespoke v3 cards
EXTRA_WARMUPS = {
    'lesson-er-verbs': (
        'present',
        {'ru': 'Какое окончание у «Nous» для глагола parler?', 'uk': 'Яке закінчення у «Nous» для дієслова parler?', 'en': 'What is the “Nous” ending for parler?', 'fr': 'Terminaison de « Nous » pour parler ?'},
        [('parlons', True), ('parlez', False), ('parlent', False)],
    ),
    'lesson-ir-verbs': (
        'present',
        {'ru': 'Заполните пропуск: «Nous ___ notre travail.» (finir)', 'uk': 'Заповніть пропуск: «Nous ___ notre travail.» (finir)', 'en': 'Fill in: “Nous ___ notre travail.” (finir)', 'fr': 'Complétez : « Nous ___ notre travail. »'},
        [('finissons', True), ('finons', False), ('finit', False)],
    ),
    'lesson-aller': (
        'present',
        {'ru': 'Как сказать «Они идут в кино»?', 'uk': 'Як сказати «Вони йдуть у кіно»?', 'en': 'How do you say “They go to the cinema”?', 'fr': 'Forme correcte pour « Ils » (aller) :'},
        [('Ils vont', True), ('Ils allent', False), ('Ils vais', False)],
    ),
    'lesson-faire': (
        'present',
        {'ru': 'Выберите правильную форму для «Vous» (faire):', 'uk': 'Оберіть правильну форму для «Vous» (faire):', 'en': 'Choose the correct “Vous” form of faire:', 'fr': 'Forme correcte pour « Vous » (faire) :'},
        [('Vous faites', True), ('Vous faisez', False), ('Vous font', False)],
    ),
    'lesson-modals': (
        'present',
        {'ru': 'Заполните пропуск: «Je ___ parler français.» (vouloir)', 'uk': 'Заповніть пропуск: «Je ___ parler français.» (vouloir)', 'en': 'Fill in: “Je ___ parler français.” (vouloir)', 'fr': 'Complétez : « Je ___ parler français. »'},
        [('veux', True), ('veut', False), ('voulons', False)],
    ),
    'lesson-passe-compose': (
        'passe_compose',
        {'ru': 'Какой вспомогательный глагол нужен для «aller» в Passé Composé?', 'uk': 'Яке допоміжне дієслово потрібне для «aller» у Passé Composé?', 'en': 'Which auxiliary verb does “aller” take in Passé Composé?', 'fr': 'Quel auxiliaire pour « aller » au Passé Composé ?'},
        [('Je suis allé(e)', True), ("J'ai allé", False), ('Je vais allé', False)],
    ),
    'lesson-imparfait': (
        'imparfait',
        {'ru': 'Единственное исключение по основе в Imparfait (être):', 'uk': 'Єдиний виняток за основою в Imparfait (être):', 'en': 'The only irregular stem in Imparfait (être):', 'fr': 'Radical irrégulier de « être » à l’Imparfait :'},
        [("J'étais", True), ('Je suisais', False), ('Je serais', False)],
    ),
    'lesson-futur-simple': (
        'futur',
        {'ru': 'Выберите форму Futur Simple: «Demain, je ___ à Paris.» (aller)', 'uk': 'Оберіть форму Futur Simple: «Demain, je ___ à Paris.» (aller)', 'en': 'Choose Futur Simple: “Demain, je ___ à Paris.” (aller)', 'fr': 'Futur Simple de « aller » (je) :'},
        [("J'irai", True), ("J'allerai", False), ('Je vais', False)],
    ),
}


def main():
    # 1. Deep-upgrade être, avoir, irregular verbs, savoir/connaître
    special = [
        ('lesson3', ETRE_CFG, _deep_etre_avoir_card),
        ('lesson-avoir', AVOIR_CFG, _deep_etre_avoir_card),
        ('lesson-key-irregular-verbs', IRREGULAR_CFG, _three_col_verb_card),
        ('lesson-savoir-connaitre-3rd-group', SAVOIR_CFG, _three_col_verb_card),
    ]
    for slug, cfg, builder in special:
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            continue
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            cleaned = TOP_RE.sub('', raw)
            cleaned = AUTO_RE.sub('', cleaned).lstrip()
            card = builder(cfg, lang)
            setattr(lesson, f'content_html_{lang}', card + cleaned)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])

    # 2. Inject gentle 5-sec warmups + /verbs-trainer/ CTA into the other 8 core verb/tense lessons
    warmups_added = 0
    for slug, (tense, q_map, options) in EXTRA_WARMUPS.items():
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            continue
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            if '<!--VC_END-->' not in raw:
                continue
            # Remove any existing warmup before re-inserting cleanly
            raw = re.sub(r'<div class="vc-warmup">.*?<div class="vc-wu-msg"[^>]*></div></div>', '', raw, flags=re.S)
            wu = _warmup_html(lang, q_map, options, tense)
            raw = raw.replace('</section><!--VC_END-->', f'{wu}</section><!--VC_END-->', 1)
            setattr(lesson, f'content_html_{lang}', raw)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        warmups_added += 1

    print(f'Deep-upgraded 4 flagship verb lessons (être, avoir, irregulars, savoir/connaître) + added warmups to {warmups_added} core verb lessons (x4 languages).')


if __name__ == '__main__':
    main()
