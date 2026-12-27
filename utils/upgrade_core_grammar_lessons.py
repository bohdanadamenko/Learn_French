"""Idempotent script upgrading 6 core A1 grammar lessons (Topic 2) with bespoke audio-ready visual cards & 5-second warmups."""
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
GRAMMAR_RE = re.compile(r'<!--VC_GRAMMAR_START-->.*?<!--VC_GRAMMAR_END-->\s*', re.S)

INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<line x1="12" y1="16" x2="12" y2="12"></line>'
    '<line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
)

BADGE = {'ru': 'Грамматика A1', 'uk': 'Граматика A1', 'en': 'Grammar A1', 'fr': 'Grammaire A1'}
WARMUP_LABEL = {
    'ru': 'Быстрая проверка за 5 секунд',
    'uk': 'Швидка перевірка за 5 секунд',
    'en': '5-Second Warm-Up',
    'fr': 'Échauffement express (5 sec)',
}


def _build_grammar_card(cfg: dict, lang: str) -> str:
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
        '<!--VC_GRAMMAR_START-->'
        '<section class="vc-card vc-first5-card" data-first5-card="v1" data-grammar-card="v1" data-lesson-card="v3">'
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
        '<!--VC_GRAMMAR_END-->\n'
    )


CORE_GRAMMAR = {
    'lesson-articles-basic': {
        'title': {
            'ru': 'Артикли за 30 секунд: UN / UNE / DES и LE / LA / LES',
            'uk': 'Артиклі за 30 секунд: UN / UNE / DES та LE / LA / LES',
            'en': 'Articles in 30 Seconds: UN / UNE / DES vs LE / LA / LES',
            'fr': 'Les articles en 30 secondes : UN / UNE / DES & LE / LA / LES',
        },
        'subtitle': {
            'ru': 'Во французском почти каждое существительное идёт с артиклем — он сразу подсказывает род и число.',
            'uk': 'У французькій майже кожен іменник іде з артиклем — він одразу підказує рід і число.',
            'en': 'Almost every French noun needs an article — it immediately signals gender and number.',
            'fr': 'Presque chaque nom porte un article qui indique immédiatement son genre et son nombre.',
        },
        'tiles': {
            'ru': [
                ('un (муж. р., какой-то)', 'un café, un livre, un train', 'un café, un livre'),
                ('une (жен. р., какая-то)', 'une table, une maison, une ville', 'une table, une maison'),
                ('des (мн. ч., несколько)', 'des amis, des croissants', 'des amis, des croissants'),
                ('le (муж. р., этот / вообще)', 'le chocolat, le métro', 'le chocolat, le métro'),
                ('la (жен. р., эта / вообще)', 'la gare, la Belgique', 'la gare, la Belgique'),
                ('l’ / les (гласная / мн. ч.)', 'l’hôtel, l’eau / les enfants', "l'hôtel, les enfants"),
            ],
            'uk': [
                ('un (чол. р., якийсь)', 'un café, un livre, un train', 'un café, un livre'),
                ('une (жін. р., якась)', 'une table, une maison, une ville', 'une table, une maison'),
                ('des (мн., кілька)', 'des amis, des croissants', 'des amis, des croissants'),
                ('le (чол. р., цей / взагалі)', 'le chocolat, le métro', 'le chocolat, le métro'),
                ('la (жін. р., ця / взагалі)', 'la gare, la Belgique', 'la gare, la Belgique'),
                ('l’ / les (голосна / мн.)', 'l’hôtel, l’eau / les enfants', "l'hôtel, les enfants"),
            ],
            'en': [
                ('un (masc., a / an)', 'un café, un livre, un train', 'un café, un livre'),
                ('une (fem., a / an)', 'une table, une maison, une ville', 'une table, une maison'),
                ('des (plural, some)', 'des amis, des croissants', 'des amis, des croissants'),
                ('le (masc., the)', 'le chocolat, le métro', 'le chocolat, le métro'),
                ('la (fem., the)', 'la gare, la Belgique', 'la gare, la Belgique'),
                ('l’ / les (vowel / plural)', 'l’hôtel, l’eau / les enfants', "l'hôtel, les enfants"),
            ],
            'fr': [
                ('un (masc. indéfini)', 'un café, un livre, un train', 'un café, un livre'),
                ('une (fém. indéfini)', 'une table, une maison, une ville', 'une table, une maison'),
                ('des (pluriel indéfini)', 'des amis, des croissants', 'des amis, des croissants'),
                ('le (masc. défini)', 'le chocolat, le métro', 'le chocolat, le métro'),
                ('la (fém. défini)', 'la gare, la Belgique', 'la gare, la Belgique'),
                ('l’ / les (voyelle / pluriel)', 'l’hôtel, l’eau / les enfants', "l'hôtel, les enfants"),
            ],
        },
        'note': {
            'ru': 'После глаголов вкуса (aimer, adorer, détester, préférer) всегда ставится определённый артикль: J’aime le chocolat !',
            'uk': 'Після дієслів смаку (aimer, adorer, détester, préférer) завжди ставиться означений артикль: J’aime le chocolat !',
            'en': 'After preference verbs (aimer, adorer, détester, préférer), always use le / la / les: J’aime le chocolat !',
            'fr': 'Après aimer, adorer, préférer, détester, on utilise toujours le / la / les.',
        },
        'warmup': {
            'q': {
                'ru': 'Какой артикль перед словом «hôtel» (начинается на немую h)?',
                'uk': 'Який артикль перед словом «hôtel» (починається на німу h)?',
                'en': 'Which definite article goes before “hôtel” (silent h)?',
                'fr': 'Quel article défini devant « hôtel » ?',
            },
            'options': [("l'", True), ('le', False), ('la', False)],
        },
    },
    'lesson-cest-il-y-a': {
        'title': {
            'ru': 'C’est · Il est · Il y a — 3 главных конструктора фраз',
            'uk': 'C’est · Il est · Il y a — 3 головні конструктори фраз',
            'en': 'C’est · Il est · Il y a — 3 Core Sentence Starters',
            'fr': 'C’est · Il est · Il y a : les 3 structures clés',
        },
        'subtitle': {
            'ru': 'Простая разница: «C’est» любит артикль (un/le/mon), «Il est» идёт напрямую с профессией или прилагательным.',
            'uk': 'Проста різниця: «C’est» любить артикль (un/le/mon), «Il est» іде напряму з професією чи прикметником.',
            'en': 'Simple rule: “C’est” takes an article (un/le/mon); “Il est” goes straight to a profession or adjective.',
            'fr': 'Règle simple : « C’est » + déterminant ; « Il est » + profession ou adjectif seul.',
        },
        'tiles': {
            'ru': [
                ('C’est + артикль + сущ.', 'C’est un ami / C’est ma voiture', "C'est un ami"),
                ('Ce sont + мн. ч.', 'Ce sont mes collègues', 'Ce sont mes collègues'),
                ('Il / Elle est + профессия', 'Il est médecin (БЕЗ артикля!)', 'Il est médecin'),
                ('Il / Elle est + прилаг.', 'Elle est sympa et patiente', 'Elle est sympa'),
                ('Il y a (есть / находится)', 'Il y a un parc près d’ici', "Il y a un parc près d'ici"),
                ('Il n’y a pas de (нет)', 'Il n’y a pas de problème', "Il n'y a pas de problème"),
            ],
            'uk': [
                ('C’est + артикль + іменник', 'C’est un ami / C’est ma voiture', "C'est un ami"),
                ('Ce sont + мн.', 'Ce sont mes collègues', 'Ce sont mes collègues'),
                ('Il / Elle est + професія', 'Il est médecin (БЕЗ артикля!)', 'Il est médecin'),
                ('Il / Elle est + прикм.', 'Elle est sympa et patiente', 'Elle est sympa'),
                ('Il y a (є / знаходиться)', 'Il y a un parc près d’ici', "Il y a un parc près d'ici"),
                ('Il n’y a pas de (немає)', 'Il n’y a pas de problème', "Il n'y a pas de problème"),
            ],
            'en': [
                ('C’est + article + noun', 'C’est un ami / C’est ma voiture', "C'est un ami"),
                ('Ce sont + plural noun', 'Ce sont mes collègues', 'Ce sont mes collègues'),
                ('Il / Elle est + profession', 'Il est médecin (NO article!)', 'Il est médecin'),
                ('Il / Elle est + adjective', 'Elle est sympa et patiente', 'Elle est sympa'),
                ('Il y a (there is / are)', 'Il y a un parc près d’ici', "Il y a un parc près d'ici"),
                ('Il n’y a pas de (there is no)', 'Il n’y a pas de problème', "Il n'y a pas de problème"),
            ],
            'fr': [
                ('C’est + déterminant + nom', 'C’est un ami / C’est ma voiture', "C'est un ami"),
                ('Ce sont + pluriel', 'Ce sont mes collègues', 'Ce sont mes collègues'),
                ('Il / Elle est + profession', 'Il est médecin (sans article)', 'Il est médecin'),
                ('Il / Elle est + adjectif', 'Elle est sympa et patiente', 'Elle est sympa'),
                ('Il y a (existence)', 'Il y a un parc près d’ici', "Il y a un parc près d'ici"),
                ('Il n’y a pas de (absence)', 'Il n’y a pas de problème', "Il n'y a pas de problème"),
            ],
        },
        'note': {
            'ru': 'Сравни: «Il est professeur» (без артикля), но «C’est un bon professeur» (появился артикль → нужно C’est).',
            'uk': 'Порівняй: «Il est professeur» (без артикля), але «C’est un bon professeur» (з’явився артикль → потрібне C’est).',
            'en': 'Compare: “Il est professeur” (no article), vs “C’est un bon professeur” (article added → use C’est).',
            'fr': 'Comparez : « Il est professeur » vs « C’est un bon professeur ».',
        },
        'warmup': {
            'q': {
                'ru': 'Как правильно сказать «Он врач»?',
                'uk': 'Як правильно сказати «Він лікар»?',
                'en': 'How do you say “He is a doctor”?',
                'fr': 'Quelle phrase est correcte ?',
            },
            'options': [('Il est médecin', True), ('Il est un médecin', False), ("C'est médecin", False)],
        },
    },
    'lesson4': {
        'title': {
            'ru': 'Род и множественное число: 6 главных окончаний',
            'uk': 'Рід і множина: 6 головних закінчень',
            'en': 'Gender & Plural: 6 Key Ending Patterns',
            'fr': 'Féminin et pluriel : 6 règles clés',
        },
        'subtitle': {
            'ru': 'Базовая логика простая: женский род обычно добавляет -e, а множественное число — немую -s.',
            'uk': 'Базова логіка проста: жіночий рід зазвичай додає -e, а множина — німу -s.',
            'en': 'Simple core rule: feminine usually adds -e, and plural usually adds a silent -s.',
            'fr': 'Base simple : on ajoute -e au féminin et un -s muet au pluriel.',
        },
        'tiles': {
            'ru': [
                ('Жен. род: +e', 'un ami → une amie / petit → petite', 'un ami, une amie'),
                ('-er → -ère', 'boulanger → boulangère', 'boulanger, boulangère'),
                ('-eur → -euse / -trice', 'chanteur → chanteuse / acteur → actrice', 'acteur, actrice'),
                ('Мн. ч.: +s (немая)', 'un livre → des livres', 'un livre, des livres'),
                ('-eau / -eu → +x', 'un gâteau → des gâteaux', 'un gâteau, des gâteaux'),
                ('-al → -aux', 'un journal → des journaux', 'un journal, des journaux'),
            ],
            'uk': [
                ('Жін. рід: +e', 'un ami → une amie / petit → petite', 'un ami, une amie'),
                ('-er → -ère', 'boulanger → boulangère', 'boulanger, boulangère'),
                ('-eur → -euse / -trice', 'chanteur → chanteuse / acteur → actrice', 'acteur, actrice'),
                ('Множина: +s (німа)', 'un livre → des livres', 'un livre, des livres'),
                ('-eau / -eu → +x', 'un gâteau → des gâteaux', 'un gâteau, des gâteaux'),
                ('-al → -aux', 'un journal → des journaux', 'un journal, des journaux'),
            ],
            'en': [
                ('Feminine: +e', 'un ami → une amie / petit → petite', 'un ami, une amie'),
                ('-er → -ère', 'boulanger → boulangère', 'boulanger, boulangère'),
                ('-eur → -euse / -trice', 'chanteur → chanteuse / acteur → actrice', 'acteur, actrice'),
                ('Plural: +s (silent)', 'un livre → des livres', 'un livre, des livres'),
                ('-eau / -eu → +x', 'un gâteau → des gâteaux', 'un gâteau, des gâteaux'),
                ('-al → -aux', 'un journal → des journaux', 'un journal, des journaux'),
            ],
            'fr': [
                ('Féminin : +e', 'un ami → une amie / petit → petite', 'un ami, une amie'),
                ('-er → -ère', 'boulanger → boulangère', 'boulanger, boulangère'),
                ('-eur → -euse / -trice', 'chanteur → chanteuse / acteur → actrice', 'acteur, actrice'),
                ('Pluriel : +s (muet)', 'un livre → des livres', 'un livre, des livres'),
                ('-eau / -eu → +x', 'un gâteau → des gâteaux', 'un gâteau, des gâteaux'),
                ('-al → -aux', 'un journal → des journaux', 'un journal, des journaux'),
            ],
        },
        'note': {
            'ru': 'Слова на -tion / -sion / -té почти всегда женского рода (la station, la liberté), а на -age / -ment — мужского (le voyage, le moment).',
            'uk': 'Слова на -tion / -sion / -té майже завжди жіночого роду (la station, la liberté), а на -age / -ment — чоловічого (le voyage, le moment).',
            'en': 'Nouns ending in -tion / -sion / -té are almost always feminine; -age / -ment are usually masculine.',
            'fr': 'Les noms en -tion / -sion / -té sont presque toujours féminins.',
        },
        'warmup': {
            'q': {
                'ru': 'Как будет во множественном числе слово «un journal» (газета)?',
                'uk': 'Як буде у множині слово «un journal» (газета)?',
                'en': 'What is the plural of “un journal” (newspaper)?',
                'fr': 'Quel est le pluriel de « un journal » ?',
            },
            'options': [('des journaux', True), ('des journals', False), ('des journalx', False)],
        },
    },
    'lesson-negation': {
        'title': {
            'ru': 'Отрицание NE … PAS: формула сэндвича',
            'uk': 'Заперечення NE … PAS: формула сендвіча',
            'en': 'Negation NE … PAS: The Verb Sandwich',
            'fr': 'La négation NE … PAS : la formule sandwich',
        },
        'subtitle': {
            'ru': 'NE ставится ПЕРЕД глаголом, PAS — сразу ПОСЛЕ глагола. Перед гласной NE превращается в N’.',
            'uk': 'NE ставиться ПЕРЕД дієсловом, PAS — одразу ПІСЛЯ дієслова. Перед голосною NE стає N’.',
            'en': 'Put NE before the verb and PAS right after it. Before a vowel, NE becomes N’.',
            'fr': 'NE se place avant le verbe, PAS juste après. Devant une voyelle, NE devient N’.',
        },
        'tiles': {
            'ru': [
                ('ne + глагол + pas', 'Je ne parle pas allemand.', 'Je ne parle pas allemand.'),
                ('n’ + гласная + pas', 'Je n’aime pas le froid.', "Je n'aime pas le froid."),
                ('un / une / des → de', 'Je n’ai pas de voiture.', "Je n'ai pas de voiture."),
                ('du / de la → de', 'Il ne boit pas de café.', 'Il ne boit pas de café.'),
                ('Исключение с ÊTRE!', 'Ce n’est pas un problème (артикль остаётся!).', "Ce n'est pas un problème."),
                ('2 глагола', 'Je ne veux pas partir (вокруг 1-го глагола).', 'Je ne veux pas partir.'),
            ],
            'uk': [
                ('ne + дієслово + pas', 'Je ne parle pas allemand.', 'Je ne parle pas allemand.'),
                ('n’ + голосна + pas', 'Je n’aime pas le froid.', "Je n'aime pas le froid."),
                ('un / une / des → de', 'Je n’ai pas de voiture.', "Je n'ai pas de voiture."),
                ('du / de la → de', 'Il ne boit pas de café.', 'Il ne boit pas de café.'),
                ('Виняток із ÊTRE!', 'Ce n’est pas un problème (артикль лишається!).', "Ce n'est pas un problème."),
                ('2 дієслова', 'Je ne veux pas partir (навколо 1-го дієслова).', 'Je ne veux pas partir.'),
            ],
            'en': [
                ('ne + verb + pas', 'Je ne parle pas allemand.', 'Je ne parle pas allemand.'),
                ('n’ + vowel + pas', 'Je n’aime pas le froid.', "Je n'aime pas le froid."),
                ('un / une / des → de', 'Je n’ai pas de voiture.', "Je n'ai pas de voiture."),
                ('du / de la → de', 'Il ne boit pas de café.', 'Il ne boit pas de café.'),
                ('Exception with ÊTRE!', 'Ce n’est pas un problème (article stays!).', "Ce n'est pas un problème."),
                ('2 verbs', 'Je ne veux pas partir (wraps 1st verb).', 'Je ne veux pas partir.'),
            ],
            'fr': [
                ('ne + verbe + pas', 'Je ne parle pas allemand.', 'Je ne parle pas allemand.'),
                ('n’ + voyelle + pas', 'Je n’aime pas le froid.', "Je n'aime pas le froid."),
                ('un / une / des → de', 'Je n’ai pas de voiture.', "Je n'ai pas de voiture."),
                ('du / de la → de', 'Il ne boit pas de café.', 'Il ne boit pas de café.'),
                ('Exception avec ÊTRE', 'Ce n’est pas un problème.', "Ce n'est pas un problème."),
                ('Verbe + infinitif', 'Je ne veux pas partir.', 'Je ne veux pas partir.'),
            ],
        },
        'note': {
            'ru': 'В живой разговорной речи французы и бельгийцы часто глотают «ne» («Je sais pas»), но на письме и на экзаменах «ne» обязательно!',
            'uk': 'У живій розмовній мові часто опускають «ne» («Je sais pas»), але на письмі та на іспитах «ne» обов’язкове!',
            'en': 'In casual speech people often drop “ne” (“Je sais pas”), but always write both ne… pas in formal writing & exams.',
            'fr': 'À l’oral familier, le « ne » disparaît souvent, mais il reste obligatoire à l’écrit.',
        },
        'warmup': {
            'q': {
                'ru': 'Выберите правильное отрицание к «J’ai un chat»:',
                'uk': 'Оберіть правильне заперечення до «J’ai un chat»:',
                'en': 'Choose the correct negation of “J’ai un chat”:',
                'fr': 'Négation correcte de « J’ai un chat » :',
            },
            'options': [("Je n'ai pas de chat", True), ("Je n'ai pas un chat", False), ('Je ne ai pas chat', False)],
        },
    },
    'lesson-partitive': {
        'title': {
            'ru': 'Частичные артикли: DU · DE LA · DE L’ · DES',
            'uk': 'Часткові артиклі: DU · DE LA · DE L’ · DES',
            'en': 'Partitive Articles: DU · DE LA · DE L’ · DES',
            'fr': 'Les articles partitifs : DU · DE LA · DE L’ · DES',
        },
        'subtitle': {
            'ru': 'Когда речь о еде, напитках или неисчисляемых понятиях («немного кофе / воды / времени»).',
            'uk': 'Коли йдеться про їжу, напої або незлічувані поняття («трохи кави / води / часу»).',
            'en': 'Used for food, drinks, and uncountable quantities (“some coffee / water / time”).',
            'fr': 'Utilisés pour une quantité indéterminée (nourriture, boissons, notions abstraites).',
        },
        'tiles': {
            'ru': [
                ('du (муж. р. = de + le)', 'du pain, du fromage, du café', 'du pain, du fromage'),
                ('de la (жен. р.)', 'de la confiture, de la bière', 'de la confiture, de la bière'),
                ('de l’ (гласная / h)', 'de l’eau, de l’huile', "de l'eau, de l'huile"),
                ('des (мн. ч.)', 'des frites, des légumes', 'des frites, des légumes'),
                ('После отрицания → de', 'Je ne mange pas de viande.', 'Je ne mange pas de viande.'),
                ('После количества → de', 'beaucoup de sucre / un peu de lait', 'beaucoup de sucre, un peu de lait'),
            ],
            'uk': [
                ('du (чол. р. = de + le)', 'du pain, du fromage, du café', 'du pain, du fromage'),
                ('de la (жін. р.)', 'de la confiture, de la bière', 'de la confiture, de la bière'),
                ('de l’ (голосна / h)', 'de l’eau, de l’huile', "de l'eau, de l'huile"),
                ('des (мн.)', 'des frites, des légumes', 'des frites, des légumes'),
                ('Після заперечення → de', 'Je ne mange pas de viande.', 'Je ne mange pas de viande.'),
                ('Після кількості → de', 'beaucoup de sucre / un peu de lait', 'beaucoup de sucre, un peu de lait'),
            ],
            'en': [
                ('du (masc. = de + le)', 'du pain, du fromage, du café', 'du pain, du fromage'),
                ('de la (fem.)', 'de la confiture, de la bière', 'de la confiture, de la bière'),
                ('de l’ (vowel / h)', 'de l’eau, de l’huile', "de l'eau, de l'huile"),
                ('des (plural)', 'des frites, des légumes', 'des frites, des légumes'),
                ('After negation → de', 'Je ne mange pas de viande.', 'Je ne mange pas de viande.'),
                ('After quantity → de', 'beaucoup de sucre / un peu de lait', 'beaucoup de sucre, un peu de lait'),
            ],
            'fr': [
                ('du (masc. = de + le)', 'du pain, du fromage, du café', 'du pain, du fromage'),
                ('de la (fém.)', 'de la confiture, de la bière', 'de la confiture, de la bière'),
                ('de l’ (voyelle / h)', 'de l’eau, de l’huile', "de l'eau, de l'huile"),
                ('des (pluriel)', 'des frites, des légumes', 'des frites, des légumes'),
                ('À la négation → de', 'Je ne mange pas de viande.', 'Je ne mange pas de viande.'),
                ('Après quantité → de', 'beaucoup de sucre / un peu de lait', 'beaucoup de sucre, un peu de lait'),
            ],
        },
        'note': {
            'ru': 'Никогда не говорите «de le» (всегда сливается в «du») и «beaucoup des» (после beaucoup всегда просто «de»)!',
            'uk': 'Ніколи не кажіть «de le» (завжди зливається в «du») та «beaucoup des» (після beaucoup завжди просто «de»)!',
            'en': 'Never say “de le” (always contracts to “du”) or “beaucoup des” (always “beaucoup de”)!',
            'fr': 'Jamais « de le » (→ du) et jamais « beaucoup des » (→ beaucoup de) !',
        },
        'warmup': {
            'q': {
                'ru': 'Заполните пропуск: «Je bois ___ eau.»',
                'uk': 'Заповніть пропуск: «Je bois ___ eau.»',
                'en': 'Fill in the blank: “Je bois ___ eau.”',
                'fr': 'Complétez : « Je bois ___ eau. »',
            },
            'options': [("de l'", True), ('du', False), ('de la', False)],
        },
    },
    'lesson-possessives': {
        'title': {
            'ru': 'Притяжательные: MON / MA / MES (Мой, твой, его/её)',
            'uk': 'Присвійні: MON / MA / MES (Мій, твій, його/її)',
            'en': 'Possessives: MON / MA / MES (My, Your, His/Her)',
            'fr': 'Les adjectifs possessifs : MON / MA / MES',
        },
        'subtitle': {
            'ru': 'Главное отличие от английского: во французском род выбирается по ПРЕДМЕТУ, а не по владельцу!',
            'uk': 'Головна відмінність від англійської: у французькій рід обирається за ПРЕДМЕТОМ, а не за власником!',
            'en': 'Key difference from English: French possessives agree with the NOUN owned, NOT the owner!',
            'fr': 'Le possessif s’accorde toujours avec le nom possédé, jamais avec le possesseur !',
        },
        'tiles': {
            'ru': [
                ('Je → mon / ma / mes', 'mon livre, ma maison, mes clés', 'mon livre, ma maison, mes clés'),
                ('Tu → ton / ta / tes', 'ton téléphone, ta voiture, tes amis', 'ton téléphone, ta voiture'),
                ('Il / Elle → son / sa / ses', 'son père, sa mère, ses enfants', 'son père, sa mère'),
                ('Nous → notre / nos', 'notre ville, nos voisins', 'notre ville, nos voisins'),
                ('Vous → votre / vos', 'votre passeport, vos documents', 'votre passeport, vos documents'),
                ('Ils / Elles → leur / leurs', 'leur maison, leurs projets', 'leur maison, leurs projets'),
            ],
            'uk': [
                ('Je → mon / ma / mes', 'mon livre, ma maison, mes clés', 'mon livre, ma maison, mes clés'),
                ('Tu → ton / ta / tes', 'ton téléphone, ta voiture, tes amis', 'ton téléphone, ta voiture'),
                ('Il / Elle → son / sa / ses', 'son père, sa mère, ses enfants', 'son père, sa mère'),
                ('Nous → notre / nos', 'notre ville, nos voisins', 'notre ville, nos voisins'),
                ('Vous → votre / vos', 'votre passeport, vos documents', 'votre passeport, vos documents'),
                ('Ils / Elles → leur / leurs', 'leur maison, leurs projets', 'leur maison, leurs projets'),
            ],
            'en': [
                ('Je → mon / ma / mes', 'mon livre, ma maison, mes clés', 'mon livre, ma maison, mes clés'),
                ('Tu → ton / ta / tes', 'ton téléphone, ta voiture, tes amis', 'ton téléphone, ta voiture'),
                ('Il / Elle → son / sa / ses', 'son père, sa mère, ses enfants', 'son père, sa mère'),
                ('Nous → notre / nos', 'notre ville, nos voisins', 'notre ville, nos voisins'),
                ('Vous → votre / vos', 'votre passeport, vos documents', 'votre passeport, vos documents'),
                ('Ils / Elles → leur / leurs', 'leur maison, leurs projets', 'leur maison, leurs projets'),
            ],
            'fr': [
                ('Je → mon / ma / mes', 'mon livre, ma maison, mes clés', 'mon livre, ma maison, mes clés'),
                ('Tu → ton / ta / tes', 'ton téléphone, ta voiture, tes amis', 'ton téléphone, ta voiture'),
                ('Il / Elle → son / sa / ses', 'son père, sa mère, ses enfants', 'son père, sa mère'),
                ('Nous → notre / nos', 'notre ville, nos voisins', 'notre ville, nos voisins'),
                ('Vous → votre / vos', 'votre passeport, vos documents', 'votre passeport, vos documents'),
                ('Ils / Elles → leur / leurs', 'leur maison, leurs projets', 'leur maison, leurs projets'),
            ],
        },
        'note': {
            'ru': 'Перед женским словом на гласную (amie, école, adresse) вместо ma/ta/sa ставится mon/ton/son для благозвучия: mon amie, mon adresse !',
            'uk': 'Перед жіночим словом на голосну (amie, école, adresse) замість ma/ta/sa ставиться mon/ton/son для милозвучності: mon amie, mon adresse !',
            'en': 'Before feminine nouns starting with a vowel (amie, école, adresse), use mon/ton/son for smooth sound: mon amie, mon adresse!',
            'fr': 'Devant un nom féminin commençant par une voyelle, on utilise mon/ton/son : mon amie, mon adresse.',
        },
        'warmup': {
            'q': {
                'ru': 'Как правильно сказать «мой адрес» (adresse — жен. род)?',
                'uk': 'Як правильно сказати «моя адреса» (adresse — жін. рід)?',
                'en': 'How do you say “my address” (adresse is feminine)?',
                'fr': 'Forme correcte devant « adresse » (féminin) :',
            },
            'options': [('mon adresse', True), ('ma adresse', False), ('mes adresse', False)],
        },
    },
}


def main():
    updated = 0
    for slug, cfg in CORE_GRAMMAR.items():
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            print(f'[WARN] Missing {slug}')
            continue
        for lang in ('ru', 'uk', 'en', 'fr'):
            raw = getattr(lesson, f'content_html_{lang}', None) or ''
            cleaned = GRAMMAR_RE.sub('', raw)
            cleaned = AUTO_CARD_RE.sub('', cleaned).lstrip()
            card_html = _build_grammar_card(cfg, lang)
            setattr(lesson, f'content_html_{lang}', card_html + cleaned)
        lesson.content_html = lesson.content_html_ru
        lesson.save(update_fields=[
            'content_html', 'content_html_ru', 'content_html_uk', 'content_html_en', 'content_html_fr'
        ])
        updated += 1
    print(f'Upgraded {updated} core A1 grammar lessons with bespoke audio cards & 5-second warmups (x4 languages).')


if __name__ == '__main__':
    main()
