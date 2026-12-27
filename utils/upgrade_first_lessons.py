"""Idempotent script upgrading the first 5 lessons (Topic 1) with bespoke audio-ready visual cards & instant warmups."""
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
FIRST5_RE = re.compile(r'<!--VC_FIRST5_START-->.*?<!--VC_FIRST5_END-->\s*', re.S)

INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<line x1="12" y1="16" x2="12" y2="12"></line>'
    '<line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
)

BADGE = {'ru': 'Основы A1', 'uk': 'Основи A1', 'en': 'Basics A1', 'fr': 'Bases A1'}
WARMUP_LABEL = {
    'ru': 'Быстрая проверка за 5 секунд',
    'uk': 'Швидка перевірка за 5 секунд',
    'en': '5-Second Warm-Up',
    'fr': 'Échauffement express (5 sec)',
}


def _build_first5_card(cfg: dict, lang: str) -> str:
    tiles_html = []
    for head, sub, audio in cfg['tiles'][lang]:
        audio_attr = f' data-speak="{audio}"' if audio else ''
        tiles_html.append(
            f'<div class="vc-tile vc-tile-audio"{audio_attr}>'
            '<div class="vc-tile-top">'
            f'<div class="vc-tile-head">{head}</div>'
            '</div>'
            f'<div class="vc-tile-sub">{sub}</div>'
            '</div>'
        )

    wu = cfg['warmup']
    wu_btns = ''.join(
        f'<button type="button" class="vc-wu-btn" data-ok="{"1" if is_ok else "0"}" onclick="checkLessonWarmup(this)">{opt}</button>'
        for opt, is_ok in wu['options']
    )

    return (
        '<!--VC_FIRST5_START-->'
        '<section class="vc-card vc-first5-card" data-first5-card="v1" data-lesson-card="v3">'
        '<div class="vc-head"><div>'
        f'<h3 class="vc-title">{cfg["title"][lang]}</h3>'
        f'<p class="vc-subtitle">{cfg["subtitle"][lang]}</p>'
        '</div>'
        f'<span class="vc-topic-badge">{BADGE[lang]}</span>'
        '</div>'
        f'<div class="vc-grid">{"".join(tiles_html)}</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{cfg["note"][lang]}</span></div>'
        '<div class="vc-warmup">'
        f'<div class="vc-wu-label">{WARMUP_LABEL[lang]}</div>'
        f'<div class="vc-wu-q">{wu["q"][lang]}</div>'
        f'<div class="vc-wu-opts">{wu_btns}</div>'
        '<div class="vc-wu-msg" aria-live="polite"></div>'
        '</div>'
        '</section>'
        '<!--VC_FIRST5_END-->\n'
    )


FIRST5 = {
    'lesson1': {
        'title': {
            'ru': 'Главные правила чтения: 6 сочетаний на каждый день',
            'uk': 'Головні правила читання: 6 поєднань на щодень',
            'en': 'Core Reading Rules: 6 Everyday Combinations',
            'fr': 'Règles de lecture : 6 combinaisons clés',
        },
        'subtitle': {
            'ru': 'Нажмите на любую карточку, чтобы услышать живое произношение (можно переключить на 0.75×).',
            'uk': 'Натисніть на будь-яку картку, щоб почути живу вимову (можна перемкнути на 0.75×).',
            'en': 'Tap any card to hear natural French pronunciation (switch to 0.75× for slow mode).',
            'fr': 'Cliquez sur une carte pour écouter la prononciation (mode lent 0.75× disponible).',
        },
        'tiles': {
            'ru': [
                ('OU → [у]', 'bonjour, vous, rouge', 'bonjour, vous, rouge'),
                ('AU / EAU → [о]', 'château, beaucoup, eau', 'château, beaucoup, eau'),
                ('OI → [уа]', 'moi, trois, bonsoir', 'moi, trois, bonsoir'),
                ('AI / EI → [э]', 'français, maison, treize', 'français, maison, treize'),
                ('CH → [ш]', 'chat, chocolat, chaud', 'chat, chocolat, chaud'),
                ('GN → [нь]', 'champagne, montagne', 'champagne, montagne'),
            ],
            'uk': [
                ('OU → [у]', 'bonjour, vous, rouge', 'bonjour, vous, rouge'),
                ('AU / EAU → [о]', 'château, beaucoup, eau', 'château, beaucoup, eau'),
                ('OI → [уа]', 'moi, trois, bonsoir', 'moi, trois, bonsoir'),
                ('AI / EI → [е]', 'français, maison, treize', 'français, maison, treize'),
                ('CH → [ш]', 'chat, chocolat, chaud', 'chat, chocolat, chaud'),
                ('GN → [нь]', 'champagne, montagne', 'champagne, montagne'),
            ],
            'en': [
                ('OU → [u]', 'bonjour, vous, rouge', 'bonjour, vous, rouge'),
                ('AU / EAU → [o]', 'château, beaucoup, eau', 'château, beaucoup, eau'),
                ('OI → [wa]', 'moi, trois, bonsoir', 'moi, trois, bonsoir'),
                ('AI / EI → [ɛ]', 'français, maison, treize', 'français, maison, treize'),
                ('CH → [ʃ]', 'chat, chocolat, chaud', 'chat, chocolat, chaud'),
                ('GN → [ɲ]', 'champagne, montagne', 'champagne, montagne'),
            ],
            'fr': [
                ('OU → [u]', 'bonjour, vous, rouge', 'bonjour, vous, rouge'),
                ('AU / EAU → [o]', 'château, beaucoup, eau', 'château, beaucoup, eau'),
                ('OI → [wa]', 'moi, trois, bonsoir', 'moi, trois, bonsoir'),
                ('AI / EI → [ɛ]', 'français, maison, treize', 'français, maison, treize'),
                ('CH → [ʃ]', 'chat, chocolat, chaud', 'chat, chocolat, chaud'),
                ('GN → [ɲ]', 'champagne, montagne', 'champagne, montagne'),
            ],
        },
        'note': {
            'ru': 'Главный секрет: конечные -s, -t, -d, -p, -x, -z почти никогда не читаются (Paris → [пари], salut → [салю]).',
            'uk': 'Головний секрет: кінцеві -s, -t, -d, -p, -x, -z майже ніколи не читаються (Paris → [парі], salut → [салю]).',
            'en': 'Golden rule: final -s, -t, -d, -p, -x, -z are usually silent (Paris → [pa-ri], salut → [sa-ly]).',
            'fr': 'Secret clé : les consonnes finales -s, -t, -d, -p, -x, -z sont presque toujours muettes.',
        },
        'warmup': {
            'q': {
                'ru': 'Как читается сочетание «eau» в слове «beaucoup»?',
                'uk': 'Як читається поєднання «eau» у слові «beaucoup»?',
                'en': 'How is “eau” pronounced in “beaucoup”?',
                'fr': 'Comment se prononce « eau » dans « beaucoup » ?',
            },
            'options': [('[о]', True), ('[эау]', False), ('[уа]', False)],
        },
    },
    'lesson2': {
        'title': {
            'ru': '6 фраз, с которых начинается каждый день в Бельгии',
            'uk': '6 фраз, з яких починається кожен день у Бельгії',
            'en': '6 Phrases That Start Every Day in Belgium',
            'fr': '6 phrases essentielles au quotidien en Belgique',
        },
        'subtitle': {
            'ru': 'Прослушайте и повторите вслух — этого набора уже хватит для кафе, магазина и общения с соседями.',
            'uk': 'Прослухайте та повторіть уголос — цього набору вже вистачить для кафе, магазину та спілкування.',
            'en': 'Listen and repeat out loud — these 6 phrases cover cafés, shops, and friendly greetings.',
            'fr': 'Écoutez et répétez à voix haute — ces 6 expressions suffisent pour bien démarrer.',
        },
        'tiles': {
            'ru': [
                ('Bonjour !', 'Здравствуйте / Добрый день [бонжур]', 'Bonjour !'),
                ('Bonsoir !', 'Добрый вечер (после 18:00) [бонсуар]', 'Bonsoir !'),
                ('Merci beaucoup', 'Большое спасибо [мерси боку]', 'Merci beaucoup'),
                ('S’il vous plaît', 'Пожалуйста (вежливо) [силь ву пле]', "S'il vous plaît"),
                ('Excusez-moi', 'Извините (обратиться / пройти) [экскюзе-муа]', 'Excusez-moi'),
                ('Bonne journée !', 'Хорошего дня! (прощание) [бон журне]', 'Bonne journée !'),
            ],
            'uk': [
                ('Bonjour !', 'Добрий день [бонжур]', 'Bonjour !'),
                ('Bonsoir !', 'Добрий вечір (після 18:00) [бонсуар]', 'Bonsoir !'),
                ('Merci beaucoup', 'Дуже дякую [мерсі боку]', 'Merci beaucoup'),
                ('S’il vous plaît', 'Будь ласка (ввічливо) [сіль ву пле]', "S'il vous plaît"),
                ('Excusez-moi', 'Вибачте (звернутися / пройти) [екскюзе-муа]', 'Excusez-moi'),
                ('Bonne journée !', 'Гарного дня! (прощання) [бон журне]', 'Bonne journée !'),
            ],
            'en': [
                ('Bonjour !', 'Hello / Good morning [bɔ̃-ʒuʁ]', 'Bonjour !'),
                ('Bonsoir !', 'Good evening (after 6 PM) [bɔ̃-swaʁ]', 'Bonsoir !'),
                ('Merci beaucoup', 'Thank you very much [mɛʁ-si bo-ku]', 'Merci beaucoup'),
                ('S’il vous plaît', 'Please (polite) [sil vu plɛ]', "S'il vous plaît"),
                ('Excusez-moi', 'Excuse me [ɛk-sky-ze mwa]', 'Excusez-moi'),
                ('Bonne journée !', 'Have a nice day! [bɔn ʒuʁ-ne]', 'Bonne journée !'),
            ],
            'fr': [
                ('Bonjour !', 'Salutation en journée', 'Bonjour !'),
                ('Bonsoir !', 'Salutation dès 18h', 'Bonsoir !'),
                ('Merci beaucoup', 'Remerciement chaleureux', 'Merci beaucoup'),
                ('S’il vous plaît', 'Formule de politesse (vous)', "S'il vous plaît"),
                ('Excusez-moi', 'Attirer l’attention poliment', 'Excusez-moi'),
                ('Bonne journée !', 'Formule d’au revoir en journée', 'Bonne journée !'),
            ],
        },
        'note': {
            'ru': 'В Бельгии и Франции «Bonjour» говорят ВСЕГДА перед любым вопросом в магазине или транспорте — это знак уважения.',
            'uk': 'У Бельгії та Франції «Bonjour» кажуть ЗАВЖДИ перед будь-яким запитанням у магазині чи транспорті — це знак поваги.',
            'en': 'In Belgium & France, always say “Bonjour” before asking any question in a shop — it opens every door.',
            'fr': 'En Belgique comme en France, on commence toujours par « Bonjour » avant toute demande.',
        },
        'warmup': {
            'q': {
                'ru': 'Как вежливо попросить «пожалуйста» у незнакомого человека?',
                'uk': 'Як ввічливо сказати «будь ласка» незнайомій людині?',
                'en': 'How do you politely say “please” to someone you don’t know?',
                'fr': 'Comment dire « please » poliment à un inconnu ?',
            },
            'options': [("S'il vous plaît", True), ('Salut', False), ('De rien', False)],
        },
    },
    'lesson-numbers-100': {
        'title': {
            'ru': 'Числа от 0 до 100: почему в Бельгии считать проще',
            'uk': 'Числа від 0 до 100: чому в Бельгії рахувати простіше',
            'en': 'Numbers 0 to 100: Why Belgian French Is Simpler',
            'fr': 'Les nombres de 0 à 100 (standard belge inclus)',
        },
        'subtitle': {
            'ru': 'В Бельгии вместо сложных формул «60+10» и «4×20+10» используют понятные слова septante и nonante.',
            'uk': 'У Бельгії замість складних формул «60+10» і «4×20+10» використовують прості слова septante та nonante.',
            'en': 'Belgium skips “60+10” and “4×20+10” and uses clean words: septante (70) and nonante (90).',
            'fr': 'En Belgique, on utilise les formes simples septante (70) et nonante (90).',
        },
        'tiles': {
            'ru': [
                ('21 = vingt et un', 'Перед единицей ставится союз «et»', 'vingt et un'),
                ('50 = cinquante', 'Пятьдесят [сэнконт]', 'cinquante'),
                ('60 = soixante', 'Шестьдесят [суасонт]', 'soixante'),
                ('70 = septante (Бельгия)', 'Во Франции: soixante-dix [сэптант]', 'septante'),
                ('80 = quatre-vingts', 'Восемьдесят (везде одинаково)', 'quatre-vingts'),
                ('90 = nonante (Бельгия)', 'Во Франции: quatre-vingt-dix [нонант]', 'nonante'),
            ],
            'uk': [
                ('21 = vingt et un', 'Перед одиницею ставиться сполучник «et»', 'vingt et un'),
                ('50 = cinquante', 'П’ятдесят [сенконт]', 'cinquante'),
                ('60 = soixante', 'Шістдесят [суасонт]', 'soixante'),
                ('70 = septante (Бельгія)', 'У Франції: soixante-dix [септант]', 'septante'),
                ('80 = quatre-vingts', 'Вісімдесят (скрізь однаково)', 'quatre-vingts'),
                ('90 = nonante (Бельгія)', 'У Франції: quatre-vingt-dix [нонант]', 'nonante'),
            ],
            'en': [
                ('21 = vingt et un', 'Add “et” before 1 (21, 31, 41…)', 'vingt et un'),
                ('50 = cinquante', 'Fifty', 'cinquante'),
                ('60 = soixante', 'Sixty', 'soixante'),
                ('70 = septante (Belgium)', 'In France: soixante-dix', 'septante'),
                ('80 = quatre-vingts', 'Eighty (same in Belgium & France)', 'quatre-vingts'),
                ('90 = nonante (Belgium)', 'In France: quatre-vingt-dix', 'nonante'),
            ],
            'fr': [
                ('21 = vingt et un', 'On ajoute « et » devant un', 'vingt et un'),
                ('50 = cinquante', 'Cinquante', 'cinquante'),
                ('60 = soixante', 'Soixante', 'soixante'),
                ('70 = septante (Belgique)', 'France : soixante-dix', 'septante'),
                ('80 = quatre-vingts', 'Identique en Belgique et en France', 'quatre-vingts'),
                ('90 = nonante (Belgique)', 'France : quatre-vingt-dix', 'nonante'),
            ],
        },
        'note': {
            'ru': 'В Бельгии вас поймут с любым вариантом, но местные в магазинах и банках почти всегда говорят septante (70) и nonante (90).',
            'uk': 'У Бельгії вас зрозуміють із будь-яким варіантом, але місцеві в магазинах і банках майже завжди кажуть septante (70) і nonante (90).',
            'en': 'Both forms are understood everywhere in Belgium, while locals almost always say septante (70) and nonante (90).',
            'fr': 'En Belgique, les commerçants et banques disent presque toujours septante et nonante.',
        },
        'warmup': {
            'q': {
                'ru': 'Как в Бельгии говорят число 90?',
                'uk': 'Як у Бельгії кажуть число 90?',
                'en': 'How do you say 90 in Belgian French?',
                'fr': 'Comment dit-on 90 en Belgique ?',
            },
            'options': [('nonante', True), ('septante', False), ('soixante', False)],
        },
    },
    'lesson-time': {
        'title': {
            'ru': 'Который час? 6 главных формул времени',
            'uk': 'Котра година? 6 головних формул часу',
            'en': 'Telling Time: 6 Essential Formulas',
            'fr': 'Dire l’heure : 6 formules essentielles',
        },
        'subtitle': {
            'ru': 'Во французском время всегда начинается с «Il est…» — слово «heure(s)» никогда не опускается.',
            'uk': 'У французькій час завжди починається з «Il est…» — слово «heure(s)» ніколи не опускається.',
            'en': 'French time always starts with “Il est…” and always includes the word “heure(s)”.',
            'fr': 'En français, l’heure commence toujours par « Il est… » suivi de « heure(s) ».',
        },
        'tiles': {
            'ru': [
                ('Quelle heure est-il ?', 'Который час? (вежливый вопрос)', 'Quelle heure est-il ?'),
                ('Il est huit heures', 'Сейчас 8:00 ровно', 'Il est huit heures'),
                ('… et quart (:15)', 'Четверть (Il est neuf heures et quart)', 'Il est neuf heures et quart'),
                ('… et demie (:30)', 'Половина (Il est dix heures et demie)', 'Il est dix heures et demie'),
                ('… moins le quart (:45)', 'Без четверти (Il est midi moins le quart)', 'Il est midi moins le quart'),
                ('Il est midi / minuit', 'Полдень (12:00) / Полночь (00:00)', 'Il est midi. Il est minuit.'),
            ],
            'uk': [
                ('Quelle heure est-il ?', 'Котра година? (ввічливе питання)', 'Quelle heure est-il ?'),
                ('Il est huit heures', 'Зараз 8:00 рівно', 'Il est huit heures'),
                ('… et quart (:15)', 'Чверть (Il est neuf heures et quart)', 'Il est neuf heures et quart'),
                ('… et demie (:30)', 'Половина (Il est dix heures et demie)', 'Il est dix heures et demie'),
                ('… moins le quart (:45)', 'За чверть (Il est midi moins le quart)', 'Il est midi moins le quart'),
                ('Il est midi / minuit', 'Полудень (12:00) / Північ (00:00)', 'Il est midi. Il est minuit.'),
            ],
            'en': [
                ('Quelle heure est-il ?', 'What time is it?', 'Quelle heure est-il ?'),
                ('Il est huit heures', 'It is 8:00 sharp', 'Il est huit heures'),
                ('… et quart (:15)', 'Quarter past (neuf heures et quart)', 'Il est neuf heures et quart'),
                ('… et demie (:30)', 'Half past (dix heures et demie)', 'Il est dix heures et demie'),
                ('… moins le quart (:45)', 'Quarter to (midi moins le quart)', 'Il est midi moins le quart'),
                ('Il est midi / minuit', 'Noon (12:00) / Midnight (00:00)', 'Il est midi. Il est minuit.'),
            ],
            'fr': [
                ('Quelle heure est-il ?', 'Demander l’heure poliment', 'Quelle heure est-il ?'),
                ('Il est huit heures', '8h00 pile', 'Il est huit heures'),
                ('… et quart (:15)', 'Il est neuf heures et quart', 'Il est neuf heures et quart'),
                ('… et demie (:30)', 'Il est dix heures et demie', 'Il est dix heures et demie'),
                ('… moins le quart (:45)', 'Il est midi moins le quart', 'Il est midi moins le quart'),
                ('Il est midi / minuit', '12h00 / 00h00 (jamais douze heures)', 'Il est midi. Il est minuit.'),
            ],
        },
        'note': {
            'ru': 'Для 12:00 дня всегда говорят «Il est midi», а для 00:00 — «Il est minuit» (не «douze heures»).',
            'uk': 'Для 12:00 дня завжди кажуть «Il est midi», а для 00:00 — «Il est minuit» (не «douze heures»).',
            'en': 'For 12:00 PM always say “Il est midi”, and for midnight “Il est minuit” (never “douze heures”).',
            'fr': 'On dit toujours « Il est midi » (12h) et « Il est minuit » (00h).',
        },
        'warmup': {
            'q': {
                'ru': 'Как сказать «Сейчас 12:00 дня (полдень)»?',
                'uk': 'Як сказати «Зараз 12:00 дня (полудень)»?',
                'en': 'How do you say “It is noon (12:00 PM)”?',
                'fr': 'Comment dit-on 12h00 en français ?',
            },
            'options': [('Il est midi', True), ('Il est minuit', False), ('Il est douze', False)],
        },
    },
    'lesson-days-months-dates': {
        'title': {
            'ru': 'Дни недели, месяцы и даты: шпаргалка',
            'uk': 'Дні тижня, місяці та дати: шпаргалка',
            'en': 'Days, Months & Dates: Quick Cheat-Sheet',
            'fr': 'Jours, mois et dates : mémo express',
        },
        'subtitle': {
            'ru': 'Во французском дни недели и месяцы всегда пишутся с маленькой буквы и все — мужского рода.',
            'uk': 'У французькій дні тижня та місяці завжди пишуться з малої літери і всі — чоловічого роду.',
            'en': 'French days and months are never capitalized and are all masculine.',
            'fr': 'Les jours et les mois s’écrivent en minuscule et sont tous masculins.',
        },
        'tiles': {
            'ru': [
                ('lundi, mardi, mercredi', 'понедельник, вторник, среда', 'lundi, mardi, mercredi'),
                ('jeudi, vendredi, samedi, dimanche', 'четверг, пятница, суббота, воскресенье', 'jeudi, vendredi, samedi, dimanche'),
                ('le lundi = каждый понедельник', 'С артиклем le — регулярное действие', 'Je travaille le lundi'),
                ('le 1er (premier) mai', 'Только 1-е число — порядковое (premier)', 'le premier mai'),
                ('le 14 juillet', 'Все остальные числа — обычные (le + число)', 'le quatorze juillet'),
                ('en janvier / en 2026', 'С месяцами и годами всегда предлог EN', 'en janvier, en deux mille vingt-six'),
            ],
            'uk': [
                ('lundi, mardi, mercredi', 'понеділок, вівторок, середа', 'lundi, mardi, mercredi'),
                ('jeudi, vendredi, samedi, dimanche', 'четвер, п’ятниця, субота, неділя', 'jeudi, vendredi, samedi, dimanche'),
                ('le lundi = щопонеділка', 'З артиклем le — регулярна дія', 'Je travaille le lundi'),
                ('le 1er (premier) mai', 'Лише 1-ше число — порядкове (premier)', 'le premier mai'),
                ('le 14 juillet', 'Усі інші числа — звичайні (le + число)', 'le quatorze juillet'),
                ('en janvier / en 2026', 'Із місяцями та роками завжди прийменник EN', 'en janvier, en deux mille vingt-six'),
            ],
            'en': [
                ('lundi, mardi, mercredi', 'Monday, Tuesday, Wednesday', 'lundi, mardi, mercredi'),
                ('jeudi, vendredi, samedi, dimanche', 'Thursday, Friday, Saturday, Sunday', 'jeudi, vendredi, samedi, dimanche'),
                ('le lundi = every Monday', 'Adding “le” means every week on that day', 'Je travaille le lundi'),
                ('le 1er (premier) mai', 'Only the 1st of the month uses “premier”', 'le premier mai'),
                ('le 14 juillet', 'All other dates use regular numbers', 'le quatorze juillet'),
                ('en janvier / en 2026', 'Always use “en” with months and years', 'en janvier, en deux mille vingt-six'),
            ],
            'fr': [
                ('lundi, mardi, mercredi', 'Début de semaine', 'lundi, mardi, mercredi'),
                ('jeudi, vendredi, samedi, dimanche', 'Fin de semaine et week-end', 'jeudi, vendredi, samedi, dimanche'),
                ('le lundi = chaque lundi', 'Habitude avec l’article « le »', 'Je travaille le lundi'),
                ('le 1er (premier) mai', 'Seul le 1er est ordinal', 'le premier mai'),
                ('le 14 juillet', 'Nombre cardinal pour les autres jours', 'le quatorze juillet'),
                ('en janvier / en 2026', 'Préposition « en » devant mois et années', 'en janvier, en deux mille vingt-six'),
            ],
        },
        'note': {
            'ru': 'Для 1-го числа всегда говорим «le premier» (le 1er janvier), а для остальных — обычное число (le 2 janvier, le 15 mars).',
            'uk': 'Для 1-го числа завжди кажемо «le premier» (le 1er janvier), а для решти — звичайне число (le 2 janvier, le 15 mars).',
            'en': 'Use “le premier” ONLY for the 1st of the month; all other days use regular numbers (le 2, le 15).',
            'fr': 'Seul le 1er du mois prend « premier » ; ensuite on dit le deux, le quinze, etc.',
        },
        'warmup': {
            'q': {
                'ru': 'Какой предлог ставится перед месяцем: «___ janvier»?',
                'uk': 'Який прийменник ставиться перед місяцем: «___ janvier»?',
                'en': 'Which preposition goes before a month: “___ janvier”?',
                'fr': 'Quelle préposition devant un mois : « ___ janvier » ?',
            },
            'options': [('en', True), ('à', False), ('dans', False)],
        },
    },
}


def main():
    updated = 0
    for slug, cfg in FIRST5.items():
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            print(f'[WARN] Missing {slug}')
            continue
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            cleaned = FIRST5_RE.sub('', raw)
            cleaned = AUTO_CARD_RE.sub('', cleaned).lstrip()
            card_html = _build_first5_card(cfg, lang)
            setattr(lesson, f'content_html_{lang}', card_html + cleaned)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        updated += 1
    print(f'Upgraded first {updated} lessons with bespoke audio-ready visual cards & 5-second warmups (x4 languages).')


if __name__ == '__main__':
    main()
