"""
Script to add Pack 4 (Final CEFR A2 Pack - 6 lessons) completing the A1-A2 curriculum
with full multilingual content (UK, RU, EN, FR), interactive flip-cards, and quizzes:
  1. lesson-adverbs-quantity      (Topic 2: Grammar)   - Adverbs (-ment, frequency) & Quantity expressions
  2. lesson-connectors-si-clauses (Topic 2: Grammar)   - Logical connectors & Si-clauses
  3. lesson-hobbies-sport         (Topic 4: Vocab)     - Hobbies, sport & Faire du vs Jouer à/de
  4. lesson-holidays-hotel        (Topic 4: Vocab)     - Holidays, hotel & narrating a trip
  5. lesson-emotions-opinion      (Topic 6: Dialogues) - Emotions, feelings & expressing opinions
  6. lesson-writing-a2            (Topic 6: Dialogues) - A2 Writing: postcard, informal & formal email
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


def seed_a2_final_pack():
    t_grammar = Topic.objects.filter(id=2).first() or Topic.objects.filter(order=2).first()
    t_vocab = Topic.objects.filter(id=4).first() or Topic.objects.filter(order=4).first()
    t_dialogues = Topic.objects.filter(id=6).first() or Topic.objects.filter(order=6).first()

    if not t_grammar or not t_vocab or not t_dialogues:
        raise RuntimeError("Required topics (2, 4, 6) not found in DB.")

    # =========================================================================
    # 1. ADVERBS & QUANTITY EXPRESSIONS
    # =========================================================================
    l1_cards_ru = make_flip_cards(
        [
            ("Медленно / Быстро", "Lentement / Rapidement", "Прилагательное (жен. р.) + -ment"),
            ("Часто / Иногда / Редко", "Souvent / Parfois / Rarement", "Наречия частоты"),
            ("Уже / Всё ещё", "Déjà / Encore", "J'ai déjà mangé / Il dort encore"),
            ("Много друзей (всегда DE!)", "Beaucoup d'amis", "НЕ *beaucoup des amis!"),
            ("Слишком много сахара", "Trop de sucre", "trop de + существительное"),
            ("Достаточно времени", "Assez de temps", "assez de + существительное"),
        ],
        "Карточки для запоминания: Наречия и количество",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("Повільно / Швидко", "Lentement / Rapidement", "Прикметник (жін. р.) + -ment"),
            ("Часто / Іноді / Рідко", "Souvent / Parfois / Rarement", "Прислівники частоти"),
            ("Вже / Ще", "Déjà / Encore", "J'ai déjà mangé / Il dort encore"),
            ("Багато друзів (завжди DE!)", "Beaucoup d'amis", "НЕ *beaucoup des amis!"),
            ("Занадто багато цукру", "Trop de sucre", "trop de + іменник"),
            ("Достатньо часу", "Assez de temps", "assez de + іменник"),
        ],
        "Картки для запам'ятовування: Прислівники та кількість",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("Slowly / Quickly", "Lentement / Rapidement", "Feminine adj. + -ment"),
            ("Often / Sometimes / Rarely", "Souvent / Parfois / Rarement", "Frequency adverbs"),
            ("Already / Still", "Déjà / Encore", "J'ai déjà mangé / Il dort encore"),
            ("Many friends (always DE!)", "Beaucoup d'amis", "NEVER *beaucoup des amis!"),
            ("Too much sugar", "Trop de sucre", "trop de + noun"),
            ("Enough time", "Assez de temps", "assez de + noun"),
        ],
        "Flashcards: Adverbs & Quantity",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("🐢⚡ Adverbes de manière (-ment)", "Lentement / Rapidement", "Adjectif féminin + -ment"),
            ("🔁 Fréquence", "Toujours, souvent, parfois, rarement", "Après le verbe au présent"),
            ("⏱️ Déjà / Encore", "J'ai déjà fini / Il travaille encore", "Entre l'auxiliaire et le participe !"),
            ("📦 Grande quantité (+ DE)", "Beaucoup d'amis / Beaucoup de travail", "Jamais « des » après beaucoup !"),
            ("➕ Excès (+ DE)", "Trop de sucre / Trop de bruit", "Toujours « de / d' »"),
            ("✅ Quantité suffisante (+ DE)", "Assez de temps / Un peu de lait", "Et les mesures : un kilo de pommes"),
        ],
        "Cartes mémoire : Adverbes et quantités",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 2. LOGICAL CONNECTORS & SI-CLAUSES
    # =========================================================================
    l2_cards_ru = make_flip_cards(
        [
            ("Потому что (причина)", "Parce que / Car", "J'étudie parce que j'aime le français"),
            ("Поэтому / Следовательно", "Donc / Alors", "Il pleut, donc je prends mon parapluie"),
            ("Но / Однако", "Mais / Pourtant / Cependant", "Противопоставление"),
            ("Сначала... затем... наконец", "D'abord... ensuite... enfin", "Логика рассказа"),
            ("Если пойдёт дождь, мы поедем на метро", "S'il pleut, nous prendrons le métro", "Si + Présent ➔ Futur"),
            ("Если она устала (без элизии!)", "Si elle est fatiguée", "si ➔ s' ТОЛЬКО перед il / ils!"),
        ],
        "Карточки для запоминания: Связки и условие Si",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Тому що (причина)", "Parce que / Car", "J'étudie parce que j'aime le français"),
            ("Тому / Отже", "Donc / Alors", "Il pleut, donc je prends mon parapluie"),
            ("Але / Проте", "Mais / Pourtant / Cependant", "Протиставлення"),
            ("Спочатку... потім... нарешті", "D'abord... ensuite... enfin", "Логіка розповіді"),
            ("Якщо піде дощ, ми поїдемо метро", "S'il pleut, nous prendrons le métro", "Si + Présent ➔ Futur"),
            ("Якщо вона втомлена (без елізії!)", "Si elle est fatiguée", "si ➔ s' ЛИШЕ перед il / ils!"),
        ],
        "Картки для запам'ятовування: Зв'язки та умова Si",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("Because (cause)", "Parce que / Car", "J'étudie parce que j'aime le français"),
            ("Therefore / So (consequence)", "Donc / Alors", "Il pleut, donc je prends mon parapluie"),
            ("But / However (contrast)", "Mais / Pourtant / Cependant", "Opposition"),
            ("First... then... finally", "D'abord... ensuite... enfin", "Structuring a story"),
            ("If it rains, we will take the metro", "S'il pleut, nous prendrons le métro", "Si + Present ➔ Future"),
            ("If she is tired (no elision!)", "Si elle est fatiguée", "si ➔ s' ONLY before il / ils!"),
        ],
        "Flashcards: Connectors & Si-Clauses",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("💡 La cause", "Parce que / Car", "Il reste chez lui parce qu'il est malade"),
            ("➡️ La conséquence", "Donc / Alors", "Il pleut, donc je prends le bus"),
            ("⚡ L'opposition", "Mais / Cependant / Pourtant", "C'est cher, mais c'est très bon"),
            ("🔢 La chronologie", "D'abord, ensuite, puis, enfin", "Essentiel pour le DELF A2"),
            ("🌦️ Hypothèse réaliste", "S'il pleut, nous prendrons le métro", "Si + Présent ➔ Futur / Impératif"),
            ("⚠️ Élision de « si »", "S'il / S'ils — MAIS : Si elle / Si on !", "Élision uniquement devant « i »"),
        ],
        "Cartes mémoire : Connecteurs et « Si »",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 3. HOBBIES, SPORT & FAIRE DU VS JOUER À/DE
    # =========================================================================
    l3_cards_ru = make_flip_cards(
        [
            ("Кататься на велосипеде / плавать", "Faire du vélo / de la natation", "FAIRE + du / de la / de l' (индив. спорт)"),
            ("Играть в футбол / теннис", "Jouer au football / au tennis", "JOUER À (au / à la / aux) — игры и командный спорт"),
            ("Играть на пианино / гитаре", "Jouer du piano / de la guitare", "JOUER DE (du / de la) — муз. инструменты!"),
            ("Ходить в поход / на прогулку", "Faire de la randonnée / une promenade", "Активный отдых"),
            ("Читать / Рисовать / Фотографировать", "Lire / Dessiner / Faire de la photo", "Творческие хобби"),
            ("В свободное время я люблю...", "Pendant mon temps libre, j'aime...", "Отличное начало ответа на DELF!"),
        ],
        "Карточки для запоминания: Хобби и спорт",
        "Нажмите на карточку, чтобы проверить предлог:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("Кататися на велосипеді / плавати", "Faire du vélo / de la natation", "FAIRE + du / de la / de l'"),
            ("Грати у футбол / теніс", "Jouer au football / au tennis", "JOUER À (au / à la / aux) — ігри"),
            ("Грати на піаніно / гітарі", "Jouer du piano / de la guitare", "JOUER DE (du / de la) — муз. інструменти!"),
            ("Ходити в похід / на прогулянку", "Faire de la randonnée / une promenade", "Активний відпочинок"),
            ("Читати / Малювати / Фотографувати", "Lire / Dessiner / Faire de la photo", "Творчі хобі"),
            ("У вільний час я люблю...", "Pendant mon temps libre, j'aime...", "Чудовий початок відповіді на DELF!"),
        ],
        "Картки для запам'ятовування: Хобі та спорт",
        "Натисніть на картку, щоб перевірити прийменник:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("To cycle / To swim", "Faire du vélo / de la natation", "FAIRE + du / de la / de l'"),
            ("To play football / tennis", "Jouer au football / au tennis", "JOUER À (au / à la / aux) — games & sports"),
            ("To play the piano / guitar", "Jouer du piano / de la guitare", "JOUER DE (du / de la) — instruments!"),
            ("To go hiking / for a walk", "Faire de la randonnée / une promenade", "Outdoor hobbies"),
            ("To read / draw / do photography", "Lire / Dessiner / Faire de la photo", "Creative hobbies"),
            ("In my free time, I like...", "Pendant mon temps libre, j'aime...", "Great DELF A2 starter"),
        ],
        "Flashcards: Hobbies & Sports",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("🚴🏊 Activités & sports individuels", "Faire du vélo / de la natation", "FAIRE + du / de la / de l'"),
            ("⚽🎾 Sports collectifs & jeux", "Jouer au foot / aux cartes / aux échecs", "JOUER + au / à la / aux"),
            ("🎹🎸 Instruments de musique", "Jouer du piano / de la guitare", "JOUER + du / de la / de l'"),
            ("🥾 Nature & plein air", "Faire de la randonnée", "En Ardenne 🇧🇪 ou à la montagne"),
            ("🎨 Loisirs créatifs", "Dessiner, cuisiner, faire de la photo", "Activités du week-end"),
            ("⏳ Parler de ses loisirs", "Pendant mon temps libre, j'adore...", "Expression clé A2"),
        ],
        "Cartes mémoire : Loisirs et sport",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 4. HOLIDAYS, HOTEL & NARRATING A TRIP
    # =========================================================================
    l4_cards_ru = make_flip_cards(
        [
            ("Забронировать номер на двоих", "Réserver une chambre double", "chambre simple (на 1) / double (на 2)"),
            ("Завтрак включён?", "Le petit-déjeuner est-il compris ?", "Вопрос на ресепшене"),
            ("На море / В горах / В деревне", "À la mer / À la montagne / À la campagne", "Предлог À LA!"),
            ("Собрать чемодан", "Faire sa valise", "Перед поездкой"),
            ("Было солнечно (фон — Imparfait)", "Il faisait beau / Il y avait du soleil", "Описание погоды и атмосферы"),
            ("Мы посетили музей (событие — Passé Composé)", "Nous avons visité un musée", "Конкретное действие в поездке"),
        ],
        "Карточки для запоминания: Отпуск и отель",
        "Нажмите на карточку, чтобы проверить фразу:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Забронювати номер на двох", "Réserver une chambre double", "chambre simple (на 1) / double (на 2)"),
            ("Сніданок включений?", "Le petit-déjeuner est-il compris ?", "Питання на рецепції"),
            ("На морі / У горах / У селі", "À la mer / À la montagne / À la campagne", "Прийменник À LA!"),
            ("Зібрати валізу", "Faire sa valise", "Перед поїздкою"),
            ("Було сонячно (фон — Imparfait)", "Il faisait beau / Il y avait du soleil", "Опис погоди та атмосфери"),
            ("Ми відвідали музей (подія — Passé Composé)", "Nous avons visité un musée", "Конкретна дія у поїздці"),
        ],
        "Картки для запам'ятовування: Відпустка та готель",
        "Натисніть на картку, щоб перевірити фразу:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("To book a double room", "Réserver une chambre double", "chambre simple / double"),
            ("Is breakfast included?", "Le petit-déjeuner est-il compris ?", "At the hotel reception"),
            ("At the sea / mountains / countryside", "À la mer / À la montagne / À la campagne", "Preposition À LA"),
            ("To pack one's suitcase", "Faire sa valise", "Before leaving"),
            ("The weather was nice (Imparfait)", "Il faisait beau", "Background description"),
            ("We visited a museum (Passé Composé)", "Nous avons visité un musée", "Completed event"),
        ],
        "Flashcards: Holidays & Hotel",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("🏨 À la réception de l'hôtel", "Réserver une chambre double", "Pour deux nuits, avec balcon"),
            ("🥐 Vérifier les services", "Le petit-déjeuner est-il compris ?", "Compris / inclus dans le prix"),
            ("🏖️⛰️ Destinations classiques", "À la mer / À la montagne / À la campagne", "Préposition « à la »"),
            ("🧳 Préparer son départ", "Faire sa valise / Partir en vacances", "Ne pas oublier son passeport !"),
            ("☀️ Décrire le décor (Imparfait)", "Il faisait beau, l'hôtel était calme", "Imparfait = description"),
            ("📸 Raconter les actions (Passé Composé)", "Nous avons visité Bruges", "Passé composé = événements"),
        ],
        "Cartes mémoire : Vacances et hôtel",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 5. EMOTIONS, FEELINGS & EXPRESSING OPINION
    # =========================================================================
    l5_cards_ru = make_flip_cards(
        [
            ("Счастливый / Довольный", "Heureux (heureuse) / Content(e)", "Je suis très content(e) !"),
            ("Грустный / Разочарованный", "Triste / Déçu(e)", "Je suis un peu déçu(e)"),
            ("Взволнованный / Обеспокоенный", "Inquiet (inquiète) / Stressé(e)", "Ne sois pas inquiet !"),
            ("По-моему / Я думаю, что...", "À mon avis / Je pense que...", "Выражение мнения (A2)"),
            ("Я согласен / Я не согласен", "Je suis d'accord / Je ne suis pas d'accord", "Согласие и несогласие"),
            ("Мне кажется, это хорошая идея", "Je trouve que c'est une bonne idée", "Вежливая оценка"),
        ],
        "Карточки для запоминания: Эмоции и мнение",
        "Нажмите на карточку, чтобы проверить фразу:",
        "Нажмите для перевода",
    )
    l5_cards_uk = make_flip_cards(
        [
            ("Щасливий / Задоволений", "Heureux (heureuse) / Content(e)", "Je suis très content(e) !"),
            ("Сумний / Розчарований", "Triste / Déçu(e)", "Je suis un peu déçu(e)"),
            ("Стурбований / Знервований", "Inquiet (inquiète) / Stressé(e)", "Ne sois pas inquiet !"),
            ("На мою думку / Я думаю, що...", "À mon avis / Je pense que...", "Висловлення думки (A2)"),
            ("Я згоден / Я не згоден", "Je suis d'accord / Je ne suis pas d'accord", "Згода та незгода"),
            ("Мені здається, це гарна ідея", "Je trouve que c'est une bonne idée", "Ввічлива оцінка"),
        ],
        "Картки для запам'ятовування: Емоції та думка",
        "Натисніть на картку, щоб перевірити фразу:",
        "Натисніть для перекладу",
    )
    l5_cards_en = make_flip_cards(
        [
            ("Happy / Glad", "Heureux (heureuse) / Content(e)", "Je suis très content(e) !"),
            ("Sad / Disappointed", "Triste / Déçu(e)", "Je suis un peu déçu(e)"),
            ("Worried / Stressed", "Inquiet (inquiète) / Stressé(e)", "Ne sois pas inquiet !"),
            ("In my opinion / I think that...", "À mon avis / Je pense que...", "Giving an opinion"),
            ("I agree / I disagree", "Je suis d'accord / Je ne suis pas d'accord", "Agreement / disagreement"),
            ("I think it's a good idea", "Je trouve que c'est une bonne idée", "Polite evaluation"),
        ],
        "Flashcards: Emotions & Opinion",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l5_cards_fr = make_flip_cards(
        [
            ("😄 Sentiments positifs", "Heureux(se), content(e), ravi(e)", "Je suis ravi de vous voir !"),
            ("😢 Sentiments négatifs", "Triste, déçu(e), en colère", "Être en colère = être fâché"),
            ("😟 Inquiétude", "Inquiet / Inquiète, stressé(e)", "Elle est un peu inquiète"),
            ("💭 Donner son avis", "À mon avis / Je pense que / Je trouve que", "Pour argumenter au DELF A2"),
            ("👍👎 Accord / Désaccord", "Je suis d'accord / Je ne suis pas d'accord", "Tu as raison ! / C'est vrai, mais..."),
            ("😮 Surprise", "Surpris(e) / Étonné(e)", "Je suis vraiment surpris !"),
        ],
        "Cartes mémoire : Émotions et opinion",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 6. A2 WRITING: POSTCARD, INFORMAL & FORMAL EMAIL
    # =========================================================================
    l6_cards_ru = make_flip_cards(
        [
            ("Привет / Дорогой Поль (дружеское)", "Salut Paul / Cher Paul / Chère Marie", "Начало личного письма"),
            ("Уважаемые госпожа/господин (деловое)", "Madame, Monsieur,", "Начало официального email"),
            ("Я пишу вам, чтобы...", "Je vous écris pour...", "Цель делового письма"),
            ("Заранее спасибо", "Merci d'avance", "Вежливая формула"),
            ("С уважением (деловое 🇫🇷 / 🇧🇪)", "Cordialement / Bien à vous 🇧🇪", "В Бельгии «Bien à vous» — стандарт!"),
            ("Целую / До скорого (дружеское)", "Bisous / Bises / À bientôt / Amitiés", "Концовка личного письма"),
        ],
        "Карточки для запоминания: Письма и Email",
        "Нажмите на карточку, чтобы проверить формулу:",
        "Нажмите для перевода",
    )
    l6_cards_uk = make_flip_cards(
        [
            ("Привіт / Дорогий Поль (дружнє)", "Salut Paul / Cher Paul / Chère Marie", "Початок особистого листа"),
            ("Шановні пані/пане (ділове)", "Madame, Monsieur,", "Початок офіційного email"),
            ("Я пишу вам, щоб...", "Je vous écris pour...", "Мета ділового листа"),
            ("Наперед дякую", "Merci d'avance", "Ввічлива формула"),
            ("З повагою (ділове 🇫🇷 / 🇧🇪)", "Cordialement / Bien à vous 🇧🇪", "У Бельгії «Bien à vous» — стандарт!"),
            ("Цілую / До зустрічі (дружнє)", "Bisous / Bises / À bientôt / Amitiés", "Завершення дружнього листа"),
        ],
        "Картки для запам'ятовування: Листи та Email",
        "Натисніть на картку, щоб перевірити формулу:",
        "Натисніть для перекладу",
    )
    l6_cards_en = make_flip_cards(
        [
            ("Hi / Dear Paul (informal)", "Salut Paul / Cher Paul / Chère Marie", "Informal greeting"),
            ("Dear Sir or Madam (formal)", "Madame, Monsieur,", "Formal email opening"),
            ("I am writing to you to...", "Je vous écris pour...", "Stating the purpose"),
            ("Thank you in advance", "Merci d'avance", "Polite closing line"),
            ("Best regards (formal 🇫🇷 / 🇧🇪)", "Cordialement / Bien à vous 🇧🇪", "'Bien à vous' is huge in Belgium!"),
            ("Kisses / See you soon (informal)", "Bisous / À bientôt / Amitiés", "Informal sign-off"),
        ],
        "Flashcards: A2 Writing & Emails",
        "Click a card to flip it and check:",
        "Click to flip",
    )
    l6_cards_fr = make_flip_cards(
        [
            ("👋 Début amical", "Salut / Coucou / Cher Paul / Chère Marie", "Pour un ami ou la famille"),
            ("💼 Début formel", "Madame, Monsieur, / Bonjour Madame Dupont,", "Administration, travail, école"),
            ("🎯 Expliquer la raison", "Je vous écris pour demander / réserver...", "Phrase d'introduction"),
            ("🙏 Remercier à la fin", "Je vous remercie d'avance.", "Très poli et apprécié"),
            ("✉️ Fin formelle (🇫🇷 / 🇧🇪)", "Cordialement, / Bien à vous, 🇧🇪", "Formules professionnelles standard"),
            ("💛 Fin amicale", "À très bientôt ! / Bisous / Amitiés,", "Pour un proche"),
        ],
        "Cartes mémoire : Écrire un mail / une lettre",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # LESSON 1: ADVERBS & QUANTITY
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 48,
            "data_lesson_id": "lesson-adverbs-quantity",
            "title_uk": "📐 Прислівники (-ment, частота) та вирази кількості",
            "title_ru": "📐 Наречия (-ment, частота) и выражения количества",
            "title_en": "📐 Adverbs (-ment, Frequency) & Quantity Expressions",
            "title_fr": "📐 Les adverbes et les expressions de quantité",
            "content_html_ru": f"""
            <h2>Наречия образа действия, частоты и выражения количества</h2>
            <p>Наречия делают речь выразительной и точной, а выражения количества позволяют грамотно говорить о мерах и объёмах.</p>

            <h3>1. ⚙️ Как образовать наречие на -MENT</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Простое правило: Женский род прилагательного + -ment</div>
                <div class="callout-content">
                    <ul>
                        <li><em>lent → lente</em> ➔ <strong>lentement</strong> (медленно)</li>
                        <li><em>heureux → heureuse</em> ➔ <strong>heureusement</strong> (к счастью)</li>
                        <li><em>facile</em> (уже на -e) ➔ <strong>facilement</strong> (легко)</li>
                        <li>Если муж. род оканчивается на гласную: <em>vrai</em> ➔ <strong>vraiment</strong>, <em>poli</em> ➔ <strong>poliment</strong>.</li>
                        <li>Особые формы: <em>bon ➔ <strong>bien</strong></em>, <em>mauvais ➔ <strong>mal</strong></em>, <em>rapide ➔ <strong>vite / rapidement</strong></em>.</li>
                    </ul>
                </div>
            </div>

            <h3>2. 📦 Выражения количества: ВСЕГДА предлог DE (D')!</h3>
            <div class="conjugation-grid">
                <div><strong>beaucoup de</strong> — много</div>
                <div><strong>un peu de</strong> — немного</div>
                <div><strong>trop de</strong> — слишком много</div>
                <div><strong>assez de</strong> — достаточно</div>
                <div><strong>peu de</strong> — мало</div>
                <div><strong>un kilo de / un verre de / une bouteille de</strong></div>
            </div>

            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Никаких DU / DE LA / DES после слов количества!</div>
                <div class="callout-content">
                    <p>❌ <em>J'ai beaucoup des amis.</em> ➔ ✅ <strong>J'ai beaucoup d'amis.</strong><br>
                    ❌ <em>Il boit trop du café.</em> ➔ ✅ <strong>Il boit trop de café.</strong></p>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Прислівники способу дії, частоти та вирази кількості</h2>
            <h3>1. ⚙️ Утворення прислівників на -MENT</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Правило: Жіночий рід прикметника + -ment</div>
                <div class="callout-content">
                    <ul>
                        <li><em>lent → lente</em> ➔ <strong>lentement</strong>, <em>heureux → heureuse</em> ➔ <strong>heureusement</strong></li>
                        <li><em>facile</em> ➔ <strong>facilement</strong>, <em>vrai</em> ➔ <strong>vraiment</strong></li>
                        <li>Винятки: <em>bon ➔ <strong>bien</strong></em>, <em>mauvais ➔ <strong>mal</strong></em>.</li>
                    </ul>
                </div>
            </div>

            <h3>2. 📦 Вирази кількості: ЗАВЖДИ прийменник DE (D')!</h3>
            <div class="conjugation-grid">
                <div><strong>beaucoup de</strong> — багато</div>
                <div><strong>un peu de</strong> — трохи</div>
                <div><strong>trop de</strong> — забагато</div>
                <div><strong>assez de</strong> — достатньо</div>
                <div><strong>peu de</strong> — мало</div>
                <div><strong>un kilo de / un verre de</strong></div>
            </div>
            <p><strong>Запам'ятайте:</strong> <em>beaucoup <strong>d'</strong>amis</em> (НЕ *des amis!), <em>trop <strong>de</strong> café</em> (НЕ *du café!).</p>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Adverbs (-ment, Frequency) & Quantity Expressions</h2>
            <h3>1. ⚙️ Forming -MENT Adverbs</h3>
            <p>Take the <strong>feminine adjective + -ment</strong>: <em>lente → lentement</em>, <em>heureuse → heureusement</em>, <em>facile → facilement</em>. (If masc. ends in a vowel: <em>vrai → vraiment</em>. Irregulars: <em>bien, mal, vite</em>.)</p>

            <h3>2. 📦 Quantity Expressions: ALWAYS DE / D'!</h3>
            <div class="conjugation-grid">
                <div><strong>beaucoup de</strong> (a lot of)</div>
                <div><strong>un peu de</strong> (a little)</div>
                <div><strong>trop de</strong> (too much/many)</div>
                <div><strong>assez de</strong> (enough)</div>
                <div><strong>peu de</strong> (few/little)</div>
                <div><strong>un kilo de / un verre de</strong></div>
            </div>
            <p>Never use <em>du / de la / des</em> after quantity words: <em>beaucoup <strong>d'</strong>amis</em>, <em>trop <strong>de</strong> sucre</em>.</p>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les adverbes et les expressions de quantité</h2>
            <p><strong>Formation en -ment :</strong> adjectif féminin + <em>-ment</em> (<em>lentement, heureusement, facilement</em>). Irréguliers : <em>bien, mal, vraiment, vite</em>.</p>
            <div class="callout-box callout-warning">
                <div class="callout-title">⚠️ Quantité + DE / D' (jamais du / de la / des !)</div>
                <div class="callout-content">
                    <p><em>Beaucoup d'amis, trop de sucre, assez de temps, un peu de lait, un kilo de pommes.</em></p>
                </div>
            </div>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную фразу: «У него много друзей в Бельгии»:",
                    "text_uk": "Оберіть правильне речення: «У нього багато друзів у Бельгії»:",
                    "text_en": "Choose the correct sentence: 'He has many friends in Belgium':",
                    "text_fr": "Quelle phrase est correcte ?",
                    "choices": [
                        ("Il a beaucoup d'amis en Belgique.", "Il a beaucoup d'amis en Belgique.", "Il a beaucoup d'amis en Belgique.", "Il a beaucoup d'amis en Belgique.", True),
                        ("Il a beaucoup des amis en Belgique.", "Il a beaucoup des amis en Belgique.", "Il a beaucoup des amis en Belgique.", "Il a beaucoup des amis en Belgique.", False),
                        ("Il a beaucoup les amis en Belgique.", "Il a beaucoup les amis en Belgique.", "Il a beaucoup les amis en Belgique.", "Il a beaucoup les amis en Belgique.", False),
                        ("Il a beaucoup de amis en Belgique.", "Il a beaucoup de amis en Belgique.", "Il a beaucoup de amis en Belgique.", "Il a beaucoup de amis en Belgique.", False),
                    ],
                },
                {
                    "text_ru": "Как образуется наречие от прилагательного « lent » (медленный)?",
                    "text_uk": "Як утворюється прислівник від прикметника « lent » (повільний)?",
                    "text_en": "What is the adverb formed from 'lent' (slow)?",
                    "text_fr": "Quel est l'adverbe dérivé de « lent » ?",
                    "choices": [
                        ("lentement", "lentement", "lentement", "lentement", True),
                        ("lentment", "lentment", "lentment", "lentment", False),
                        ("lentament", "lentament", "lentament", "lentament", False),
                        ("lente", "lente", "lente", "lente", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Il y a ___ bruit dans la rue ! » (слишком много шума)",
                    "text_uk": "Заповніть пропуск: « Il y a ___ bruit dans la rue ! » (забагато шуму)",
                    "text_en": "Fill in the blank: 'Il y a ___ bruit dans la rue !' (too much noise)",
                    "text_fr": "Complétez : « Il y a ___ bruit dans la rue ! »",
                    "choices": [
                        ("trop de", "trop de", "trop de", "trop de", True),
                        ("trop du", "trop du", "trop du", "trop du", False),
                        ("trop le", "trop le", "trop le", "trop le", False),
                        ("beaucoup du", "beaucoup du", "beaucoup du", "beaucoup du", False),
                    ],
                },
                {
                    "text_ru": "Где обычно стоит короткое наречие « déjà » в Passé Composé?",
                    "text_uk": "Де зазвичай стоїть короткий прислівник « déjà » у Passé Composé?",
                    "text_en": "Where does the short adverb 'déjà' go in Passé Composé?",
                    "text_fr": "Quelle phrase au passé composé est correcte ?",
                    "choices": [
                        ("J'ai déjà visité Bruges.", "J'ai déjà visité Bruges.", "J'ai déjà visité Bruges.", "J'ai déjà visité Bruges.", True),
                        ("Je déjà ai visité Bruges.", "Je déjà ai visité Bruges.", "Je déjà ai visité Bruges.", "Je déjà ai visité Bruges.", False),
                        ("Déjà j'ai visité Bruges.", "Déjà j'ai visité Bruges.", "Déjà j'ai visité Bruges.", "Déjà j'ai visité Bruges.", False),
                        ("J'ai visité Bruges déjà pas.", "J'ai visité Bruges déjà pas.", "J'ai visité Bruges déjà pas.", "J'ai visité Bruges déjà pas.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 2: LOGICAL CONNECTORS & SI-CLAUSES
        # =====================================================================
        {
            "topic": t_grammar,
            "order": 49,
            "data_lesson_id": "lesson-connectors-si-clauses",
            "title_uk": "🧩 Логічні зв'язки та умовні речення з Si",
            "title_ru": "🧩 Логические связки речи и условные фразы с Si",
            "title_en": "🧩 Logical Connectors & Si-Clauses",
            "title_fr": "🧩 Les connecteurs logiques et l'hypothèse avec « Si »",
            "content_html_ru": f"""
            <h2>Как строить связную речь уровня A2</h2>
            <p>На экзамене <strong>DELF A2</strong> оценивается умение логично связывать мысли: объяснять причину, делать вывод, возражать и ставить условия.</p>

            <h3>1. 🔗 4 группы логических связок</h3>
            <div class="conjugation-grid">
                <div><strong>💡 Причина:</strong> <em>parce que, car</em><br><em>Je reste chez moi <strong>parce qu'</strong>il pleut.</em></div>
                <div><strong>➡️ Следствие:</strong> <em>donc, alors</em><br><em>Il pleut, <strong>donc</strong> je prends le métro.</em></div>
                <div><strong>⚡ Противопоставление:</strong> <em>mais, pourtant, cependant</em><br><em>C'est cher, <strong>mais</strong> c'est délicieux.</em></div>
                <div><strong>🔢 Последовательность:</strong> <em>d'abord, ensuite, puis, enfin</em><br><em><strong>D'abord</strong> le travail, <strong>ensuite</strong> le repos !</em></div>
            </div>

            <h3>2. 🌦️ Условные предложения с SI (уровень A2)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула реального условия: SI + Présent ➔ Présent / Futur / Impératif</div>
                <div class="callout-content">
                    <ul>
                        <li><em><strong>S'il</strong> fait beau demain, nous <strong>irons</strong> à la mer.</em> (Если завтра будет хорошая погода, мы поедем на море.)</li>
                        <li><em><strong>Si</strong> tu as le temps, <strong>appelle</strong>-moi !</em> (Если у тебя будет время, позвони мне!)</li>
                    </ul>
                    <p><strong>⚠️ Внимание:</strong> после <strong>si</strong> НИКОГДА не ставится Futur (не <em>*s'il fera beau</em> — только <em>s'il fait beau</em>!). А элизия <strong>s'</strong> бывает ТОЛЬКО перед <em>il / ils</em> (<em>s'il</em>, но <em>si elle, si on</em>).</p>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як будувати зв'язне мовлення рівня A2</h2>
            <div class="conjugation-grid">
                <div><strong>💡 Причина:</strong> <em>parce que, car</em></div>
                <div><strong>➡️ Наслідок:</strong> <em>donc, alors</em></div>
                <div><strong>⚡ Протиставлення:</strong> <em>mais, pourtant, cependant</em></div>
                <div><strong>🔢 Послідовність:</strong> <em>d'abord, ensuite, puis, enfin</em></div>
            </div>

            <h3>2. 🌦️ Умовні речення з SI (A2)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 SI + Présent ➔ Présent / Futur / Impératif</div>
                <div class="callout-content">
                    <p><em><strong>S'il</strong> fait beau demain, nous <strong>irons</strong> à la mer.</em><br>
                    <strong>⚠️ Пам'ятайте:</strong> після <em>si</em> ніколи не вживається Futur! Скорочення <strong>s'</strong> — лише перед <em>il / ils</em> (<em>s'il</em>, але <em>si elle</em>).</p>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Logical Connectors & Real Si-Clauses (A2)</h2>
            <div class="conjugation-grid">
                <div><strong>Cause:</strong> <em>parce que, car</em></div>
                <div><strong>Consequence:</strong> <em>donc, alors</em></div>
                <div><strong>Contrast:</strong> <em>mais, pourtant, cependant</em></div>
                <div><strong>Order:</strong> <em>d'abord, ensuite, puis, enfin</em></div>
            </div>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Real Conditions: SI + Present ➔ Present / Future / Imperative</div>
                <div class="callout-content">
                    <p><em><strong>S'il</strong> fait beau demain, nous <strong>irons</strong> à la mer.</em><br>
                    Never put Future right after <em>si</em>, and only elide <em>si → s'</em> before <em>il / ils</em> (<em>s'il</em>, NOT <em>*s'elle</em>).</p>
                </div>
            </div>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les connecteurs logiques et les phrases avec « Si »</h2>
            <div class="conjugation-grid">
                <div><strong>Cause :</strong> parce que, car</div>
                <div><strong>Conséquence :</strong> donc, alors</div>
                <div><strong>Opposition :</strong> mais, pourtant, cependant</div>
                <div><strong>Hypothèse :</strong> Si + Présent ➔ Futur / Impératif</div>
            </div>
            <p><strong>Attention :</strong> jamais de futur après « si » (<em>S'il pleut, je resterai</em>) et élision uniquement devant « il / ils » (<em>s'il</em>, mais <em>si elle</em>).</p>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную фразу с « Si »:",
                    "text_uk": "Оберіть правильне речення з « Si »:",
                    "text_en": "Choose the grammatically correct 'Si' sentence:",
                    "text_fr": "Quelle phrase avec « si » est correcte ?",
                    "choices": [
                        ("S'il fait beau demain, nous irons au parc.", "S'il fait beau demain, nous irons au parc.", "S'il fait beau demain, nous irons au parc.", "S'il fait beau demain, nous irons au parc.", True),
                        ("S'il fera beau demain, nous irons au parc.", "S'il fera beau demain, nous irons au parc.", "S'il fera beau demain, nous irons au parc.", "S'il fera beau demain, nous irons au parc.", False),
                        ("Si il fait beau demain, nous irons au parc.", "Si il fait beau demain, nous irons au parc.", "Si il fait beau demain, nous irons au parc.", "Si il fait beau demain, nous irons au parc.", False),
                        ("S'il ferait beau demain, nous irons au parc.", "S'il ferait beau demain, nous irons au parc.", "S'il ferait beau demain, nous irons au parc.", "S'il ferait beau demain, nous irons au parc.", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск (следствие): « Je suis malade, ___ je reste à la maison. »",
                    "text_uk": "Заповніть пропуск (наслідок): « Je suis malade, ___ je reste à la maison. »",
                    "text_en": "Fill in the blank (consequence): 'Je suis malade, ___ je reste à la maison.'",
                    "text_fr": "Complétez (conséquence) : « Je suis malade, ___ je reste à la maison. »",
                    "choices": [
                        ("donc", "donc", "donc", "donc", True),
                        ("parce que", "parce que", "parce que", "parce que", False),
                        ("mais", "mais", "mais", "mais", False),
                        ("car", "car", "car", "car", False),
                    ],
                },
                {
                    "text_ru": "Как правильно написать «Если она придёт»?",
                    "text_uk": "Як правильно написати «Якщо вона прийде»?",
                    "text_en": "How do you correctly write 'If she comes'?",
                    "text_fr": "Quelle forme est correcte ?",
                    "choices": [
                        ("Si elle vient", "Si elle vient", "Si elle vient", "Si elle vient", True),
                        ("S'elle vient", "S'elle vient", "S'elle vient", "S'elle vient", False),
                        ("Si elle viendra", "Si elle viendra", "Si elle viendra", "Si elle viendra", False),
                        ("S'elle viendra", "S'elle viendra", "S'elle viendra", "S'elle viendra", False),
                    ],
                },
                {
                    "text_ru": "Какая связка вводит причину?",
                    "text_uk": "Яка зв'язка вводить причину?",
                    "text_en": "Which connector introduces a cause?",
                    "text_fr": "Quel connecteur exprime la cause ?",
                    "choices": [
                        ("parce que", "parce que", "parce que", "parce que", True),
                        ("donc", "donc", "donc", "donc", False),
                        ("cependant", "cependant", "cependant", "cependant", False),
                        ("ensuite", "ensuite", "ensuite", "ensuite", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 3: HOBBIES & SPORT
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 19,
            "data_lesson_id": "lesson-hobbies-sport",
            "title_uk": "⚽ Хобі, спорт і дозвілля (Faire du vs Jouer à / de)",
            "title_ru": "⚽ Хобби, спорт и досуг (Faire du vs Jouer à / de)",
            "title_en": "⚽ Hobbies, Sports & Leisure (Faire du vs. Jouer à / de)",
            "title_fr": "⚽ Les loisirs et le sport (Faire du / Jouer à / Jouer de)",
            "content_html_ru": f"""
            <h2>Как рассказывать о хобби, спорте и музыке</h2>
            <p>Главная грамматическая тонкость этой темы — правильный выбор предлога после глаголов <strong>faire</strong> и <strong>jouer</strong>.</p>

            <h3>1. 🏆 Золотое правило: FAIRE DE vs JOUER À vs JOUER DE</h3>
            <div class="conjugation-grid">
                <div><strong>FAIRE + DU / DE LA / DE L'</strong><br>Индивидуальный спорт и занятия:<br><em>faire du vélo, de la natation, du yoga, de la danse, de l'escalade</em></div>
                <div><strong>JOUER + AU / À LA / AUX</strong><br>Командный спорт и игры:<br><em>jouer au football, au tennis, aux échecs, aux jeux vidéo</em></div>
                <div><strong>JOUER + DU / DE LA / DE L'</strong><br>Музыкальные инструменты:<br><em>jouer du piano, de la guitare, du violon</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💬 Полезные фразы для диалога</div>
                <div class="callout-content">
                    <p><em>— Qu'est-ce que tu fais pendant ton temps libre ?</em><br>
                    <em>— Le week-end, je fais du vélo, je lis et je joue parfois de la guitare.</em></p>
                </div>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як розповідати про хобі, спорт і музику</h2>
            <div class="conjugation-grid">
                <div><strong>FAIRE + DU / DE LA / DE L'</strong><br>Індивідуальний спорт і заняття:<br><em>faire du vélo, de la natation, du yoga</em></div>
                <div><strong>JOUER + AU / À LA / AUX</strong><br>Командний спорт та ігри:<br><em>jouer au football, au tennis, aux échecs</em></div>
                <div><strong>JOUER + DU / DE LA / DE L'</strong><br>Музичні інструменти:<br><em>jouer du piano, de la guitare</em></div>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Talking About Hobbies, Sports & Music</h2>
            <div class="conjugation-grid">
                <div><strong>FAIRE + DU / DE LA / DE L'</strong><br>Individual sports & activities:<br><em>faire du vélo, de la natation, du yoga</em></div>
                <div><strong>JOUER + AU / À LA / AUX</strong><br>Team sports & games:<br><em>jouer au football, au tennis, aux échecs</em></div>
                <div><strong>JOUER + DU / DE LA / DE L'</strong><br>Musical instruments:<br><em>jouer du piano, de la guitare</em></div>
            </div>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les loisirs et le sport : Faire du / Jouer à / Jouer de</h2>
            <div class="conjugation-grid">
                <div><strong>FAIRE DE :</strong> du vélo, de la natation, du ski, de la photo</div>
                <div><strong>JOUER À :</strong> au foot, au tennis, aux cartes, aux jeux vidéo</div>
                <div><strong>JOUER DE :</strong> du piano, de la guitare, du violon</div>
            </div>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Заполните пропуск: « Mon frère joue ___ guitare depuis trois ans. »",
                    "text_uk": "Заповніть пропуск: « Mon frère joue ___ guitare depuis trois ans. »",
                    "text_en": "Fill in the blank: 'Mon frère joue ___ guitare depuis trois ans.'",
                    "text_fr": "Complétez (instrument de musique) : « Mon frère joue ___ guitare. »",
                    "choices": [
                        ("de la", "de la", "de la", "de la", True),
                        ("à la", "à la", "à la", "à la", False),
                        ("au", "au", "au", "au", False),
                        ("du", "du", "du", "du", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Le samedi, nous jouons ___ tennis. »",
                    "text_uk": "Заповніть пропуск: « Le samedi, nous jouons ___ tennis. »",
                    "text_en": "Fill in the blank: 'Le samedi, nous jouons ___ tennis.'",
                    "text_fr": "Complétez (sport) : « Le samedi, nous jouons ___ tennis. »",
                    "choices": [
                        ("au", "au", "au", "au", True),
                        ("du", "du", "du", "du", False),
                        ("de la", "de la", "de la", "de la", False),
                        ("en", "en", "en", "en", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « En été, je fais ___ natation. »",
                    "text_uk": "Заповніть пропуск: « En été, je fais ___ natation. »",
                    "text_en": "Fill in the blank: 'En été, je fais ___ natation.'",
                    "text_fr": "Complétez : « En été, je fais ___ natation. »",
                    "choices": [
                        ("de la", "de la", "de la", "de la", True),
                        ("à la", "à la", "à la", "à la", False),
                        ("du", "du", "du", "du", False),
                        ("au", "au", "au", "au", False),
                    ],
                },
                {
                    "text_ru": "Что означает « faire de la randonnée »?",
                    "text_uk": "Що означає « faire de la randonnée »?",
                    "text_en": "What does 'faire de la randonnée' mean?",
                    "text_fr": "Que signifie « faire de la randonnée » ?",
                    "choices": [
                        ("Ходить в пеший поход (хайкинг)", "Ходити в піший похід (хайкінг)", "To go hiking", "Marcher longuement dans la nature", True),
                        ("Играть в шахматы", "Грати в шахи", "To play chess", "Jouer aux échecs", False),
                        ("Кататься на коньках", "Кататися на ковзанах", "To go ice-skating", "Faire du patin à glace", False),
                        ("Заниматься рисованием", "Займатися малюванням", "To draw", "Faire du dessin", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 4: HOLIDAYS, HOTEL & NARRATING A TRIP
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 20,
            "data_lesson_id": "lesson-holidays-hotel",
            "title_uk": "🏖️ Відпустка, готель та розповідь про подорож",
            "title_ru": "🏖️ Отпуск, отель и рассказ о поездке",
            "title_en": "🏖️ Holidays, Hotel & Narrating a Trip",
            "title_fr": "🏖️ Les vacances, l'hôtel et raconter un voyage",
            "content_html_ru": f"""
            <h2>Бронируем отель и рассказываем о своих каникулах</h2>
            <p>Рассказ о прошлой поездке — классическое задание <strong>DELF A2</strong>, где вместе работают <strong>Imparfait</strong> (фон и погода) и <strong>Passé Composé</strong> (главные события).</p>

            <h3>1. 🏨 В отеле (À l'hôtel)</h3>
            <div class="conjugation-grid">
                <div><strong>réserver une chambre simple / double</strong> — забронировать номер на 1 / 2 чел.</div>
                <div><strong>la réception / la clé / la carte</strong> — ресепшен / ключ / карта</div>
                <div><strong>le petit-déjeuner est compris</strong> — завтрак включён</div>
                <div><strong>à la mer / à la montagne / à la campagne</strong> — на море / в горах / в деревне</div>
            </div>

            <h3>2. ✍️ Образец рассказа A2 (Imparfait + Passé Composé)</h3>
            <div class="example-box">
                <p><em>« L'été dernier, <strong>nous sommes partis</strong> en vacances à la mer du Nord (à Ostende 🇧🇪). <strong>Il faisait</strong> très beau et l'hôtel <strong>était</strong> calme et confortable. Chaque matin, nous <strong>prenions</strong> le petit-déjeuner sur la terrasse. Un jour, <strong>nous avons loué</strong> des vélos et <strong>nous avons visité</strong> Bruges. C'<strong>était</strong> inoubliable ! »</em></p>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Бронюємо готель і розповідаємо про відпустку</h2>
            <p>Розповідь про минулу подорож — класичне завдання <strong>DELF A2</strong>, де поєднуються <strong>Imparfait</strong> (фон і погода) та <strong>Passé Composé</strong> (події).</p>

            <h3>1. 🏨 У готелі (À l'hôtel)</h3>
            <div class="conjugation-grid">
                <div><strong>réserver une chambre simple / double</strong></div>
                <div><strong>la réception / la clé / le wifi</strong></div>
                <div><strong>le petit-déjeuner est compris</strong></div>
                <div><strong>à la mer / à la montagne / à la campagne</strong></div>
            </div>

            <h3>2. ✍️ Зразок розповіді A2</h3>
            <div class="example-box">
                <p><em>« L'été dernier, <strong>nous sommes partis</strong> à la mer du Nord (à Ostende 🇧🇪). <strong>Il faisait</strong> beau et l'hôtel <strong>était</strong> calme. Un jour, <strong>nous avons loué</strong> des vélos et <strong>nous avons visité</strong> Bruges. C'<strong>était</strong> inoubliable ! »</em></p>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Booking a Hotel & Talking About a Past Trip</h2>
            <p>Narrating a trip is a classic <strong>DELF A2</strong> task combining <strong>Imparfait</strong> (background/weather) and <strong>Passé Composé</strong> (events).</p>

            <h3>1. 🏨 Hotel Essentials</h3>
            <div class="conjugation-grid">
                <div><strong>réserver une chambre simple / double</strong></div>
                <div><strong>le petit-déjeuner est compris</strong></div>
                <div><strong>faire sa valise</strong> (pack one's bag)</div>
                <div><strong>à la mer / à la montagne / à la campagne</strong></div>
            </div>

            <h3>2. ✍️ Model A2 Story</h3>
            <div class="example-box">
                <p><em>« L'été dernier, <strong>nous sommes partis</strong> à Ostende 🇧🇪. <strong>Il faisait</strong> beau et l'hôtel <strong>était</strong> calme. Un jour, <strong>nous avons loué</strong> des vélos et <strong>nous avons visité</strong> Bruges. C'<strong>était</strong> inoubliable ! »</em></p>
            </div>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les vacances, l'hôtel et raconter un voyage</h2>
            <div class="example-box">
                <p><em>« L'été dernier, <strong>nous sommes partis</strong> à Ostende 🇧🇪. <strong>Il faisait</strong> très beau et l'hôtel <strong>était</strong> calme. Un jour, <strong>nous avons loué</strong> des vélos et <strong>nous avons visité</strong> Bruges. C'<strong>était</strong> inoubliable ! »</em></p>
            </div>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как спросить на ресепшене «Завтрак включён?»?",
                    "text_uk": "Як запитати на рецепції «Сніданок включений?»?",
                    "text_en": "How do you ask 'Is breakfast included?' at a hotel?",
                    "text_fr": "Comment demander si le petit-déjeuner est inclus dans le prix ?",
                    "choices": [
                        ("Le petit-déjeuner est-il compris ?", "Le petit-déjeuner est-il compris ?", "Le petit-déjeuner est-il compris ?", "Le petit-déjeuner est-il compris ?", True),
                        ("Le petit-déjeuner est-il parti ?", "Le petit-déjeuner est-il parti ?", "Le petit-déjeuner est-il parti ?", "Le petit-déjeuner est-il parti ?", False),
                        ("Le petit-déjeuner est-il réservé ?", "Le petit-déjeuner est-il réservé ?", "Le petit-déjeuner est-il réservé ?", "Le petit-déjeuner est-il réservé ?", False),
                        ("Le petit-déjeuner est-il double ?", "Le petit-déjeuner est-il double ?", "Le petit-déjeuner est-il double ?", "Le petit-déjeuner est-il double ?", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильное время для описания погоды в прошлом: « В тот день светило солнце »:",
                    "text_uk": "Оберіть правильний час для опису погоди в минулому:",
                    "text_en": "Choose the right tense for describing past weather:",
                    "text_fr": "Quel temps utilise-t-on pour décrire la météo dans un récit au passé ?",
                    "choices": [
                        ("Il faisait beau (Imparfait)", "Il faisait beau (Imparfait)", "Il faisait beau (Imparfait)", "Il faisait beau (Imparfait)", True),
                        ("Il fera beau (Futur)", "Il fera beau (Futur)", "Il fera beau (Futur)", "Il fera beau (Futur)", False),
                        ("Il va faire beau (Futur Proche)", "Il va faire beau (Futur Proche)", "Il va faire beau (Futur Proche)", "Il va faire beau (Futur Proche)", False),
                        ("Fais beau (Impératif)", "Fais beau (Impératif)", "Fais beau (Impératif)", "Fais beau (Impératif)", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Поехать в отпуск в горы»?",
                    "text_uk": "Як сказати «Поїхати у відпустку в гори»?",
                    "text_en": "How do you say 'To go on holiday to the mountains'?",
                    "text_fr": "Complétez : « Cet hiver, nous partons en vacances ___ montagne. »",
                    "choices": [
                        ("à la", "à la", "à la", "à la", True),
                        ("au", "au", "au", "au", False),
                        ("dans", "dans", "dans", "dans", False),
                        ("du", "du", "du", "du", False),
                    ],
                },
                {
                    "text_ru": "Что означает « faire sa valise »?",
                    "text_uk": "Що означає « faire sa valise »?",
                    "text_en": "What does 'faire sa valise' mean?",
                    "text_fr": "Que signifie « faire sa valise » ?",
                    "choices": [
                        ("Собирать чемодан", "Збирати валізу", "To pack one's suitcase", "Préparer ses affaires pour partir", True),
                        ("Покупать билет на поезд", "Купувати квиток на поїзд", "To buy a train ticket", "Acheter un billet de train", False),
                        ("Бронировать гостиницу", "Бронювати готель", "To book a hotel", "Réserver un hôtel", False),
                        ("Осматривать город", "Оглядати місто", "To visit a city", "Visiter une ville", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 5: EMOTIONS & OPINION
        # =====================================================================
        {
            "topic": t_dialogues,
            "order": 37,
            "data_lesson_id": "lesson-emotions-opinion",
            "title_uk": "💭 Емоції, почуття та висловлення думки",
            "title_ru": "💭 Эмоции, чувства и выражение мнения",
            "title_en": "💭 Emotions, Feelings & Expressing Opinion",
            "title_fr": "💭 Les émotions et exprimer son opinion",
            "content_html_ru": f"""
            <h2>Как выразить свои эмоции и точку зрения</h2>
            <p>На уровне A2 важно уметь не только называть факты, но и говорить, <strong>что вы чувствуете</strong> и <strong>что вы думаете</strong> о ситуации.</p>

            <h3>1. 😊 Эмоции и состояния (с глаголом ÊTRE)</h3>
            <div class="conjugation-grid">
                <div><strong>heureux / heureuse</strong> — счастливый</div>
                <div><strong>content(e) / ravi(e)</strong> — довольный / рад</div>
                <div><strong>triste / déçu(e)</strong> — грустный / разочарованный</div>
                <div><strong>inquiet / inquiète</strong> — обеспокоенный</div>
                <div><strong>surpris(e)</strong> — удивлённый</div>
                <div><strong>en colère / fâché(e)</strong> — злой / сердитый</div>
            </div>

            <h3>2. 💭 Как высказать мнение и поддержать дискуссию</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Готовые фразы для устной части DELF A2</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Высказать мнение:</strong> <em><strong>À mon avis</strong>, c'est super. / <strong>Je pense que</strong> c'est utile. / <strong>Je trouve que</strong> cette ville est magnifique.</em></li>
                        <li><strong>Согласиться:</strong> <em><strong>Je suis d'accord</strong> avec toi. / <strong>Tu as raison !</strong> / Tout à fait !</em></li>
                        <li><strong>Вежливо возразить:</strong> <em><strong>Je ne suis pas d'accord.</strong> / <strong>C'est vrai, mais</strong> je préfère...</em></li>
                    </ul>
                </div>
            </div>
            {l5_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як висловити свої емоції та точку зору</h2>
            <div class="conjugation-grid">
                <div><strong>heureux / heureuse</strong> — щасливий</div>
                <div><strong>content(e) / ravi(e)</strong> — задоволений / радий</div>
                <div><strong>triste / déçu(e)</strong> — сумний / розчарований</div>
                <div><strong>inquiet / inquiète</strong> — стурбований</div>
                <div><strong>surpris(e)</strong> — здивований</div>
                <div><strong>en colère / fâché(e)</strong> — сердитий</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Готові фрази для DELF A2</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Думка:</strong> <em>À mon avis... / Je pense que... / Je trouve que...</em></li>
                        <li><strong>Згода:</strong> <em>Je suis d'accord. / Tu as raison !</em></li>
                        <li><strong>Незгода:</strong> <em>Je ne suis pas d'accord. / C'est vrai, mais...</em></li>
                    </ul>
                </div>
            </div>
            {l5_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Expressing Emotions & Opinions (A2)</h2>
            <div class="conjugation-grid">
                <div><strong>heureux(se) / content(e)</strong> — happy / glad</div>
                <div><strong>triste / déçu(e)</strong> — sad / disappointed</div>
                <div><strong>inquiet / inquiète</strong> — worried</div>
                <div><strong>surpris(e) / en colère</strong> — surprised / angry</div>
            </div>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Key DELF A2 Opinion Starters</div>
                <div class="callout-content">
                    <ul>
                        <li><em><strong>À mon avis</strong>... / <strong>Je pense que</strong>... / <strong>Je trouve que</strong>...</em></li>
                        <li><em><strong>Je suis d'accord</strong> / <strong>Tu as raison !</strong> / <strong>Je ne suis pas d'accord</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l5_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Exprimer ses émotions et son opinion</h2>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Formules indispensables</div>
                <div class="callout-content">
                    <p><strong>Émotions :</strong> <em>être heureux(se), content(e), ravi(e), triste, déçu(e), inquiet(ète), surpris(e), en colère</em>.<br>
                    <strong>Opinion :</strong> <em>À mon avis, je pense que, je trouve que, je suis d'accord, je ne suis pas d'accord, tu as raison</em>.</p>
                </div>
            </div>
            {l5_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как сказать «По-моему, это отличная идея»?",
                    "text_uk": "Як сказати «На мою думку, це чудова ідея»?",
                    "text_en": "How do you say 'In my opinion, it's a great idea'?",
                    "text_fr": "Complétez pour donner votre opinion : « ___, c'est une excellente idée. »",
                    "choices": [
                        ("À mon avis", "À mon avis", "À mon avis", "À mon avis", True),
                        ("En mon avis", "En mon avis", "En mon avis", "En mon avis", False),
                        ("Pour mon avis", "Pour mon avis", "Pour mon avis", "Pour mon avis", False),
                        ("De mon avis", "De mon avis", "De mon avis", "De mon avis", False),
                    ],
                },
                {
                    "text_ru": "Какая форма женского рода у прилагательного « inquiet » (обеспокоенный)?",
                    "text_uk": "Яка форма жіночого роду у прикметника « inquiet » (стурбований)?",
                    "text_en": "What is the feminine form of 'inquiet' (worried)?",
                    "text_fr": "Quel est le féminin de « inquiet » ?",
                    "choices": [
                        ("inquiète", "inquiète", "inquiète", "inquiète", True),
                        ("inquiete", "inquiete", "inquiete", "inquiete", False),
                        ("inquiette", "inquiette", "inquiette", "inquiette", False),
                        ("inquieuse", "inquieuse", "inquieuse", "inquieuse", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Я с тобой согласен»?",
                    "text_uk": "Як сказати «Я з тобою згоден»?",
                    "text_en": "How do you say 'I agree with you'?",
                    "text_fr": "Quelle expression signifie que l'on partage l'avis de quelqu'un ?",
                    "choices": [
                        ("Je suis d'accord avec toi.", "Je suis d'accord avec toi.", "Je suis d'accord avec toi.", "Je suis d'accord avec toi.", True),
                        ("J'ai d'accord avec toi.", "J'ai d'accord avec toi.", "J'ai d'accord avec toi.", "J'ai d'accord avec toi.", False),
                        ("Je fais d'accord avec toi.", "Je fais d'accord avec toi.", "Je fais d'accord avec toi.", "Je fais d'accord avec toi.", False),
                        ("Je suis en colère avec toi.", "Je suis en colère avec toi.", "Je suis en colère avec toi.", "Je suis en colère avec toi.", False),
                    ],
                },
                {
                    "text_ru": "Что означает « Je suis déçu(e) »?",
                    "text_uk": "Що означає « Je suis déçu(e) »?",
                    "text_en": "What does 'Je suis déçu(e)' mean?",
                    "text_fr": "Que signifie « être déçu » ?",
                    "choices": [
                        ("Я разочарован(а)", "Я розчарований(а)", "I am disappointed", "Ne pas être satisfait d'un résultat", True),
                        ("Я в восторге", "Я у захваті", "I am thrilled", "Être ravi", False),
                        ("Я устал(а)", "Я втомився(лась)", "I am tired", "Être fatigué", False),
                        ("Я спокоен(на)", "Я спокійний(а)", "I am calm", "Être calme", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 6: A2 WRITING (POSTCARD, INFORMAL & FORMAL EMAIL)
        # =====================================================================
        {
            "topic": t_dialogues,
            "order": 38,
            "data_lesson_id": "lesson-writing-a2",
            "title_uk": "✉️ Письмове мовлення A2: листівка, дружній та діловий email",
            "title_ru": "✉️ Письменная речь A2: открытка, личное письмо и деловой email",
            "title_en": "✉️ A2 Writing: Postcard, Informal & Formal Email",
            "title_fr": "✉️ Écrire en français (A2) : lettre amicale et mail professionnel",
            "content_html_ru": f"""
            <h2>Как правильно написать письмо или email по-французски</h2>
            <p>Во франкоязычной среде (и особенно в бельгийских учреждениях!) очень важно соблюдать <strong>регистр общения</strong>: дружеский (<em>tu</em>) или официальный (<em>vous</em>).</p>

            <h3>1. 📊 Дружеское vs Деловое письмо</h3>
            <div class="conjugation-grid">
                <div>
                    <strong>💛 Личное письмо / открытка (Tu)</strong><br>
                    • <strong>Начало:</strong> <em>Salut Paul ! / Coucou ! / Cher Paul, / Chère Marie,</em><br>
                    • <strong>Вступление:</strong> <em>Comment ça va ? Je t'écris de Bruxelles...</em><br>
                    • <strong>Концовка:</strong> <em>À très bientôt ! / Bisous / Bises / Amitiés,</em>
                </div>
                <div>
                    <strong>💼 Деловой email (Vous)</strong><br>
                    • <strong>Начало:</strong> <em>Madame, Monsieur, / Bonjour Madame Dupont,</em><br>
                    • <strong>Цель:</strong> <em>Je vous écris pour réserver / demander des informations...</em><br>
                    • <strong>Концовка:</strong> <em>Merci d'avance. Cordialement, / <strong>Bien à vous,</strong> 🇧🇪</em>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Секрет бельгийской деловой переписки!</div>
                <div class="callout-content">
                    <p>В Бельгии формула <strong>« Bien à vous, »</strong> (С наилучшими пожеланиями / Искренне ваш) — самый естественный и универсальный способ завершить любой вежливый email (в коммуну, школу, банк или коллеге).</p>
                </div>
            </div>
            {l6_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Як правильно написати листа або email французькою</h2>
            <div class="conjugation-grid">
                <div>
                    <strong>💛 Дружній лист / листівка (Tu)</strong><br>
                    • <em>Salut ! / Cher Paul, / Chère Marie,</em><br>
                    • <em>À très bientôt ! / Bisous / Amitiés,</em>
                </div>
                <div>
                    <strong>💼 Діловий email (Vous)</strong><br>
                    • <em>Madame, Monsieur, / Bonjour Madame Dupont,</em><br>
                    • <em>Je vous écris pour... / Merci d'avance.</em><br>
                    • <em>Cordialement, / <strong>Bien à vous,</strong> 🇧🇪</em>
                </div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгійський стандарт!</div>
                <div class="callout-content">
                    <p>У Бельгії формула <strong>« Bien à vous, »</strong> — найпоширеніше ввічливе завершення для будь-якого ділового email.</p>
                </div>
            </div>
            {l6_cards_uk}
            """,
            "content_html_en": f"""
            <h2>How to Write Informal & Formal Emails in French (A2)</h2>
            <div class="conjugation-grid">
                <div>
                    <strong>💛 Informal (Tu)</strong><br>
                    • <em>Salut ! / Cher Paul, / Chère Marie,</em><br>
                    • <em>À bientôt ! / Bisous / Amitiés,</em>
                </div>
                <div>
                    <strong>💼 Formal (Vous)</strong><br>
                    • <em>Madame, Monsieur, / Bonjour Madame Dupont,</em><br>
                    • <em>Je vous écris pour... / Merci d'avance.</em><br>
                    • <em>Cordialement, / <strong>Bien à vous,</strong> 🇧🇪</em>
                </div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Belgian Email Pro-Tip!</div>
                <div class="callout-content">
                    <p>In Belgium, <strong>« Bien à vous, »</strong> is the gold-standard polite closing for emails to administrations, schools, landlords, and colleagues.</p>
                </div>
            </div>
            {l6_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Écrire une lettre amicale ou un mail professionnel (A2)</h2>
            <div class="conjugation-grid">
                <div><strong>Registre amical (tu) :</strong> <em>Salut, Cher/Chère...</em> → <em>À bientôt, Bisous, Amitiés</em></div>
                <div><strong>Registre formel (vous) :</strong> <em>Madame, Monsieur,</em> → <em>Cordialement, Bien à vous 🇧🇪</em></div>
            </div>
            {l6_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как вежливо начать официальный email, если вы не знаете имени адресата?",
                    "text_uk": "Як ввічливо почати офіційний email, якщо ви не знаєте імені адресата?",
                    "text_en": "How do you politely start a formal email when you don't know the recipient's name?",
                    "text_fr": "Quelle formule d'ouverture convient pour un mail officiel ?",
                    "choices": [
                        ("Madame, Monsieur,", "Madame, Monsieur,", "Madame, Monsieur,", "Madame, Monsieur,", True),
                        ("Coucou !", "Coucou !", "Coucou !", "Coucou !", False),
                        ("Salut tout le monde !", "Salut tout le monde !", "Salut tout le monde !", "Salut tout le monde !", False),
                        ("Bisous,", "Bisous,", "Bisous,", "Bisous,", False),
                    ],
                },
                {
                    "text_ru": "Какая формула окончания делового email особенно популярна в Бельгии 🇧🇪?",
                    "text_uk": "Яка формула завершення ділового email особливо популярна в Бельгії 🇧🇪?",
                    "text_en": "Which polite email sign-off is especially standard in Belgium 🇧🇪?",
                    "text_fr": "Quelle formule de politesse finale est très courante en Belgique 🇧🇪 ?",
                    "choices": [
                        ("Bien à vous,", "Bien à vous,", "Bien à vous,", "Bien à vous,", True),
                        ("Gros bisous,", "Gros bisous,", "Gros bisous,", "Gros bisous,", False),
                        ("Salut !", "Salut !", "Salut !", "Salut !", False),
                        ("À plus !", "À plus !", "À plus !", "À plus !", False),
                    ],
                },
                {
                    "text_ru": "Как правильно обратиться в начале дружеского письма к подруге Мари?",
                    "text_uk": "Як правильно звернутися на початку дружнього листа до подруги Марі?",
                    "text_en": "How do you greet a female friend named Marie in a letter?",
                    "text_fr": "Quelle formule est correcte pour écrire à son amie Marie ?",
                    "choices": [
                        ("Chère Marie,", "Chère Marie,", "Chère Marie,", "Chère Marie,", True),
                        ("Cher Marie,", "Cher Marie,", "Cher Marie,", "Cher Marie,", False),
                        ("Chers Marie,", "Chers Marie,", "Chers Marie,", "Chers Marie,", False),
                        ("Madame Marie,", "Madame Marie,", "Madame Marie,", "Madame Marie,", False),
                    ],
                },
                {
                    "text_ru": "Как вежливо написать «Заранее спасибо» в конце письма?",
                    "text_uk": "Як ввічливо написати «Наперед дякую» в кінці листа?",
                    "text_en": "How do you politely write 'Thank you in advance'?",
                    "text_fr": "Comment remercier par anticipation dans un mail ?",
                    "choices": [
                        ("Merci d'avance.", "Merci d'avance.", "Merci d'avance.", "Merci d'avance.", True),
                        ("Merci après.", "Merci après.", "Merci après.", "Merci après.", False),
                        ("Merci demain.", "Merci demain.", "Merci demain.", "Merci demain.", False),
                        ("Pardon d'avance.", "Pardon d'avance.", "Pardon d'avance.", "Pardon d'avance.", False),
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
    seed_a2_final_pack()
    print("A2 Final Pack (6 lessons) seeded successfully!")
