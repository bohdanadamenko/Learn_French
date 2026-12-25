"""
Script to add Pack 1 of missing CEFR A1 critical grammar lessons (5 lessons)
with full multilingual content (UK, RU, EN, FR), interactive flip-cards, and quizzes:
  1. lesson-articles-basic   (Topic 2: Basic Grammar)   - Articles définis et indéfinis
  2. lesson-cest-il-y-a      (Topic 2: Basic Grammar)   - C'est / Il est & Il y a
  3. lesson-pronouns-toniques (Topic 2: Basic Grammar)  - Pronoms toniques (moi, toi, lui...)
  4. lesson-question-words   (Topic 3: Verbs & Questions) - Mots interrogatifs (qui, que, où, quel...)
  5. lesson-imperatif        (Topic 3: Verbs & Questions) - L'Impératif
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learn_french.settings")
django.setup()

from apps.lessons.models import Topic, Lesson
from apps.quizzes.models import Question, Choice


def make_flip_cards(cards, heading, subtitle, hint):
    items = []
    for front, back_fr, back_note in cards:
        items.append(
            f"""
        <div class="flip-card">
            <div class="flip-card-inner">
                <div class="flip-card-front">
                    <strong style="font-size:1.15rem; color:var(--accent-blue);">{front}</strong>
                    <span class="flip-hint">{hint}</span>
                </div>
                <div class="flip-card-back">
                    <strong style="font-size:1.05rem;">{back_fr}</strong>
                    <span style="font-size:0.82rem; margin-top:4px;">{back_note}</span>
                </div>
            </div>
        </div>"""
        )
    return f"""
    <h3>🃏 {heading}</h3>
    <p>{subtitle}</p>
    <div class="flip-grid">
        {"".join(items)}
    </div>
    """


def seed_a1_grammar_pack():
    t_grammar = Topic.objects.filter(id=2).first() or Topic.objects.filter(order=2).first()
    t_verbs = Topic.objects.filter(id=3).first() or Topic.objects.filter(order=3).first()

    if not t_grammar or not t_verbs:
        raise RuntimeError("Required topics (Topic 2 Grammar / Topic 3 Verbs) not found in DB.")

    # =========================================================================
    # 1. DEFINITE & INDEFINITE ARTICLES (UN, UNE, DES / LE, LA, L', LES)
    # =========================================================================
    l1_cards_ru = make_flip_cards(
        [
            ("Какой-то кофе / Один кофе", "Un café", "[эн кафе] — мужской род, неопр."),
            ("Какая-то машина / Одна машина", "Une voiture", "[юн вуатюр] — женский род, неопр."),
            ("Друзья (какие-то / несколько)", "Des amis", "[дез-ами] — мн. ч., неопр."),
            ("Этот (конкретный) поезд", "Le train", "[лё трэн] — мужской род, опр."),
            ("Отель (перед гласной / немой h)", "L'hôtel", "[лотель] — элизия l'"),
            ("У меня нет машины (отрицание!)", "Je n'ai pas de voiture", "[жё нэ па дё вуатюр] — pas de!"),
        ],
        "Карточки для запоминания: Артикли",
        "Нажмите на карточку, чтобы проверить правильный артикль:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("Якась кава / Одна кава", "Un café", "[ен кафе] — чол. рід, неозн."),
            ("Якась машина / Одна машина", "Une voiture", "[юн вуатюр] — жін. рід, неозн."),
            ("Друзі (кілька друзів)", "Des amis", "[дез-амі] — множина, неозн."),
            ("Цей (конкретний) поїзд", "Le train", "[льо трен] — чол. рід, озн."),
            ("Готель (перед голосною / німою h)", "L'hôtel", "[лотель] — елізія l'"),
            ("У мене немає машини (заперечення!)", "Je n'ai pas de voiture", "[жьо не па дьо вуатюр] — pas de!"),
        ],
        "Картки для запам'ятовування: Артиклі",
        "Натисніть на картку, щоб перевірити правильний артикль:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("A coffee", "Un café", "[œ̃ kafe] — masculine indefinite"),
            ("A car", "Une voiture", "[yn vwatyʁ] — feminine indefinite"),
            ("Some friends", "Des amis", "[dezami] — plural indefinite"),
            ("The train", "Le train", "[lə tʁɛ̃] — masculine definite"),
            ("The hotel (before vowel / silent h)", "L'hôtel", "[lotɛl] — elision l'"),
            ("I don't have a car (negation!)", "Je n'ai pas de voiture", "un/une/des → de after pas"),
        ],
        "Flashcards: Definite & Indefinite Articles",
        "Click a card to flip it and check the correct French article:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("☕ Un objet non précisé (masc.)", "Un café", "Article indéfini masculin"),
            ("🚗 Un objet non précisé (fém.)", "Une voiture", "Article indéfini féminin"),
            ("👥 Plusieurs personnes non précisées", "Des amis", "Article indéfini pluriel"),
            ("🚆 Un objet précis / connu (masc.)", "Le train", "Article défini masculin"),
            ("🏨 Devant une voyelle ou un h muet", "L'hôtel", "Élision : le/la → l'"),
            ("🚫 À la forme négative (avoir)", "Je n'ai pas de voiture", "un / une / des → de (ou d')"),
        ],
        "Cartes mémoire : Les articles",
        "Cliquez sur une carte pour réviser les articles de base :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 2. C'EST / IL EST & IL Y A
    # =========================================================================
    l2_cards_ru = make_flip_cards(
        [
            ("Это мой друг (представление)", "C'est mon ami", "[сэ мон-ами] — C'est + артикль/притяж."),
            ("Он бельгиец (национальность/профессия)", "Il est belge", "[иль э бэльж] — Il est + без артикля!"),
            ("Это вкусно! / Это здорово!", "C'est bon ! / C'est super !", "[сэ бон / сэ сюпэр] — общая оценка"),
            ("Это мои ключи (мн. число)", "Ce sont mes clés", "[сё сон мэ кле] — мн. ч. от C'est"),
            ("На улице есть булочная", "Il y a une boulangerie dans la rue", "[иль я юн буланжри] — наличие"),
            ("Здесь нет метро", "Il n'y a pas de métro ici", "[иль ня па дё мэтро иси] — отсутствие"),
        ],
        "Карточки для запоминания: C'est / Il est / Il y a",
        "Нажмите на карточку, чтобы проверить конструкцию:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Це мій друг (представлення)", "C'est mon ami", "[се мон-амі] — C'est + артикль/присв."),
            ("Він бельгієць (національність/професія)", "Il est belge", "[іль е бельж] — Il est + без артикля!"),
            ("Це смачно! / Це чудово!", "C'est bon ! / C'est super !", "[се бон / се сюпер] — загальна оцінка"),
            ("Це мої ключі (множина)", "Ce sont mes clés", "[сьо сон ме кле] — мн. від C'est"),
            ("На вулиці є пекарня", "Il y a une boulangerie dans la rue", "[іль я юн буланжрі] — наявність"),
            ("Тут немає метро", "Il n'y a pas de métro ici", "[іль ня па дьо метро ісі] — відсутність"),
        ],
        "Картки для запам'ятовування: C'est / Il est / Il y a",
        "Натисніть на картку, щоб перевірити конструкцію:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("This is my friend (identifying)", "C'est mon ami", "C'est + determiner + noun"),
            ("He is Belgian (nationality/job)", "Il est belge", "Il est + adjective/job (no article)"),
            ("It's good! / It's great!", "C'est bon ! / C'est super !", "General comment (masc. adj.)"),
            ("These are my keys (plural)", "Ce sont mes clés", "Plural form of C'est"),
            ("There is a bakery on the street", "Il y a une boulangerie dans la rue", "Existence / presence"),
            ("There is no metro here", "Il n'y a pas de métro ici", "Negative existence (pas de)"),
        ],
        "Flashcards: C'est / Il est & Il y a",
        "Click a card to flip it and check the French structure:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("👉 Identifier une personne (+ déterminant)", "C'est mon ami", "C'est + un/le/mon + nom"),
            ("💼 Dire la profession ou la nationalité", "Il est belge / Elle est médecin", "Il/Elle est + sans article"),
            ("⭐ Donner un avis général", "C'est bon ! / C'est facile !", "Toujours au masculin singulier"),
            ("🔑 Identifier plusieurs choses", "Ce sont mes clés", "Forme plurielle de « C'est »"),
            ("📍 Indiquer la présence de quelque chose", "Il y a une boulangerie", "Invariable (singulier ou pluriel)"),
            ("🚫 Indiquer l'absence", "Il n'y a pas de métro", "Ne... pas + de / d'"),
        ],
        "Cartes mémoire : C'est / Il est et Il y a",
        "Cliquez sur une carte pour réviser ces constructions essentielles :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 3. STRESSED PRONOUNS (PRONOMS TONIQUES: MOI, TOI, LUI, ELLE...)
    # =========================================================================
    l3_cards_ru = make_flip_cards(
        [
            ("А ты? / У тебя всё хорошо?", "Et toi ?", "[э туа] — ударная форма от tu"),
            ("У меня дома", "Chez moi", "[шэ муа] — после предлога chez"),
            ("С ним", "Avec lui", "[авэк люи] — НЕ *avec il!"),
            ("Для неё", "Pour elle", "[пур эль] — после предлога pour"),
            ("С ними (муж. / смешанная группа)", "Avec eux", "[авэк ё] — НЕ *avec ils!"),
            ("Я тоже! / Я тоже нет!", "Moi aussi ! / Moi non plus !", "[муа оси / муа нон плю]"),
        ],
        "Карточки для запоминания: Ударные местоимения",
        "Нажмите на карточку, чтобы проверить ударную форму:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("А ти? / У тебе як?", "Et toi ?", "[е туа] — наголошена форма від tu"),
            ("У мене вдома", "Chez moi", "[ше муа] — після прийменника chez"),
            ("З ним", "Avec lui", "[авек люї] — НЕ *avec il!"),
            ("Для неї", "Pour elle", "[пур ель] — після прийменника pour"),
            ("З ними (чол. / змішана група)", "Avec eux", "[авек йо] — НЕ *avec ils!"),
            ("Я теж! / Я теж ні!", "Moi aussi ! / Moi non plus !", "[муа осі / муа нон плю]"),
        ],
        "Картки для запам'ятовування: Наголошені займенники",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("And you? (informal)", "Et toi ?", "Stressed form of tu"),
            ("At my place", "Chez moi", "After preposition chez"),
            ("With him", "Avec lui", "Never *avec il!"),
            ("For her", "Pour elle", "After preposition pour"),
            ("With them (masc. / mixed)", "Avec eux", "Never *avec ils!"),
            ("Me too! / Me neither!", "Moi aussi ! / Moi non plus !", "Short emphatic answers"),
        ],
        "Flashcards: Stressed Pronouns",
        "Click a card to flip it and check the stressed pronoun:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("🗣️ Renvoyer une question (tu)", "Et toi ?", "Pronom tonique correspondant à « tu »"),
            ("🏠 À la maison de « je »", "Chez moi", "Après la préposition « chez »"),
            ("🤝 Accompagné de « il »", "Avec lui", "Après une préposition : lui"),
            ("🎁 Destiné à « elle »", "Pour elle", "Après la préposition « pour »"),
            ("👥 Accompagné de « ils »", "Avec eux", "Pluriel masculin : eux"),
            ("✅ Exprimer son accord", "Moi aussi ! / Moi non plus !", "Réponse courte après « moi »"),
        ],
        "Cartes mémoire : Les pronoms toniques",
        "Cliquez sur une carte pour réviser les pronoms toniques :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 4. QUESTION WORDS (MOTS INTERROGATIFS)
    # =========================================================================
    l4_cards_ru = make_flip_cards(
        [
            ("Где ты живёшь?", "Où habites-tu ? / Tu habites où ?", "[у абит-тю] — Où = Где / Куда"),
            ("Когда ты приезжаешь?", "Quand arrives-tu ?", "[кан арив-тю] — Quand = Когда"),
            ("Почему ты учишь французский?", "Pourquoi étudies-tu le français ?", "[пуркуа] — Почему (ответ: Parce que)"),
            ("Сколько это стоит?", "Combien ça coûte ?", "[комбьен са кут] — Combien = Сколько"),
            ("Какой сегодня день? (муж. р.)", "Quel jour sommes-nous ?", "[кель жур] — Quel (муж. ед.)"),
            ("Который час? (жен. р.)", "Quelle heure est-il ?", "[кель ёр] — Quelle (жен. ед.)"),
        ],
        "Карточки для запоминания: Вопросительные слова",
        "Нажмите на карточку, чтобы проверить вопрос:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Де ти живеш?", "Où habites-tu ? / Tu habites où ?", "[у абіт-тю] — Où = Де / Куди"),
            ("Коли ти приїжджаєш?", "Quand arrives-tu ?", "[кан арів-тю] — Quand = Коли"),
            ("Чому ти вчиш французьку?", "Pourquoi étudies-tu le français ?", "[пуркуа] — Чому (відповідь: Parce que)"),
            ("Скільки це коштує?", "Combien ça coûte ?", "[комб'єн са кут] — Combien = Скільки"),
            ("Який сьогодні день? (чол. р.)", "Quel jour sommes-nous ?", "[кель жур] — Quel (чол. одн.)"),
            ("Котра година? (жін. р.)", "Quelle heure est-il ?", "[кель ор] — Quelle (жін. одн.)"),
        ],
        "Картки для запам'ятовування: Питальні слова",
        "Натисніть на картку, щоб перевірити запитання:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("Where do you live?", "Où habites-tu ? / Tu habites où ?", "Où = Where"),
            ("When do you arrive?", "Quand arrives-tu ?", "Quand = When"),
            ("Why are you learning French?", "Pourquoi étudies-tu le français ?", "Pourquoi = Why (Answer: Parce que)"),
            ("How much does it cost?", "Combien ça coûte ?", "Combien = How much / How many"),
            ("What day is it? (masc. sg.)", "Quel jour sommes-nous ?", "Quel agrees with 'jour' (masc.)"),
            ("What time is it? (fem. sg.)", "Quelle heure est-il ?", "Quelle agrees with 'heure' (fem.)"),
        ],
        "Flashcards: Question Words",
        "Click a card to flip it and practice asking questions:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("📍 Demander un lieu", "Où habites-tu ?", "Où = le lieu"),
            ("📅 Demander un moment", "Quand arrives-tu ?", "Quand = le temps"),
            ("💡 Demander la cause", "Pourquoi ?", "Réponse : Parce que..."),
            ("💶 Demander un prix ou une quantité", "Combien ça coûte ?", "Combien (de) = la quantité"),
            ("📆 Devant un nom masculin singulier", "Quel jour sommes-nous ?", "Quel (m.s.) / Quels (m.p.)"),
            ("⏰ Devant un nom féminin singulier", "Quelle heure est-il ?", "Quelle (f.s.) / Quelles (f.p.)"),
        ],
        "Cartes mémoire : Les mots interrogatifs",
        "Cliquez sur une carte pour réviser les mots interrogatifs :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 5. IMPERATIVE MOOD (L'IMPÉRATIF)
    # =========================================================================
    l5_cards_ru = make_flip_cards(
        [
            ("Слушай! (на «ты», без -s!)", "Écoute !", "[экут] — глагол -ER теряет -s!"),
            ("Пойдём! / Поехали!", "Allons-y !", "[алонз-и] — форма «мы» (nous)"),
            ("Поверните налево! (на «вы»)", "Tournez à gauche !", "[турнэ а гош] — форма «вы» (vous)"),
            ("Не волнуйся!", "Ne t'inquiète pas !", "[нё тэнкьэт па] — отрицание"),
            ("Будь осторожен! (исключение être)", "Sois prudent !", "[суа прюдан] — être: sois/soyons/soyez"),
            ("Не бойся! (исключение avoir)", "N'aie pas peur !", "[нэ па пёр] — avoir: aie/ayons/ayez"),
        ],
        "Карточки для запоминания: Повелительное наклонение",
        "Нажмите на карточку, чтобы проверить форму Impératif:",
        "Нажмите для перевода",
    )
    l5_cards_uk = make_flip_cards(
        [
            ("Слухай! (на «ти», без -s!)", "Écoute !", "[екут] — дієслово -ER втрачає -s!"),
            ("Ходімо! / Поїхали!", "Allons-y !", "[алонз-і] — форма «ми» (nous)"),
            ("Поверніть ліворуч! (на «ви»)", "Tournez à gauche !", "[турне а гош] — форма «ви» (vous)"),
            ("Не хвилюйся!", "Ne t'inquiète pas !", "[ньо тенкет па] — заперечення"),
            ("Будь обережний! (виняток être)", "Sois prudent !", "[суа прюдан] — être: sois/soyons/soyez"),
            ("Не бійся! (виняток avoir)", "N'aie pas peur !", "[не па пьор] — avoir: aie/ayons/ayez"),
        ],
        "Картки для запам'ятовування: Наказовий спосіб",
        "Натисніть на картку, щоб перевірити форму Impératif:",
        "Натисніть для перекладу",
    )
    l5_cards_en = make_flip_cards(
        [
            ("Listen! (tu — no -s!)", "Écoute !", "-ER verbs drop the final -s in tu"),
            ("Let's go!", "Allons-y !", "Nous form (suggestion)"),
            ("Turn left! (vous)", "Tournez à gauche !", "Vous form (polite / plural)"),
            ("Don't worry!", "Ne t'inquiète pas !", "Negative reflexive imperative"),
            ("Be careful! (irregular être)", "Sois prudent !", "être: sois / soyons / soyez"),
            ("Don't be afraid! (irregular avoir)", "N'aie pas peur !", "avoir: aie / ayons / ayez"),
        ],
        "Flashcards: The Imperative (L'Impératif)",
        "Click a card to flip it and check the imperative form:",
        "Click to flip",
    )
    l5_cards_fr = make_flip_cards(
        [
            ("👂 Verbe en -ER avec « tu » (sans -s !)", "Écoute ! / Parle !", "Pas de « s » final pour les verbes en -ER"),
            ("🚶 Proposer une action ensemble (nous)", "Allons-y !", "Forme « nous » sans pronom sujet"),
            ("🗺️ Donner un itinéraire poli (vous)", "Tournez à gauche !", "Forme « vous »"),
            ("😌 Rassurer un ami (forme négative)", "Ne t'inquiète pas !", "Ne + pronom + verbe + pas"),
            ("⚠️ Impératif irrégulier de ÊTRE", "Sois prudent ! / Soyez patient !", "sois, soyons, soyez"),
            ("💪 Impératif irrégulier de AVOIR", "N'aie pas peur ! / Ayez confiance !", "aie, ayons, ayez"),
        ],
        "Cartes mémoire : L'Impératif",
        "Cliquez sur une carte pour réviser les formes de l'impératif :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # LESSON 1: DEFINITE & INDEFINITE ARTICLES
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 3,
            "data_lesson_id": "lesson-articles-basic",
            "title_uk": "🏷️ Означені та неозначені артиклі (Un, Une, Des / Le, La, Les)",
            "title_ru": "🏷️ Определённые и неопределённые артикли (Un, Une, Des / Le, La, Les)",
            "title_en": "🏷️ Definite & Indefinite Articles (Un, Une, Des / Le, La, Les)",
            "title_fr": "🏷️ Les articles définis et indéfinis (Un, Une, Des / Le, La, Les)",
            "content_html_ru": f"""
            <h2>Артикли — обязательный спутник каждого существительного</h2>
            <p>Во французском языке существительные почти никогда не употребляются сами по себе. Перед ними ставится <strong>артикль</strong>, который сразу показывает <strong>род</strong> (мужской/женский) и <strong>число</strong> (единственное/множественное).</p>

            <h3>1. 📊 Сводная таблица артиклей</h3>
            <div class="conjugation-grid">
                <div><strong>Неопределённые (какой-то / один)</strong><br><em>un</em> (муж. р.) — <strong>un café</strong><br><em>une</em> (жен. р.) — <strong>une table</strong><br><em>des</em> (мн. ч.) — <strong>des amis</strong></div>
                <div><strong>Определённые (этот / конкретный / вообще)</strong><br><em>le</em> (муж. р.) — <strong>le train</strong><br><em>la</em> (жен. р.) — <strong>la gare</strong><br><em>l'</em> (гласная / h) — <strong>l'hôtel</strong><br><em>les</em> (мн. ч.) — <strong>les enfants</strong></div>
            </div>

            <h3>2. 🧭 Когда выбрать UN/UNE/DES, а когда LE/LA/LES?</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Главное различие</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Неопределённый (un, une, des):</strong> упоминаем предмет <strong>впервые</strong>, один из многих, неизвестно какой именно.<br><em>J'ai <strong>un</strong> chat.</em> (У меня есть [какой-то] кот.)</li>
                        <li><strong>Определённый (le, la, l', les):</strong> предмет <strong>уже известен</strong>, единственный в своём роде, или речь о предпочтениях с глаголами <em>aimer, adorer, préférer, détester</em>.<br><em><strong>Le</strong> chat est noir.</em> (Этот кот чёрный.)<br><em>J'aime <strong>le</strong> chocolat belge !</em> (Я люблю бельгийский шоколад!)</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Золотое правило отрицания: UN / UNE / DES ➔ DE (D')</div>
                <div class="callout-content">
                    <p>В отрицательных фразах (кроме глагола <strong>être</strong>!) неопределённые артикли <em>un, une, des</em> превращаются в <strong>de</strong> (или <strong>d'</strong> перед гласной):</p>
                    <ul>
                        <li><em>J'ai <strong>une</strong> voiture.</em> ➔ <em>Je n'ai pas <strong>de</strong> voiture.</em></li>
                        <li><em>Il y a <strong>des</strong> amis.</em> ➔ <em>Il n'y a pas <strong>d'</strong>amis.</em></li>
                        <li>Но с <strong>être</strong> артикль сохраняется: <em>Ce n'est pas <strong>un</strong> problème.</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Элизия: Le / La ➔ L'</div>
                <div class="callout-content">
                    <p>Если слово начинается на гласную (<em>a, e, i, o, u, y</em>) или немую <strong>h</strong>, то <strong>le</strong> и <strong>la</strong> сокращаются до <strong>l'</strong>: <em>l'ami, l'école, l'hôtel, l'heure</em>.</p>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Артиклі — обов'язковий супутник кожного іменника</h2>
            <p>У французькій мові іменники майже ніколи не вживаються самі по собі. Перед ними ставиться <strong>артикль</strong>, який одразу показує <strong>рід</strong> (чоловічий/жіночий) та <strong>число</strong> (однина/множина).</p>

            <h3>1. 📊 Зведена таблиця артиклів</h3>
            <div class="conjugation-grid">
                <div><strong>Неозначені (якийсь / один)</strong><br><em>un</em> (чол. р.) — <strong>un café</strong><br><em>une</em> (жін. р.) — <strong>une table</strong><br><em>des</em> (мн.) — <strong>des amis</strong></div>
                <div><strong>Означені (цей / конкретний / взагалі)</strong><br><em>le</em> (чол. р.) — <strong>le train</strong><br><em>la</em> (жін. р.) — <strong>la gare</strong><br><em>l'</em> (голосна / h) — <strong>l'hôtel</strong><br><em>les</em> (мн.) — <strong>les enfants</strong></div>
            </div>

            <h3>2. 🧭 Коли обрати UN/UNE/DES, а коли LE/LA/LES?</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Головна різниця</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Неозначений (un, une, des):</strong> згадуємо предмет <strong>вперше</strong>, один із багатьох.<br><em>J'ai <strong>un</strong> chat.</em> (У мене є [якийсь] кіт.)</li>
                        <li><strong>Означений (le, la, l', les):</strong> предмет <strong>вже відомий</strong>, єдиний у своєму роді або йдеться про вподобання з дієсловами <em>aimer, adorer, préférer, détester</em>.<br><em><strong>Le</strong> chat est noir.</em> (Цей кіт чорний.)<br><em>J'aime <strong>le</strong> chocolat belge !</em> (Я люблю бельгійський шоколад!)</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Золоте правило заперечення: UN / UNE / DES ➔ DE (D')</div>
                <div class="callout-content">
                    <p>У заперечних реченнях (окрім дієслова <strong>être</strong>!) неозначені артиклі <em>un, une, des</em> змінюються на <strong>de</strong> (або <strong>d'</strong> перед голосною):</p>
                    <ul>
                        <li><em>J'ai <strong>une</strong> voiture.</em> ➔ <em>Je n'ai pas <strong>de</strong> voiture.</em></li>
                        <li><em>Il y a <strong>des</strong> amis.</em> ➔ <em>Il n'y a pas <strong>d'</strong>amis.</em></li>
                        <li>Але з <strong>être</strong> артикль зберігається: <em>Ce n'est pas <strong>un</strong> problème.</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Елізія: Le / La ➔ L'</div>
                <div class="callout-content">
                    <p>Якщо слово починається на голосну (<em>a, e, i, o, u, y</em>) або німу <strong>h</strong>, то <strong>le</strong> і <strong>la</strong> скорочуються до <strong>l'</strong>: <em>l'ami, l'école, l'hôtel, l'heure</em>.</p>
                </div>
            </div>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Articles — Essential Companions of Every French Noun</h2>
            <p>In French, nouns almost never stand alone. They are preceded by an <strong>article</strong> that immediately signals <strong>gender</strong> (masculine/feminine) and <strong>number</strong> (singular/plural).</p>

            <h3>1. 📊 Summary Table</h3>
            <div class="conjugation-grid">
                <div><strong>Indefinite (a / an / some)</strong><br><em>un</em> (masc.) — <strong>un café</strong><br><em>une</em> (fem.) — <strong>une table</strong><br><em>des</em> (plural) — <strong>des amis</strong></div>
                <div><strong>Definite (the / in general)</strong><br><em>le</em> (masc.) — <strong>le train</strong><br><em>la</em> (fem.) — <strong>la gare</strong><br><em>l'</em> (vowel / silent h) — <strong>l'hôtel</strong><br><em>les</em> (plural) — <strong>les enfants</strong></div>
            </div>

            <h3>2. 🧭 Indefinite vs. Definite</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Key Difference</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Indefinite (un, une, des):</strong> introducing something for the <strong>first time</strong> or one of many.<br><em>J'ai <strong>un</strong> chat.</em> (I have a cat.)</li>
                        <li><strong>Definite (le, la, l', les):</strong> something <strong>specific / already known</strong>, or general likes/dislikes with <em>aimer, adorer, préférer, détester</em>.<br><em><strong>Le</strong> chat est noir.</em> (The cat is black.)<br><em>J'aime <strong>le</strong> chocolat belge !</em> (I love Belgian chocolate!)</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Golden Rule of Negation: UN / UNE / DES ➔ DE (D')</div>
                <div class="callout-content">
                    <p>In negative sentences (except with <strong>être</strong>!), indefinite articles become <strong>de</strong> (or <strong>d'</strong> before a vowel):</p>
                    <ul>
                        <li><em>J'ai <strong>une</strong> voiture.</em> ➔ <em>Je n'ai pas <strong>de</strong> voiture.</em></li>
                        <li><em>Il y a <strong>des</strong> amis.</em> ➔ <em>Il n'y a pas <strong>d'</strong>amis.</em></li>
                        <li>With <strong>être</strong>, the article stays: <em>Ce n'est pas <strong>un</strong> problème.</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Elision: Le / La ➔ L'</div>
                <div class="callout-content">
                    <p>Before a vowel or silent <strong>h</strong>, both <strong>le</strong> and <strong>la</strong> contract to <strong>l'</strong>: <em>l'ami, l'école, l'hôtel, l'heure</em>.</p>
                </div>
            </div>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les articles définis et indéfinis</h2>
            <p>En français, presque tous les noms sont accompagnés d'un <strong>article</strong> qui indique le <strong>genre</strong> (masculin/féminin) et le <strong>nombre</strong> (singulier/pluriel).</p>

            <h3>1. 📊 Tableau récapitulatif</h3>
            <div class="conjugation-grid">
                <div><strong>Articles indéfinis</strong><br><em>un</em> (masc. sg.) — <strong>un café</strong><br><em>une</em> (fém. sg.) — <strong>une table</strong><br><em>des</em> (pluriel) — <strong>des amis</strong></div>
                <div><strong>Articles définis</strong><br><em>le</em> (masc. sg.) — <strong>le train</strong><br><em>la</em> (fém. sg.) — <strong>la gare</strong><br><em>l'</em> (voyelle / h muet) — <strong>l'hôtel</strong><br><em>les</em> (pluriel) — <strong>les enfants</strong></div>
            </div>

            <h3>2. 🧭 Quand utiliser l'un ou l'autre ?</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 La règle principale</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Article indéfini (un, une, des) :</strong> on présente une chose ou une personne <strong>pour la première fois</strong> (non identifiée).<br><em>J'ai <strong>un</strong> chat.</em></li>
                        <li><strong>Article défini (le, la, l', les) :</strong> la chose est <strong>connue / précise</strong>, ou pour parler des goûts (<em>aimer, adorer, préférer, détester</em>).<br><em><strong>Le</strong> chat est noir.</em> / <em>J'aime <strong>le</strong> chocolat belge !</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ À la forme négative : UN / UNE / DES ➔ DE (D')</div>
                <div class="callout-content">
                    <p>Après <em>ne... pas</em> (sauf avec le verbe <strong>être</strong>), l'article indéfini devient <strong>de / d'</strong> :</p>
                    <ul>
                        <li><em>J'ai <strong>une</strong> voiture.</em> ➔ <em>Je n'ai pas <strong>de</strong> voiture.</em></li>
                        <li><em>Mais avec être :</em> <em>Ce n'est pas <strong>un</strong> problème.</em></li>
                    </ul>
                </div>
            </div>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильный артикль: « J'aime ___ chocolat belge. »",
                    "text_uk": "Оберіть правильний артикль: « J'aime ___ chocolat belge. »",
                    "text_en": "Choose the correct article: 'J'aime ___ chocolat belge.'",
                    "text_fr": "Complétez : « J'aime ___ chocolat belge. »",
                    "choices": [
                        ("le", "le", "le", "le", True),
                        ("un", "un", "un", "un", False),
                        ("la", "la", "la", "la", False),
                        ("des", "des", "des", "des", False),
                    ],
                },
                {
                    "text_ru": "Как правильно сказать в отрицании: «У меня нет машины»?",
                    "text_uk": "Як правильно сказати у запереченні: «У мене немає машини»?",
                    "text_en": "How do you correctly say 'I don't have a car'?",
                    "text_fr": "Quelle phrase négative est correcte ?",
                    "choices": [
                        ("Je n'ai pas de voiture.", "Je n'ai pas de voiture.", "Je n'ai pas de voiture.", "Je n'ai pas de voiture.", True),
                        ("Je n'ai pas une voiture.", "Je n'ai pas une voiture.", "Je n'ai pas une voiture.", "Je n'ai pas une voiture.", False),
                        ("Je n'ai pas la voiture.", "Je n'ai pas la voiture.", "Je n'ai pas la voiture.", "Je n'ai pas la voiture.", False),
                        ("Je n'ai pas des voiture.", "Je n'ai pas des voiture.", "Je n'ai pas des voiture.", "Je n'ai pas des voiture.", False),
                    ],
                },
                {
                    "text_ru": "Какой определённый артикль ставится перед словом « hôtel »?",
                    "text_uk": "Який означений артикль ставиться перед словом « hôtel »?",
                    "text_en": "Which definite article goes before 'hôtel'?",
                    "text_fr": "Quel article défini utilise-t-on devant « hôtel » ?",
                    "choices": [
                        ("l' (l'hôtel)", "l' (l'hôtel)", "l' (l'hôtel)", "l' (l'hôtel)", True),
                        ("le (le hôtel)", "le (le hôtel)", "le (le hôtel)", "le (le hôtel)", False),
                        ("la (la hôtel)", "la (la hôtel)", "la (la hôtel)", "la (la hôtel)", False),
                        ("un (un hôtel)", "un (un hôtel)", "un (un hôtel)", "un (un hôtel)", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильную фразу с глаголом être в отрицании:",
                    "text_uk": "Оберіть правильне речення з дієсловом être у запереченні:",
                    "text_en": "Choose the correct negative sentence with 'être':",
                    "text_fr": "Quelle phrase négative avec « être » est correcte ?",
                    "choices": [
                        ("Ce n'est pas un problème.", "Ce n'est pas un problème.", "Ce n'est pas un problème.", "Ce n'est pas un problème.", True),
                        ("Ce n'est pas de problème.", "Ce n'est pas de problème.", "Ce n'est pas de problème.", "Ce n'est pas de problème.", False),
                        ("Ce n'est pas des problème.", "Ce n'est pas des problème.", "Ce n'est pas des problème.", "Ce n'est pas des problème.", False),
                        ("C'est pas d'un problème.", "C'est pas d'un problème.", "C'est pas d'un problème.", "C'est pas d'un problème.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 2: C'EST / IL EST & IL Y A
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 6,
            "data_lesson_id": "lesson-cest-il-y-a",
            "title_uk": "✨ Конструкції C'est / Il est та Il y a",
            "title_ru": "✨ Конструкции C'est / Il est и Il y a",
            "title_en": "✨ Structures: C'est / Il est & Il y a",
            "title_fr": "✨ Les structures C'est / Il est et Il y a",
            "content_html_ru": f"""
            <h2>Три базовых оборота, без которых не обойтись на уровне A1</h2>
            <p>Чтобы представить человека, описать предмет или сказать, что где-то что-то находится, французы постоянно используют <strong>C'est</strong>, <strong>Il/Elle est</strong> и <strong>Il y a</strong>.</p>

            <h3>1. 🔍 C'est vs Il / Elle est</h3>
            <div class="conjugation-grid">
                <div>
                    <strong>C'est / Ce sont</strong> (идентификация)<br>
                    Используется с <strong>артиклем / притяжательным</strong> + существительным, именем или общей оценкой:<br>
                    • <em><strong>C'est</strong> Paul.</em> (Это Поль.)<br>
                    • <em><strong>C'est</strong> un bon restaurant.</em><br>
                    • <em><strong>Ce sont</strong> mes amis.</em> (мн. ч.)<br>
                    • <em><strong>C'est</strong> super / facile !</em> (всегда муж. р.!)
                </div>
                <div>
                    <strong>Il est / Elle est</strong> (описание)<br>
                    Используется с <strong>прилагательным</strong>, <strong>профессией</strong> или <strong>национальностью</strong> (БЕЗ артикля!):<br>
                    • <em><strong>Il est</strong> médecin.</em> (Он врач.)<br>
                    • <em><strong>Elle est</strong> belge.</em> (Она бельгийка.)<br>
                    • <em><strong>Il est</strong> sympa et grand.</em><br>
                    • <em><strong>Ils sont</strong> fatigués.</em> (мн. ч.)
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Частая ошибка новичков!</div>
                <div class="callout-content">
                    <p>❌ <em>Il est un médecin.</em> ➔ ✅ <strong>Il est médecin.</strong> ИЛИ <strong>C'est un médecin.</strong><br>
                    Правило простое: есть артикль перед профессией — берите <strong>C'est</strong>; нет артикля — берите <strong>Il / Elle est</strong>.</p>
                </div>
            </div>

            <h3>2. 📍 Конструкция IL Y A («есть / имеется / находится»)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Неизменяемая формула</div>
                <div class="callout-content">
                    <p><strong>Il y a</strong> [иль я] переводится как «есть / имеется» и <strong>не меняется</strong> во множественном числе!</p>
                    <ul>
                        <li><strong>Утверждение:</strong> <em>Il y a <strong>un</strong> parc près d'ici.</em> / <em>Il y a <strong>des</strong> cafés sur la Grand-Place.</em></li>
                        <li><strong>Отрицание:</strong> <em>Il <strong>n'y a pas de</strong> métro ici.</em> (после <em>pas</em> ставим <strong>de / d'</strong>!)</li>
                        <li><strong>Вопрос:</strong> <em>Est-ce qu'il y a une pharmacie ?</em> / <em>Il y a du wifi ?</em></li>
                    </ul>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Три базові конструкції, без яких не обійтися на рівні A1</h2>
            <p>Щоб представити людину, описати предмет або сказати, що десь щось є, французи постійно вживають <strong>C'est</strong>, <strong>Il/Elle est</strong> та <strong>Il y a</strong>.</p>

            <h3>1. 🔍 C'est vs Il / Elle est</h3>
            <div class="conjugation-grid">
                <div>
                    <strong>C'est / Ce sont</strong> (ідентифікація)<br>
                    Вживається з <strong>артиклем / присвійним</strong> + іменником, ім'ям або загальною оцінкою:<br>
                    • <em><strong>C'est</strong> Paul.</em> (Це Поль.)<br>
                    • <em><strong>C'est</strong> un bon restaurant.</em><br>
                    • <em><strong>Ce sont</strong> mes amis.</em> (мн.)<br>
                    • <em><strong>C'est</strong> super / facile !</em> (завжди чол. р.!)
                </div>
                <div>
                    <strong>Il est / Elle est</strong> (опис)<br>
                    Вживається з <strong>прикметником</strong>, <strong>професією</strong> або <strong>національністю</strong> (БЕЗ артикля!):<br>
                    • <em><strong>Il est</strong> médecin.</em> (Він лікар.)<br>
                    • <em><strong>Elle est</strong> belge.</em> (Вона бельгійка.)<br>
                    • <em><strong>Il est</strong> sympa et grand.</em><br>
                    • <em><strong>Ils sont</strong> fatigués.</em> (мн.)
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Часта помилка початківців!</div>
                <div class="callout-content">
                    <p>❌ <em>Il est un médecin.</em> ➔ ✅ <strong>Il est médecin.</strong> АБО <strong>C'est un médecin.</strong><br>
                    Правило просте: є артикль перед професією — беріть <strong>C'est</strong>; немає артикля — беріть <strong>Il / Elle est</strong>.</p>
                </div>
            </div>

            <h3>2. 📍 Конструкція IL Y A («є / знаходиться»)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Незмінна формула</div>
                <div class="callout-content">
                    <p><strong>Il y a</strong> [іль я] означає «є / знаходиться» і <strong>не змінюється</strong> у множині!</p>
                    <ul>
                        <li><strong>Ствердження:</strong> <em>Il y a <strong>un</strong> parc près d'ici.</em> / <em>Il y a <strong>des</strong> cafés sur la Grand-Place.</em></li>
                        <li><strong>Заперечення:</strong> <em>Il <strong>n'y a pas de</strong> métro ici.</em> (після <em>pas</em> ставимо <strong>de / d'</strong>!)</li>
                        <li><strong>Питання:</strong> <em>Est-ce qu'il y a une pharmacie ?</em> / <em>Il y a du wifi ?</em></li>
                    </ul>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Three Core A1 Structures You Use Every Day</h2>
            <p>To identify people or objects, describe someone, or say what exists somewhere, French relies on <strong>C'est</strong>, <strong>Il/Elle est</strong>, and <strong>Il y a</strong>.</p>

            <h3>1. 🔍 C'est vs. Il / Elle est</h3>
            <div class="conjugation-grid">
                <div>
                    <strong>C'est / Ce sont</strong> (identifying)<br>
                    Used with a <strong>determiner + noun</strong>, a name, or a general comment:<br>
                    • <em><strong>C'est</strong> Paul.</em> (This is Paul.)<br>
                    • <em><strong>C'est</strong> un bon restaurant.</em><br>
                    • <em><strong>Ce sont</strong> mes amis.</em> (plural)<br>
                    • <em><strong>C'est</strong> super / facile !</em> (always masc. sg.)
                </div>
                <div>
                    <strong>Il est / Elle est</strong> (describing)<br>
                    Used directly with an <strong>adjective</strong>, <strong>profession</strong>, or <strong>nationality</strong> (NO article!):<br>
                    • <em><strong>Il est</strong> médecin.</em> (He is a doctor.)<br>
                    • <em><strong>Elle est</strong> belge.</em> (She is Belgian.)<br>
                    • <em><strong>Il est</strong> sympa et grand.</em><br>
                    • <em><strong>Ils sont</strong> fatigués.</em> (plural)
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Common Beginner Mistake!</div>
                <div class="callout-content">
                    <p>❌ <em>Il est un médecin.</em> ➔ ✅ <strong>Il est médecin.</strong> OR <strong>C'est un médecin.</strong><br>
                    Easy shortcut: article before the noun → <strong>C'est</strong>; no article → <strong>Il / Elle est</strong>.</p>
                </div>
            </div>

            <h3>2. 📍 IL Y A ("There is / There are")</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Invariable Structure</div>
                <div class="callout-content">
                    <p><strong>Il y a</strong> means both "there is" and "there are" — it <strong>never changes</strong> in the plural!</p>
                    <ul>
                        <li><strong>Affirmative:</strong> <em>Il y a <strong>un</strong> parc près d'ici.</em> / <em>Il y a <strong>des</strong> cafés sur la Grand-Place.</em></li>
                        <li><strong>Negative:</strong> <em>Il <strong>n'y a pas de</strong> métro ici.</em> (use <strong>de / d'</strong> after <em>pas</em>!)</li>
                        <li><strong>Question:</strong> <em>Est-ce qu'il y a une pharmacie ?</em> / <em>Il y a du wifi ?</em></li>
                    </ul>
                </div>
            </div>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>C'est / Il est et Il y a : les bases indispensables</h2>
            <p>Pour présenter, décrire ou indiquer la présence de quelque chose, on utilise trois structures incontournables : <strong>C'est</strong>, <strong>Il/Elle est</strong> et <strong>Il y a</strong>.</p>

            <h3>1. 🔍 C'est ou Il / Elle est ?</h3>
            <div class="conjugation-grid">
                <div>
                    <strong>C'est / Ce sont</strong> (identifier)<br>
                    Suivi d'un <strong>déterminant + nom</strong>, d'un prénom ou d'un adjectif neutre :<br>
                    • <em><strong>C'est</strong> Paul.</em><br>
                    • <em><strong>C'est</strong> un bon restaurant.</em><br>
                    • <em><strong>Ce sont</strong> mes amis.</em> (pluriel)<br>
                    • <em><strong>C'est</strong> super / facile !</em>
                </div>
                <div>
                    <strong>Il est / Elle est</strong> (décrire)<br>
                    Suivi directement d'un <strong>adjectif</strong>, d'une <strong>profession</strong> ou d'une <strong>nationalité</strong> (sans article) :<br>
                    • <em><strong>Il est</strong> médecin.</em><br>
                    • <em><strong>Elle est</strong> belge.</em><br>
                    • <em><strong>Il est</strong> sympa et grand.</em><br>
                    • <em><strong>Ils sont</strong> fatigués.</em>
                </div>
            </div>

            <h3>2. 📍 IL Y A (présence / existence)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Une forme invariable</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Affirmatif :</strong> <em>Il y a un parc près d'ici.</em> / <em>Il y a des cafés sur la Grand-Place.</em></li>
                        <li><strong>Négatif :</strong> <em>Il <strong>n'y a pas de</strong> métro ici.</em></li>
                        <li><strong>Interrogatif :</strong> <em>Est-ce qu'il y a une pharmacie ?</em></li>
                    </ul>
                </div>
            </div>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильный вариант: « ___ un excellent professeur. »",
                    "text_uk": "Оберіть правильний варіант: « ___ un excellent professeur. »",
                    "text_en": "Choose the correct option: '___ un excellent professeur.'",
                    "text_fr": "Complétez : « ___ un excellent professeur. »",
                    "choices": [
                        ("C'est", "C'est", "C'est", "C'est", True),
                        ("Il est", "Il est", "Il est", "Il est", False),
                        ("Il y a", "Il y a", "Il y a", "Il y a", False),
                        ("Ce sont", "Ce sont", "Ce sont", "Ce sont", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильный вариант: « Marie ? ___ architecte à Bruxelles. »",
                    "text_uk": "Оберіть правильний варіант: « Marie ? ___ architecte à Bruxelles. »",
                    "text_en": "Choose the correct option: 'Marie? ___ architecte à Bruxelles.'",
                    "text_fr": "Complétez : « Marie ? ___ architecte à Bruxelles. »",
                    "choices": [
                        ("Elle est", "Elle est", "Elle est", "Elle est", True),
                        ("C'est", "C'est", "C'est", "C'est", False),
                        ("Il y a", "Il y a", "Il y a", "Il y a", False),
                        ("Elle a", "Elle a", "Elle a", "Elle a", False),
                    ],
                },
                {
                    "text_ru": "Как правильно сказать «В этой комнате нет стульев»?",
                    "text_uk": "Як правильно сказати «У цій кімнаті немає стільців»?",
                    "text_en": "How do you say 'There are no chairs in this room'?",
                    "text_fr": "Quelle phrase négative avec « il y a » est correcte ?",
                    "choices": [
                        ("Il n'y a pas de chaises dans cette pièce.", "Il n'y a pas de chaises dans cette pièce.", "Il n'y a pas de chaises dans cette pièce.", "Il n'y a pas de chaises dans cette pièce.", True),
                        ("Il n'y a pas des chaises dans cette pièce.", "Il n'y a pas des chaises dans cette pièce.", "Il n'y a pas des chaises dans cette pièce.", "Il n'y a pas des chaises dans cette pièce.", False),
                        ("Ils n'y ont pas de chaises dans cette pièce.", "Ils n'y ont pas de chaises dans cette pièce.", "Ils n'y ont pas de chaises dans cette pièce.", "Ils n'y ont pas de chaises dans cette pièce.", False),
                        ("Ce n'est pas de chaises dans cette pièce.", "Ce n'est pas de chaises dans cette pièce.", "Ce n'est pas de chaises dans cette pièce.", "Ce n'est pas de chaises dans cette pièce.", False),
                    ],
                },
                {
                    "text_ru": "Какая форма используется во множественном числе для «Это мои друзья»?",
                    "text_uk": "Яка форма вживається у множині для «Це мої друзі»?",
                    "text_en": "Which plural form is used for 'These are my friends'?",
                    "text_fr": "Complétez : « ___ mes amis. »",
                    "choices": [
                        ("Ce sont", "Ce sont", "Ce sont", "Ce sont", True),
                        ("C'est", "C'est", "C'est", "C'est", False),
                        ("Ils sont", "Ils sont", "Ils sont", "Ils sont", False),
                        ("Il y a", "Il y a", "Il y a", "Il y a", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 3: STRESSED PRONOUNS (PRONOMS TONIQUES)
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 40,
            "data_lesson_id": "lesson-pronouns-toniques",
            "title_uk": "🫵 Наголошені займенники (Moi, Toi, Lui, Elle...)",
            "title_ru": "🫵 Ударные местоимения (Moi, Toi, Lui, Elle...)",
            "title_en": "🫵 Stressed Pronouns (Moi, Toi, Lui, Elle...)",
            "title_fr": "🫵 Les pronoms toniques (Moi, Toi, Lui, Elle...)",
            "content_html_ru": f"""
            <h2>Ударные местоимения (Les pronoms toniques)</h2>
            <p>Обычные местоимения (<em>je, tu, il...</em>) работают <strong>только перед глаголом</strong>. Когда местоимение стоит отдельно, после предлога или для акцента, во французском используются <strong>ударные местоимения</strong>.</p>

            <h3>1. 📊 Таблица соответствий</h3>
            <div class="conjugation-grid">
                <div>Je ➔ <strong>moi</strong> [муа]</div>
                <div>Tu ➔ <strong>toi</strong> [туа]</div>
                <div>Il ➔ <strong>lui</strong> [люи] ⚠️</div>
                <div>Elle ➔ <strong>elle</strong> [эль]</div>
                <div>Nous ➔ <strong>nous</strong> [ну]</div>
                <div>Vous ➔ <strong>vous</strong> [ву]</div>
                <div>Ils ➔ <strong>eux</strong> [ё] ⚠️</div>
                <div>Elles ➔ <strong>elles</strong> [эль]</div>
            </div>

            <h3>2. 🎯 4 главные ситуации, где они обязательны</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Когда нужны Moi, Toi, Lui, Eux?</div>
                <div class="callout-content">
                    <ol>
                        <li><strong>После любого предлога</strong> (<em>avec, pour, chez, sans, devant, à côté de...</em>):<br>
                        <em>Viens <strong>avec moi</strong> !</em> / <em>C'est <strong>pour lui</strong>.</em> / <em>On dîne <strong>chez eux</strong>.</em></li>
                        <li><strong>В коротких ответах без глагола:</strong><br>
                        <em>— Qui veut du café ? — <strong>Moi !</strong></em> / <em>— Ça va bien, <strong>et toi ?</strong></em> / <em><strong>Moi aussi !</strong></em></li>
                        <li><strong>После конструкции C'est / Ce sont:</strong><br>
                        <em>Allô, <strong>c'est moi</strong> !</em> / <em>C'est <strong>lui</strong>, mon collègue.</em></li>
                        <li><strong>Для усиления (контраста):</strong><br>
                        <em><strong>Moi, je</strong> préfère le thé, mais <strong>lui, il</strong> boit du café.</em></li>
                    </ol>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Запомните 4 особые формы!</div>
                <div class="callout-content">
                    <p>У <em>elle, nous, vous, elles</em> формы совпадают. Чаще всего ошибаются в четырёх других: <strong>je → moi</strong>, <strong>tu → toi</strong>, <strong>il → lui</strong>, <strong>ils → eux</strong>. Никогда не говорите <em>*avec il</em> или <em>*pour ils</em>!</p>
                </div>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Наголошені займенники (Les pronoms toniques)</h2>
            <p>Звичайні займенники (<em>je, tu, il...</em>) працюють <strong>лише перед дієсловом</strong>. Коли займенник стоїть окремо, після прийменника або для підсилення, у французькій мові вживаються <strong>наголошені займенники</strong>.</p>

            <h3>1. 📊 Таблиця відповідностей</h3>
            <div class="conjugation-grid">
                <div>Je ➔ <strong>moi</strong> [муа]</div>
                <div>Tu ➔ <strong>toi</strong> [туа]</div>
                <div>Il ➔ <strong>lui</strong> [люї] ⚠️</div>
                <div>Elle ➔ <strong>elle</strong> [ель]</div>
                <div>Nous ➔ <strong>nous</strong> [ну]</div>
                <div>Vous ➔ <strong>vous</strong> [ву]</div>
                <div>Ils ➔ <strong>eux</strong> [йо] ⚠️</div>
                <div>Elles ➔ <strong>elles</strong> [ель]</div>
            </div>

            <h3>2. 🎯 4 головні ситуації використання</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Коли потрібні Moi, Toi, Lui, Eux?</div>
                <div class="callout-content">
                    <ol>
                        <li><strong>Після будь-якого прийменника</strong> (<em>avec, pour, chez, sans, devant...</em>):<br>
                        <em>Viens <strong>avec moi</strong> !</em> / <em>C'est <strong>pour lui</strong>.</em> / <em>On dîne <strong>chez eux</strong>.</em></li>
                        <li><strong>У коротких відповідях без дієслова:</strong><br>
                        <em>— Qui veut du café ? — <strong>Moi !</strong></em> / <em>— Ça va bien, <strong>et toi ?</strong></em> / <em><strong>Moi aussi !</strong></em></li>
                        <li><strong>Після конструкції C'est / Ce sont:</strong><br>
                        <em>Allô, <strong>c'est moi</strong> !</em> / <em>C'est <strong>lui</strong>, mon collègue.</em></li>
                        <li><strong>Для підсилення (контрасту):</strong><br>
                        <em><strong>Moi, je</strong> préfère le thé, mais <strong>lui, il</strong> boit du café.</em></li>
                    </ol>
                </div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Запам'ятайте 4 особливі форми!</div>
                <div class="callout-content">
                    <p>У <em>elle, nous, vous, elles</em> форми збігаються. Найчастіше плутають чотири інші: <strong>je → moi</strong>, <strong>tu → toi</strong>, <strong>il → lui</strong>, <strong>ils → eux</strong>. Ніколи не кажіть <em>*avec il</em> або <em>*pour ils</em>!</p>
                </div>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Stressed Pronouns (Les pronoms toniques)</h2>
            <p>Subject pronouns (<em>je, tu, il...</em>) can <strong>only stand right before a verb</strong>. Whenever a pronoun stands alone, follows a preposition, or adds emphasis, French uses <strong>stressed pronouns</strong>.</p>

            <h3>1. 📊 Correspondence Table</h3>
            <div class="conjugation-grid">
                <div>Je ➔ <strong>moi</strong></div>
                <div>Tu ➔ <strong>toi</strong></div>
                <div>Il ➔ <strong>lui</strong> ⚠️</div>
                <div>Elle ➔ <strong>elle</strong></div>
                <div>Nous ➔ <strong>nous</strong></div>
                <div>Vous ➔ <strong>vous</strong></div>
                <div>Ils ➔ <strong>eux</strong> ⚠️</div>
                <div>Elles ➔ <strong>elles</strong></div>
            </div>

            <h3>2. 🎯 4 Essential Uses</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 When to use Moi, Toi, Lui, Eux</div>
                <div class="callout-content">
                    <ol>
                        <li><strong>After any preposition</strong> (<em>avec, pour, chez, sans, devant...</em>):<br>
                        <em>Viens <strong>avec moi</strong> !</em> / <em>C'est <strong>pour lui</strong>.</em> / <em>On dîne <strong>chez eux</strong>.</em></li>
                        <li><strong>In short answers without a verb:</strong><br>
                        <em>— Qui veut du café ? — <strong>Moi !</strong></em> / <em>— Ça va bien, <strong>et toi ?</strong></em> / <em><strong>Moi aussi !</strong></em></li>
                        <li><strong>After C'est / Ce sont:</strong><br>
                        <em>Allô, <strong>c'est moi</strong> !</em> / <em>C'est <strong>lui</strong>, mon collègue.</em></li>
                        <li><strong>For emphasis / contrast:</strong><br>
                        <em><strong>Moi, je</strong> préfère le thé, mais <strong>lui, il</strong> boit du café.</em></li>
                    </ol>
                </div>
            </div>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les pronoms toniques (moi, toi, lui, eux...)</h2>
            <p>Les pronoms sujets (<em>je, tu, il...</em>) s'utilisent uniquement devant un verbe. Dans les autres positions, on utilise les <strong>pronoms toniques</strong>.</p>

            <h3>1. 📊 Tableau des formes</h3>
            <div class="conjugation-grid">
                <div>Je ➔ <strong>moi</strong></div>
                <div>Tu ➔ <strong>toi</strong></div>
                <div>Il ➔ <strong>lui</strong> ⚠️</div>
                <div>Elle ➔ <strong>elle</strong></div>
                <div>Nous ➔ <strong>nous</strong></div>
                <div>Vous ➔ <strong>vous</strong></div>
                <div>Ils ➔ <strong>eux</strong> ⚠️</div>
                <div>Elles ➔ <strong>elles</strong></div>
            </div>

            <h3>2. 🎯 Les 4 emplois principaux</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Quand les utiliser ?</div>
                <div class="callout-content">
                    <ol>
                        <li><strong>Après une préposition</strong> (<em>avec, pour, chez, sans...</em>) : <em>Je travaille avec <strong>lui</strong>. On va chez <strong>eux</strong>.</em></li>
                        <li><strong>Dans une réponse courte :</strong> <em>— Qui est là ? — <strong>Moi !</strong></em> / <em>Ça va, <strong>et toi</strong> ?</em></li>
                        <li><strong>Après C'est / Ce sont :</strong> <em>C'est <strong>toi</strong> ?</em> / <em>Ce sont <strong>eux</strong>.</em></li>
                        <li><strong>Pour insister ou opposer :</strong> <em><strong>Moi, je</strong> viens de Liège ; <strong>elle, elle</strong> habite à Gand.</em></li>
                    </ol>
                </div>
            </div>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск: « Je vais au cinéma avec ___ (он). »",
                    "text_uk": "Заповніть пропуск: « Je vais au cinéma avec ___ (він). »",
                    "text_en": "Fill in the blank: 'Je vais au cinéma avec ___ (him).'",
                    "text_fr": "Complétez : « Je vais au cinéma avec ___ (Paul). »",
                    "choices": [
                        ("lui", "lui", "lui", "lui", True),
                        ("il", "il", "il", "il", False),
                        ("le", "le", "le", "le", False),
                        ("eux", "eux", "eux", "eux", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Ce soir, nous dînons chez ___ (они — Поль и Марк). »",
                    "text_uk": "Заповніть пропуск: « Ce soir, nous dînons chez ___ (вони — Поль і Марк). »",
                    "text_en": "Fill in the blank: 'Ce soir, nous dînons chez ___ (Paul and Marc).'",
                    "text_fr": "Complétez : « Ce soir, nous dînons chez ___ (Paul et Marc). »",
                    "choices": [
                        ("eux", "eux", "eux", "eux", True),
                        ("ils", "ils", "ils", "ils", False),
                        ("lui", "lui", "lui", "lui", False),
                        ("leur", "leur", "leur", "leur", False),
                    ],
                },
                {
                    "text_ru": "Как ответить «Я тоже!» на фразу « J'aime la Belgique ! »?",
                    "text_uk": "Як відповісти «Я теж!» на фразу « J'aime la Belgique ! »?",
                    "text_en": "How do you reply 'Me too!' to 'J'aime la Belgique !'?",
                    "text_fr": "Comment répondre positivement à « J'aime la Belgique ! » ?",
                    "choices": [
                        ("Moi aussi !", "Moi aussi !", "Moi aussi !", "Moi aussi !", True),
                        ("Je aussi !", "Je aussi !", "Je aussi !", "Je aussi !", False),
                        ("Moi non plus !", "Moi non plus !", "Moi non plus !", "Moi non plus !", False),
                        ("Me aussi !", "Me aussi !", "Me aussi !", "Me aussi !", False),
                    ],
                },
                {
                    "text_ru": "Какая фраза грамматически правильна?",
                    "text_uk": "Яке речення є граматично правильним?",
                    "text_en": "Which sentence is grammatically correct?",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("Ce cadeau est pour toi.", "Ce cadeau est pour toi.", "Ce cadeau est pour toi.", "Ce cadeau est pour toi.", True),
                        ("Ce cadeau est pour tu.", "Ce cadeau est pour tu.", "Ce cadeau est pour tu.", "Ce cadeau est pour tu.", False),
                        ("Ce cadeau est pour te.", "Ce cadeau est pour te.", "Ce cadeau est pour te.", "Ce cadeau est pour te.", False),
                        ("Ce cadeau est pour ton.", "Ce cadeau est pour ton.", "Ce cadeau est pour ton.", "Ce cadeau est pour ton.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 4: QUESTION WORDS (MOTS INTERROGATIFS)
        # =====================================================================
        {
            "topic": t_verbs,
            "order": 10,
            "data_lesson_id": "lesson-question-words",
            "title_uk": "🔎 Питальні слова (Qui, Que, Où, Quand, Comment, Pourquoi, Quel)",
            "title_ru": "🔎 Вопросительные слова (Qui, Que, Où, Quand, Comment, Pourquoi, Quel)",
            "title_en": "🔎 Question Words (Qui, Que, Où, Quand, Comment, Pourquoi, Quel)",
            "title_fr": "🔎 Les mots interrogatifs (Qui, Que, Où, Quand, Comment, Pourquoi, Quel)",
            "content_html_ru": f"""
            <h2>Вопросительные слова — ключ к любому диалогу</h2>
            <p>Чтобы уточнять детали (где, когда, почему, сколько, какой), во французском языке используются специальные <strong>вопросительные слова</strong>. Их легко сочетать с конструкцией <strong>est-ce que</strong> или разговорным порядком слов.</p>

            <h3>1. 📊 Главные вопросительные слова</h3>
            <div class="conjugation-grid">
                <div><strong>Qui ?</strong> — Кто? / Кого?<br><em>Qui est-ce ? / Tu invites qui ?</em></div>
                <div><strong>Que / Qu'est-ce que / Quoi ?</strong> — Что?<br><em>Qu'est-ce que tu fais ? / Tu fais quoi ?</em></div>
                <div><strong>Où ?</strong> — Где? / Куда?<br><em>Où habitez-vous ?</em></div>
                <div><strong>Quand ?</strong> — Когда?<br><em>Quand part le train ?</em></div>
                <div><strong>Comment ?</strong> — Как? / Каким образом?<br><em>Comment tu t'appelles ?</em></div>
                <div><strong>Pourquoi ?</strong> — Почему? / Зачем?<br><em>Pourquoi ? — <strong>Parce que...</strong></em></div>
                <div><strong>Combien (de) ?</strong> — Сколько?<br><em>Combien ça coûte ? / Combien de jours ?</em></div>
                <div><strong>Quel / Quelle ?</strong> — Какой / Какая?<br><em>Quelle heure est-il ?</em></div>
            </div>

            <h3>2. 🎯 Особое внимание: QUEL согласуется в роде и числе!</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 4 формы слова QUEL (произносятся одинаково — [кель]!)</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Quel</strong> (муж. ед.): <em><strong>Quel</strong> est ton numéro ? / <strong>Quel</strong> âge as-tu ?</em></li>
                        <li><strong>Quelle</strong> (жен. ед.): <em><strong>Quelle</strong> est ton adresse ? / <strong>Quelle</strong> heure est-il ?</em></li>
                        <li><strong>Quels</strong> (муж. мн.): <em><strong>Quels</strong> films aimes-tu ?</em></li>
                        <li><strong>Quelles</strong> (жен. мн.): <em><strong>Quelles</strong> langues parles-tu ?</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Que vs Quoi («Что?»)</div>
                <div class="callout-content">
                    <p>В начале вопроса используется <strong>Que / Qu'est-ce que</strong> (<em>Qu'est-ce que tu manges ?</em>), а в конце фразы или после предлога — <strong>quoi</strong> (<em>Tu manges <strong>quoi</strong> ? / Tu penses <strong>à quoi</strong> ?</em>).</p>
                </div>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Питальні слова — ключ до будь-якого діалогу</h2>
            <p>Щоб уточнювати деталі (де, коли, чому, скільки, який), у французькій мові використовуються спеціальні <strong>питальні слова</strong>. Їх легко поєднувати з <strong>est-ce que</strong> або розмовним порядком слів.</p>

            <h3>1. 📊 Головні питальні слова</h3>
            <div class="conjugation-grid">
                <div><strong>Qui ?</strong> — Хто? / Кого?<br><em>Qui est-ce ? / Tu invites qui ?</em></div>
                <div><strong>Que / Qu'est-ce que / Quoi ?</strong> — Що?<br><em>Qu'est-ce que tu fais ? / Tu fais quoi ?</em></div>
                <div><strong>Où ?</strong> — Де? / Куди?<br><em>Où habitez-vous ?</em></div>
                <div><strong>Quand ?</strong> — Коли?<br><em>Quand part le train ?</em></div>
                <div><strong>Comment ?</strong> — Як?<br><em>Comment tu t'appelles ?</em></div>
                <div><strong>Pourquoi ?</strong> — Чому? / Навіщо?<br><em>Pourquoi ? — <strong>Parce que...</strong></em></div>
                <div><strong>Combien (de) ?</strong> — Скільки?<br><em>Combien ça coûte ? / Combien de jours ?</em></div>
                <div><strong>Quel / Quelle ?</strong> — Який / Яка?<br><em>Quelle heure est-il ?</em></div>
            </div>

            <h3>2. 🎯 Особлива увага: QUEL узгоджується за родом і числом!</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 4 форми слова QUEL (вимовляються однаково — [кель]!)</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Quel</strong> (чол. одн.): <em><strong>Quel</strong> est ton numéro ? / <strong>Quel</strong> âge as-tu ?</em></li>
                        <li><strong>Quelle</strong> (жін. одн.): <em><strong>Quelle</strong> est ton adresse ? / <strong>Quelle</strong> heure est-il ?</em></li>
                        <li><strong>Quels</strong> (чол. мн.): <em><strong>Quels</strong> films aimes-tu ?</em></li>
                        <li><strong>Quelles</strong> (жін. мн.): <em><strong>Quelles</strong> langues parles-tu ?</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Que vs Quoi («Що?»)</div>
                <div class="callout-content">
                    <p>На початку питання вживається <strong>Que / Qu'est-ce que</strong> (<em>Qu'est-ce que tu manges ?</em>), а в кінці речення або після прийменника — <strong>quoi</strong> (<em>Tu manges <strong>quoi</strong> ? / Tu penses <strong>à quoi</strong> ?</em>).</p>
                </div>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Question Words — The Key to Every Conversation</h2>
            <p>To ask for specific details (where, when, why, how much, which), French uses <strong>question words</strong> that combine easily with <strong>est-ce que</strong> or casual word order.</p>

            <h3>1. 📊 Essential Question Words</h3>
            <div class="conjugation-grid">
                <div><strong>Qui ?</strong> — Who? / Whom?<br><em>Qui est-ce ? / Tu invites qui ?</em></div>
                <div><strong>Que / Qu'est-ce que / Quoi ?</strong> — What?<br><em>Qu'est-ce que tu fais ? / Tu fais quoi ?</em></div>
                <div><strong>Où ?</strong> — Where?<br><em>Où habitez-vous ?</em></div>
                <div><strong>Quand ?</strong> — When?<br><em>Quand part le train ?</em></div>
                <div><strong>Comment ?</strong> — How?<br><em>Comment tu t'appelles ?</em></div>
                <div><strong>Pourquoi ?</strong> — Why?<br><em>Pourquoi ? — <strong>Parce que...</strong></em></div>
                <div><strong>Combien (de) ?</strong> — How much / many?<br><em>Combien ça coûte ? / Combien de jours ?</em></div>
                <div><strong>Quel / Quelle ?</strong> — Which / What?<br><em>Quelle heure est-il ?</em></div>
            </div>

            <h3>2. 🎯 Watch Out: QUEL Agrees in Gender & Number!</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 The 4 Forms of QUEL (all pronounced [kɛl]!)</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Quel</strong> (masc. sg.): <em><strong>Quel</strong> est ton numéro ? / <strong>Quel</strong> âge as-tu ?</em></li>
                        <li><strong>Quelle</strong> (fem. sg.): <em><strong>Quelle</strong> est ton adresse ? / <strong>Quelle</strong> heure est-il ?</em></li>
                        <li><strong>Quels</strong> (masc. pl.): <em><strong>Quels</strong> films aimes-tu ?</em></li>
                        <li><strong>Quelles</strong> (fem. pl.): <em><strong>Quelles</strong> langues parles-tu ?</em></li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Que vs. Quoi ("What?")</div>
                <div class="callout-content">
                    <p>Use <strong>Que / Qu'est-ce que</strong> at the start of a question (<em>Qu'est-ce que tu manges ?</em>), and <strong>quoi</strong> at the end or after a preposition (<em>Tu manges <strong>quoi</strong> ? / Tu penses <strong>à quoi</strong> ?</em>).</p>
                </div>
            </div>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les mots interrogatifs</h2>
            <p>Pour obtenir une information précise, on utilise les <strong>mots interrogatifs</strong> (avec <em>est-ce que</em>, l'inversion ou l'intonation).</p>

            <h3>1. 📊 Les mots clés</h3>
            <div class="conjugation-grid">
                <div><strong>Qui ?</strong> (une personne)<br><em>Qui est-ce ?</em></div>
                <div><strong>Que / Qu'est-ce que / Quoi ?</strong> (une chose)<br><em>Qu'est-ce que tu fais ? / Tu fais quoi ?</em></div>
                <div><strong>Où ?</strong> (un lieu)<br><em>Où habitez-vous ?</em></div>
                <div><strong>Quand ?</strong> (un moment)<br><em>Quand part le train ?</em></div>
                <div><strong>Comment ?</strong> (la manière)<br><em>Comment tu t'appelles ?</em></div>
                <div><strong>Pourquoi ?</strong> (la cause)<br><em>Pourquoi ? — <strong>Parce que...</strong></em></div>
                <div><strong>Combien (de) ?</strong> (la quantité / le prix)<br><em>Combien ça coûte ?</em></div>
                <div><strong>Quel / Quelle ?</strong> (le choix / l'identification)<br><em>Quelle heure est-il ?</em></div>
            </div>

            <h3>2. 🎯 L'accord de QUEL</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Quatre orthographes, une seule prononciation [kɛl]</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Quel</strong> (masc. sg.) : <em>Quel âge as-tu ?</em></li>
                        <li><strong>Quelle</strong> (fém. sg.) : <em>Quelle est ton adresse ?</em></li>
                        <li><strong>Quels</strong> (masc. pl.) : <em>Quels films aimes-tu ?</em></li>
                        <li><strong>Quelles</strong> (fém. pl.) : <em>Quelles langues parles-tu ?</em></li>
                    </ul>
                </div>
            </div>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную форму: « ___ langues parles-tu ? » (une langue — жен. род)",
                    "text_uk": "Оберіть правильну форму: « ___ langues parles-tu ? » (une langue — жін. рід)",
                    "text_en": "Choose the right form: '___ langues parles-tu ?' (une langue — feminine)",
                    "text_fr": "Complétez : « ___ langues parles-tu ? »",
                    "choices": [
                        ("Quelles", "Quelles", "Quelles", "Quelles", True),
                        ("Quels", "Quels", "Quels", "Quels", False),
                        ("Quelle", "Quelle", "Quelle", "Quelle", False),
                        ("Quel", "Quel", "Quel", "Quel", False),
                    ],
                },
                {
                    "text_ru": "Какое слово нужно для ответа на вопрос « Pourquoi étudies-tu le français ? »?",
                    "text_uk": "Яке слово потрібне для відповіді на питання « Pourquoi étudies-tu le français ? »?",
                    "text_en": "Which expression answers a 'Pourquoi ?' question?",
                    "text_fr": "Comment répond-on généralement à une question avec « Pourquoi » ?",
                    "choices": [
                        ("Parce que...", "Parce que...", "Parce que...", "Parce que...", True),
                        ("Combien...", "Combien...", "Combien...", "Combien...", False),
                        ("Quand...", "Quand...", "Quand...", "Quand...", False),
                        ("Comment...", "Comment...", "Comment...", "Comment...", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « ___ coûte ce croissant ? »",
                    "text_uk": "Заповніть пропуск: « ___ coûte ce croissant ? »",
                    "text_en": "Fill in the blank: '___ coûte ce croissant ?'",
                    "text_fr": "Complétez pour demander le prix : « ___ coûte ce croissant ? »",
                    "choices": [
                        ("Combien", "Combien", "Combien", "Combien", True),
                        ("Quand", "Quand", "Quand", "Quand", False),
                        ("Qui", "Qui", "Qui", "Qui", False),
                        ("Où", "Où", "Où", "Où", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильный разговорный вопрос «Что ты делаешь?»:",
                    "text_uk": "Оберіть правильне розмовне питання «Що ти робиш?»:",
                    "text_en": "Choose the correct casual question for 'What are you doing?':",
                    "text_fr": "Quelle question familière est correcte ?",
                    "choices": [
                        ("Tu fais quoi ?", "Tu fais quoi ?", "Tu fais quoi ?", "Tu fais quoi ?", True),
                        ("Tu fais que ?", "Tu fais que ?", "Tu fais que ?", "Tu fais que ?", False),
                        ("Quoi tu fais ?", "Quoi tu fais ?", "Quoi tu fais ?", "Quoi tu fais ?", False),
                        ("Qui tu fais ?", "Qui tu fais ?", "Qui tu fais ?", "Qui tu fais ?", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 5: THE IMPERATIVE (L'IMPÉRATIF)
        # =====================================================================
        {
            "topic": t_verbs,
            "order": 13,
            "data_lesson_id": "lesson-imperatif",
            "title_uk": "👉 Наказовий спосіб (L'Impératif)",
            "title_ru": "👉 Повелительное наклонение (L'Impératif)",
            "title_en": "👉 The Imperative Mood (L'Impératif)",
            "title_fr": "👉 L'Impératif (Ordres, conseils et itinéraires)",
            "content_html_ru": f"""
            <h2>L'Impératif — просьбы, советы, рецепты и маршруты</h2>
            <p><strong>Повелительное наклонение</strong> нужно, чтобы попросить о чём-то, дать совет, объяснить дорогу или предложить сделать что-то вместе. Главная особенность: оно употребляется <strong>БЕЗ местоимения-подлежащего</strong> (<em>tu, nous, vous</em>) и имеет всего <strong>3 формы</strong>.</p>

            <h3>1. 📐 Как образуется Impératif?</h3>
            <p>Берём формы настоящего времени (<strong>Présent</strong>) для <em>tu, nous, vous</em> и просто убираем местоимения:</p>
            <div class="conjugation-grid">
                <div><strong>Parler (-ER)</strong><br><em>Parle !</em> (без -s! ⚠️)<br><em>Parlons !</em><br><em>Parlez !</em></div>
                <div><strong>Finir (-IR)</strong><br><em>Finis !</em><br><em>Finissons !</em><br><em>Finissez !</em></div>
                <div><strong>Prendre (3-я гр.)</strong><br><em>Prends !</em><br><em>Prenons !</em><br><em>Prenez !</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Главное правило правописания: минус « -s » у глаголов на -ER!</div>
                <div class="callout-content">
                    <p>У всех глаголов 1-й группы (на <strong>-ER</strong>) и у глагола <strong>aller</strong> в форме <strong>tu</strong> конечная буква <strong>-s</strong> исчезает:</p>
                    <ul>
                        <li><em>Tu écoutes</em> ➔ <strong>Écoute !</strong> (Слушай!)</li>
                        <li><em>Tu regardes</em> ➔ <strong>Regarde !</strong> (Смотри!)</li>
                        <li><em>Tu vas</em> ➔ <strong>Va !</strong> (Иди!) — но <em>Vas-y !</em> (Давай! / Иди туда!) для благозвучия.</li>
                    </ul>
                </div>
            </div>

            <h3>2. ⭐ 3 важных исключения</h3>
            <div class="conjugation-grid">
                <div><strong>ÊTRE (быть)</strong><br><em>Sois ! / Soyons ! / Soyez !</em><br><em>Soyez les bienvenus !</em></div>
                <div><strong>AVOIR (иметь)</strong><br><em>Aie ! / Ayons ! / Ayez !</em><br><em>N'aie pas peur !</em></div>
                <div><strong>SAVOIR (знать)</strong><br><em>Sache ! / Sachons ! / Sachez !</em><br><em>Sachez que...</em></div>
            </div>

            <h3>3. 🚫 Отрицание и возвратные глаголы</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Полезные шаблоны на каждый день</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Отрицание:</strong> <em>Ne + глагол + pas</em> ➔ <strong>Ne parle pas trop vite !</strong> (Не говори слишком быстро!)</li>
                        <li><strong>Возвратные (утверждение):</strong> <em>Lève-toi !</em> (Вставай!) / <em>Asseyez-vous !</em> (Садитесь!)</li>
                        <li><strong>Возвратные (отрицание):</strong> <em>Ne t'inquiète pas !</em> (Не волнуйся!) / <em>Ne vous dépêchez pas !</em></li>
                    </ul>
                </div>
            </div>
            {l5_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>L'Impératif — прохання, поради, рецепти та маршрути</h2>
            <p><strong>Наказовий спосіб</strong> потрібен, щоб попросити про щось, дати пораду, пояснити дорогу або запропонувати зробити щось разом. Головна особливість: він вживається <strong>БЕЗ займенника-підмета</strong> (<em>tu, nous, vous</em>) і має лише <strong>3 форми</strong>.</p>

            <h3>1. 📐 Як утворюється Impératif?</h3>
            <p>Беремо форми теперішнього часу (<strong>Présent</strong>) для <em>tu, nous, vous</em> і просто прибираємо займенники:</p>
            <div class="conjugation-grid">
                <div><strong>Parler (-ER)</strong><br><em>Parle !</em> (без -s! ⚠️)<br><em>Parlons !</em><br><em>Parlez !</em></div>
                <div><strong>Finir (-IR)</strong><br><em>Finis !</em><br><em>Finissons !</em><br><em>Finissez !</em></div>
                <div><strong>Prendre (3-тя гр.)</strong><br><em>Prends !</em><br><em>Prenons !</em><br><em>Prenez !</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Головне правило правопису: мінус « -s » у дієслів на -ER!</div>
                <div class="callout-content">
                    <p>У всіх дієслів 1-ї групи (на <strong>-ER</strong>) та у дієслова <strong>aller</strong> у формі <strong>tu</strong> кінцева літера <strong>-s</strong> зникає:</p>
                    <ul>
                        <li><em>Tu écoutes</em> ➔ <strong>Écoute !</strong> (Слухай!)</li>
                        <li><em>Tu regardes</em> ➔ <strong>Regarde !</strong> (Дивись!)</li>
                        <li><em>Tu vas</em> ➔ <strong>Va !</strong> (Йди!) — але <em>Vas-y !</em> (Давай!) для милозвучності.</li>
                    </ul>
                </div>
            </div>

            <h3>2. ⭐ 3 важливі винятки</h3>
            <div class="conjugation-grid">
                <div><strong>ÊTRE (бути)</strong><br><em>Sois ! / Soyons ! / Soyez !</em><br><em>Soyez les bienvenus !</em></div>
                <div><strong>AVOIR (мати)</strong><br><em>Aie ! / Ayons ! / Ayez !</em><br><em>N'aie pas peur !</em></div>
                <div><strong>SAVOIR (знати)</strong><br><em>Sache ! / Sachons ! / Sachez !</em><br><em>Sachez que...</em></div>
            </div>

            <h3>3. 🚫 Заперечення та зворотні дієслова</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Корисні шаблони на щодень</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Заперечення:</strong> <em>Ne + дієслово + pas</em> ➔ <strong>Ne parle pas trop vite !</strong></li>
                        <li><strong>Зворотні (ствердження):</strong> <em>Lève-toi !</em> (Вставай!) / <em>Asseyez-vous !</em> (Сідайте!)</li>
                        <li><strong>Зворотні (заперечення):</strong> <em>Ne t'inquiète pas !</em> (Не хвилюйся!)</li>
                    </ul>
                </div>
            </div>
            {l5_cards_uk}
            """,
            "content_html_en": f"""
            <h2>L'Impératif — Requests, Advice, Recipes & Directions</h2>
            <p>The <strong>imperative mood</strong> is used to give advice, instructions, directions, or suggestions. It has only <strong>3 forms</strong> (<em>tu, nous, vous</em>) and is used <strong>WITHOUT subject pronouns</strong>.</p>

            <h3>1. 📐 How to Form the Imperative</h3>
            <p>Take the <strong>Présent</strong> forms for <em>tu, nous, vous</em> and drop the subject pronouns:</p>
            <div class="conjugation-grid">
                <div><strong>Parler (-ER)</strong><br><em>Parle !</em> (no -s! ⚠️)<br><em>Parlons !</em><br><em>Parlez !</em></div>
                <div><strong>Finir (-IR)</strong><br><em>Finis !</em><br><em>Finissons !</em><br><em>Finissez !</em></div>
                <div><strong>Prendre (3rd gr.)</strong><br><em>Prends !</em><br><em>Prenons !</em><br><em>Prenez !</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Key Spelling Rule: Drop the "-s" for -ER Verbs!</div>
                <div class="callout-content">
                    <p>All <strong>-ER</strong> verbs (plus <strong>aller</strong>) drop the final <strong>-s</strong> in the <strong>tu</strong> form:</p>
                    <ul>
                        <li><em>Tu écoutes</em> ➔ <strong>Écoute !</strong> (Listen!)</li>
                        <li><em>Tu regardes</em> ➔ <strong>Regarde !</strong> (Look!)</li>
                        <li><em>Tu vas</em> ➔ <strong>Va !</strong> (Go!) — except <em>Vas-y !</em> (Go ahead!) before <em>y/en</em>.</li>
                    </ul>
                </div>
            </div>

            <h3>2. ⭐ 3 Essential Irregular Verbs</h3>
            <div class="conjugation-grid">
                <div><strong>ÊTRE</strong><br><em>Sois ! / Soyons ! / Soyez !</em><br><em>Soyez les bienvenus !</em></div>
                <div><strong>AVOIR</strong><br><em>Aie ! / Ayons ! / Ayez !</em><br><em>N'aie pas peur !</em></div>
                <div><strong>SAVOIR</strong><br><em>Sache ! / Sachons ! / Sachez !</em><br><em>Sachez que...</em></div>
            </div>

            <h3>3. 🚫 Negation & Reflexive Verbs</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Everyday Patterns</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Negative:</strong> <em>Ne + verb + pas</em> ➔ <strong>Ne parle pas trop vite !</strong></li>
                        <li><strong>Reflexive (affirmative):</strong> <em>Lève-toi !</em> (Get up!) / <em>Asseyez-vous !</em> (Sit down!)</li>
                        <li><strong>Reflexive (negative):</strong> <em>Ne t'inquiète pas !</em> (Don't worry!)</li>
                    </ul>
                </div>
            </div>
            {l5_cards_en}
            """,
            "content_html_fr": f"""
            <h2>L'Impératif : donner un conseil, un ordre ou un itinéraire</h2>
            <p>L'<strong>impératif présent</strong> s'utilise <strong>sans pronom sujet</strong> et n'existe qu'à trois personnes : <em>tu, nous, vous</em>.</p>

            <h3>1. 📐 Formation</h3>
            <div class="conjugation-grid">
                <div><strong>Parler (-ER)</strong><br><em>Parle !</em> (sans -s ⚠️)<br><em>Parlons !</em><br><em>Parlez !</em></div>
                <div><strong>Finir (-IR)</strong><br><em>Finis !</em><br><em>Finissons !</em><br><em>Finissez !</em></div>
                <div><strong>Prendre</strong><br><em>Prends !</em><br><em>Prenons !</em><br><em>Prenez !</em></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Attention aux verbes en -ER avec « tu » !</div>
                <div class="callout-content">
                    <p>À la 2e personne du singulier, les verbes en <strong>-ER</strong> (et <strong>aller</strong>) perdent le <strong>-s</strong> final : <em>Écoute ! Regarde ! Va !</em> (sauf devant <em>y</em> ou <em>en</em> : <em>Vas-y ! Manges-en !</em>).</p>
                </div>
            </div>

            <h3>2. ⭐ Les 3 irréguliers principaux</h3>
            <div class="conjugation-grid">
                <div><strong>ÊTRE</strong><br><em>Sois / Soyons / Soyez</em></div>
                <div><strong>AVOIR</strong><br><em>Aie / Ayons / Ayez</em></div>
                <div><strong>SAVOIR</strong><br><em>Sache / Sachons / Sachez</em></div>
            </div>

            <h3>3. 🚫 Forme négative et verbes pronominaux</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 À retenir</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Négation :</strong> <em>Ne parle pas trop vite !</em></li>
                        <li><strong>Pronominaux (affirmatif) :</strong> <em>Lève-toi ! / Asseyez-vous !</em></li>
                        <li><strong>Pronominaux (négatif) :</strong> <em>Ne t'inquiète pas !</em></li>
                    </ul>
                </div>
            </div>
            {l5_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную форму повелительного наклонения (на «ты») от глагола « parler »:",
                    "text_uk": "Оберіть правильну форму наказового способу (на «ти») від дієслова « parler »:",
                    "text_en": "Choose the correct 'tu' imperative form of 'parler':",
                    "text_fr": "Quelle est la bonne forme de l'impératif (tu) du verbe « parler » ?",
                    "choices": [
                        ("Parle !", "Parle !", "Parle !", "Parle !", True),
                        ("Parles !", "Parles !", "Parles !", "Parles !", False),
                        ("Tu parle !", "Tu parle !", "Tu parle !", "Tu parle !", False),
                        ("Parler !", "Parler !", "Parler !", "Parler !", False),
                    ],
                },
                {
                    "text_ru": "Как вежливо сказать «Будьте осторожны!» (глагол être, форма vous)?",
                    "text_uk": "Як ввічливо сказати «Будьте обережні!» (дієслово être, форма vous)?",
                    "text_en": "How do you politely say 'Be careful!' (verb être, vous form)?",
                    "text_fr": "Complétez à l'impératif (vous) avec le verbe « être » : « ___ prudent ! »",
                    "choices": [
                        ("Soyez prudent !", "Soyez prudent !", "Soyez prudent !", "Soyez prudent !", True),
                        ("Êtes prudent !", "Êtes prudent !", "Êtes prudent !", "Êtes prudent !", False),
                        ("Sois prudent !", "Sois prudent !", "Sois prudent !", "Sois prudent !", False),
                        ("Soyons prudent !", "Soyons prudent !", "Soyons prudent !", "Soyons prudent !", False),
                    ],
                },
                {
                    "text_ru": "Как сказать другу «Не волнуйся!» (возвратный глагол s'inquiéter)?",
                    "text_uk": "Як сказати другу «Не хвилюйся!» (зворотне дієслово s'inquiéter)?",
                    "text_en": "How do you tell a friend 'Don't worry!' (s'inquiéter)?",
                    "text_fr": "Quelle forme négative est correcte ?",
                    "choices": [
                        ("Ne t'inquiète pas !", "Ne t'inquiète pas !", "Ne t'inquiète pas !", "Ne t'inquiète pas !", True),
                        ("Ne inquiète-toi pas !", "Ne inquiète-toi pas !", "Ne inquiète-toi pas !", "Ne inquiète-toi pas !", False),
                        ("Ne te inquiètes pas !", "Ne te inquiètes pas !", "Ne te inquiètes pas !", "Ne te inquiètes pas !", False),
                        ("T'inquiète pas ne !", "T'inquiète pas ne !", "T'inquiète pas ne !", "T'inquiète pas ne !", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Пойдём! / Поехали!» в форме nous (aller)?",
                    "text_uk": "Як сказати «Ходімо! / Поїхали!» у формі nous (aller)?",
                    "text_en": "How do you say 'Let's go!' using 'aller' (nous form)?",
                    "text_fr": "Comment proposer de partir ensemble avec « aller » ?",
                    "choices": [
                        ("Allons-y !", "Allons-y !", "Allons-y !", "Allons-y !", True),
                        ("Nous allons-y !", "Nous allons-y !", "Nous allons-y !", "Nous allons-y !", False),
                        ("Allez-y !", "Allez-y !", "Allez-y !", "Allez-y !", False),
                        ("Va-y !", "Va-y !", "Va-y !", "Va-y !", False),
                    ],
                },
            ],
        },
    ]

    for l_data in lessons_data:
        lesson, l_created = Lesson.objects.update_or_create(
            data_lesson_id=l_data["data_lesson_id"],
            defaults={
                "topic": l_data["topic"],
                "order": l_data["order"],
                "title": l_data["title_uk"],
                "title_uk": l_data["title_uk"],
                "title_ru": l_data["title_ru"],
                "title_en": l_data["title_en"],
                "title_fr": l_data["title_fr"],
                "content_html": l_data["content_html_uk"],
                "content_html_uk": l_data["content_html_uk"],
                "content_html_ru": l_data["content_html_ru"],
                "content_html_en": l_data["content_html_en"],
                "content_html_fr": l_data["content_html_fr"],
            },
        )
        print(f"  Lesson {'created' if l_created else 'updated'}: [{lesson.order}] {lesson.data_lesson_id} ({lesson.topic.title_ru})")

        lesson.questions.all().delete()
        for q_idx, q_data in enumerate(l_data["questions"], start=1):
            question = Question.objects.create(
                lesson=lesson,
                order=q_idx,
                text=q_data["text_uk"],
                text_uk=q_data["text_uk"],
                text_ru=q_data["text_ru"],
                text_en=q_data["text_en"],
                text_fr=q_data["text_fr"],
            )
            for c_ru, c_uk, c_en, c_fr, is_corr in q_data["choices"]:
                Choice.objects.create(
                    question=question,
                    text=c_uk,
                    text_uk=c_uk,
                    text_ru=c_ru,
                    text_en=c_en,
                    text_fr=c_fr,
                    is_correct=is_corr,
                )


if __name__ == "__main__":
    seed_a1_grammar_pack()
    print("A1 Grammar Pack (5 lessons) seeded successfully!")
