"""Idempotent script adding 6 essential B1 lessons (102 -> 108) with commercial .vc-card summaries and 30 B1 quiz questions."""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson, Topic
from apps.quizzes.models import Choice, Question

INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="10"></circle>'
    '<line x1="12" y1="16" x2="12" y2="12"></line>'
    '<line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
)

BADGE_B1 = {'ru': 'Уровень B1', 'uk': 'Рівень B1', 'en': 'Level B1', 'fr': 'Niveau B1'}


def _build_b1_html(lang: str, card_title: str, card_sub: str, tiles: list[tuple[str, str]], note: str, h2: str, body_p: str, examples: list[tuple[str, str]], callout_title: str, callout_body: str) -> str:
    tiles_html = ''.join(
        f'<div class="vc-tile"><div class="vc-tile-head">{h}</div><div class="vc-tile-sub">{d}</div></div>'
        for h, d in tiles
    )
    ex_html = ''.join(f'<li><strong>{fr}</strong> — {tr}</li>' for fr, tr in examples)
    return (
        '<!--VC_START-->'
        '<section class="vc-card" data-verb-diagram="v3" data-lesson-card="v3">'
        '<div class="vc-head"><div>'
        f'<h3 class="vc-title">{card_title}</h3>'
        f'<p class="vc-subtitle">{card_sub}</p>'
        '</div>'
        f'<span class="vc-topic-badge">{BADGE_B1[lang]}</span>'
        '</div>'
        f'<div class="vc-grid">{tiles_html}</div>'
        f'<div class="vc-note">{INFO_ICON}<span>{note}</span></div>'
        '</section>'
        '<!--VC_END-->\n'
        f'<h2>{h2}</h2>\n'
        f'<p>{body_p}</p>\n'
        f'<div class="example-box"><ul>{ex_html}</ul></div>\n'
        f'<div class="callout-box callout-rule"><div class="callout-title">{callout_title}</div>'
        f'<div class="callout-content"><p>{callout_body}</p></div></div>\n'
    )


B1_LESSONS = [
    {
        'slug': 'lesson-b1-discours-rapporte',
        'titles': {
            'ru': 'Косвенная речь в прошедшем времени (Concordance des temps)',
            'uk': 'Непряма мова в минулому часі (Concordance des temps)',
            'en': 'Reported Speech in the Past (Concordance des temps)',
            'fr': 'Le discours rapporté au passé (Concordance des temps)',
        },
        'card_title': {
            'ru': 'Согласование времён после «Il a dit que…»',
            'uk': 'Узгодження часів після «Il a dit que…»',
            'en': 'Tense Shifts after “Il a dit que…”',
            'fr': 'Changements de temps après « Il a dit que… »',
        },
        'card_sub': {
            'ru': 'Если вводный глагол стоит в прошлом (a dit, a demandé), время внутри придаточного сдвигается назад.',
            'uk': 'Якщо ввідне дієслово стоїть у минулому (a dit, a demandé), час у підрядному зсувається назад.',
            'en': 'When the reporting verb is in the past (a dit, a demandé), the tense inside shifts back.',
            'fr': 'Quand le verbe introducteur est au passé, le temps de la subordonnée recule.',
        },
        'tiles': {
            'ru': [
                ('Présent → Imparfait', '«Je suis prêt» → Il a dit qu’il était prêt.'),
                ('Passé Composé → Plus-que-parfait', '«J’ai fini» → Elle a dit qu’elle avait fini.'),
                ('Futur Simple → Conditionnel', '«Je viendrai» → Il a promis qu’il viendrait.'),
                ('Impératif → de + Infinitif', '«Viens !» → Elle m’a dit de venir.'),
                ('aujourd’hui → ce jour-là', 'Сдвиг маркера времени в прошлом.'),
                ('demain → le lendemain', '«Завтра» становится «на следующий день».'),
            ],
            'uk': [
                ('Présent → Imparfait', '«Je suis prêt» → Il a dit qu’il était prêt.'),
                ('Passé Composé → Plus-que-parfait', '«J’ai fini» → Elle a dit qu’elle avait fini.'),
                ('Futur Simple → Conditionnel', '«Je viendrai» → Il a promis qu’il viendrait.'),
                ('Impératif → de + Infinitif', '«Viens !» → Elle m’a dit de venir.'),
                ('aujourd’hui → ce jour-là', 'Зсув маркера часу в минулому.'),
                ('demain → le lendemain', '«Завтра» стає «наступного дня».'),
            ],
            'en': [
                ('Présent → Imparfait', '“Je suis prêt” → Il a dit qu’il était prêt.'),
                ('Passé Composé → Plus-que-parfait', '“J’ai fini” → Elle a dit qu’elle avait fini.'),
                ('Futur Simple → Conditionnel', '“Je viendrai” → Il a promis qu’il viendrait.'),
                ('Impératif → de + Infinitif', '“Viens !” → Elle m’a dit de venir.'),
                ('aujourd’hui → ce jour-là', 'Time marker shifts to “that day”.'),
                ('demain → le lendemain', '“Tomorrow” becomes “the next day”.'),
            ],
            'fr': [
                ('Présent → Imparfait', '« Je suis prêt » → Il a dit qu’il était prêt.'),
                ('Passé Composé → Plus-que-parfait', '« J’ai fini » → Elle a dit qu’elle avait fini.'),
                ('Futur Simple → Conditionnel', '« Je viendrai » → Il a promis qu’il viendrait.'),
                ('Impératif → de + Infinitif', '« Viens ! » → Elle m’a dit de venir.'),
                ('aujourd’hui → ce jour-là', 'Changement de repère temporel.'),
                ('demain → le lendemain', 'Hier → la veille ; demain → le lendemain.'),
            ],
        },
        'note': {
            'ru': 'Если вводный глагол в настоящем (Il dit que…), время НЕ меняется: Il dit qu’il viendra.',
            'uk': 'Якщо ввідне дієслово в теперішньому (Il dit que…), час НЕ змінюється: Il dit qu’il viendra.',
            'en': 'If the reporting verb is in the present (Il dit que…), tenses do NOT shift.',
            'fr': 'Au présent (Il dit que…), les temps ne changent pas.',
        },
        'examples': {
            'ru': [
                ('Il a demandé si nous pouvions venir.', 'Он спросил, сможем ли мы прийти (вопрос без вопросительного слова → si).'),
                ('Elle a expliqué qu’elle avait déjà envoyé le dossier.', 'Она объяснила, что уже отправила документы.'),
                ('Le médecin m’a conseillé de me reposer.', 'Врач посоветовал мне отдохнуть.'),
            ],
            'uk': [
                ('Il a demandé si nous pouvions venir.', 'Він запитав, чи зможемо ми прийти (питання без питального слова → si).'),
                ('Elle a expliqué qu’elle avait déjà envoyé le dossier.', 'Вона пояснила, що вже надіслала документи.'),
                ('Le médecin m’a conseillé de me reposer.', 'Лікар порадив мені відпочити.'),
            ],
            'en': [
                ('Il a demandé si nous pouvions venir.', 'He asked whether we could come (yes/no question → si).'),
                ('Elle a expliqué qu’elle avait déjà envoyé le dossier.', 'She explained that she had already sent the file.'),
                ('Le médecin m’a conseillé de me reposer.', 'The doctor advised me to rest.'),
            ],
            'fr': [
                ('Il a demandé si nous pouvions venir.', 'Question fermée → si + Imparfait.'),
                ('Elle a expliqué qu’elle avait déjà envoyé le dossier.', 'Antériorité → Plus-que-parfait.'),
                ('Le médecin m’a conseillé de me reposer.', 'Conseil / ordre → de + infinitif.'),
            ],
        },
        'callout_title': {'ru': 'Правило экзамена DELF B1', 'uk': 'Правило іспиту DELF B1', 'en': 'DELF B1 Exam Rule', 'fr': 'Règle clé DELF B1'},
        'callout_body': {
            'ru': 'Прямой вопрос «Qu’est-ce que tu fais ?» в косвенной речи всегда превращается в «ce que»: Il m’a demandé ce que je faisais.',
            'uk': 'Пряме питання «Qu’est-ce que tu fais ?» у непрямій мові завжди стає «ce que»: Il m’a demandé ce que je faisais.',
            'en': 'Direct “Qu’est-ce que tu fais ?” always becomes “ce que”: Il m’a demandé ce que je faisais.',
            'fr': '« Qu’est-ce que » devient toujours « ce que » : Il m’a demandé ce que je faisais.',
        },
        'questions': [
            (
                {'ru': '«Je viens demain» → Il a dit qu’il ___ le lendemain.', 'uk': '«Je viens demain» → Il a dit qu’il ___ le lendemain.', 'en': '“Je viens demain” → Il a dit qu’il ___ le lendemain.', 'fr': '« Je viens demain » → Il a dit qu’il ___ le lendemain.'},
                [('venait', True), ('vient', False), ('est venu', False), ('vienne', False)],
            ),
            (
                {'ru': '«J’ai envoyé le mail» → Elle a dit qu’elle ___ le mail.', 'uk': '«J’ai envoyé le mail» → Elle a dit qu’elle ___ le mail.', 'en': '“J’ai envoyé le mail” → Elle a dit qu’elle ___ le mail.', 'fr': '« J’ai envoyé le mail » → Elle a dit qu’elle ___ le mail.'},
                [('avait envoyé', True), ('a envoyé', False), ('enverrait', False), ('envoie', False)],
            ),
            (
                {'ru': '«Je t’appellerai» → Il m’a promis qu’il m’___.', 'uk': '«Je t’appellerai» → Il m’a promis qu’il m’___.', 'en': '“Je t’appellerai” → Il m’a promis qu’il m’___.', 'fr': '« Je t’appellerai » → Il m’a promis qu’il m’___.'},
                [('appellerait', True), ('appellera', False), ('appelle', False), ('a appelé', False)],
            ),
            (
                {'ru': '«Attends ici !» → Elle m’a dit ___ ici.', 'uk': '«Attends ici !» → Elle m’a dit ___ ici.', 'en': '“Attends ici !” → Elle m’a dit ___ ici.', 'fr': '« Attends ici ! » → Elle m’a dit ___ ici.'},
                [('d’attendre', True), ('que j’attends', False), ('attendre', False), ('si j’attends', False)],
            ),
            (
                {'ru': '«Qu’est-ce que tu cherches ?» → Il a demandé ___ je cherchais.', 'uk': '«Qu’est-ce que tu cherches ?» → Il a demandé ___ je cherchais.', 'en': '“Qu’est-ce que tu cherches ?” → Il a demandé ___ je cherchais.', 'fr': '« Qu’est-ce que tu cherches ? » → Il a demandé ___ je cherchais.'},
                [('ce que', True), ('qu’est-ce que', False), ('si', False), ('dont', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-pronoms-doubles',
        'titles': {
            'ru': 'Двойные местоимения (Je le lui donne / Il m’en parle)',
            'uk': 'Подвійні займенники (Je le lui donne / Il m’en parle)',
            'en': 'Double Object Pronouns (Je le lui donne / Il m’en parle)',
            'fr': 'Les pronoms doubles (Je le lui donne / Il m’en parle)',
        },
        'card_title': {
            'ru': 'Порядок двух местоимений перед глаголом',
            'uk': 'Порядок двох займенників перед дієсловом',
            'en': 'Order of Two Pronouns Before the Verb',
            'fr': 'Ordre des pronoms doubles avant le verbe',
        },
        'card_sub': {
            'ru': 'Когда в одной фразе два местоимения («я даю это ему»), их порядок строго фиксирован.',
            'uk': 'Коли в одному реченні два займенники («я даю це йому»), їхній порядок суворо фіксований.',
            'en': 'When two object pronouns appear together (“I give it to him”), their order is strictly fixed.',
            'fr': 'Quand deux pronoms se suivent, leur ordre obéit à une règle stricte.',
        },
        'tiles': {
            'ru': [
                ('1. me / te / nous / vous', 'Всегда ПЕРЕД le / la / les (Il me le donne).'),
                ('2. le / la / les', 'Всегда ПЕРЕД lui / leur (Je le lui donne).'),
                ('3. lui / leur', 'После le/la/les, но перед y / en (Je lui en parle).'),
                ('4. y → 5. en', 'Y и EN всегда в самом конце (Il y en a).'),
                ('Отрицание', 'Ne стоит перед обоими: Je ne le lui ai pas dit.'),
                ('Утвердительный Impératif', 'После глагола через дефис: Donne-le-moi !'),
            ],
            'uk': [
                ('1. me / te / nous / vous', 'Завжди ПЕРЕД le / la / les (Il me le donne).'),
                ('2. le / la / les', 'Завжди ПЕРЕД lui / leur (Je le lui donne).'),
                ('3. lui / leur', 'Після le/la/les, але перед y / en (Je lui en parle).'),
                ('4. y → 5. en', 'Y та EN завжди в самому кінці (Il y en a).'),
                ('Заперечення', 'Ne стоїть перед обома: Je ne le lui ai pas dit.'),
                ('Стверджувальний Impératif', 'Після дієслова через дефіс: Donne-le-moi !'),
            ],
            'en': [
                ('1. me / te / nous / vous', 'Always BEFORE le / la / les (Il me le donne).'),
                ('2. le / la / les', 'Always BEFORE lui / leur (Je le lui donne).'),
                ('3. lui / leur', 'After le/la/les, before y / en (Je lui en parle).'),
                ('4. y → 5. en', 'Y and EN always come last (Il y en a).'),
                ('Negation', 'Ne goes before both: Je ne le lui ai pas dit.'),
                ('Affirmative Impératif', 'After verb with hyphens: Donne-le-moi !'),
            ],
            'fr': [
                ('1. me / te / nous / vous', 'Toujours AVANT le / la / les (Il me le donne).'),
                ('2. le / la / les', 'Toujours AVANT lui / leur (Je le lui donne).'),
                ('3. lui / leur', 'Après le/la/les, avant y / en (Je lui en parle).'),
                ('4. y → 5. en', 'Y et EN toujours en dernier (Il y en a).'),
                ('Négation', 'Ne précède le bloc : Je ne le lui ai pas dit.'),
                ('Impératif affirmatif', 'Après le verbe : Donne-le-moi !'),
            ],
        },
        'note': {
            'ru': 'Запомните простую пару: «me le» (мне его), но «le lui» (его ему)!',
            'uk': 'Запам’ятайте просту пару: «me le» (мені його), але «le lui» (його йому)!',
            'en': 'Easy shortcut: “me le” (it to me), but “le lui” (it to him/her)!',
            'fr': 'Astuce : « me le » mais « le lui » !',
        },
        'examples': {
            'ru': [
                ('Tu m’envoies le rapport ? — Oui, je te l’envoie.', 'Ты отправишь мне отчёт? — Да, я тебе его отправляю.'),
                ('Tu as parlé du projet à Paul ? — Oui, je lui en ai parlé.', 'Ты говорил о проекте Полю? — Да, я ему об этом говорил.'),
                ('Passe-le-moi, s’il te plaît !', 'Передай мне его, пожалуйста!'),
            ],
            'uk': [
                ('Tu m’envoies le rapport ? — Oui, je te l’envoie.', 'Ти надішлеш мені звіт? — Так, я тобі його надсилаю.'),
                ('Tu as parlé du projet à Paul ? — Oui, je lui en ai parlé.', 'Ти говорив про проєкт Полю? — Так, я йому про це говорив.'),
                ('Passe-le-moi, s’il te plaît !', 'Передай мені його, будь ласка!'),
            ],
            'en': [
                ('Tu m’envoies le rapport ? — Oui, je te l’envoie.', 'Are you sending me the report? — Yes, I’m sending it to you.'),
                ('Tu as parlé du projet à Paul ? — Oui, je lui en ai parlé.', 'Did you tell Paul about the project? — Yes, I told him about it.'),
                ('Passe-le-moi, s’il te plaît !', 'Pass it to me, please!'),
            ],
            'fr': [
                ('Oui, je te l’envoie tout de suite.', 'te + le → te l’'),
                ('Oui, je lui en ai parlé hier.', 'lui + en → lui en'),
                ('Passe-le-moi, s’il te plaît !', 'Impératif affirmatif : le-moi'),
            ],
        },
        'callout_title': {'ru': 'Главный маркер живого B1', 'uk': 'Головний маркер живого B1', 'en': 'Key Fluency Marker at B1', 'fr': 'Marqueur clé du niveau B1'},
        'callout_body': {
            'ru': 'В Passé Composé оба местоимения стоят перед вспомогательным глаголом: «Je le lui ai donné» (а НЕ «J’ai le lui donné»).',
            'uk': 'У Passé Composé обидва займенники стоять перед допоміжним дієсловом: «Je le lui ai donné».',
            'en': 'In Passé Composé both pronouns go before the auxiliary: “Je le lui ai donné”.',
            'fr': 'Au Passé Composé, le bloc se place avant l’auxiliaire : « Je le lui ai donné ».',
        },
        'questions': [
            (
                {'ru': '«Je donne le livre à Marie» → Je ___ donne.', 'uk': '«Je donne le livre à Marie» → Je ___ donne.', 'en': '“Je donne le livre à Marie” → Je ___ donne.', 'fr': '« Je donne le livre à Marie » → Je ___ donne.'},
                [('le lui', True), ('lui le', False), ('la lui', False), ('me le', False)],
            ),
            (
                {'ru': '«Il m’explique la règle» → Il ___ explique.', 'uk': '«Il m’explique la règle» → Il ___ explique.', 'en': '“Il m’explique la règle” → Il ___ explique.', 'fr': '« Il m’explique la règle » → Il ___ explique.'},
                [('me l’', True), ('la m’', False), ('lui l’', False), ('l’en', False)],
            ),
            (
                {'ru': '«Je parle de ce voyage à Luc» → Je ___ parle.', 'uk': '«Je parle de ce voyage à Luc» → Je ___ parle.', 'en': '“Je parle de ce voyage à Luc” → Je ___ parle.', 'fr': '« Je parle de ce voyage à Luc » → Je ___ parle.'},
                [('lui en', True), ('en lui', False), ('le lui', False), ('lui y', False)],
            ),
            (
                {'ru': 'Как сказать «Дай мне это!» в Impératif?', 'uk': 'Як сказати «Дай мені це!» в Impératif?', 'en': 'How do you say “Give it to me!” in Impératif?', 'fr': 'Impératif affirmatif : « ___ ! »'},
                [('Donne-le-moi', True), ('Donne-moi-le', False), ('Me le donne', False), ('Le me donne', False)],
            ),
            (
                {'ru': 'Выберите правильное место в Passé Composé:', 'uk': 'Оберіть правильне місце у Passé Composé:', 'en': 'Choose the correct Passé Composé placement:', 'fr': 'Place correcte au Passé Composé :'},
                [('Je ne le lui ai pas dit.', True), ('Je n’ai pas le lui dit.', False), ('Je ne lui le ai pas dit.', False), ('Je le lui n’ai pas dit.', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-hypotheses-si',
        'titles': {
            'ru': 'Все 3 типа условий с SI (Гипотезы и сожаления)',
            'uk': 'Усі 3 типи умов із SI (Гіпотези та жаль)',
            'en': 'All 3 SI-Clause Conditionals (Hypotheses & Regrets)',
            'fr': 'Les 3 types d’hypothèses avec SI',
        },
        'card_title': {
            'ru': 'Золотая формула всех 3 условий с SI',
            'uk': 'Золота формула всіх 3 умов із SI',
            'en': 'Golden Formula of All 3 SI-Clauses',
            'fr': 'Les 3 formules d’or avec SI',
        },
        'card_sub': {
            'ru': 'Главное правило: после SI никогда не ставится Futur Simple и никогда не ставится Conditionnel!',
            'uk': 'Головне правило: після SI ніколи не ставиться Futur Simple і ніколи не ставиться Conditionnel!',
            'en': 'Golden rule: NEVER put Futur Simple or Conditionnel directly after SI!',
            'fr': 'Règle d’or : jamais de Futur ni de Conditionnel juste après SI !',
        },
        'tiles': {
            'ru': [
                ('Тип 1: Реальное будущее', 'Si + Présent → Futur Simple / Impératif'),
                ('Пример (Тип 1)', 'S’il fait beau, nous irons à Bruges.'),
                ('Тип 2: Мечта / Гипотеза сейчас', 'Si + Imparfait → Conditionnel Présent'),
                ('Пример (Тип 2)', 'Si j’avais le temps, j’apprendrais le néerlandais.'),
                ('Тип 3: Сожаление о прошлом', 'Si + Plus-que-parfait → Conditionnel Passé'),
                ('Пример (Тип 3)', 'Si j’avais su, je serais venu plus tôt.'),
            ],
            'uk': [
                ('Тип 1: Реальне майбутнє', 'Si + Présent → Futur Simple / Impératif'),
                ('Приклад (Тип 1)', 'S’il fait beau, nous irons à Bruges.'),
                ('Тип 2: Мрія / Гіпотеза зараз', 'Si + Imparfait → Conditionnel Présent'),
                ('Приклад (Тип 2)', 'Si j’avais le temps, j’apprendrais le néerlandais.'),
                ('Тип 3: Жаль про минуле', 'Si + Plus-que-parfait → Conditionnel Passé'),
                ('Приклад (Тип 3)', 'Si j’avais su, je serais venu plus tôt.'),
            ],
            'en': [
                ('Type 1: Real future', 'Si + Présent → Futur Simple / Impératif'),
                ('Example (Type 1)', 'S’il fait beau, nous irons à Bruges.'),
                ('Type 2: Present hypothetical', 'Si + Imparfait → Conditionnel Présent'),
                ('Example (Type 2)', 'Si j’avais le temps, j’apprendrais le néerlandais.'),
                ('Type 3: Past regret', 'Si + Plus-que-parfait → Conditionnel Passé'),
                ('Example (Type 3)', 'Si j’avais su, je serais venu plus tôt.'),
            ],
            'fr': [
                ('Type 1 : Réel / Futur', 'Si + Présent → Futur Simple / Impératif'),
                ('Exemple (Type 1)', 'S’il fait beau, nous irons à Bruges.'),
                ('Type 2 : Hypothèse présente', 'Si + Imparfait → Conditionnel Présent'),
                ('Exemple (Type 2)', 'Si j’avais le temps, j’apprendrais le néerlandais.'),
                ('Type 3 : Regret passé', 'Si + Plus-que-parfait → Conditionnel Passé'),
                ('Exemple (Type 3)', 'Si j’avais su, je serais venu plus tôt.'),
            ],
        },
        'note': {
            'ru': 'Перед «il / ils» слово si сокращается до s’ (s’il pleut), но перед «elle» НЕ сокращается (si elle vient).',
            'uk': 'Перед «il / ils» слово si скорочується до s’ (s’il pleut), але перед «elle» НЕ скорочується (si elle vient).',
            'en': 'Si contracts to s’ ONLY before il / ils (s’il pleut), NEVER before elle (si elle vient).',
            'fr': 'Élision uniquement devant il / ils (s’il vient), jamais devant elle (si elle vient).',
        },
        'examples': {
            'ru': [
                ('Si tu as besoin d’aide, appelle-moi.', 'Если тебе нужна помощь, позвони мне (Тип 1).'),
                ('Si j’étais à ta place, j’accepterais ce poste.', 'На твоём месте я бы принял эту должность (Тип 2).'),
                ('S’ils avaient réservé plus tôt, ils auraient payé moins cher.', 'Если бы они забронировали раньше, заплатили бы меньше (Тип 3).'),
            ],
            'uk': [
                ('Si tu as besoin d’aide, appelle-moi.', 'Якщо тобі потрібна допомога, подзвони мені (Тип 1).'),
                ('Si j’étais à ta place, j’accepterais ce poste.', 'На твоєму місці я б прийняв цю посаду (Тип 2).'),
                ('S’ils avaient réservé plus tôt, ils auraient payé moins cher.', 'Якби вони забронювали раніше, заплатили б менше (Тип 3).'),
            ],
            'en': [
                ('Si tu as besoin d’aide, appelle-moi.', 'If you need help, call me (Type 1).'),
                ('Si j’étais à ta place, j’accepterais ce poste.', 'If I were you, I would accept this job (Type 2).'),
                ('S’ils avaient réservé plus tôt, ils auraient payé moins cher.', 'If they had booked earlier, they would have paid less (Type 3).'),
            ],
            'fr': [
                ('Si tu as besoin d’aide, appelle-moi.', 'Condition réelle (Type 1).'),
                ('Si j’étais à ta place, j’accepterais ce poste.', 'Conseil hypothétique (Type 2).'),
                ('S’ils avaient réservé plus tôt, ils auraient payé moins cher.', 'Regret dans le passé (Type 3).'),
            ],
        },
        'callout_title': {'ru': 'Типичная ошибка на экзамене', 'uk': 'Типова помилка на іспиті', 'en': 'Most Common Exam Trap', 'fr': 'Piège classique à l’examen'},
        'callout_body': {
            'ru': 'Никогда не говорите «Si j’aurais su»! После SI в 3-м типе всегда Plus-que-parfait: «Si j’avais su».',
            'uk': 'Ніколи не кажіть «Si j’aurais su»! Після SI у 3-му типі завжди Plus-que-parfait: «Si j’avais su».',
            'en': 'Never say “Si j’aurais su”! Always use Plus-que-parfait after SI: “Si j’avais su”.',
            'fr': 'Ne dites jamais « Si j’aurais su » ! Utilisez toujours « Si j’avais su ».',
        },
        'questions': [
            (
                {'ru': 'Тип 2: Si j’___ riche, j’achèterais une maison à Gand.', 'uk': 'Тип 2: Si j’___ riche, j’achèterais une maison à Gand.', 'en': 'Type 2: Si j’___ riche, j’achèterais une maison à Gand.', 'fr': 'Type 2 : Si j’___ riche, j’achèterais une maison à Gand.'},
                [('étais', True), ('serais', False), ('suis', False), ('serai', False)],
            ),
            (
                {'ru': 'Тип 1: S’il ___ demain, nous resterons à la maison.', 'uk': 'Тип 1: S’il ___ demain, nous resterons à la maison.', 'en': 'Type 1: S’il ___ demain, nous resterons à la maison.', 'fr': 'Type 1 : S’il ___ demain, nous resterons à la maison.'},
                [('pleut', True), ('pleuvra', False), ('pleuvrait', False), ('pleuve', False)],
            ),
            (
                {'ru': 'Тип 3: Si tu m’___ prévenu, je serais venu.', 'uk': 'Тип 3: Si tu m’___ prévenu, je serais venu.', 'en': 'Type 3: Si tu m’___ prévenu, je serais venu.', 'fr': 'Type 3 : Si tu m’___ prévenu, je serais venu.'},
                [('avais', True), ('aurais', False), ('as', False), ('auras', False)],
            ),
            (
                {'ru': 'Какая форма правильная перед «elle»?', 'uk': 'Яка форма правильна перед «elle»?', 'en': 'Which form is correct before “elle”?', 'fr': 'Quelle forme est correcte devant « elle » ?'},
                [('Si elle vient', True), ('S’elle vient', False), ('Si elle viendra', False), ('Si elle viendrait', False)],
            ),
            (
                {'ru': 'Si nous avions plus de temps, nous ___ en train.', 'uk': 'Si nous avions plus de temps, nous ___ en train.', 'en': 'Si nous avions plus de temps, nous ___ en train.', 'fr': 'Si nous avions plus de temps, nous ___ en train.'},
                [('voyagerions', True), ('voyagerons', False), ('voyageons', False), ('voyagions', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-sante-mutuelle-be',
        'titles': {
            'ru': 'Медицина, Mutuelle и больничный в Бельгии (B1)',
            'uk': 'Медицина, Mutuelle та лікарняний у Бельгії (B1)',
            'en': 'Healthcare, Mutuelle & Sick Leave in Belgium (B1)',
            'fr': 'Santé, Mutuelle et certificat médical en Belgique (B1)',
        },
        'card_title': {
            'ru': 'Ключевая лексика бельгийской медицины (B1)',
            'uk': 'Ключова лексика бельгійської медицини (B1)',
            'en': 'Essential Belgian Healthcare Vocabulary (B1)',
            'fr': 'Vocabulaire clé de la santé en Belgique (B1)',
        },
        'card_sub': {
            'ru': 'Как оформить возмещение в Mutuelle, взять больничный и объяснить симптомы специалисту.',
            'uk': 'Як оформити відшкодування в Mutuelle, взяти лікарняний і пояснити симптоми спеціалісту.',
            'en': 'How to claim Mutuelle reimbursements, submit sick leave, and describe symptoms clearly.',
            'fr': 'Gérer les remboursements de mutuelle, le certificat médical et les rendez-vous.',
        },
        'tiles': {
            'ru': [
                ('La mutuelle', 'Обязательная медицинская страховка в Бельгии.'),
                ('La vignette jaune / bleue', 'Наклейка mutuelle для возмещения визита.'),
                ('Le certificat médical', 'Больничный лист для работодателя.'),
                ('Le médecin traitant (DMG)', 'Семейный врач с глобальным меддосье.'),
                ('Le ticket modérateur', 'Небольшая часть стоимости, которую платит пациент.'),
                ('Le tiers payant', 'Прямая оплата через mutuelle (платите только остаток).'),
            ],
            'uk': [
                ('La mutuelle', 'Обов’язкове медичне страхування в Бельгії.'),
                ('La vignette jaune / bleue', 'Наліпка mutuelle для відшкодування візиту.'),
                ('Le certificat médical', 'Лікарняний лист для роботодавця.'),
                ('Le médecin traitant (DMG)', 'Сімейний лікар із глобальним меддосьє.'),
                ('Le ticket modérateur', 'Невелика частка вартості, яку сплачує пацієнт.'),
                ('Le tiers payant', 'Пряма оплата через mutuelle (платите лише залишок).'),
            ],
            'en': [
                ('La mutuelle', 'Mandatory Belgian health insurance fund.'),
                ('La vignette', 'Mutuelle sticker used for reimbursement.'),
                ('Le certificat médical', 'Official sick note for your employer.'),
                ('Le médecin traitant (DMG)', 'Family doctor holding your global medical file.'),
                ('Le ticket modérateur', 'Small co-pay portion paid by the patient.'),
                ('Le tiers payant', 'Third-party payer system (mutuelle pays directly).'),
            ],
            'fr': [
                ('La mutuelle', 'Assurance maladie obligatoire en Belgique.'),
                ('La vignette', 'Vignette d’identification pour le remboursement.'),
                ('Le certificat médical', 'Justificatif d’incapacité de travail.'),
                ('Le DMG', 'Dossier Médical Global chez le médecin traitant.'),
                ('Le ticket modérateur', 'Part personnelle restant à charge du patient.'),
                ('Le tiers payant', 'Paiement direct par la mutuelle.'),
            ],
        },
        'note': {
            'ru': 'Оформив DMG (Dossier Médical Global) у семейного врача, вы получаете до 30% больше возмещения от Mutuelle.',
            'uk': 'Оформивши DMG (Dossier Médical Global) у сімейного лікаря, ви отримуєте до 30% більше відшкодування від Mutuelle.',
            'en': 'Opening a DMG with your family doctor increases your Mutuelle reimbursement by up to 30%.',
            'fr': 'Ouvrir un DMG chez votre généraliste augmente vos remboursements jusqu’à 30 %.',
        },
        'examples': {
            'ru': [
                ('Je souhaite ouvrir mon Dossier Médical Global chez vous.', 'Я хотел бы открыть у вас своё глобальное меддосье (DMG).'),
                ('Pouvez-vous m’établir un certificat médical pour mon employeur ?', 'Можете выписать мне больничный для работодателя?'),
                ('Appliquez-vous le système du tiers payant ?', 'Вы применяете систему прямой оплаты через mutuelle?'),
            ],
            'uk': [
                ('Je souhaite ouvrir mon Dossier Médical Global chez vous.', 'Я хотів би відкрити у вас своє глобальне меддосьє (DMG).'),
                ('Pouvez-vous m’établir un certificat médical pour mon employeur ?', 'Можете виписати мені лікарняний для роботодавця?'),
                ('Appliquez-vous le système du tiers payant ?', 'Ви застосовуєте систему прямої оплати через mutuelle?'),
            ],
            'en': [
                ('Je souhaite ouvrir mon Dossier Médical Global chez vous.', 'I would like to open my Global Medical File (DMG) with you.'),
                ('Pouvez-vous m’établir un certificat médical pour mon employeur ?', 'Can you issue a sick note for my employer?'),
                ('Appliquez-vous le système du tiers payant ?', 'Do you apply the third-party payer system?'),
            ],
            'fr': [
                ('Je souhaite ouvrir mon DMG chez vous.', 'Demande de Dossier Médical Global.'),
                ('Pouvez-vous m’établir un certificat médical ?', 'Demande de certificat d’incapacité.'),
                ('Appliquez-vous le tiers payant ?', 'Question pratique en consultation.'),
            ],
        },
        'callout_title': {'ru': 'Практика в Бельгии', 'uk': 'Практика в Бельгії', 'en': 'Belgian Practice', 'fr': 'Pratique en Belgique'},
        'callout_body': {
            'ru': 'Большинство врачей в Бельгии отправляют e-Attest в Mutuelle электронно — бумажную справку относить уже не нужно.',
            'uk': 'Більшість лікарів у Бельгії надсилають e-Attest у Mutuelle електронно — паперову довідку нести вже не потрібно.',
            'en': 'Most Belgian doctors submit e-Attest digitally directly to your Mutuelle — no paper form needed.',
            'fr': 'La plupart des médecins utilisent l’e-Attest : le remboursement est automatique.',
        },
        'questions': [
            (
                {'ru': 'Что такое «le certificat médical» в Бельгии?', 'uk': 'Що таке «le certificat médical» у Бельгії?', 'en': 'What is “le certificat médical” in Belgium?', 'fr': 'Qu’est-ce qu’un « certificat médical » ?'},
                [('Больничный лист / справка для работы', True), ('Рецепт на очки', False), ('Договор аренды', False), ('Банковская выписка', False)],
            ),
            (
                {'ru': 'Что даёт открытие DMG у семейного врача?', 'uk': 'Що дає відкриття DMG у сімейного лікаря?', 'en': 'What benefit does opening a DMG give you?', 'fr': 'Quel est l’avantage du DMG ?'},
                [('Более высокое возмещение от Mutuelle', True), ('Бесплатный транспорт', False), ('Скидку в супермаркете', False), ('Отмену налогов', False)],
            ),
            (
                {'ru': 'Как называется часть оплаты, которая остаётся на пациенте?', 'uk': 'Як називається частка оплати, що залишається на пацієнті?', 'en': 'What is the patient’s co-pay called in Belgium?', 'fr': 'Comment s’appelle la part restant à charge du patient ?'},
                [('Le ticket modérateur', True), ('Le bail', False), ('Le préavis', False), ('La caution', False)],
            ),
            (
                {'ru': 'Что означает «le tiers payant»?', 'uk': 'Що означає «le tiers payant»?', 'en': 'What does “le tiers payant” mean?', 'fr': 'Que signifie « le tiers payant » ?'},
                [('Mutuelle оплачивает свою долю врачу напрямую', True), ('Оплата тремя частями', False), ('Оплата только наличными', False), ('Визит без записи', False)],
            ),
            (
                {'ru': 'Зачем нужна «la vignette» от Mutuelle?', 'uk': 'Навіщо потрібна «la vignette» від Mutuelle?', 'en': 'What is a Mutuelle “vignette” sticker used for?', 'fr': 'À quoi sert la vignette de mutuelle ?'},
                [('Для идентификации и возмещения расходов', True), ('Для парковки', False), ('Для оплаты поезда', False), ('Для открытия счёта', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-logement-droits-be',
        'titles': {
            'ru': 'Жильё в Бельгии: права арендатора, индексация и споры (B1)',
            'uk': 'Житло в Бельгії: права орендаря, індексація та спори (B1)',
            'en': 'Housing in Belgium: Tenant Rights, Indexation & Disputes (B1)',
            'fr': 'Logement en Belgique : droits du locataire et indexation (B1)',
        },
        'card_title': {
            'ru': 'Ключевые термины аренды в Бельгии (B1)',
            'uk': 'Ключові терміни оренди в Бельгії (B1)',
            'en': 'Key Belgian Rental & Tenant Rights Terms (B1)',
            'fr': 'Termes clés du bail et droits en Belgique (B1)',
        },
        'card_sub': {
            'ru': 'Как уверенно общаться с арендодателем (propriétaire) по поводу ремонта, залога и расторжения договора.',
            'uk': 'Як впевнено спілкуватися з орендодавцем (propriétaire) щодо ремонту, застави та розірвання договору.',
            'en': 'How to negotiate confidently with your landlord about repairs, deposit, indexation, and notice.',
            'fr': 'Dialoguer avec le propriétaire sur l’indexation, le préavis, la garantie et les travaux.',
        },
        'tiles': {
            'ru': [
                ('Le préavis', 'Уведомление о выезде (обычно за 3 месяца заказным письмом).'),
                ('La garantie locative', 'Залог (2–3 месяца) на заблокированном счёте.'),
                ('L’état des lieux', 'Опись состояния квартиры при въезде и выезде.'),
                ('L’indexation du loyer', 'Ежегодная индексация аренды (зависит от PEB).'),
                ('Le certificat PEB', 'Энергетический класс жилья (A–G).'),
                ('Lettre recommandée', 'Заказное письмо — юридически значимый документ.'),
            ],
            'uk': [
                ('Le préavis', 'Повідомлення про виїзд (зазвичай за 3 місяці рекомендованим листом).'),
                ('La garantie locative', 'Застава (2–3 місяці) на заблокованому рахунку.'),
                ('L’état des lieux', 'Опис стану квартири при в’їзді та виїзді.'),
                ('L’indexation du loyer', 'Щорічна індексація оренди (залежить від PEB).'),
                ('Le certificat PEB', 'Енергетичний клас житла (A–G).'),
                ('Lettre recommandée', 'Рекомендований лист — юридично значущий документ.'),
            ],
            'en': [
                ('Le préavis', 'Notice period to end a lease (usually 3 months by registered mail).'),
                ('La garantie locative', 'Rental deposit held in a blocked bank account.'),
                ('L’état des lieux', 'Detailed entry/exit property inventory.'),
                ('L’indexation du loyer', 'Annual rent indexation (linked to PEB energy rating).'),
                ('Le certificat PEB', 'Energy performance certificate (A–G).'),
                ('Lettre recommandée', 'Registered letter with legal proof of delivery.'),
            ],
            'fr': [
                ('Le préavis', 'Délai de résiliation du bail (souvent 3 mois par recommandé).'),
                ('La garantie locative', 'Caution bloquée sur un compte dédié.'),
                ('L’état des lieux', 'Constat détaillé d’entrée et de sortie.'),
                ('L’indexation du loyer', 'Adaptation annuelle liée au certificat PEB.'),
                ('Le certificat PEB', 'Performance énergétique du bâtiment (A–G).'),
                ('Lettre recommandée', 'Courrier officiel avec valeur juridique.'),
            ],
        },
        'note': {
            'ru': 'Никогда не переводите залог (garantie locative) на личный счёт хозяина — по закону Бельгии он кладётся на заблокированный счёт на ваше имя.',
            'uk': 'Ніколи не переказуйте заставу (garantie locative) на особистий рахунок власника — за законом Бельгії вона кладеться на заблокований рахунок на ваше ім’я.',
            'en': 'Never wire the deposit to a landlord’s personal account — Belgian law requires a blocked account in your name.',
            'fr': 'La garantie locative doit toujours être placée sur un compte bloqué à votre nom.',
        },
        'examples': {
            'ru': [
                ('Je vous envoie mon préavis de trois mois par lettre recommandée.', 'Я направляю вам уведомление о выезде за 3 месяца заказным письмом.'),
                ('Pourriez-vous me transmettre le certificat PEB avant l’indexation ?', 'Не могли бы вы прислать сертификат PEB перед индексацией?'),
                ('Le chauffage ne fonctionne plus, une réparation urgente est nécessaire.', 'Отопление не работает, необходим срочный ремонт.'),
            ],
            'uk': [
                ('Je vous envoie mon préavis de trois mois par lettre recommandée.', 'Я надсилаю вам повідомлення про виїзд за 3 місяці рекомендованим листом.'),
                ('Pourriez-vous me transmettre le certificat PEB avant l’indexation ?', 'Чи не могли б ви надіслати сертифікат PEB перед індексацією?'),
                ('Le chauffage ne fonctionne plus, une réparation urgente est nécessaire.', 'Опалення не працює, потрібен терміновий ремонт.'),
            ],
            'en': [
                ('Je vous envoie mon préavis de trois mois par lettre recommandée.', 'I am sending you my 3-month notice by registered letter.'),
                ('Pourriez-vous me transmettre le certificat PEB avant l’indexation ?', 'Could you send me the PEB certificate prior to indexation?'),
                ('Le chauffage ne fonctionne plus, une réparation urgente est nécessaire.', 'The heating stopped working; an urgent repair is needed.'),
            ],
            'fr': [
                ('Je vous notifie mon préavis de trois mois par recommandé.', 'Résiliation officielle du bail.'),
                ('Merci de me communiquer le certificat PEB.', 'Vérification légale d’indexation.'),
                ('Une intervention urgente est nécessaire pour le chauffage.', 'Signalement de panne au bailleur.'),
            ],
        },
        'callout_title': {'ru': 'Важно знать в Бельгии', 'uk': 'Важливо знати в Бельгії', 'en': 'Important in Belgium', 'fr': 'Bon à savoir en Belgique'},
        'callout_body': {
            'ru': 'Если договор аренды (bail) не зарегистрирован хозяином, в ряде случаев арендатор может выехать без штрафа — всегда проверяйте регистрацию на MyMinfin.',
            'uk': 'Якщо договір оренди (bail) не зареєстрований власником, у низці випадків орендар може виїхати без штрафу — перевіряйте реєстрацію на MyMinfin.',
            'en': 'Always verify your lease registration on MyMinfin — unregistered leases give tenants extra legal protection.',
            'fr': 'Vérifiez l’enregistrement de votre bail sur MyMinfin : cela protège vos droits.',
        },
        'questions': [
            (
                {'ru': 'Как нужно отправлять уведомление о выезде (préavis) в Бельгии?', 'uk': 'Як потрібно надсилати повідомлення про виїзд (préavis) у Бельгії?', 'en': 'How should you send your lease notice (préavis) in Belgium?', 'fr': 'Comment envoyer un préavis officiel en Belgique ?'},
                [('Заказным письмом (par lettre recommandée)', True), ('Обычным SMS', False), ('Устно по телефону', False), ('Запиской в ящик', False)],
            ),
            (
                {'ru': 'Где должна храниться «la garantie locative»?', 'uk': 'Де має зберігатися «la garantie locative»?', 'en': 'Where should “la garantie locative” be kept?', 'fr': 'Où doit être déposée la garantie locative ?'},
                [('На заблокированном счёте в банке', True), ('Наличными у хозяина', False), ('На личной карте агента', False), ('В коммуне', False)],
            ),
            (
                {'ru': 'Что такое «l’état des lieux»?', 'uk': 'Що таке «l’état des lieux»?', 'en': 'What is “l’état des lieux”?', 'fr': 'Qu’est-ce que l’état des lieux ?'},
                [('Подробная опись состояния квартиры', True), ('Счёт за электричество', False), ('Страховка от пожара', False), ('План города', False)],
            ),
            (
                {'ru': 'Что показывает «le certificat PEB»?', 'uk': 'Що показує «le certificat PEB»?', 'en': 'What does “le certificat PEB” show?', 'fr': 'Qu’indique le certificat PEB ?'},
                [('Энергоэффективность жилья (A–G)', True), ('Стоимость интернета', False), ('Количество соседей', False), ('Размер налога на авто', False)],
            ),
            (
                {'ru': 'Что означает «le préavis»?', 'uk': 'Що означає «le préavis»?', 'en': 'What does “le préavis” mean?', 'fr': 'Que signifie « le préavis » ?'},
                [('Срок предварительного уведомления о расторжении', True), ('Ежемесячная коммуналка', False), ('Скидка на аренду', False), ('Мебель в квартире', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-presse-medias-be',
        'titles': {
            'ru': 'Пресса, новости Бельгии (RTBF / Le Soir) и выражение позиции (B1)',
            'uk': 'Преса, новини Бельгії (RTBF / Le Soir) та висловлення позиції (B1)',
            'en': 'Belgian News (RTBF / Le Soir) & Expressing Your Viewpoint (B1)',
            'fr': 'Presse belge (RTBF / Le Soir) et débat d’actualité (B1)',
        },
        'card_title': {
            'ru': 'Фразы для обсуждения новостей и дебатов (B1)',
            'uk': 'Фрази для обговорення новин і дебатів (B1)',
            'en': 'Key Phrases for Discussing News & Debates (B1)',
            'fr': 'Expressions clés pour commenter l’actualité (B1)',
        },
        'card_sub': {
            'ru': 'Как пересказать статью из Le Soir / RTBF и грамотно высказать своё мнение на устной части DELF B1.',
            'uk': 'Як переказати статтю з Le Soir / RTBF і грамотно висловити свою думку на усній частині DELF B1.',
            'en': 'How to summarize an article from Le Soir / RTBF and defend your opinion on the DELF B1 speaking exam.',
            'fr': 'Résumer un article de presse et structurer son point de vue au DELF B1.',
        },
        'tiles': {
            'ru': [
                ('Cet article porte sur…', 'Эта статья посвящена…'),
                ('Selon les journalistes…', 'По данным журналистов…'),
                ('D’un côté… de l’autre…', 'С одной стороны… с другой стороны…'),
                ('Il convient de souligner que…', 'Стоит подчеркнуть, что…'),
                ('En ce qui me concerne…', 'Что касается меня…'),
                ('En conclusion, je suis convaincu(e) que…', 'В заключение я убеждён(а), что…'),
            ],
            'uk': [
                ('Cet article porte sur…', 'Ця стаття присвячена…'),
                ('Selon les journalistes…', 'За даними журналістів…'),
                ('D’un côté… de l’autre…', 'З одного боку… з іншого боку…'),
                ('Il convient de souligner que…', 'Варто підкреслити, що…'),
                ('En ce qui me concerne…', 'Щодо мене…'),
                ('En conclusion, je suis convaincu(e) que…', 'На завершення я переконаний(а), що…'),
            ],
            'en': [
                ('Cet article porte sur…', 'This article focuses on…'),
                ('Selon les journalistes…', 'According to journalists…'),
                ('D’un côté… de l’autre…', 'On one hand… on the other hand…'),
                ('Il convient de souligner que…', 'It is worth emphasizing that…'),
                ('En ce qui me concerne…', 'As far as I am concerned…'),
                ('En conclusion, je suis convaincu(e) que…', 'In conclusion, I am convinced that…'),
            ],
            'fr': [
                ('Cet article porte sur…', 'Présenter le thème principal.'),
                ('Selon les journalistes…', 'Citer une source de presse.'),
                ('D’un côté… de l’autre…', 'Nuancer deux arguments.'),
                ('Il convient de souligner que…', 'Mettre un point en valeur.'),
                ('En ce qui me concerne…', 'Introduire son avis personnel.'),
                ('En conclusion, je suis convaincu(e) que…', 'Conclure avec assurance.'),
            ],
        },
        'note': {
            'ru': 'Отличный бесплатный ресурс для практики B1 в Бельгии: новости RTBF Info (Auvio) и газета Le Soir.',
            'uk': 'Чудовий безкоштовний ресурс для практики B1 у Бельгії: новини RTBF Info (Auvio) та газета Le Soir.',
            'en': 'Top free Belgian B1 resources: RTBF Info (Auvio) and Le Soir newspaper.',
            'fr': 'Ressources belges idéales pour le B1 : RTBF Info (Auvio) et Le Soir.',
        },
        'examples': {
            'ru': [
                ('Cet article de la RTBF porte sur la mobilité douce à Bruxelles.', 'Эта статья RTBF посвящена экологичному транспорту в Брюсселе.'),
                ('D’un côté, les pistes cyclables réduisent la pollution ; de l’autre, les automobilistes se plaignent.', 'С одной стороны, велодорожки снижают загрязнение; с другой — водители жалуются.'),
                ('En ce qui me concerne, je suis favorable à cette mesure.', 'Что касается меня, я поддерживаю эту меру.'),
            ],
            'uk': [
                ('Cet article de la RTBF porte sur la mobilité douce à Bruxelles.', 'Ця стаття RTBF присвячена екологічному транспорту в Брюсселі.'),
                ('D’un côté, les pistes cyclables réduisent la pollution ; de l’autre, les automobilistes se plaignent.', 'З одного боку, велодоріжки зменшують забруднення; з іншого — водії скаржаться.'),
                ('En ce qui me concerne, je suis favorable à cette mesure.', 'Щодо мене, я підтримую цей захід.'),
            ],
            'en': [
                ('Cet article de la RTBF porte sur la mobilité douce à Bruxelles.', 'This RTBF article focuses on soft mobility in Brussels.'),
                ('D’un côté, les pistes cyclables réduisent la pollution ; de l’autre, les automobilistes se plaignent.', 'On one hand bike lanes cut pollution; on the other, drivers complain.'),
                ('En ce qui me concerne, je suis favorable à cette mesure.', 'As for me, I am in favor of this measure.'),
            ],
            'fr': [
                ('Cet article de la RTBF porte sur la mobilité douce à Bruxelles.', 'Introduction claire du sujet.'),
                ('D’un côté…, de l’autre…', 'Structure équilibrée pour le débat.'),
                ('En ce qui me concerne, je suis favorable à cette mesure.', 'Prise de position nette.'),
            ],
        },
        'callout_title': {'ru': 'Секрет высокого балла на устном DELF B1', 'uk': 'Секрет високого балу на усному DELF B1', 'en': 'Secret to a High DELF B1 Speaking Score', 'fr': 'Clé de réussite à l’oral DELF B1'},
        'callout_body': {
            'ru': 'Всегда стройте монолог по схеме из 3 частей: 1) Тема статьи (Cet article porte sur…), 2) Плюсы и минусы (D’un côté / de l’autre), 3) Личный вывод (En conclusion…).',
            'uk': 'Завжди будуйте монолог за схемою з 3 частин: 1) Тема статті (Cet article porte sur…), 2) Плюси і мінуси (D’un côté / de l’autre), 3) Особистий висновок (En conclusion…).',
            'en': 'Always structure your monologue in 3 parts: 1) Article topic, 2) Pros & cons, 3) Personal conclusion.',
            'fr': 'Structurez en 3 temps : 1) Thème, 2) Arguments pour/contre, 3) Conclusion personnelle.',
        },
        'questions': [
            (
                {'ru': 'Как красиво ввести тему статьи на B1?', 'uk': 'Як красиво ввести тему статті на B1?', 'en': 'How do you introduce an article’s topic at B1?', 'fr': 'Comment présenter le sujet d’un article au B1 ?'},
                [('Cet article porte sur…', True), ('Cet article mange…', False), ('Cet article fait…', False), ('Cet article est sur de…', False)],
            ),
            (
                {'ru': 'Что означает связка «D’un côté… de l’autre…»?', 'uk': 'Що означає зв’язка «D’un côté… de l’autre…»?', 'en': 'What does “D’un côté… de l’autre…” mean?', 'fr': 'À quoi sert « D’un côté… de l’autre… » ?'},
                [('С одной стороны… с другой стороны…', True), ('Потому что… следовательно…', False), ('Вчера… завтра…', False), ('Никогда… всегда…', False)],
            ),
            (
                {'ru': 'Какое выражение означает «По данным журналистов»?', 'uk': 'Який вираз означає «За даними журналістів»?', 'en': 'Which phrase means “According to journalists”?', 'fr': 'Quelle expression cite une source ?'},
                [('Selon les journalistes', True), ('Malgré les journalistes', False), ('Sans les journalistes', False), ('Contre les journalistes', False)],
            ),
            (
                {'ru': 'Что означает «Je suis favorable à cette mesure»?', 'uk': 'Що означає «Je suis favorable à cette mesure»?', 'en': 'What does “Je suis favorable à cette mesure” mean?', 'fr': 'Que signifie « Je suis favorable à cette mesure » ?'},
                [('Я поддерживаю эту меру', True), ('Я против этой меры', False), ('Я не понимаю эту меру', False), ('Я забыл об этой мере', False)],
            ),
            (
                {'ru': 'Как сказать «Что касается меня…» на уровне B1?', 'uk': 'Як сказати «Щодо мене…» на рівні B1?', 'en': 'How do you say “As far as I am concerned…” at B1?', 'fr': 'Comment introduire son avis personnel ?'},
                [('En ce qui me concerne…', True), ('Parce que moi…', False), ('Pour je…', False), ('Avec moi…', False)],
            ),
        ],
    },
]


def main():
    topic_b1 = Topic.objects.filter(order=9).first()
    if not topic_b1:
        print('[ERROR] B1 topic (order=9) not found!')
        return

    max_order = Lesson.objects.order_by('-order').first().order if Lesson.objects.exists() else 102
    created_lessons = 0
    created_questions = 0

    for item in B1_LESSONS:
        slug = item['slug']
        lesson = Lesson.objects.filter(data_lesson_id=slug).first()
        if not lesson:
            max_order += 1
            lesson = Lesson(
                topic=topic_b1,
                data_lesson_id=slug,
                order=max_order,
            )
            created_lessons += 1

        for lang in ('ru', 'uk', 'en', 'fr'):
            setattr(lesson, f'title_{lang}', item['titles'][lang])
            html = _build_b1_html(
                lang,
                item['card_title'][lang],
                item['card_sub'][lang],
                item['tiles'][lang],
                item['note'][lang],
                item['titles'][lang],
                item['card_sub'][lang],
                item['examples'][lang],
                item['callout_title'][lang],
                item['callout_body'][lang],
            )
            setattr(lesson, f'content_html_{lang}', html)

        lesson.title = lesson.title_ru
        lesson.content_html = lesson.content_html_ru
        lesson.save()

        if lesson.questions.count() == 0:
            for q_idx, (q_texts, choices) in enumerate(item['questions'], start=1):
                q = Question.objects.create(
                    lesson=lesson,
                    order=q_idx,
                    text=q_texts['ru'],
                    text_ru=q_texts['ru'],
                    text_uk=q_texts['uk'],
                    text_en=q_texts['en'],
                    text_fr=q_texts['fr'],
                )
                for c_text, is_ok in choices:
                    Choice.objects.create(
                        question=q,
                        text=c_text,
                        text_ru=c_text,
                        text_uk=c_text,
                        text_en=c_text,
                        text_fr=c_text,
                        is_correct=is_ok,
                    )
                created_questions += 1

    print(f'B1 Level-Up Pack complete: +{created_lessons} lessons (total={Lesson.objects.count()}), +{created_questions} questions (total={Question.objects.count()}).')


if __name__ == '__main__':
    main()
