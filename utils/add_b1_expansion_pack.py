"""Idempotent script adding 6 new CEFR B1 Pro lessons (orders 97-102) with 4-language content & quizzes."""
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learn_french.settings')

import django
django.setup()

from apps.lessons.models import Lesson, Topic
from apps.quizzes.models import Question, Choice


def _build_cards_html(cards: list[tuple[str, str, str]]) -> str:
    parts = ['<div class="flip-cards-grid">']
    for front, back, note in cards:
        parts.append(
            '<div class="flip-card"><div class="flip-card-inner">'
            f'<div class="flip-card-front"><strong>{front}</strong></div>'
            f'<div class="flip-card-back"><strong>{back}</strong><span>{note}</span></div>'
            '</div></div>'
        )
    parts.append('</div>')
    return ''.join(parts)


B1_LESSONS = [
    {
        'slug': 'lesson-b1-gerondif',
        'order': 97,
        'title': {
            'ru': '🔄 Деепричастие (Le Gérondif: en + -ant)',
            'uk': '🔄 Дієприслівник (Le Gérondif: en + -ant)',
            'en': '🔄 The Gerund (Le Gérondif: en + -ant)',
            'fr': '🔄 Le Gérondif (en + participe présent)',
        },
        'intro': {
            'ru': (
                '<h2>Как образуется Gérondif?</h2>'
                '<p>Берём основу глагола в <strong>nous</strong> настоящего времени, убираем <code>-ons</code> и добавляем <code>en + ...-ant</code>: '
                '<em>nous parlons → en parlant</em>, <em>nous finissons → en finissant</em>.</p>'
                '<p><strong>3 исключения:</strong> <code>être → en étant</code>, <code>avoir → en ayant</code>, <code>savoir → en sachant</code>.</p>'
                '<h3>Когда используется?</h3>'
                '<ul>'
                '<li><strong>Одновременность:</strong> <em>J’écoute la radio en conduisant.</em> (Я слушаю радио, ведя машину.)</li>'
                '<li><strong>Способ / причина:</strong> <em>On apprend le français en pratiquant.</em> (Французский учат, практикуясь.)</li>'
                '<li><strong>Условие:</strong> <em>En partant tôt, tu éviteras les embouteillages.</em> (Выехав рано, избежишь пробок.)</li>'
                '<li><strong>Уступка с tout:</strong> <em>Tout en travaillant, il étudie le soir.</em> (Работая, он всё же учится вечером.)</li>'
                '</ul>'
            ),
            'uk': (
                '<h2>Як утворюється Gérondif?</h2>'
                '<p>Беремо основу дієслова у формі <strong>nous</strong> теперішнього часу, прибираємо <code>-ons</code> і додаємо <code>en + ...-ant</code>: '
                '<em>nous parlons → en parlant</em>, <em>nous finissons → en finissant</em>.</p>'
                '<p><strong>3 винятки:</strong> <code>être → en étant</code>, <code>avoir → en ayant</code>, <code>savoir → en sachant</code>.</p>'
                '<h3>Коли використовується?</h3>'
                '<ul>'
                '<li><strong>Одночасність:</strong> <em>J’écoute la radio en conduisant.</em></li>'
                '<li><strong>Спосіб / причина:</strong> <em>On apprend le français en pratiquant.</em></li>'
                '<li><strong>Умова:</strong> <em>En partant tôt, tu éviteras les embouteillages.</em></li>'
                '<li><strong>Допуст із tout:</strong> <em>Tout en travaillant, il étudie le soir.</em></li>'
                '</ul>'
            ),
            'en': (
                '<h2>How to Form the Gérondif</h2>'
                '<p>Take the <strong>nous</strong> present stem, drop <code>-ons</code>, and add <code>en + ...-ant</code>: '
                '<em>nous parlons → en parlant</em>, <em>nous finissons → en finissant</em>.</p>'
                '<p><strong>3 irregular forms:</strong> <code>être → en étant</code>, <code>avoir → en ayant</code>, <code>savoir → en sachant</code>.</p>'
                '<h3>Main Uses</h3>'
                '<ul>'
                '<li><strong>Simultaneity:</strong> <em>J’écoute la radio en conduisant.</em></li>'
                '<li><strong>Means / cause:</strong> <em>On apprend le français en pratiquant.</em></li>'
                '<li><strong>Condition:</strong> <em>En partant tôt, tu éviteras les embouteillages.</em></li>'
                '<li><strong>Contrast with tout:</strong> <em>Tout en travaillant, il étudie le soir.</em></li>'
                '</ul>'
            ),
            'fr': (
                '<h2>Formation du gérondif</h2>'
                '<p>Radical de <strong>nous</strong> au présent sans <code>-ons</code> + <code>en ...-ant</code> : '
                '<em>nous parlons → en parlant</em>, <em>nous finissons → en finissant</em>.</p>'
                '<p><strong>3 exceptions :</strong> <code>être → en étant</code>, <code>avoir → en ayant</code>, <code>savoir → en sachant</code>.</p>'
                '<h3>Emplois principaux</h3>'
                '<ul>'
                '<li><strong>Simultanéité :</strong> <em>J’écoute la radio en conduisant.</em></li>'
                '<li><strong>Manière / moyen :</strong> <em>On apprend le français en pratiquant.</em></li>'
                '<li><strong>Condition :</strong> <em>En partant tôt, tu éviteras les embouteillages.</em></li>'
                '<li><strong>Opposition avec tout :</strong> <em>Tout en travaillant, il étudie le soir.</em></li>'
                '</ul>'
            ),
        },
        'cards': {
            'ru': [
                ('Говоря', 'en parlant', 'parler → nous parlons'),
                ('Зная', 'en sachant', 'исключение savoir'),
                ('Будучи', 'en étant', 'исключение être'),
                ('Имея', 'en ayant', 'исключение avoir'),
                ('Практикуясь каждый день', 'en pratiquant tous les jours', 'способ действия'),
                ('Несмотря на усталость / будучи усталым', 'tout en étant fatigué', 'уступка'),
            ],
            'uk': [
                ('Говорячи', 'en parlant', 'parler → nous parlons'),
                ('Знаючи', 'en sachant', 'виняток savoir'),
                ('Будучи', 'en étant', 'виняток être'),
                ('Маючи', 'en ayant', 'виняток avoir'),
                ('Практикуючись щодня', 'en pratiquant tous les jours', 'спосіб дії'),
                ('Попри втому', 'tout en étant fatigué', 'допуст'),
            ],
            'en': [
                ('While speaking', 'en parlant', 'parler → nous parlons'),
                ('Knowing', 'en sachant', 'irregular savoir'),
                ('Being', 'en étant', 'irregular être'),
                ('Having', 'en ayant', 'irregular avoir'),
                ('By practicing daily', 'en pratiquant tous les jours', 'means'),
                ('Even while tired', 'tout en étant fatigué', 'concession'),
            ],
            'fr': [
                ('Simultanéité (parler)', 'en parlant', 'radical nous + -ant'),
                ('Exception (savoir)', 'en sachant', 'forme irrégulière'),
                ('Exception (être)', 'en étant', 'forme irrégulière'),
                ('Exception (avoir)', 'en ayant', 'forme irrégulière'),
                ('Moyen d’apprendre', 'en pratiquant tous les jours', 'manière'),
                ('Opposition (tout en)', 'tout en étant fatigué', 'concession'),
            ],
        },
        'questions': [
            (
                {'ru': 'Какая правильная форма Gérondif от «savoir»?', 'uk': 'Яка правильна форма Gérondif від «savoir»?', 'en': 'What is the Gérondif of “savoir”?', 'fr': 'Quel est le gérondif de « savoir » ?'},
                [('en sachant', True), ('en savant', False), ('en su', False), ('en sait', False)],
            ),
            (
                {'ru': 'Какая форма Gérondif от «finir»?', 'uk': 'Яка форма Gérondif від «finir»?', 'en': 'What is the Gérondif of “finir”?', 'fr': 'Quel est le gérondif de « finir » ?'},
                [('en finissant', True), ('en finant', False), ('en fini', False), ('en finirant', False)],
            ),
            (
                {'ru': 'Какая форма Gérondif от «être»?', 'uk': 'Яка форма Gérondif від «être»?', 'en': 'What is the Gérondif of “être”?', 'fr': 'Quel est le gérondif de « être » ?'},
                [('en étant', True), ('en sommes', False), ('en été', False), ('en êtrant', False)],
            ),
            (
                {'ru': 'Какая форма Gérondif от «avoir»?', 'uk': 'Яка форма Gérondif від «avoir»?', 'en': 'What is the Gérondif of “avoir”?', 'fr': 'Quel est le gérondif de « avoir » ?'},
                [('en ayant', True), ('en avant', False), ('en eu', False), ('en avoirant', False)],
            ),
            (
                {'ru': 'Какое слово усиливает оттенок уступки перед Gérondif («несмотря на то что»)?', 'uk': 'Яке слово підсилює відтінок допусту перед Gérondif?', 'en': 'Which word adds a nuance of contrast before the Gérondif?', 'fr': 'Quel mot renforce l’opposition devant le gérondif ?'},
                [('tout (tout en travaillant)', True), ('très', False), ('bien', False), ('plus', False)],
            ),
            (
                {'ru': 'Дополните: «On apprend le français ___ tous les jours.»', 'uk': 'Доповніть: «On apprend le français ___ tous les jours.»', 'en': 'Complete: “On apprend le français ___ tous les jours.”', 'fr': 'Complétez : « On apprend le français ___ tous les jours. »'},
                [('en pratiquant', True), ('en pratique', False), ('à pratiquer', False), ('pour pratiquant', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-relatifs-composes',
        'order': 98,
        'title': {
            'ru': '🔗 Сложные относительные местоимения (Dont, Lequel, Ce qui / Ce que)',
            'uk': '🔗 Складні відносні займенники (Dont, Lequel, Ce qui / Ce que)',
            'en': '🔗 Complex Relative Pronouns (Dont, Lequel, Ce qui / Ce que)',
            'fr': '🔗 Pronoms relatifs composés (Dont, Lequel, Ce qui / Ce que)',
        },
        'intro': {
            'ru': (
                '<h2>Точная связь предложений на уровне B1</h2>'
                '<ul>'
                '<li><strong>dont</strong> заменяет дополнение с предлогом <code>de</code> (parler de, avoir besoin de, être fier de): '
                '<em>C’est le livre <strong>dont</strong> je t’ai parlé.</em></li>'
                '<li><strong>lequel / laquelle / lesquels / lesquelles</strong> используется после предлогов (avec, pour, sur, dans, sans): '
                '<em>La table sur <strong>laquelle</strong> j’ai posé mes clés.</em></li>'
                '<li><strong>ce qui</strong> («то, что» — подлежащее, сразу глагол): <em>Dis-moi <strong>ce qui</strong> se passe.</em></li>'
                '<li><strong>ce que</strong> («то, что» — дополнение, дальше подлежащее): <em>Je comprends <strong>ce que</strong> tu veux dire.</em></li>'
                '<li><strong>ce dont</strong> («то, о чём / в чём» — с глаголами на <code>de</code>): <em>Voilà <strong>ce dont</strong> j’ai besoin.</em></li>'
                '</ul>'
            ),
            'uk': (
                '<h2>Точний зв’язок речень на рівні B1</h2>'
                '<ul>'
                '<li><strong>dont</strong> замінює додаток із прийменником <code>de</code>: <em>C’est le livre <strong>dont</strong> je t’ai parlé.</em></li>'
                '<li><strong>lequel / laquelle / lesquels / lesquelles</strong> після прийменників (avec, pour, sur, dans): <em>La table sur <strong>laquelle</strong> j’ai posé mes clés.</em></li>'
                '<li><strong>ce qui</strong> («те, що» — підмет): <em>Dis-moi <strong>ce qui</strong> se passe.</em></li>'
                '<li><strong>ce que</strong> («те, що» — додаток): <em>Je comprends <strong>ce que</strong> tu veux dire.</em></li>'
                '<li><strong>ce dont</strong> (з дієсловами з <code>de</code>): <em>Voilà <strong>ce dont</strong> j’ai besoin.</em></li>'
                '</ul>'
            ),
            'en': (
                '<h2>Connecting Clauses Precisely at B1</h2>'
                '<ul>'
                '<li><strong>dont</strong> replaces a complement with <code>de</code>: <em>C’est le livre <strong>dont</strong> je t’ai parlé.</em></li>'
                '<li><strong>lequel / laquelle / lesquels / lesquelles</strong> follows prepositions (avec, pour, sur, dans): <em>La table sur <strong>laquelle</strong> j’ai posé mes clés.</em></li>'
                '<li><strong>ce qui</strong> (“what” as subject): <em>Dis-moi <strong>ce qui</strong> se passe.</em></li>'
                '<li><strong>ce que</strong> (“what” as object): <em>Je comprends <strong>ce que</strong> tu veux dire.</em></li>'
                '<li><strong>ce dont</strong> (“what ... of/about” with <code>de</code>): <em>Voilà <strong>ce dont</strong> j’ai besoin.</em></li>'
                '</ul>'
            ),
            'fr': (
                '<h2>Relier les phrases avec précision (B1)</h2>'
                '<ul>'
                '<li><strong>dont</strong> remplace un complément introduit par <code>de</code> : <em>C’est le livre <strong>dont</strong> je t’ai parlé.</em></li>'
                '<li><strong>lequel / laquelle / lesquels / lesquelles</strong> s’emploie après une préposition : <em>La table sur <strong>laquelle</strong> j’ai posé mes clés.</em></li>'
                '<li><strong>ce qui</strong> (sujet) : <em>Dis-moi <strong>ce qui</strong> se passe.</em></li>'
                '<li><strong>ce que</strong> (COD) : <em>Je comprends <strong>ce que</strong> tu veux dire.</em></li>'
                '<li><strong>ce dont</strong> (avec <code>de</code>) : <em>Voilà <strong>ce dont</strong> j’ai besoin.</em></li>'
                '</ul>'
            ),
        },
        'cards': {
            'ru': [
                ('Книга, о которой я говорил', 'le livre dont j’ai parlé', 'parler de → dont'),
                ('То, что мне нужно', 'ce dont j’ai besoin', 'avoir besoin de → ce dont'),
                ('Скажи, что происходит', 'dis-moi ce qui se passe', 'ce qui + глагол'),
                ('Я понимаю, что ты говоришь', 'je comprends ce que tu dis', 'ce que + подлежащее'),
                ('Стол, на котором лежат ключи', 'la table sur laquelle sont les clés', 'жен. род → laquelle'),
                ('Причина, по которой я здесь', 'la raison pour laquelle je suis ici', 'pour + laquelle'),
            ],
            'uk': [
                ('Книга, про яку я говорив', 'le livre dont j’ai parlé', 'parler de → dont'),
                ('Те, що мені потрібно', 'ce dont j’ai besoin', 'avoir besoin de → ce dont'),
                ('Скажи, що відбувається', 'dis-moi ce qui se passe', 'ce qui + дієслово'),
                ('Я розумію, що ти кажеш', 'je comprends ce que tu dis', 'ce que + підмет'),
                ('Стіл, на якому лежать ключі', 'la table sur laquelle sont les clés', 'жін. рід → laquelle'),
                ('Причина, з якої я тут', 'la raison pour laquelle je suis ici', 'pour + laquelle'),
            ],
            'en': [
                ('The book I talked about', 'le livre dont j’ai parlé', 'parler de → dont'),
                ('What I need', 'ce dont j’ai besoin', 'avoir besoin de → ce dont'),
                ('Tell me what is happening', 'dis-moi ce qui se passe', 'ce qui + verb'),
                ('I understand what you say', 'je comprends ce que tu dis', 'ce que + subject'),
                ('The table on which the keys are', 'la table sur laquelle sont les clés', 'fem. → laquelle'),
                ('The reason why I am here', 'la raison pour laquelle je suis ici', 'pour + laquelle'),
            ],
            'fr': [
                ('Complément avec de', 'le livre dont j’ai parlé', 'parler de → dont'),
                ('Avoir besoin de', 'ce dont j’ai besoin', 'ce dont'),
                ('Sujet indéfini', 'dis-moi ce qui se passe', 'ce qui + verbe'),
                ('COD indéfini', 'je comprends ce que tu dis', 'ce que + sujet'),
                ('Préposition + féminin', 'la table sur laquelle sont les clés', 'laquelle'),
                ('Cause / motif', 'la raison pour laquelle je suis ici', 'pour laquelle'),
            ],
        },
        'questions': [
            (
                {'ru': 'Дополните: «C’est le film ___ je t’ai parlé hier.» (parler de)', 'uk': 'Доповніть: «C’est le film ___ je t’ai parlé hier.»', 'en': 'Complete: “C’est le film ___ je t’ai parlé hier.”', 'fr': 'Complétez : « C’est le film ___ je t’ai parlé hier. »'},
                [('dont', True), ('que', False), ('qui', False), ('où', False)],
            ),
            (
                {'ru': 'Дополните: «Voilà ___ j’ai besoin.» (avoir besoin de)', 'uk': 'Доповніть: «Voilà ___ j’ai besoin.»', 'en': 'Complete: “Voilà ___ j’ai besoin.”', 'fr': 'Complétez : « Voilà ___ j’ai besoin. »'},
                [('ce dont', True), ('ce que', False), ('ce qui', False), ('lequel', False)],
            ),
            (
                {'ru': 'Дополните: «Dis-moi ___ se passe !» (подлежащее)', 'uk': 'Доповніть: «Dis-moi ___ se passe !»', 'en': 'Complete: “Dis-moi ___ se passe !”', 'fr': 'Complétez : « Dis-moi ___ se passe ! »'},
                [('ce qui', True), ('ce que', False), ('ce dont', False), ('dont', False)],
            ),
            (
                {'ru': 'Дополните: «Je comprends ___ tu veux dire.» (дополнение)', 'uk': 'Доповніть: «Je comprends ___ tu veux dire.»', 'en': 'Complete: “Je comprends ___ tu veux dire.”', 'fr': 'Complétez : « Je comprends ___ tu veux dire. »'},
                [('ce que', True), ('ce qui', False), ('ce dont', False), ('laquelle', False)],
            ),
            (
                {'ru': 'Дополните (la raison — жен. род): «La raison pour ___ je suis venu.»', 'uk': 'Доповніть (la raison — жін. рід): «La raison pour ___ je suis venu.»', 'en': 'Complete (la raison — fem.): “La raison pour ___ je suis venu.”', 'fr': 'Complétez : « La raison pour ___ je suis venu. »'},
                [('laquelle', True), ('lequel', False), ('lesquels', False), ('dont', False)],
            ),
            (
                {'ru': 'Дополните (les collègues — мн. ч. муж. род): «Les collègues avec ___ je travaille.»', 'uk': 'Доповніть: «Les collègues avec ___ je travaille.»', 'en': 'Complete: “Les collègues avec ___ je travaille.”', 'fr': 'Complétez : « Les collègues avec ___ je travaille. »'},
                [('lesquels', True), ('lequel', False), ('laquelle', False), ('dont', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-cause-consequence',
        'order': 99,
        'title': {
            'ru': '🎯 Причина, следствие и уступка (Grâce à, À cause de, Malgré, Bien que)',
            'uk': '🎯 Причина, наслідок і допуст (Grâce à, À cause de, Malgré, Bien que)',
            'en': '🎯 Cause, Consequence & Concession (Grâce à, À cause de, Malgré)',
            'fr': '🎯 Cause, conséquence et concession (Grâce à, À cause de, Malgré)',
        },
        'intro': {
            'ru': (
                '<h2>Точные логические связки уровня B1</h2>'
                '<ul>'
                '<li><strong>grâce à + существительное</strong> — позитивная причина («благодаря»): <em>Grâce à son aide, j’ai réussi.</em></li>'
                '<li><strong>à cause de + существительное</strong> — негативная причина («из-за»): <em>À cause de la pluie, le match est annulé.</em></li>'
                '<li><strong>puisque / comme</strong> — известная причина («поскольку»): <em>Comme il est tard, nous rentrons.</em></li>'
                '<li><strong>donc / par conséquent / c’est pourquoi</strong> — следствие («поэтому / следовательно»): <em>Il neige, par conséquent les trains ont du retard.</em></li>'
                '<li><strong>malgré + существительное</strong> — уступка («несмотря на»): <em>Malgré le froid, il sort courir.</em></li>'
                '<li><strong>bien que + Subjonctif</strong> — «хотя»: <em>Bien qu’il soit fatigué, il continue.</em></li>'
                '</ul>'
            ),
            'uk': (
                '<h2>Точні логічні зв’язки рівня B1</h2>'
                '<ul>'
                '<li><strong>grâce à + іменник</strong> — позитивна причина («завдяки»): <em>Grâce à son aide, j’ai réussi.</em></li>'
                '<li><strong>à cause de + іменник</strong> — негативна причина («через»): <em>À cause de la pluie, le match est annulé.</em></li>'
                '<li><strong>puisque / comme</strong> — відома причина («оскільки»): <em>Comme il est tard, nous rentrons.</em></li>'
                '<li><strong>donc / par conséquent / c’est pourquoi</strong> — наслідок («тому / отже»).</li>'
                '<li><strong>malgré + іменник</strong> — «попри»: <em>Malgré le froid, il sort courir.</em></li>'
                '<li><strong>bien que + Subjonctif</strong> — «хоча»: <em>Bien qu’il soit fatigué, il continue.</em></li>'
                '</ul>'
            ),
            'en': (
                '<h2>Precise Logical Connectors at B1</h2>'
                '<ul>'
                '<li><strong>grâce à + noun</strong> — positive cause (“thanks to”): <em>Grâce à son aide, j’ai réussi.</em></li>'
                '<li><strong>à cause de + noun</strong> — negative cause (“because of”): <em>À cause de la pluie, le match est annulé.</em></li>'
                '<li><strong>puisque / comme</strong> — known cause (“since/as”): <em>Comme il est tard, nous rentrons.</em></li>'
                '<li><strong>donc / par conséquent / c’est pourquoi</strong> — consequence (“therefore”).</li>'
                '<li><strong>malgré + noun</strong> — concession (“despite”): <em>Malgré le froid, il sort courir.</em></li>'
                '<li><strong>bien que + Subjonctif</strong> — “although”: <em>Bien qu’il soit fatigué, il continue.</em></li>'
                '</ul>'
            ),
            'fr': (
                '<h2>Articulateurs logiques clés (B1)</h2>'
                '<ul>'
                '<li><strong>grâce à + nom</strong> — cause positive : <em>Grâce à son aide, j’ai réussi.</em></li>'
                '<li><strong>à cause de + nom</strong> — cause négative : <em>À cause de la pluie, le match est annulé.</em></li>'
                '<li><strong>puisque / comme</strong> — cause évidente : <em>Comme il est tard, nous rentrons.</em></li>'
                '<li><strong>donc / par conséquent / c’est pourquoi</strong> — conséquence.</li>'
                '<li><strong>malgré + nom</strong> — concession : <em>Malgré le froid, il sort courir.</em></li>'
                '<li><strong>bien que + subjonctif</strong> — concession : <em>Bien qu’il soit fatigué, il continue.</em></li>'
                '</ul>'
            ),
        },
        'cards': {
            'ru': [
                ('Благодаря твоей помощи', 'grâce à ton aide', 'позитивная причина'),
                ('Из-за дождя', 'à cause de la pluie', 'негативная причина'),
                ('Несмотря на холод', 'malgré le froid', 'malgré + сущ.'),
                ('Хотя он устал', 'bien qu’il soit fatigué', 'bien que + subjonctif'),
                ('Следовательно / поэтому', 'par conséquent', 'следствие'),
                ('Поскольку ты здесь', 'puisque tu es là', 'очевидная причина'),
            ],
            'uk': [
                ('Завдяки твоїй допомозі', 'grâce à ton aide', 'позитивна причина'),
                ('Через дощ', 'à cause de la pluie', 'негативна причина'),
                ('Попри холод', 'malgré le froid', 'malgré + іменник'),
                ('Хоча він втомився', 'bien qu’il soit fatigué', 'bien que + subjonctif'),
                ('Отже / тому', 'par conséquent', 'наслідок'),
                ('Оскільки ти тут', 'puisque tu es là', 'відома причина'),
            ],
            'en': [
                ('Thanks to your help', 'grâce à ton aide', 'positive cause'),
                ('Because of the rain', 'à cause de la pluie', 'negative cause'),
                ('Despite the cold', 'malgré le froid', 'malgré + noun'),
                ('Although he is tired', 'bien qu’il soit fatigué', 'bien que + subjonctif'),
                ('Therefore / consequently', 'par conséquent', 'consequence'),
                ('Since you are here', 'puisque tu es là', 'known cause'),
            ],
            'fr': [
                ('Cause positive', 'grâce à ton aide', 'grâce à + nom'),
                ('Cause négative', 'à cause de la pluie', 'à cause de + nom'),
                ('Concession + nom', 'malgré le froid', 'malgré'),
                ('Concession + subjonctif', 'bien qu’il soit fatigué', 'bien que'),
                ('Conséquence formelle', 'par conséquent', 'conséquence'),
                ('Cause évidente', 'puisque tu es là', 'puisque'),
            ],
        },
        'questions': [
            (
                {'ru': 'Какую связку выбрать для ПОЗИТИВНОЙ причины: «___ son travail, il a réussi»?', 'uk': 'Яку зв’язку обрати для ПОЗИТИВНОЇ причини: «___ son travail, il a réussi»?', 'en': 'Choose the connector for a POSITIVE cause: “___ son travail, il a réussi”?', 'fr': 'Choisissez le connecteur pour une cause POSITIVE : « ___ son travail, il a réussi. »'},
                [('Grâce à', True), ('À cause de', False), ('Malgré', False), ('Bien que', False)],
            ),
            (
                {'ru': 'Какую связку выбрать для НЕГАТИВНОЙ причины: «___ la grève, le train est annulé»?', 'uk': 'Яку зв’язку обрати для НЕГАТИВНОЇ причини: «___ la grève, le train est annulé»?', 'en': 'Choose the connector for a NEGATIVE cause: “___ la grève, le train est annulé”?', 'fr': 'Choisissez le connecteur pour une cause NÉGATIVE : « ___ la grève, le train est annulé. »'},
                [('À cause de', True), ('Grâce à', False), ('Par conséquent', False), ('Pour que', False)],
            ),
            (
                {'ru': 'Что ставится перед существительным в значении «несмотря на»: «___ la fatigue, il travaille»?', 'uk': 'Що ставиться перед іменником у значенні «попри»: «___ la fatigue, il travaille»?', 'en': 'Which word means “despite” before a noun: “___ la fatigue, il travaille”?', 'fr': 'Quel mot signifie « despite » devant un nom : « ___ la fatigue, il travaille » ?'},
                [('Malgré', True), ('Bien que', False), ('Donc', False), ('Puisque', False)],
            ),
            (
                {'ru': 'Какое наклонение требуется после «bien que»?', 'uk': 'Який спосіб дієслова потрібен після «bien que»?', 'en': 'Which mood is required after “bien que”?', 'fr': 'Quel mode emploie-t-on après « bien que » ?'},
                [('Le Subjonctif (bien qu’il soit)', True), ('Le Futur Simple', False), ('L’Impératif', False), ('L’Infinitif', False)],
            ),
            (
                {'ru': 'Какая связка выражает СЛЕДСТВИЕ («следовательно»)?', 'uk': 'Яка зв’язка виражає НАСЛІДОК («отже»)?', 'en': 'Which connector expresses CONSEQUENCE (“therefore”)?', 'fr': 'Quel connecteur exprime la CONSÉQUENCE ?'},
                [('par conséquent', True), ('malgré', False), ('à cause de', False), ('bien que', False)],
            ),
            (
                {'ru': 'Какая фраза грамматически верна?', 'uk': 'Яка фраза граматично правильна?', 'en': 'Which sentence is grammatically correct?', 'fr': 'Quelle phrase est grammaticalement correcte ?'},
                [('Bien qu’il soit tard, nous continuons.', True), ('Malgré qu’il est tard, nous continuons.', False), ('À cause de son succès, je suis heureux.', False), ('Grâce à l’accident, il est blessé.', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-subjonctif-doute',
        'order': 100,
        'title': {
            'ru': '🎭 Subjonctif в эмоциях, сомнениях и времени (Avant que, Je doute que)',
            'uk': '🎭 Subjonctif в емоціях, сумнівах і часі (Avant que, Je doute que)',
            'en': '🎭 Subjunctive with Emotions, Doubt & Time (Avant que, Je doute que)',
            'fr': '🎭 Le Subjonctif : émotions, doute et conjonctions',
        },
        'intro': {
            'ru': (
                '<h2>Когда Subjonctif обязателен на уровне B1</h2>'
                '<ul>'
                '<li><strong>Эмоции и оценки:</strong> <em>Je suis content que tu <strong>viennes</strong>. C’est dommage qu’il <strong>fasse</strong> froid.</em></li>'
                '<li><strong>Сомнение и отрицание мнения:</strong> <em>Je doute qu’il <strong>puisse</strong> venir. Je ne pense pas qu’elle <strong>soit</strong> là.</em></li>'
                '<li><strong>Внимание! Уверенность = Indicatif:</strong> <em>Je pense qu’elle <strong>est</strong> là. Je suis sûr qu’il <strong>vient</strong>.</em></li>'
                '<li><strong>Ключевые союзы с Subjonctif:</strong> <code>avant que</code> (прежде чем), <code>pour que / afin que</code> (чтобы), <code>bien que</code> (хотя), <code>jusqu’à ce que</code> (до тех пор пока).</li>'
                '<li><strong>Важно:</strong> <code>après que</code> используется с <strong>Indicatif</strong>!</li>'
                '</ul>'
            ),
            'uk': (
                '<h2>Коли Subjonctif обов’язковий на рівні B1</h2>'
                '<ul>'
                '<li><strong>Емоції та оцінки:</strong> <em>Je suis content que tu <strong>viennes</strong>. C’est dommage qu’il <strong>fasse</strong> froid.</em></li>'
                '<li><strong>Сумнів і заперечення думки:</strong> <em>Je doute qu’il <strong>puisse</strong> venir. Je ne pense pas qu’elle <strong>soit</strong> là.</em></li>'
                '<li><strong>Увага! Впевненість = Indicatif:</strong> <em>Je pense qu’elle <strong>est</strong> là.</em></li>'
                '<li><strong>Ключові сполучники з Subjonctif:</strong> <code>avant que</code>, <code>pour que / afin que</code>, <code>bien que</code>, <code>jusqu’à ce que</code>.</li>'
                '</ul>'
            ),
            'en': (
                '<h2>When the Subjunctive Is Required at B1</h2>'
                '<ul>'
                '<li><strong>Emotions & judgments:</strong> <em>Je suis content que tu <strong>viennes</strong>. C’est dommage qu’il <strong>fasse</strong> froid.</em></li>'
                '<li><strong>Doubt & negated opinion:</strong> <em>Je doute qu’il <strong>puisse</strong> venir. Je ne pense pas qu’elle <strong>soit</strong> là.</em></li>'
                '<li><strong>Certainty uses Indicatif:</strong> <em>Je pense qu’elle <strong>est</strong> là. Je suis sûr qu’il <strong>vient</strong>.</em></li>'
                '<li><strong>Key conjunctions + Subjonctif:</strong> <code>avant que</code>, <code>pour que / afin que</code>, <code>bien que</code>, <code>jusqu’à ce que</code>.</li>'
                '</ul>'
            ),
            'fr': (
                '<h2>Emplois essentiels du subjonctif (B1)</h2>'
                '<ul>'
                '<li><strong>Émotions et jugements :</strong> <em>Je suis content que tu <strong>viennes</strong>. C’est dommage qu’il <strong>fasse</strong> froid.</em></li>'
                '<li><strong>Doute et opinion négative :</strong> <em>Je doute qu’il <strong>puisse</strong> venir. Je ne pense pas qu’elle <strong>soit</strong> là.</em></li>'
                '<li><strong>Certitude = indicatif :</strong> <em>Je pense qu’elle <strong>est</strong> là. Je suis sûr qu’il <strong>vient</strong>.</em></li>'
                '<li><strong>Conjonctions + subjonctif :</strong> <code>avant que</code>, <code>pour que / afin que</code>, <code>bien que</code>, <code>jusqu’à ce que</code>.</li>'
                '</ul>'
            ),
        },
        'cards': {
            'ru': [
                ('Я рад, что ты придёшь', 'Je suis content que tu viennes', 'эмоция + subjonctif'),
                ('Я сомневаюсь, что он сможет', 'Je doute qu’il puisse', 'сомнение + subjonctif'),
                ('Я не думаю, что она здесь', 'Je ne pense pas qu’elle soit là', 'отрицание мнения'),
                ('Я думаю, что она здесь', 'Je pense qu’elle est là', 'уверенность = indicatif'),
                ('Прежде чем ты уйдёшь', 'avant que tu partes', 'avant que + subjonctif'),
                ('Чтобы вы поняли', 'pour que vous compreniez', 'цель + subjonctif'),
            ],
            'uk': [
                ('Я радий, що ти прийдеш', 'Je suis content que tu viennes', 'емоція + subjonctif'),
                ('Я сумніваюся, що він зможе', 'Je doute qu’il puisse', 'сумнів + subjonctif'),
                ('Я не думаю, що вона тут', 'Je ne pense pas qu’elle soit là', 'заперечення думки'),
                ('Я думаю, що вона тут', 'Je pense qu’elle est là', 'впевненість = indicatif'),
                ('Перш ніж ти підеш', 'avant que tu partes', 'avant que + subjonctif'),
                ('Щоб ви зрозуміли', 'pour que vous compreniez', 'мета + subjonctif'),
            ],
            'en': [
                ('I am glad you are coming', 'Je suis content que tu viennes', 'emotion + subjonctif'),
                ('I doubt he can', 'Je doute qu’il puisse', 'doubt + subjonctif'),
                ('I don’t think she is here', 'Je ne pense pas qu’elle soit là', 'negated opinion'),
                ('I think she is here', 'Je pense qu’elle est là', 'belief = indicatif'),
                ('Before you leave', 'avant que tu partes', 'avant que + subjonctif'),
                ('So that you understand', 'pour que vous compreniez', 'purpose + subjonctif'),
            ],
            'fr': [
                ('Émotion (venir)', 'Je suis content que tu viennes', 'subjonctif'),
                ('Doute (pouvoir)', 'Je doute qu’il puisse', 'subjonctif'),
                ('Opinion négative', 'Je ne pense pas qu’elle soit là', 'subjonctif'),
                ('Opinion affirmative', 'Je pense qu’elle est là', 'indicatif'),
                ('Antériorité (avant que)', 'avant que tu partes', 'subjonctif'),
                ('But (pour que)', 'pour que vous compreniez', 'subjonctif'),
            ],
        },
        'questions': [
            (
                {'ru': 'Выберите правильную форму: «Je doute qu’il ___ venir.» (pouvoir)', 'uk': 'Оберіть правильну форму: «Je doute qu’il ___ venir.»', 'en': 'Choose the right form: “Je doute qu’il ___ venir.”', 'fr': 'Complétez : « Je doute qu’il ___ venir. »'},
                [('puisse', True), ('peut', False), ('pourra', False), ('pouvait', False)],
            ),
            (
                {'ru': 'Выберите правильную форму: «Je pense qu’elle ___ prête.» (уверенность)', 'uk': 'Оберіть правильну форму: «Je pense qu’elle ___ prête.»', 'en': 'Choose the right form: “Je pense qu’elle ___ prête.” (affirmative opinion)', 'fr': 'Complétez : « Je pense qu’elle ___ prête. »'},
                [('est', True), ('soit', False), ('fût', False), ('être', False)],
            ),
            (
                {'ru': 'Выберите правильную форму: «Je ne pense pas qu’elle ___ là.»', 'uk': 'Оберіть правильну форму: «Je ne pense pas qu’elle ___ là.»', 'en': 'Choose the right form: “Je ne pense pas qu’elle ___ là.”', 'fr': 'Complétez : « Je ne pense pas qu’elle ___ là. »'},
                [('soit', True), ('est', False), ('sera', False), ('était', False)],
            ),
            (
                {'ru': 'Дополните: «Appelle-moi ___ tu partes.» (прежде чем)', 'uk': 'Доповніть: «Appelle-moi ___ tu partes.»', 'en': 'Complete: “Appelle-moi ___ tu partes.” (before)', 'fr': 'Complétez : « Appelle-moi ___ tu partes. »'},
                [('avant que', True), ('après que', False), ('parce que', False), ('pendant que', False)],
            ),
            (
                {'ru': 'Дополните: «Je suis ravi que tu ___ avec nous.» (venir)', 'uk': 'Доповніть: «Je suis ravi que tu ___ avec nous.»', 'en': 'Complete: “Je suis ravi que tu ___ avec nous.”', 'fr': 'Complétez : « Je suis ravi que tu ___ avec nous. »'},
                [('viennes', True), ('viens', False), ('viendras', False), ('venais', False)],
            ),
            (
                {'ru': 'Какой союз требует Subjonctif для выражения ЦЕЛИ («чтобы»)?', 'uk': 'Який сполучник вимагає Subjonctif для вираження МЕТИ («щоб»)?', 'en': 'Which conjunction takes Subjonctif to express PURPOSE (“so that”)?', 'fr': 'Quelle conjonction exprime le BUT avec le subjonctif ?'},
                [('pour que / afin que', True), ('parce que', False), ('puisque', False), ('donc', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-argumentation-delf',
        'order': 101,
        'title': {
            'ru': '📝 Аргументация, эссе и структура DELF B1',
            'uk': '📝 Аргументація, есе та структура DELF B1',
            'en': '📝 Argumentation, Essays & DELF B1 Structure',
            'fr': '📝 Argumenter, rédiger un essai et réussir le DELF B1',
        },
        'intro': {
            'ru': (
                '<h2>Как построить убедительное эссе и речь на DELF B1</h2>'
                '<p>На экзамене DELF B1 нужно написать связный текст (160–180 слов) и выступить с монологом (3–4 минуты), выражая и аргументируя своё мнение.</p>'
                '<h3>4 шага идеальной структуры:</h3>'
                '<ol>'
                '<li><strong>Введение:</strong> <em>De nos jours, la question de... suscite de nombreux débats.</em></li>'
                '<li><strong>Аргумент 1 (за):</strong> <em>Tout d’abord / En premier lieu... Par exemple...</em></li>'
                '<li><strong>Нюанс / контраргумент:</strong> <em>Cependant / Toutefois / En revanche, il faut reconnaître que...</em></li>'
                '<li><strong>Вывод и личное мнение:</strong> <em>En conclusion / Pour conclure, à mon avis...</em></li>'
                '</ol>'
            ),
            'uk': (
                '<h2>Як побудувати переконливе есе та промову на DELF B1</h2>'
                '<p>На іспиті DELF B1 потрібно написати зв’язний текст (160–180 слів) і виступити з монологом (3–4 хвилини), аргументуючи свою думку.</p>'
                '<h3>4 кроки ідеальної структури:</h3>'
                '<ol>'
                '<li><strong>Вступ:</strong> <em>De nos jours, la question de... suscite de nombreux débats.</em></li>'
                '<li><strong>Аргумент 1:</strong> <em>Tout d’abord / En premier lieu... Par exemple...</em></li>'
                '<li><strong>Контраргумент:</strong> <em>Cependant / Toutefois / En revanche...</em></li>'
                '<li><strong>Висновок:</strong> <em>En conclusion / Pour conclure, à mon avis...</em></li>'
                '</ol>'
            ),
            'en': (
                '<h2>How to Structure a Persuasive DELF B1 Essay & Speech</h2>'
                '<p>DELF B1 requires a structured text (160–180 words) and a 3–4 minute defended opinion.</p>'
                '<h3>4-Step Winning Structure:</h3>'
                '<ol>'
                '<li><strong>Introduction:</strong> <em>De nos jours, la question de... suscite de nombreux débats.</em></li>'
                '<li><strong>Argument 1:</strong> <em>Tout d’abord / En premier lieu... Par exemple...</em></li>'
                '<li><strong>Counterargument / Nuance:</strong> <em>Cependant / Toutefois / En revanche...</em></li>'
                '<li><strong>Conclusion:</strong> <em>En conclusion / Pour conclure, à mon avis...</em></li>'
                '</ol>'
            ),
            'fr': (
                '<h2>Structurer un essai argumentatif au DELF B1</h2>'
                '<p>Au DELF B1, la production écrite demande un texte structuré de 160 à 180 mots exprimant un point de vue argumenté.</p>'
                '<h3>Plan en 4 étapes :</h3>'
                '<ol>'
                '<li><strong>Introduction :</strong> <em>De nos jours, la question de... suscite de nombreux débats.</em></li>'
                '<li><strong>Premier argument :</strong> <em>Tout d’abord / En premier lieu... Par exemple...</em></li>'
                '<li><strong>Nuance / opposition :</strong> <em>Cependant / Toutefois / En revanche...</em></li>'
                '<li><strong>Conclusion :</strong> <em>En conclusion / Pour conclure, à mon avis...</em></li>'
                '</ol>'
            ),
        },
        'cards': {
            'ru': [
                ('Прежде всего / во-первых', 'Tout d’abord / En premier lieu', 'ввод 1-го аргумента'),
                ('Однако / тем не менее', 'Cependant / Toutefois', 'контраргумент'),
                ('Зато / напротив', 'En revanche', 'противопоставление'),
                ('Кроме того', 'De plus / Par ailleurs', 'добавление аргумента'),
                ('В заключение', 'En conclusion / Pour conclure', 'итог'),
                ('По моему мнению', 'À mon avis / Selon moi', 'личная позиция'),
            ],
            'uk': [
                ('Перш за все / по-перше', 'Tout d’abord / En premier lieu', '1-й аргумент'),
                ('Однак / проте', 'Cependant / Toutefois', 'контраргумент'),
                ('Натомість / навпаки', 'En revanche', 'протиставлення'),
                ('Крім того', 'De plus / Par ailleurs', 'додавання'),
                ('На завершення', 'En conclusion / Pour conclure', 'підсумок'),
                ('На мою думку', 'À mon avis / Selon moi', 'особиста позиція'),
            ],
            'en': [
                ('First of all', 'Tout d’abord / En premier lieu', 'first argument'),
                ('However / nevertheless', 'Cependant / Toutefois', 'contrast'),
                ('On the other hand', 'En revanche', 'opposition'),
                ('Moreover / furthermore', 'De plus / Par ailleurs', 'addition'),
                ('In conclusion', 'En conclusion / Pour conclure', 'closing'),
                ('In my opinion', 'À mon avis / Selon moi', 'stance'),
            ],
            'fr': [
                ('Introduire le 1er point', 'Tout d’abord / En premier lieu', 'ordre'),
                ('Nuancer', 'Cependant / Toutefois', 'opposition'),
                ('Opposer deux aspects', 'En revanche', 'contraste'),
                ('Ajouter une idée', 'De plus / Par ailleurs', 'addition'),
                ('Terminer l’essai', 'En conclusion / Pour conclure', 'conclusion'),
                ('Donner son opinion', 'À mon avis / Selon moi', 'point de vue'),
            ],
        },
        'questions': [
            (
                {'ru': 'Какой рекомендуемый объём письменного задания (Production écrite) на DELF B1?', 'uk': 'Який рекомендований обсяг письмового завдання на DELF B1?', 'en': 'What is the target word count for DELF B1 writing?', 'fr': 'Quelle est la longueur attendue en production écrite au DELF B1 ?'},
                [('160–180 слов / mots', True), ('40–50 слов / mots', False), ('500–600 слов / mots', False), ('20–30 слов / mots', False)],
            ),
            (
                {'ru': 'Какая связка лучше всего вводит КОНТРАРГУМЕНТ («однако»)?', 'uk': 'Яка зв’язка найкраще вводить КОНТРАРГУМЕНТ («однак»)?', 'en': 'Which connector best introduces a COUNTERARGUMENT (“however”)?', 'fr': 'Quel connecteur introduit le mieux une nuance ou opposition ?'},
                [('Cependant / Toutefois', True), ('Tout d’abord', False), ('En conclusion', False), ('Par exemple', False)],
            ),
            (
                {'ru': 'Как красиво добавить второй аргумент («кроме того»)?', 'uk': 'Як красиво додати другий аргумент («крім того»)?', 'en': 'How do you smoothly add a second argument (“moreover”)?', 'fr': 'Quel connecteur ajoute un nouvel argument ?'},
                [('De plus / Par ailleurs', True), ('En revanche', False), ('Pour conclure', False), ('Malgré', False)],
            ),
            (
                {'ru': 'Какая фраза подходит для ВВЕДЕНИЯ темы дебатов?', 'uk': 'Яка фраза підходить для ВСТУПУ до теми дебатів?', 'en': 'Which phrase works best to introduce a debate topic?', 'fr': 'Quelle formule convient pour introduire un sujet de débat ?'},
                [('De nos jours, cette question suscite de nombreux débats.', True), ('En conclusion, je suis d’accord.', False), ('Toutefois, il pleut.', False), ('Au revoir et merci.', False)],
            ),
            (
                {'ru': 'Как выразить личное мнение в эссе?', 'uk': 'Як висловити особисту думку в есе?', 'en': 'How do you express your personal opinion in an essay?', 'fr': 'Quelle expression introduit votre point de vue personnel ?'},
                [('À mon avis / Selon moi', True), ('Par exemple', False), ('Tout d’abord', False), ('Cependant', False)],
            ),
            (
                {'ru': 'Какая связка начинает ЗАКЛЮЧЕНИЕ?', 'uk': 'Яка зв’язка починає ВИСНОВОК?', 'en': 'Which connector begins the CONCLUSION?', 'fr': 'Quelle formule introduit la conclusion ?'},
                [('En conclusion / Pour conclure', True), ('En premier lieu', False), ('De plus', False), ('En revanche', False)],
            ),
        ],
    },
    {
        'slug': 'lesson-b1-formal-letters-be',
        'order': 102,
        'title': {
            'ru': '✉️ Деловая переписка и официальные обращения в Бельгии',
            'uk': '✉️ Ділове листування та офіційні звернення в Бельгії',
            'en': '✉️ Formal Emails & Official Letters in Belgium',
            'fr': '✉️ E-mails professionnels et lettres formelles en Belgique',
        },
        'intro': {
            'ru': (
                '<h2>Этикет официального письма на французском</h2>'
                '<p>Письмо в коммуну, владельцу квартиры (propriétaire), в Mutuelle или работодателю требует чёткой структуры:</p>'
                '<ul>'
                '<li><strong>Обращение:</strong> <em>Madame, Monsieur,</em> (если имя неизвестно) или <em>Cher Monsieur Dupont,</em></li>'
                '<li><strong>Тема (Objet):</strong> <em>Objet : Demande d’attestation / Réclamation facture n°...</em></li>'
                '<li><strong>Вежливая просьба:</strong> <em>Je me permets de vous contacter au sujet de... / Pourriez-vous me transmettre...</em></li>'
                '<li><strong>Вложение:</strong> <em>Veuillez trouver ci-joint...</em> (Пожалуйста, найдите во вложении...)</li>'
                '<li><strong>Закрытие:</strong> <em>Cordialement,</em> (для e-mail) или <em>Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.</em> (официальное письмо)</li>'
                '</ul>'
            ),
            'uk': (
                '<h2>Етикет офіційного листа французькою</h2>'
                '<p>Лист до комуни, власника житла, Mutuelle або роботодавця потребує чіткої структури:</p>'
                '<ul>'
                '<li><strong>Звернення:</strong> <em>Madame, Monsieur,</em></li>'
                '<li><strong>Тема (Objet):</strong> <em>Objet : Demande d’attestation...</em></li>'
                '<li><strong>Ввічливе прохання:</strong> <em>Je me permets de vous contacter au sujet de...</em></li>'
                '<li><strong>Вкладення:</strong> <em>Veuillez trouver ci-joint...</em></li>'
                '<li><strong>Завершення:</strong> <em>Cordialement,</em> або <em>Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.</em></li>'
                '</ul>'
            ),
            'en': (
                '<h2>Formal French Letter & Email Etiquette</h2>'
                '<p>Writing to a commune, landlord, Mutuelle, or employer follows a clear structure:</p>'
                '<ul>'
                '<li><strong>Greeting:</strong> <em>Madame, Monsieur,</em></li>'
                '<li><strong>Subject (Objet):</strong> <em>Objet : Demande d’attestation...</em></li>'
                '<li><strong>Polite opening:</strong> <em>Je me permets de vous contacter au sujet de...</em></li>'
                '<li><strong>Attachment:</strong> <em>Veuillez trouver ci-joint...</em></li>'
                '<li><strong>Closing:</strong> <em>Cordialement,</em> (email) or <em>Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.</em> (formal letter)</li>'
                '</ul>'
            ),
            'fr': (
                '<h2>Codes de la correspondance formelle</h2>'
                '<p>Écrire à une commune, un propriétaire, une mutuelle ou un employeur suit des règles précises :</p>'
                '<ul>'
                '<li><strong>Appel :</strong> <em>Madame, Monsieur,</em></li>'
                '<li><strong>Objet :</strong> <em>Objet : Demande d’attestation...</em></li>'
                '<li><strong>Formule d’introduction :</strong> <em>Je me permets de vous contacter au sujet de...</em></li>'
                '<li><strong>Pièce jointe :</strong> <em>Veuillez trouver ci-joint...</em></li>'
                '<li><strong>Prise de congé :</strong> <em>Cordialement,</em> ou <em>Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.</em></li>'
                '</ul>'
            ),
        },
        'cards': {
            'ru': [
                ('Уважаемые дамы и господа (если имя неизвестно)', 'Madame, Monsieur,', 'обращение'),
                ('Позволю себе обратиться к вам по поводу...', 'Je me permets de vous contacter au sujet de...', 'начало письма'),
                ('Направляю во вложении...', 'Veuillez trouver ci-joint...', 'вложение'),
                ('С уважением (в деловом e-mail)', 'Cordialement,', 'подпись e-mail'),
                ('Примите уверения в моём глубоком уважении', 'Veuillez agréer mes salutations distinguées.', 'официальное письмо'),
                ('Заранее благодарю за ответ', 'Je vous remercie d’avance pour votre retour.', 'вежливая концовка'),
            ],
            'uk': [
                ('Шановні пані та панове', 'Madame, Monsieur,', 'звернення'),
                ('Дозволю собі звернутися щодо...', 'Je me permets de vous contacter au sujet de...', 'початок листа'),
                ('Надсилаю у вкладенні...', 'Veuillez trouver ci-joint...', 'вкладення'),
                ('З повагою (діловий e-mail)', 'Cordialement,', 'підпис e-mail'),
                ('Прийміть запевнення в глибокій повазі', 'Veuillez agréer mes salutations distinguées.', 'офіційний лист'),
                ('Наперед дякую за відповідь', 'Je vous remercie d’avance pour votre retour.', 'ввічливе завершення'),
            ],
            'en': [
                ('Dear Sir or Madam', 'Madame, Monsieur,', 'salutation'),
                ('I am writing to you regarding...', 'Je me permets de vous contacter au sujet de...', 'opening'),
                ('Please find attached...', 'Veuillez trouver ci-joint...', 'attachment'),
                ('Kind regards (email)', 'Cordialement,', 'email closing'),
                ('Yours faithfully (formal letter)', 'Veuillez agréer mes salutations distinguées.', 'formal closing'),
                ('Thank you in advance for your reply', 'Je vous remercie d’avance pour votre retour.', 'polite closing'),
            ],
            'fr': [
                ('Destinataire inconnu', 'Madame, Monsieur,', 'formule d’appel'),
                ('Introduire sa demande', 'Je me permets de vous contacter au sujet de...', 'introduction'),
                ('Mentionner une pièce jointe', 'Veuillez trouver ci-joint...', 'pièce jointe'),
                ('Clôturer un e-mail pro', 'Cordialement,', 'formule courte'),
                ('Clôturer un courrier officiel', 'Veuillez agréer mes salutations distinguées.', 'formule longue'),
                ('Remercier par avance', 'Je vous remercie d’avance pour votre retour.', 'remerciement'),
            ],
        },
        'questions': [
            (
                {'ru': 'Как правильно обратиться в официальном письме, если вы не знаете имя получателя?', 'uk': 'Як правильно звернутися в офіційному листі, якщо ім’я невідоме?', 'en': 'How do you open a formal French letter when you don’t know the recipient’s name?', 'fr': 'Quelle formule d’appel utilise-t-on si l’on ne connaît pas le destinataire ?'},
                [('Madame, Monsieur,', True), ('Salut à tous,', False), ('Bonjour ami,', False), ('Cher inconnu,', False)],
            ),
            (
                {'ru': 'Как сказать «Пожалуйста, найдите во вложении...»?', 'uk': 'Як сказати «Будь ласка, знайдіть у вкладенні...»?', 'en': 'How do you say “Please find attached...” in a formal email?', 'fr': 'Quelle formule annonce une pièce jointe ?'},
                [('Veuillez trouver ci-joint...', True), ('Regardez en bas...', False), ('J’ai mis dedans...', False), ('Prenez ce fichier...', False)],
            ),
            (
                {'ru': 'Какая подпись является стандартом для делового e-mail?', 'uk': 'Який підпис є стандартом для ділового e-mail?', 'en': 'Which closing is standard for a professional French email?', 'fr': 'Quelle formule de politesse est standard à la fin d’un e-mail professionnel ?'},
                [('Cordialement,', True), ('Bisous,', False), ('À plus,', False), ('Ciao,', False)],
            ),
            (
                {'ru': 'Как вежливо начать обращение в письме («Позволю себе связаться с вами по поводу...»)?', 'uk': 'Як ввічливо почати звернення у листі?', 'en': 'How do you politely open an inquiry email?', 'fr': 'Quelle formule d’introduction est la plus professionnelle ?'},
                [('Je me permets de vous contacter au sujet de...', True), ('Je veux te parler de...', False), ('Dis-moi vite...', False), ('C’est urgent réponds...', False)],
            ),
            (
                {'ru': 'Как называется строка «Тема письма» во французской переписке?', 'uk': 'Як називається рядок «Тема листа» у французькому листуванні?', 'en': 'What is the “Subject” line called in French correspondence?', 'fr': 'Quel mot indique le sujet d’une lettre officielle ?'},
                [('Objet', True), ('Titre', False), ('Nom', False), ('Adresse', False)],
            ),
            (
                {'ru': 'Как сказать «Заранее благодарю за ваш ответ»?', 'uk': 'Як сказати «Наперед дякую за вашу відповідь»?', 'en': 'How do you say “Thank you in advance for your reply”?', 'fr': 'Comment remercier poliment avant la réponse ?'},
                [('Je vous remercie d’avance pour votre retour.', True), ('Merci pour hier.', False), ('Répondez maintenant.', False), ('De rien pour le message.', False)],
            ),
        ],
    },
]


def main():
    b1_topic = None
    for t in Topic.objects.all():
        if t.slug == 'b1':
            b1_topic = t
            break
    if not b1_topic:
        raise RuntimeError('B1 topic not found!')

    created_lessons = 0
    created_questions = 0
    for item in B1_LESSONS:
        content_by_lang = {
            lang: item['intro'][lang] + _build_cards_html(item['cards'][lang])
            for lang in ('ru', 'uk', 'en', 'fr')
        }
        lesson, created = Lesson.objects.update_or_create(
            data_lesson_id=item['slug'],
            defaults={
                'topic': b1_topic,
                'order': item['order'],
                'title': item['title']['ru'],
                'title_ru': item['title']['ru'],
                'title_uk': item['title']['uk'],
                'title_en': item['title']['en'],
                'title_fr': item['title']['fr'],
                'content_html': content_by_lang['ru'],
                'content_html_ru': content_by_lang['ru'],
                'content_html_uk': content_by_lang['uk'],
                'content_html_en': content_by_lang['en'],
                'content_html_fr': content_by_lang['fr'],
            },
        )
        if created:
            created_lessons += 1

        existing_qs = {
            (q.text_ru or q.text or '').strip().lower()
            for q in lesson.questions.all()
        }
        next_order = lesson.questions.count() + 1
        for q_dict, choices in item['questions']:
            if q_dict['ru'].strip().lower() in existing_qs:
                continue
            q = Question.objects.create(
                lesson=lesson,
                text=q_dict['ru'],
                text_ru=q_dict['ru'],
                text_uk=q_dict['uk'],
                text_en=q_dict['en'],
                text_fr=q_dict['fr'],
                order=next_order,
            )
            for ch_val, is_corr in choices:
                Choice.objects.create(
                    question=q,
                    text=ch_val,
                    text_ru=ch_val,
                    text_uk=ch_val,
                    text_en=ch_val,
                    text_fr=ch_val,
                    is_correct=is_corr,
                )
            created_questions += 1
            next_order += 1

    print(f'B1 expansion complete: +{created_lessons} lessons, +{created_questions} questions.')
    print(f'Total lessons: {Lesson.objects.count()}, Total questions: {Question.objects.count()}')


if __name__ == '__main__':
    main()
