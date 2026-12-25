"""
Script to add Pack 2 of missing CEFR A1 basic vocabulary lessons (6 lessons)
with full multilingual content (UK, RU, EN, FR), interactive flip-cards, and quizzes:
  1. lesson-days-months-dates       (Topic 1: Basics) - Days, months, dates & big numbers
  2. lesson-family-appearance       (Topic 4: Vocab)  - Family & describing people
  3. lesson-daily-routine           (Topic 4: Vocab)  - Daily routine (La routine quotidienne)
  4. lesson-countries-nationalities (Topic 4: Vocab)  - Countries, nationalities & languages
  5. lesson-colors-antonyms         (Topic 4: Vocab)  - Colors, antonyms & adjective position
  6. lesson-food-tastes             (Topic 4: Vocab)  - Food, drinks, meals & tastes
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


def seed_a1_vocab_pack():
    t_basics = Topic.objects.filter(id=1).first() or Topic.objects.filter(order=1).first()
    t_vocab = Topic.objects.filter(id=4).first() or Topic.objects.filter(order=4).first()

    if not t_basics or not t_vocab:
        raise RuntimeError("Required topics (Topic 1 Basics / Topic 4 Vocab) not found in DB.")

    # =========================================================================
    # 1. DAYS, MONTHS, DATES & BIG NUMBERS
    # =========================================================================
    l1_cards_ru = make_flip_cards(
        [
            ("Каждый понедельник", "Le lundi", "[лё лэнди] — с артиклем le = регулярно"),
            ("В марте", "En mars", "[ан марс] — с месяцами предлог en"),
            ("1 мая (первое число!)", "Le premier mai", "[лё прёмье мэ] — только для 1-го числа!"),
            ("21 июля (нац. праздник Бельгии 🇧🇪)", "Le vingt-et-un juillet", "[лё вэнт-э-эн жюийе]"),
            ("Двести / Тысяча", "Deux cents / Mille", "[дё сан / миль] — mille не меняется"),
            ("Второй / Последний", "Deuxième / Dernier", "[дёзьем / дэрнье]"),
        ],
        "Карточки для запоминания: Даты и календарь",
        "Нажмите на карточку, чтобы проверить перевод:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("Щопонеділка", "Le lundi", "[льо ленді] — з артиклем le = регулярно"),
            ("У березні", "En mars", "[ан марс] — з місяцями прийменник en"),
            ("1 травня (перше число!)", "Le premier mai", "[льо прем'є ме] — лише для 1-го числа!"),
            ("21 липня (нац. свято Бельгії 🇧🇪)", "Le vingt-et-un juillet", "[льо вент-е-ен жюійє]"),
            ("Двісті / Тисяча", "Deux cents / Mille", "[дьо сан / міль] — mille не змінюється"),
            ("Другий / Останній", "Deuxième / Dernier", "[дьозьєм / дерньє]"),
        ],
        "Картки для запам'ятовування: Дати та календар",
        "Натисніть на картку, щоб перевірити переклад:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("Every Monday / On Mondays", "Le lundi", "With 'le' = habitual/recurring"),
            ("In March", "En mars", "Always 'en' before months"),
            ("May 1st (the first!)", "Le premier mai", "Ordinal 'premier' ONLY for the 1st"),
            ("July 21st (Belgian National Day 🇧🇪)", "Le vingt-et-un juillet", "Regular cardinal number"),
            ("Two hundred / One thousand", "Deux cents / Mille", "'mille' is invariable"),
            ("Second / Last", "Deuxième / Dernier", "Ordinal numbers"),
        ],
        "Flashcards: Days, Months & Dates",
        "Click a card to flip it and check the French phrase:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("🔁 Tous les lundis (habitude)", "Le lundi", "Avec « le » = chaque semaine"),
            ("📅 Préposition devant un mois", "En mars / au mois de mars", "Toujours « en » + mois"),
            ("1️⃣ Le 1er jour du mois", "Le premier mai", "Seul jour avec un nombre ordinal"),
            ("🇧🇪 Fête nationale belge", "Le 21 juillet", "On utilise les nombres cardinaux (2, 3...)"),
            ("💯 200 et 1 000", "Deux cents / Mille", "« Mille » est toujours invariable"),
            ("🥈 Les nombres ordinaux", "Premier, deuxième, troisième...", "Nombre + -ième"),
        ],
        "Cartes mémoire : Jours, mois et dates",
        "Cliquez sur une carte pour réviser le calendrier :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 2. FAMILY & DESCRIBING PEOPLE
    # =========================================================================
    l2_cards_ru = make_flip_cards(
        [
            ("Родители (мама и папа)", "Les parents", "[ле паран] — мн. ч."),
            ("Брат и сестра", "Le frère et la sœur", "[лё фрэр э ля сёр]"),
            ("Бабушка и дедушка", "Les grands-parents", "[ле гран-паран] — la grand-mère / le grand-père"),
            ("Дядя и тётя", "L'oncle et la tante", "[лонкль э ля тант]"),
            ("Высокий / Невысокий", "Grand(e) / Petit(e)", "[гран / пти]"),
            ("Добрый / Забавный / Застенчивый", "Gentil(le) / Drôle / Timide", "[жантий / дроль / тимид]"),
        ],
        "Карточки для запоминания: Семья и внешность",
        "Нажмите на карточку, чтобы проверить перевод:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Батьки (мама й тато)", "Les parents", "[ле паран] — мн."),
            ("Брат і сестра", "Le frère et la sœur", "[льо фрер е ля сор]"),
            ("Дідусь і бабуся", "Les grands-parents", "[ле гран-паран] — la grand-mère / le grand-père"),
            ("Дядько і тітка", "L'oncle et la tante", "[лонкль е ля тант]"),
            ("Високий / Невисокий", "Grand(e) / Petit(e)", "[гран / пті]"),
            ("Добрий / Кумедний / Сором'язливий", "Gentil(le) / Drôle / Timide", "[жантій / дроль / тімід]"),
        ],
        "Картки для запам'ятовування: Сім'я та зовнішність",
        "Натисніть на картку, щоб перевірити переклад:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("Parents (mom & dad)", "Les parents", "Plural"),
            ("Brother and sister", "Le frère et la sœur", "Siblings"),
            ("Grandparents", "Les grands-parents", "La grand-mère / le grand-père"),
            ("Uncle and aunt", "L'oncle et la tante", "Extended family"),
            ("Tall / Short", "Grand(e) / Petit(e)", "Physical appearance"),
            ("Kind / Funny / Shy", "Gentil(le) / Drôle / Timide", "Personality traits"),
        ],
        "Flashcards: Family & Appearance",
        "Click a card to flip it and check the French word:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("👨‍👩‍👧 Le père et la mère", "Les parents", "Ma mère, mon père"),
            ("👦👧 Enfants des mêmes parents", "Le frère et la sœur", "Mon frère aîné / ma petite sœur"),
            ("👴👵 Les parents de mes parents", "Les grands-parents", "Le grand-père et la grand-mère"),
            ("🧑👩 Le frère et la sœur de mes parents", "L'oncle et la tante", "Et leurs enfants : le cousin / la cousine"),
            ("📏 La taille d'une personne", "Grand(e) / Petit(e)", "Il est grand, elle est petite"),
            ("😊 Le caractère", "Gentil(le) / Drôle / Timide", "Sympa, calme, dynamique"),
        ],
        "Cartes mémoire : La famille et la description",
        "Cliquez sur une carte pour réviser le vocabulaire :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 3. DAILY ROUTINE (LA ROUTINE QUOTIDIENNE)
    # =========================================================================
    l3_cards_ru = make_flip_cards(
        [
            ("Просыпаться / Вставать", "Se réveiller / Se lever", "[сё рэвэйе / сё лёвэ]"),
            ("Принимать душ", "Prendre une douche", "[прандр юн душ]"),
            ("Завтракать", "Prendre le petit-déjeuner", "[прандр лё пти-дэжёнэ]"),
            ("Ехать на работу / учёбу", "Aller au travail / à l'école", "[алэ о травай / а леколь]"),
            ("Возвращаться домой", "Rentrer à la maison", "[рантрэ а ля мэзон]"),
            ("Ложиться спать", "Se coucher", "[сё кушэ]"),
        ],
        "Карточки для запоминания: Распорядок дня",
        "Нажмите на карточку, чтобы проверить выражение:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("Прокидатися / Вставати", "Se réveiller / Se lever", "[сьо ревейє / сьо льове]"),
            ("Приймати душ", "Prendre une douche", "[прандр юн душ]"),
            ("Снідати", "Prendre le petit-déjeuner", "[прандр льо пті-дежоне]"),
            ("Їхати на роботу / навчання", "Aller au travail / à l'école", "[але о травай / а леколь]"),
            ("Повертатися додому", "Rentrer à la maison", "[рантре а ля мезон]"),
            ("Лягати спати", "Se coucher", "[сьо куше]"),
        ],
        "Картки для запам'ятовування: Розпорядок дня",
        "Натисніть на картку, щоб перевірити вираз:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("To wake up / To get up", "Se réveiller / Se lever", "Reflexive verbs"),
            ("To take a shower", "Prendre une douche", "Or: se doucher"),
            ("To have breakfast", "Prendre le petit-déjeuner", "In Belgium also: déjeuner"),
            ("To go to work / school", "Aller au travail / à l'école", "Daily commute"),
            ("To go back home", "Rentrer à la maison", "Or: rentrer chez soi"),
            ("To go to bed", "Se coucher", "Je me couche à 23h"),
        ],
        "Flashcards: Daily Routine",
        "Click a card to flip it and practice daily routine verbs:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("⏰ Ouvrir les yeux / sortir du lit", "Se réveiller / Se lever", "Je me réveille à 7h, je me lève à 7h10"),
            ("🚿 Se laver le matin", "Prendre une douche", "Ou : se doucher"),
            ("🥐 Le premier repas du matin", "Prendre le petit-déjeuner", "En Belgique 🇧🇪 : déjeuner"),
            ("💼 Partir travailler", "Aller au travail", "En métro, en train ou à vélo"),
            ("🏠 Revenir chez soi le soir", "Rentrer à la maison", "Je rentre vers 18h30"),
            ("🌙 Aller au lit", "Se coucher", "Je me couche tôt / tard"),
        ],
        "Cartes mémoire : La routine quotidienne",
        "Cliquez sur une carte pour réviser les actions de la journée :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 4. COUNTRIES, NATIONALITIES & LANGUAGES
    # =========================================================================
    l4_cards_ru = make_flip_cards(
        [
            ("Бельгия — бельгиец / бельгийка", "La Belgique — belge", "[ля бэльжик — бэльж] — не меняется!"),
            ("Франция — француз / француженка", "La France — français / française", "[франсэ / франсэз]"),
            ("Украина — украинец / украинка", "L'Ukraine — ukrainien / ukrainienne", "[юкрэньен / юкрэньенн]"),
            ("Я живу в Бельгии (жен. р.)", "J'habite en Belgique", "[жабит ан бэльжик] — en + жен. р."),
            ("Я еду в Канаду (муж. р.)", "Je vais au Canada", "[жё вэ о канада] — au + муж. р."),
            ("Я говорю по-французски", "Je parle français", "[жё парль франсэ] — с маленькой буквы!"),
        ],
        "Карточки для запоминания: Страны и национальности",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Бельгія — бельгієць / бельгійка", "La Belgique — belge", "[ля бельжик — бельж] — не змінюється!"),
            ("Франція — француз / француженка", "La France — français / française", "[франсе / франсез]"),
            ("Україна — українець / українка", "L'Ukraine — ukrainien / ukrainienne", "[юкреньєн / юкреньєнн]"),
            ("Я живу в Бельгії (жін. р.)", "J'habite en Belgique", "[жабіт ан бельжик] — en + жін. р."),
            ("Я їду до Канади (чол. р.)", "Je vais au Canada", "[жьо ве о канада] — au + чол. р."),
            ("Я розмовляю французькою", "Je parle français", "[жьо парль франсе] — з малої літери!"),
        ],
        "Картки для запам'ятовування: Країни та національності",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("Belgium — Belgian", "La Belgique — belge", "Same form for masc. & fem."),
            ("France — French", "La France — français / française", "Add -e for feminine"),
            ("Ukraine — Ukrainian", "L'Ukraine — ukrainien / ukrainienne", "-ien → -ienne"),
            ("I live in Belgium (fem. country)", "J'habite en Belgique", "en + feminine country"),
            ("I'm going to Canada (masc. country)", "Je vais au Canada", "au + masculine country"),
            ("I speak French", "Je parle français", "Languages are lowercase!"),
        ],
        "Flashcards: Countries, Nationalities & Languages",
        "Click a card to flip it and review:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("🇧🇪 La Belgique", "belge (m. / f.)", "Il est belge / Elle est belge"),
            ("🇫🇷 La France", "français / française", "On ajoute -e au féminin"),
            ("🇺🇦 L'Ukraine", "ukrainien / ukrainienne", "Terminaison -ien ➔ -ienne"),
            ("📍 Pays féminin (en)", "J'habite en Belgique / en France", "Pays en -e (sauf Mexique, etc.)"),
            ("📍 Pays masculin (au)", "Je vais au Canada / au Japon", "Pays pluriel : aux États-Unis"),
            ("🗣️ Les langues (sans majuscule)", "Je parle français et anglais", "Toujours au masculin singulier"),
        ],
        "Cartes mémoire : Pays, nationalités et langues",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 5. COLORS, ANTONYMS & ADJECTIVE POSITION
    # =========================================================================
    l5_cards_ru = make_flip_cards(
        [
            ("Белый / Белая", "Blanc / Blanche", "[блан / бланш] — особое согласование!"),
            ("Коричневый и оранжевый (не меняются!)", "Marron / Orange", "[марон / оранж] — неизменяемые!"),
            ("Красивая чёрная машина", "Une belle voiture noire", "belle ДО, noire ПОСЛЕ!"),
            ("Дорогой / Дешёвый", "Cher (chère) / Bon marché", "[шэр / бон маршэ]"),
            ("Новый / Старый", "Nouveau (nouvelle) / Vieux (vieille)", "[нуво / вьё]"),
            ("Горячий / Холодный", "Chaud(e) / Froid(e)", "[шо / фруа]"),
        ],
        "Карточки для запоминания: Цвета и антонимы",
        "Нажмите на карточку, чтобы проверить форму:",
        "Нажмите для перевода",
    )
    l5_cards_uk = make_flip_cards(
        [
            ("Білий / Біла", "Blanc / Blanche", "[блан / бланш] — особливе узгодження!"),
            ("Коричневий та помаранчевий (не змінюються!)", "Marron / Orange", "[марон / оранж] — незмінні!"),
            ("Гарна чорна машина", "Une belle voiture noire", "belle ДО, noire ПІСЛЯ!"),
            ("Дорогий / Дешевий", "Cher (chère) / Bon marché", "[шер / бон марше]"),
            ("Новий / Старий", "Nouveau (nouvelle) / Vieux (vieille)", "[нуво / вйо]"),
            ("Гарячий / Холодний", "Chaud(e) / Froid(e)", "[шо / фруа]"),
        ],
        "Картки для запам'ятовування: Кольори та антоніми",
        "Натисніть на картку, щоб перевірити форму:",
        "Натисніть для перекладу",
    )
    l5_cards_en = make_flip_cards(
        [
            ("White (masc. / fem.)", "Blanc / Blanche", "Irregular feminine"),
            ("Brown & Orange (invariable!)", "Marron / Orange", "Never add -e or -s!"),
            ("A beautiful black car", "Une belle voiture noire", "belle BEFORE, noire AFTER"),
            ("Expensive / Cheap", "Cher (chère) / Bon marché", "Useful for shopping"),
            ("New / Old", "Nouveau (nouvelle) / Vieux (vieille)", "Placed BEFORE the noun"),
            ("Hot / Cold", "Chaud(e) / Froid(e)", "Temperature adjectives"),
        ],
        "Flashcards: Colors & Antonyms",
        "Click a card to flip it and review:",
        "Click to flip",
    )
    l5_cards_fr = make_flip_cards(
        [
            ("⚪ Couleur irrégulière au féminin", "Blanc / Blanche", "Une chemise blanche"),
            ("🟤🟠 Couleurs invariables", "Marron / Orange", "Des chaussures marron (jamais de -s !)"),
            ("🚗 Place de l'adjectif", "Une belle voiture noire", "Beau/petit/grand AVANT ; couleur APRÈS"),
            ("💶 Le prix (contraires)", "Cher / Bon marché", "Pas cher = bon marché"),
            ("🕰️ L'âge (contraires)", "Nouveau (neuf) / Vieux (ancien)", "Un nouvel appartement"),
            ("🌡️ La température", "Chaud / Froid", "Un café chaud / de l'eau froide"),
        ],
        "Cartes mémoire : Couleurs et contraires",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    # =========================================================================
    # 6. FOOD, DRINKS, MEALS & TASTES
    # =========================================================================
    l6_cards_ru = make_flip_cards(
        [
            ("Фрукты и овощи", "Les fruits et les légumes", "[ле фрюи э ле легюм]"),
            ("Мясо, курица и рыба", "La viande, le poulet et le poisson", "[ля вьянд, лё пуле, лё пуасон]"),
            ("Сыр, масло и молоко", "Le fromage, le beurre et le lait", "[лё фромаж, лё бёр, лё лэ]"),
            ("Вода (без газа / с газом)", "De l'eau plate / gazeuse", "[дё ло плат / газёз]"),
            ("Я обожаю / Я предпочитаю", "J'adore / Je préfère", "[жадор / жё прэфэр] + le/la/les"),
            ("Я не люблю / Я терпеть не могу", "Je n'aime pas / Je déteste", "[жё нэм па / жё дэтэст]"),
        ],
        "Карточки для запоминания: Еда и вкусы",
        "Нажмите на карточку, чтобы проверить перевод:",
        "Нажмите для перевода",
    )
    l6_cards_uk = make_flip_cards(
        [
            ("Фрукти та овочі", "Les fruits et les légumes", "[ле фрюї е ле легюм]"),
            ("М'ясо, курка і риба", "La viande, le poulet et le poisson", "[ля в'янд, льо пуле, льо пуасон]"),
            ("Сир, масло і молоко", "Le fromage, le beurre et le lait", "[льо фромаж, льо бьор, льо ле]"),
            ("Вода (негазована / газована)", "De l'eau plate / gazeuse", "[дьо ло плат / газьоз]"),
            ("Я обожнюю / Я віддаю перевагу", "J'adore / Je préfère", "[жадор / жьо префер] + le/la/les"),
            ("Я не люблю / Я ненавиджу", "Je n'aime pas / Je déteste", "[жьо нем па / жьо детест]"),
        ],
        "Картки для запам'ятовування: Їжа та смаки",
        "Натисніть на картку, щоб перевірити переклад:",
        "Натисніть для перекладу",
    )
    l6_cards_en = make_flip_cards(
        [
            ("Fruits and vegetables", "Les fruits et les légumes", "Always plural when general"),
            ("Meat, chicken and fish", "La viande, le poulet et le poisson", "Main proteins"),
            ("Cheese, butter and milk", "Le fromage, le beurre et le lait", "Dairy products"),
            ("Still / sparkling water", "De l'eau plate / gazeuse", "Essential at restaurants"),
            ("I love / I prefer", "J'adore / Je préfère", "Followed by le/la/les"),
            ("I don't like / I hate", "Je n'aime pas / Je déteste", "Expressing dislikes"),
        ],
        "Flashcards: Food, Drinks & Tastes",
        "Click a card to flip it and check the French phrase:",
        "Click to flip",
    )
    l6_cards_fr = make_flip_cards(
        [
            ("🍎🥕 Produits frais du marché", "Les fruits et les légumes", "Des pommes, des tomates, des carottes"),
            ("🍗🐟 Protéines principales", "La viande, le poulet, le poisson", "Et les œufs !"),
            ("🧀🥛 Produits laitiers", "Le fromage, le beurre, le lait", "Un yaourt, de la crème"),
            ("💧 Au restaurant", "De l'eau plate ou gazeuse", "Ou une carafe d'eau"),
            ("❤️ Exprimer ses goûts (+)", "J'adore / J'aime beaucoup / Je préfère", "+ article défini (le, la, les)"),
            ("👎 Exprimer ses goûts (-)", "Je n'aime pas / Je déteste", "Je déteste les brocolis !"),
        ],
        "Cartes mémoire : Alimentation et goûts",
        "Cliquez sur une carte pour réviser :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # LESSON 1: DAYS, MONTHS, DATES & BIG NUMBERS
        # =====================================================================
        {
            "topic": t_basics,
            "order": 21,
            "data_lesson_id": "lesson-days-months-dates",
            "title_uk": "📅 Дні тижня, місяці, дати та великі числа",
            "title_ru": "📅 Дни недели, месяцы, даты и большие числа",
            "title_en": "📅 Days of the Week, Months, Dates & Big Numbers",
            "title_fr": "📅 Les jours, les mois, la date et les grands nombres",
            "content_html_ru": f"""
            <h2>Календарь, даты и большие числа</h2>
            <p>Названия дней недели и месяцев во французском языке пишутся <strong>с маленькой буквы</strong> и все относятся к <strong>мужскому роду</strong>.</p>

            <h3>1. 📆 Дни недели (Les jours de la semaine)</h3>
            <div class="conjugation-grid">
                <div><strong>lundi</strong> — понедельник</div>
                <div><strong>mardi</strong> — вторник</div>
                <div><strong>mercredi</strong> — среда</div>
                <div><strong>jeudi</strong> — четверг</div>
                <div><strong>vendredi</strong> — пятница</div>
                <div><strong>samedi</strong> — суббота</div>
                <div><strong>dimanche</strong> — воскресенье</div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Важная разница: «Lundi» vs «Le lundi»</div>
                <div class="callout-content">
                    <p><strong>Lundi</strong> (без артикля) = в этот понедельник (<em>Je travaille lundi</em>).<br>
                    <strong>Le lundi</strong> (с артиклем <em>le</em>) = по понедельникам / каждый понедельник (<em>Le lundi, je fais du sport</em>).</p>
                </div>
            </div>

            <h3>2. 🗓️ 12 месяцев (Les mois de l'année)</h3>
            <div class="conjugation-grid">
                <div><strong>janvier</strong> (январь)</div>
                <div><strong>février</strong> (февраль)</div>
                <div><strong>mars</strong> (март)</div>
                <div><strong>avril</strong> (апрель)</div>
                <div><strong>mai</strong> (май)</div>
                <div><strong>juin</strong> (июнь)</div>
                <div><strong>juillet</strong> (июль)</div>
                <div><strong>août</strong> [ут] (август)</div>
                <div><strong>septembre</strong> (сентябрь)</div>
                <div><strong>octobre</strong> (октябрь)</div>
                <div><strong>novembre</strong> (ноябрь)</div>
                <div><strong>décembre</strong> (декабрь)</div>
            </div>

            <h3>3. 🎯 Как назвать дату и большие числа</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула даты: le + число + месяц</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Вопрос:</strong> <em>Quelle est la date aujourd'hui ? / On est quel jour ?</em></li>
                        <li><strong>1-е число — исключение:</strong> только для 1-го числа используется <strong>premier</strong>: <em>le premier mai (le 1er mai)</em>.</li>
                        <li><strong>Остальные числа — обычные:</strong> <em>le 2 mai, le 14 juillet, le 21 juillet 🇧🇪, le 25 décembre</em>.</li>
                        <li><strong>С месяцем и годом:</strong> <strong>en</strong> janvier, <strong>en</strong> 2026.</li>
                        <li><strong>Сотни и тысячи:</strong> 100 = <em>cent</em>, 200 = <em>deux cents</em>, 1 000 = <em>mille</em> (не меняется: <em>deux mille</em>).</li>
                        <li><strong>Порядковые:</strong> <em>premier / première</em> (1-й), <em>deuxième</em> (2-й), <em>troisième</em> (3-й), <em>dernier / dernière</em> (последний).</li>
                    </ul>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Календар, дати та великі числа</h2>
            <p>Назви днів тижня та місяців у французькій мові пишуться <strong>з малої літери</strong> і всі належать до <strong>чоловічого роду</strong>.</p>

            <h3>1. 📆 Дні тижня (Les jours de la semaine)</h3>
            <div class="conjugation-grid">
                <div><strong>lundi</strong> — понеділок</div>
                <div><strong>mardi</strong> — вівторок</div>
                <div><strong>mercredi</strong> — середа</div>
                <div><strong>jeudi</strong> — четвер</div>
                <div><strong>vendredi</strong> — п'ятниця</div>
                <div><strong>samedi</strong> — субота</div>
                <div><strong>dimanche</strong> — неділя</div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Важлива різниця: «Lundi» vs «Le lundi»</div>
                <div class="callout-content">
                    <p><strong>Lundi</strong> (без артикля) = цього понеділка (<em>Je travaille lundi</em>).<br>
                    <strong>Le lundi</strong> (з артиклем <em>le</em>) = щопонеділка (<em>Le lundi, je fais du sport</em>).</p>
                </div>
            </div>

            <h3>2. 🗓️ 12 місяців (Les mois de l'année)</h3>
            <div class="conjugation-grid">
                <div><strong>janvier</strong> (січень)</div>
                <div><strong>février</strong> (лютий)</div>
                <div><strong>mars</strong> (березень)</div>
                <div><strong>avril</strong> (квітень)</div>
                <div><strong>mai</strong> (травень)</div>
                <div><strong>juin</strong> (червень)</div>
                <div><strong>juillet</strong> (липень)</div>
                <div><strong>août</strong> [ут] (серпень)</div>
                <div><strong>septembre</strong> (вересень)</div>
                <div><strong>octobre</strong> (жовтень)</div>
                <div><strong>novembre</strong> (листопад)</div>
                <div><strong>décembre</strong> (грудень)</div>
            </div>

            <h3>3. 🎯 Як назвати дату та великі числа</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Формула дати: le + число + місяць</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>1-ше число — виняток:</strong> лише для 1-го числа вживається <strong>premier</strong>: <em>le premier mai (le 1er mai)</em>.</li>
                        <li><strong>Інші числа — звичайні:</strong> <em>le 2 mai, le 14 juillet, le 21 juillet 🇧🇪</em>.</li>
                        <li><strong>З місяцем і роком:</strong> <strong>en</strong> janvier, <strong>en</strong> 2026.</li>
                        <li><strong>Сотні та тисячі:</strong> 100 = <em>cent</em>, 200 = <em>deux cents</em>, 1 000 = <em>mille</em> (незмінне: <em>deux mille</em>).</li>
                        <li><strong>Порядкові:</strong> <em>premier / première</em> (1-й), <em>deuxième</em> (2-й), <em>troisième</em> (3-й), <em>dernier</em> (останній).</li>
                    </ul>
                </div>
            </div>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Calendar, Dates & Big Numbers</h2>
            <p>In French, days of the week and months are written in <strong>lowercase</strong> and are all <strong>masculine</strong>.</p>

            <h3>1. 📆 Days of the Week</h3>
            <div class="conjugation-grid">
                <div><strong>lundi</strong> — Monday</div>
                <div><strong>mardi</strong> — Tuesday</div>
                <div><strong>mercredi</strong> — Wednesday</div>
                <div><strong>jeudi</strong> — Thursday</div>
                <div><strong>vendredi</strong> — Friday</div>
                <div><strong>samedi</strong> — Saturday</div>
                <div><strong>dimanche</strong> — Sunday</div>
            </div>
            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Crucial Difference: "Lundi" vs. "Le lundi"</div>
                <div class="callout-content">
                    <p><strong>Lundi</strong> (no article) = this Monday (<em>Je travaille lundi</em>).<br>
                    <strong>Le lundi</strong> (with <em>le</em>) = every Monday / on Mondays (<em>Le lundi, je fais du sport</em>).</p>
                </div>
            </div>

            <h3>2. 🗓️ The 12 Months</h3>
            <div class="conjugation-grid">
                <div><strong>janvier</strong></div><div><strong>février</strong></div><div><strong>mars</strong></div><div><strong>avril</strong></div>
                <div><strong>mai</strong></div><div><strong>juin</strong></div><div><strong>juillet</strong></div><div><strong>août</strong> [ut]</div>
                <div><strong>septembre</strong></div><div><strong>octobre</strong></div><div><strong>novembre</strong></div><div><strong>décembre</strong></div>
            </div>

            <h3>3. 🎯 Dates & Big Numbers</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Formula: le + number + month</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>The 1st is special:</strong> use <strong>premier</strong> ONLY for the 1st: <em>le premier mai (le 1er mai)</em>.</li>
                        <li><strong>All other days:</strong> regular cardinal numbers: <em>le 2 mai, le 21 juillet 🇧🇪</em>.</li>
                        <li><strong>Months & years:</strong> <strong>en</strong> janvier, <strong>en</strong> 2026.</li>
                        <li><strong>Hundreds & thousands:</strong> 100 = <em>cent</em>, 200 = <em>deux cents</em>, 1,000 = <em>mille</em> (invariable).</li>
                    </ul>
                </div>
            </div>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les jours, les mois, la date et les grands nombres</h2>
            <p>En français, les jours de la semaine et les mois s'écrivent <strong>sans majuscule</strong> et sont tous <strong>masculins</strong>.</p>

            <h3>1. 📆 Les jours de la semaine</h3>
            <div class="conjugation-grid">
                <div><strong>lundi</strong></div><div><strong>mardi</strong></div><div><strong>mercredi</strong></div><div><strong>jeudi</strong></div>
                <div><strong>vendredi</strong></div><div><strong>samedi</strong></div><div><strong>dimanche</strong></div>
            </div>
            <p><em>Lundi</em> = un lundi précis ; <strong>Le lundi</strong> = tous les lundis (habitude).</p>

            <h3>2. 🗓️ Les mois et la date</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Dire la date</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>1er du mois :</strong> <em>le premier janvier, le premier mai</em>.</li>
                        <li><strong>Autres jours :</strong> <em>le 2 mai, le 21 juillet 🇧🇪, le 25 décembre</em>.</li>
                        <li><strong>Préposition :</strong> <strong>en</strong> mars, <strong>en</strong> 2026.</li>
                        <li><strong>Grands nombres :</strong> <em>cent, deux cents, mille, deux mille</em> (« mille » est invariable).</li>
                    </ul>
                </div>
            </div>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как сказать «По понедельникам (каждый понедельник) я занимаюсь спортом»?",
                    "text_uk": "Як сказати «Щопонеділка я займаюся спортом»?",
                    "text_en": "How do you say 'On Mondays (every Monday), I do sports'?",
                    "text_fr": "Comment exprimer une habitude chaque lundi ?",
                    "choices": [
                        ("Le lundi, je fais du sport.", "Le lundi, je fais du sport.", "Le lundi, je fais du sport.", "Le lundi, je fais du sport.", True),
                        ("En lundi, je fais du sport.", "En lundi, je fais du sport.", "En lundi, je fais du sport.", "En lundi, je fais du sport.", False),
                        ("À lundi, je fais du sport.", "À lundi, je fais du sport.", "À lundi, je fais du sport.", "À lundi, je fais du sport.", False),
                        ("Un lundi, je fais du sport.", "Un lundi, je fais du sport.", "Un lundi, je fais du sport.", "Un lundi, je fais du sport.", False),
                    ],
                },
                {
                    "text_ru": "Как правильно написать дату «1 мая»?",
                    "text_uk": "Як правильно написати дату «1 травня»?",
                    "text_en": "How do you correctly say 'May 1st'?",
                    "text_fr": "Quelle est la bonne façon de dire la date du 1er mai ?",
                    "choices": [
                        ("Le premier mai", "Le premier mai", "Le premier mai", "Le premier mai", True),
                        ("Le un mai", "Le un mai", "Le un mai", "Le un mai", False),
                        ("La première mai", "La première mai", "La première mai", "La première mai", False),
                        ("En premier mai", "En premier mai", "En premier mai", "En premier mai", False),
                    ],
                },
                {
                    "text_ru": "Какой предлог ставится перед месяцем: « Mon anniversaire est ___ octobre. »?",
                    "text_uk": "Який прийменник ставиться перед місяцем: « Mon anniversaire est ___ octobre. »?",
                    "text_en": "Which preposition goes before a month: 'Mon anniversaire est ___ octobre.'?",
                    "text_fr": "Complétez : « Mon anniversaire est ___ octobre. »",
                    "choices": [
                        ("en", "en", "en", "en", True),
                        ("dans", "dans", "dans", "dans", False),
                        ("à", "à", "à", "à", False),
                        ("le", "le", "le", "le", False),
                    ],
                },
                {
                    "text_ru": "Как правильно пишется число 2000 по-французски?",
                    "text_uk": "Як правильно пишеться число 2000 французькою?",
                    "text_en": "How is 2,000 correctly spelled in French?",
                    "text_fr": "Quelle est la bonne orthographe de 2 000 ?",
                    "choices": [
                        ("deux mille", "deux mille", "deux mille", "deux mille", True),
                        ("deux milles", "deux milles", "deux milles", "deux milles", False),
                        ("deux cents", "deux cents", "deux cents", "deux cents", False),
                        ("vingt mille", "vingt mille", "vingt mille", "vingt mille", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 2: FAMILY & DESCRIBING PEOPLE
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 10,
            "data_lesson_id": "lesson-family-appearance",
            "title_uk": "👨‍👩‍👧‍👦 Сім'я, родичі та опис людини",
            "title_ru": "👨‍👩‍👧‍👦 Семья, родственники и описание человека",
            "title_en": "👨‍👩‍👧‍👦 Family, Relatives & Describing People",
            "title_fr": "👨‍👩‍👧‍👦 La famille et la description physique et morale",
            "content_html_ru": f"""
            <h2>Семья и описание внешности и характера</h2>
            <p>Рассказ о своей семье и близких — одна из первых обязательных тем на экзамене <strong>DELF A1</strong>.</p>

            <h3>1. 👨‍👩‍👧‍👦 Члены семьи (Les membres de la famille)</h3>
            <div class="conjugation-grid">
                <div><strong>le père / la mère</strong> — отец / мать<br><em>papa / maman</em></div>
                <div><strong>les parents</strong> — родители</div>
                <div><strong>le frère / la sœur</strong> — брат / сестра</div>
                <div><strong>le fils [фис] / la fille</strong> — сын / дочь</div>
                <div><strong>le mari / la femme</strong> — муж / жена</div>
                <div><strong>les grands-parents</strong> — бабушка и дедушка<br><em>le grand-père / la grand-mère</em></div>
                <div><strong>l'oncle / la tante</strong> — дядя / тётя</div>
                <div><strong>le cousin / la cousine</strong> — двоюродный брат / сестра</div>
            </div>

            <h3>2. 👀 Внешность и характер</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 ÊTRE для роста и характера, AVOIR для глаз и волос!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>С глаголом ÊTRE (рост, телосложение, характер):</strong><br>
                        <em>Il est <strong>grand / petit / jeune / sportif / sympa / drôle / timide / gentil</strong>.</em></li>
                        <li><strong>С глаголом AVOIR (волосы, глаза, очки, борода):</strong><br>
                        <em>Elle <strong>a les cheveux longs et blonds</strong>.</em> (У неё длинные светлые волосы.)<br>
                        <em>Il <strong>a les yeux bleus / verts / marron</strong>.</em> (У него голубые/зелёные/карие глаза.)<br>
                        <em>Il <strong>porte des lunettes</strong>.</em> (Он носит очки.)</li>
                    </ul>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Сім'я та опис зовнішності й характеру</h2>
            <p>Розповідь про свою родину та близьких — одна з перших обов'язкових тем на іспиті <strong>DELF A1</strong>.</p>

            <h3>1. 👨‍👩‍👧‍👦 Члени сім'ї (Les membres de la famille)</h3>
            <div class="conjugation-grid">
                <div><strong>le père / la mère</strong> — батько / мати<br><em>papa / maman</em></div>
                <div><strong>les parents</strong> — батьки</div>
                <div><strong>le frère / la sœur</strong> — брат / сестра</div>
                <div><strong>le fils [фіс] / la fille</strong> — син / донька</div>
                <div><strong>le mari / la femme</strong> — чоловік / дружина</div>
                <div><strong>les grands-parents</strong> — дідусь і бабуся<br><em>le grand-père / la grand-mère</em></div>
                <div><strong>l'oncle / la tante</strong> — дядько / тітка</div>
                <div><strong>le cousin / la cousine</strong> — двоюрідний брат / сестра</div>
            </div>

            <h3>2. 👀 Зовнішність і характер</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 ÊTRE для зросту й характеру, AVOIR для очей і волосся!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>З дієсловом ÊTRE:</strong> <em>Il est <strong>grand / petit / jeune / sportif / sympa / drôle / timide / gentil</strong>.</em></li>
                        <li><strong>З дієсловом AVOIR:</strong><br>
                        <em>Elle <strong>a les cheveux longs et blonds</strong>.</em><br>
                        <em>Il <strong>a les yeux bleus / verts / marron</strong>.</em><br>
                        <em>Il <strong>porte des lunettes</strong>.</em> (Він носить окуляри.)</li>
                    </ul>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Family & Describing People</h2>
            <p>Talking about your family and describing people is a core <strong>DELF A1</strong> topic.</p>

            <h3>1. 👨‍👩‍👧‍👦 Family Members</h3>
            <div class="conjugation-grid">
                <div><strong>le père / la mère</strong> — father / mother</div>
                <div><strong>les parents</strong> — parents</div>
                <div><strong>le frère / la sœur</strong> — brother / sister</div>
                <div><strong>le fils [fis] / la fille</strong> — son / daughter</div>
                <div><strong>le mari / la femme</strong> — husband / wife</div>
                <div><strong>les grands-parents</strong> — grandparents</div>
                <div><strong>l'oncle / la tante</strong> — uncle / aunt</div>
                <div><strong>le cousin / la cousine</strong> — cousin</div>
            </div>

            <h3>2. 👀 Appearance & Personality</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 ÊTRE for height & character, AVOIR for eyes & hair!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>With ÊTRE:</strong> <em>Il est <strong>grand / petit / jeune / sportif / sympa / drôle / timide / gentil</strong>.</em></li>
                        <li><strong>With AVOIR:</strong><br>
                        <em>Elle <strong>a les cheveux longs et blonds</strong>.</em> (She has long blonde hair.)<br>
                        <em>Il <strong>a les yeux bleus / verts / marron</strong>.</em> (He has blue/green/brown eyes.)<br>
                        <em>Il <strong>porte des lunettes</strong>.</em> (He wears glasses.)</li>
                    </ul>
                </div>
            </div>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>La famille et la description d'une personne</h2>
            <h3>1. 👨‍👩‍👧‍👦 Les membres de la famille</h3>
            <div class="conjugation-grid">
                <div><strong>le père / la mère</strong></div><div><strong>les parents</strong></div>
                <div><strong>le frère / la sœur</strong></div><div><strong>le fils [fis] / la fille</strong></div>
                <div><strong>le mari / la femme</strong></div><div><strong>les grands-parents</strong></div>
                <div><strong>l'oncle / la tante</strong></div><div><strong>le cousin / la cousine</strong></div>
            </div>

            <h3>2. 👀 Décrire le physique et le caractère</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 ÊTRE ou AVOIR ?</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>ÊTRE :</strong> taille, âge, caractère (<em>Il est grand, jeune, gentil, drôle, timide</em>).</li>
                        <li><strong>AVOIR :</strong> cheveux, yeux (<em>Elle a les cheveux longs et les yeux verts</em>).</li>
                        <li><strong>PORTER :</strong> <em>Il porte des lunettes / une barbe</em>.</li>
                    </ul>
                </div>
            </div>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Кто такие « les grands-parents »?",
                    "text_uk": "Хто такі « les grands-parents »?",
                    "text_en": "Who are 'les grands-parents'?",
                    "text_fr": "Qui sont « les grands-parents » ?",
                    "choices": [
                        ("Бабушка и дедушка", "Дідусь і бабуся", "Grandparents", "Le grand-père et la grand-mère", True),
                        ("Высокие родители", "Високі батьки", "Tall parents", "Des parents très grands", False),
                        ("Дядя и тётя", "Дядько і тітка", "Uncle and aunt", "L'oncle et la tante", False),
                        ("Брат и сестра", "Брат і сестра", "Brother and sister", "Le frère et la sœur", False),
                    ],
                },
                {
                    "text_ru": "Выберите правильный глагол: « Elle ___ les yeux bleus. »",
                    "text_uk": "Оберіть правильне дієслово: « Elle ___ les yeux bleus. »",
                    "text_en": "Choose the right verb: 'Elle ___ les yeux bleus.'",
                    "text_fr": "Complétez : « Elle ___ les yeux bleus. »",
                    "choices": [
                        ("a", "a", "a", "a", True),
                        ("est", "est", "est", "est", False),
                        ("fait", "fait", "fait", "fait", False),
                        ("va", "va", "va", "va", False),
                    ],
                },
                {
                    "text_ru": "Как произносится слово « le fils » (сын)?",
                    "text_uk": "Як вимовляється слово « le fils » (син)?",
                    "text_en": "How is 'le fils' (the son) pronounced?",
                    "text_fr": "Comment prononce-t-on le mot « fils » ?",
                    "choices": [
                        ("[фис] — буква s произносится!", "[фіс] — літера s вимовляється!", "[fis] — the final 's' is pronounced!", "[fis] — on prononce le « s » final !", True),
                        ("[фи] — конечные буквы не читаются", "[фі] — кінцеві літери не читаються", "[fi] — silent ending", "[fi] — sans le « s »", False),
                        ("[фильс] — читаются все буквы", "[фільс] — читаються всі літери", "[fils] — both l and s", "[fils] — on prononce le « l » et le « s »", False),
                        ("[фий] — как «дочь»", "[фій] — як «донька»", "[fij] — like 'fille'", "[fij] — comme « fille »", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Мой брат забавный и застенчивый»?",
                    "text_uk": "Як сказати «Мій брат кумедний і сором'язливий»?",
                    "text_en": "How do you say 'My brother is funny and shy'?",
                    "text_fr": "Complétez : « Mon frère est ___ et ___. »",
                    "choices": [
                        ("Mon frère est drôle et timide.", "Mon frère est drôle et timide.", "Mon frère est drôle et timide.", "Mon frère est drôle et timide.", True),
                        ("Mon frère a drôle et timide.", "Mon frère a drôle et timide.", "Mon frère a drôle et timide.", "Mon frère a drôle et timide.", False),
                        ("Ma frère est drôle et timide.", "Ma frère est drôle et timide.", "Ma frère est drôle et timide.", "Ma frère est drôle et timide.", False),
                        ("Mon frère fait drôle et timide.", "Mon frère fait drôle et timide.", "Mon frère fait drôle et timide.", "Mon frère fait drôle et timide.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 3: DAILY ROUTINE (LA ROUTINE QUOTIDIENNE)
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 11,
            "data_lesson_id": "lesson-daily-routine",
            "title_uk": "☀️ Розпорядок дня (La routine quotidienne)",
            "title_ru": "☀️ Распорядок дня (La routine quotidienne)",
            "title_en": "☀️ Daily Routine (La routine quotidienne)",
            "title_fr": "☀️ La routine quotidienne (Ma journée type)",
            "content_html_ru": f"""
            <h2>Мой обычный день (Ma journée type)</h2>
            <p>Эта тема идеально соединяет <strong>время</strong> и <strong>возвратные глаголы</strong> (<em>se réveiller, se lever, se laver, se coucher</em>).</p>

            <h3>1. ⏰ От утра до вечера</h3>
            <div class="conjugation-grid">
                <div><strong>7h00 — Утро (Le matin)</strong><br><em>Je me réveille.</em> (Просыпаюсь)<br><em>Je me lève.</em> (Встаю)<br><em>Je prends une douche.</em><br><em>Je m'habille.</em> (Одеваюсь)<br><em>Je prends mon petit-déjeuner.</em></div>
                <div><strong>9h00–17h00 — День (La journée)</strong><br><em>Je vais au travail / en cours.</em><br><em>Je travaille / j'étudie.</em><br><em>À midi, je déjeune (🇫🇷) / je dîne (🇧🇪).</em></div>
                <div><strong>18h00–23h00 — Вечер (Le soir)</strong><br><em>Je rentre à la maison.</em><br><em>Je prépare le repas / je cuisine.</em><br><em>Je me repose / je regarde une série.</em><br><em>Je me brosse les dents et je me couche.</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгийская особенность приёмов пищи!</div>
                <div class="callout-content">
                    <p>Во Франции 🇫🇷: <em>petit-déjeuner</em> (утро) → <em>déjeuner</em> (обед) → <em>dîner</em> (ужин).<br>
                    В Бельгии 🇧🇪: <em>déjeuner</em> (утро) → <strong>dîner</strong> (обед в полдень) → <strong>souper</strong> (ужин вечером)!</p>
                </div>
            </div>

            <h3>2. 🔗 Связки для связного рассказа</h3>
            <div class="example-box">
                <p><strong>D'abord</strong> (сначала), je me lève à 7h30. <strong>Ensuite</strong> (затем), je prends un café. <strong>Puis</strong> (потом), je prends le tram pour aller au travail. <strong>Enfin</strong> (наконец), je rentre chez moi à 18h.</p>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Мій звичайний день (Ma journée type)</h2>
            <p>Ця тема ідеально поєднує <strong>час</strong> та <strong>зворотні дієслова</strong> (<em>se réveiller, se lever, se laver, se coucher</em>).</p>

            <h3>1. ⏰ Від ранку до вечора</h3>
            <div class="conjugation-grid">
                <div><strong>7h00 — Ранок (Le matin)</strong><br><em>Je me réveille.</em> (Прокидаюся)<br><em>Je me lève.</em> (Встаю)<br><em>Je prends une douche.</em><br><em>Je m'habille.</em> (Одягаюся)<br><em>Je prends mon petit-déjeuner.</em></div>
                <div><strong>9h00–17h00 — День (La journée)</strong><br><em>Je vais au travail / en cours.</em><br><em>Je travaille / j'étudie.</em><br><em>À midi, je déjeune (🇫🇷) / je dîne (🇧🇪).</em></div>
                <div><strong>18h00–23h00 — Вечір (Le soir)</strong><br><em>Je rentre à la maison.</em><br><em>Je prépare le repas / je cuisine.</em><br><em>Je me repose / je regarde une série.</em><br><em>Je me brosse les dents et je me couche.</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгійська особливість прийомів їжі!</div>
                <div class="callout-content">
                    <p>У Франції 🇫🇷: <em>petit-déjeuner</em> → <em>déjeuner</em> (обід) → <em>dîner</em> (вечеря).<br>
                    У Бельгії 🇧🇪: <em>déjeuner</em> (сніданок) → <strong>dîner</strong> (обід опівдні) → <strong>souper</strong> (вечеря ввечері)!</p>
                </div>
            </div>

            <h3>2. 🔗 Зв'язки для розповіді</h3>
            <div class="example-box">
                <p><strong>D'abord</strong> (спочатку), je me lève à 7h30. <strong>Ensuite</strong> (потім), je prends un café. <strong>Puis</strong> (далі), je prends le tram. <strong>Enfin</strong> (нарешті), je rentre chez moi à 18h.</p>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>My Typical Day (Ma journée type)</h2>
            <p>This topic brings together <strong>telling time</strong> and <strong>reflexive verbs</strong> (<em>se réveiller, se lever, se laver, se coucher</em>).</p>

            <h3>1. ⏰ From Morning to Night</h3>
            <div class="conjugation-grid">
                <div><strong>Morning (Le matin)</strong><br><em>Je me réveille / Je me lève.</em><br><em>Je prends une douche.</em><br><em>Je m'habille.</em><br><em>Je prends mon petit-déjeuner.</em></div>
                <div><strong>Daytime (La journée)</strong><br><em>Je vais au travail / en cours.</em><br><em>Je travaille / j'étudie.</em><br><em>À midi, je déjeune (🇫🇷) / je dîne (🇧🇪).</em></div>
                <div><strong>Evening (Le soir)</strong><br><em>Je rentre à la maison.</em><br><em>Je cuisine / Je me repose.</em><br><em>Je me brosse les dents et je me couche.</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 French vs. Belgian Meal Names!</div>
                <div class="callout-content">
                    <p>In France 🇫🇷: <em>petit-déjeuner</em> (breakfast) → <em>déjeuner</em> (lunch) → <em>dîner</em> (dinner).<br>
                    In Belgium 🇧🇪: <em>déjeuner</em> (breakfast) → <strong>dîner</strong> (lunch) → <strong>souper</strong> (dinner)!</p>
                </div>
            </div>

            <h3>2. 🔗 Sequence Connectors</h3>
            <div class="example-box">
                <p><strong>D'abord</strong> (first), je me lève à 7h30. <strong>Ensuite</strong> (then), je prends un café. <strong>Puis</strong> (next), je prends le tram. <strong>Enfin</strong> (finally), je rentre chez moi à 18h.</p>
            </div>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>La routine quotidienne (Ma journée type)</h2>
            <h3>1. ⏰ Les moments de la journée</h3>
            <div class="conjugation-grid">
                <div><strong>Le matin</strong><br><em>Je me réveille, je me lève, je prends une douche, je m'habille, je prends mon petit-déjeuner.</em></div>
                <div><strong>La journée</strong><br><em>Je vais au travail, je travaille, je déjeune (🇫🇷) / je dîne (🇧🇪) à midi.</em></div>
                <div><strong>Le soir</strong><br><em>Je rentre à la maison, je cuisine, je me repose, je me couche.</em></div>
            </div>

            <h3>2. 🔗 Ordonner sa journée</h3>
            <div class="example-box">
                <p><strong>D'abord</strong>, je me lève à 7h30. <strong>Ensuite</strong>, je bois un café. <strong>Puis</strong>, je prends le tram. <strong>Enfin</strong>, je rentre chez moi vers 18h.</p>
            </div>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "В чём разница между « se réveiller » и « se lever »?",
                    "text_uk": "У чому різниця між « se réveiller » та « se lever »?",
                    "text_en": "What is the difference between 'se réveiller' and 'se lever'?",
                    "text_fr": "Quelle est la différence entre « se réveiller » et « se lever » ?",
                    "choices": [
                        ("se réveiller = просыпаться, se lever = вставать с кровати", "se réveiller = прокидатися, se lever = вставати з ліжка", "se réveiller = wake up, se lever = get out of bed", "se réveiller = ouvrir les yeux, se lever = sortir du lit", True),
                        ("se réveiller = умываться, se lever = одеваться", "se réveiller = вмиватися, se lever = одягатися", "se réveiller = wash, se lever = get dressed", "se réveiller = se laver, se lever = s'habiller", False),
                        ("Это одно и то же: оба значат «ложиться спать»", "Це одне й те саме: обидва означають «лягати спати»", "Both mean 'to go to bed'", "Les deux signifient « aller au lit »", False),
                        ("se réveiller = завтракать, se lever = ужинать", "se réveiller = снідати, se lever = вечеряти", "se réveiller = have breakfast, se lever = have dinner", "se réveiller = déjeuner, se lever = souper", False),
                    ],
                },
                {
                    "text_ru": "Как в Бельгии 🇧🇪 обычно называют вечерний приём пищи (ужин)?",
                    "text_uk": "Як у Бельгії 🇧🇪 зазвичай називають вечірній прийом їжі (вечерю)?",
                    "text_en": "What is dinner (evening meal) commonly called in Belgium 🇧🇪?",
                    "text_fr": "Comment appelle-t-on le repas du soir en Belgique 🇧🇪 ?",
                    "choices": [
                        ("Le souper", "Le souper", "Le souper", "Le souper", True),
                        ("Le petit-déjeuner", "Le petit-déjeuner", "Le petit-déjeuner", "Le petit-déjeuner", False),
                        ("Le goûter", "Le goûter", "Le goûter", "Le goûter", False),
                        ("Le réveil", "Le réveil", "Le réveil", "Le réveil", False),
                    ],
                },
                {
                    "text_ru": "Как сказать «Я ложусь спать в 23:00»?",
                    "text_uk": "Як сказати «Я лягаю спати о 23:00»?",
                    "text_en": "How do you say 'I go to bed at 11 PM'?",
                    "text_fr": "Comment dit-on « aller au lit à 23h » ?",
                    "choices": [
                        ("Je me couche à 23 heures.", "Je me couche à 23 heures.", "Je me couche à 23 heures.", "Je me couche à 23 heures.", True),
                        ("Je me lève à 23 heures.", "Je me lève à 23 heures.", "Je me lève à 23 heures.", "Je me lève à 23 heures.", False),
                        ("Je m'habille à 23 heures.", "Je m'habille à 23 heures.", "Je m'habille à 23 heures.", "Je m'habille à 23 heures.", False),
                        ("Je rentre à 23 heures.", "Je rentre à 23 heures.", "Je rentre à 23 heures.", "Je rentre à 23 heures.", False),
                    ],
                },
                {
                    "text_ru": "Какое слово-связка означает «Сначала»?",
                    "text_uk": "Яке слово-зв'язка означає «Спочатку»?",
                    "text_en": "Which connector means 'First'?",
                    "text_fr": "Quel connecteur utilise-t-on pour commencer le récit de sa journée ?",
                    "choices": [
                        ("D'abord", "D'abord", "D'abord", "D'abord", True),
                        ("Enfin", "Enfin", "Enfin", "Enfin", False),
                        ("Toujours", "Toujours", "Toujours", "Toujours", False),
                        ("Jamais", "Jamais", "Jamais", "Jamais", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 4: COUNTRIES, NATIONALITIES & LANGUAGES
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 12,
            "data_lesson_id": "lesson-countries-nationalities",
            "title_uk": "🌍 Країни, національності та мови",
            "title_ru": "🌍 Страны, национальности и языки",
            "title_en": "🌍 Countries, Nationalities & Languages",
            "title_fr": "🌍 Pays, nationalités et langues",
            "content_html_ru": f"""
            <h2>Страны, национальности и языки</h2>
            <p>Во французском языке каждая страна имеет свой <strong>род</strong> (чаще всего женский, если оканчивается на <strong>-e</strong>), а национальность согласуется по роду человека.</p>

            <h3>1. 🗺️ Популярные страны и национальности</h3>
            <div class="conjugation-grid">
                <div><strong>la Belgique</strong> 🇧🇪<br>belge / belge</div>
                <div><strong>la France</strong> 🇫🇷<br>français / française</div>
                <div><strong>l'Ukraine</strong> 🇺🇦<br>ukrainien / ukrainienne</div>
                <div><strong>l'Allemagne</strong> 🇩🇪<br>allemand / allemande</div>
                <div><strong>l'Italie</strong> 🇮🇹<br>italien / italienne</div>
                <div><strong>l'Espagne</strong> 🇪🇸<br>espagnol / espagnole</div>
                <div><strong>le Canada</strong> 🇨🇦<br>canadien / canadienne</div>
                <div><strong>les États-Unis</strong> 🇺🇸<br>américain / américaine</div>
            </div>

            <h3>2. 📏 Правила для предлогов и языков</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📍 «В стране» vs «Из страны»</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Женский род / с гласной:</strong> <em>J'habite <strong>en</strong> Belgique / <strong>en</strong> Ukraine.</em> — <em>Je viens <strong>de</strong> Belgique / <strong>d'</strong>Ukraine.</em></li>
                        <li><strong>Мужской род (на согласную):</strong> <em>Je vais <strong>au</strong> Canada / <strong>au</strong> Japon.</em> — <em>Je viens <strong>du</strong> Canada.</em></li>
                        <li><strong>Множественное число:</strong> <em>Je vais <strong>aux</strong> États-Unis / <strong>aux</strong> Pays-Bas.</em> — <em>Je viens <strong>des</strong> Pays-Bas.</em></li>
                        <li><strong>Языки:</strong> всегда <strong>мужского рода и с маленькой буквы</strong>: <em>Je parle <strong>français</strong>, <strong>ukrainien</strong> et <strong>anglais</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Країни, національності та мови</h2>
            <p>У французькій мові кожна країна має свій <strong>рід</strong> (найчастіше жіночий, якщо закінчується на <strong>-e</strong>), а національність узгоджується за родом людини.</p>

            <h3>1. 🗺️ Популярні країни та національності</h3>
            <div class="conjugation-grid">
                <div><strong>la Belgique</strong> 🇧🇪<br>belge / belge</div>
                <div><strong>la France</strong> 🇫🇷<br>français / française</div>
                <div><strong>l'Ukraine</strong> 🇺🇦<br>ukrainien / ukrainienne</div>
                <div><strong>l'Allemagne</strong> 🇩🇪<br>allemand / allemande</div>
                <div><strong>l'Italie</strong> 🇮🇹<br>italien / italienne</div>
                <div><strong>l'Espagne</strong> 🇪🇸<br>espagnol / espagnole</div>
                <div><strong>le Canada</strong> 🇨🇦<br>canadien / canadienne</div>
                <div><strong>les États-Unis</strong> 🇺🇸<br>américain / américaine</div>
            </div>

            <h3>2. 📏 Прийменники та мови</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📍 «У країні» vs «З країни»</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Жіночий рід / з голосної:</strong> <em>J'habite <strong>en</strong> Belgique / <strong>en</strong> Ukraine.</em> — <em>Je viens <strong>de</strong> Belgique / <strong>d'</strong>Ukraine.</em></li>
                        <li><strong>Чоловічий рід (на приголосну):</strong> <em>Je vais <strong>au</strong> Canada.</em> — <em>Je viens <strong>du</strong> Canada.</em></li>
                        <li><strong>Множина:</strong> <em>Je vais <strong>aux</strong> États-Unis / <strong>aux</strong> Pays-Bas.</em> — <em>Je viens <strong>des</strong> Pays-Bas.</em></li>
                        <li><strong>Мови:</strong> завжди <strong>чоловічого роду і з малої літери</strong>: <em>Je parle <strong>français</strong>, <strong>ukrainien</strong> et <strong>anglais</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Countries, Nationalities & Languages</h2>
            <p>In French, every country has a <strong>gender</strong> (usually feminine if it ends in <strong>-e</strong>), and nationalities agree with the person's gender.</p>

            <h3>1. 🗺️ Common Countries & Nationalities</h3>
            <div class="conjugation-grid">
                <div><strong>la Belgique</strong> 🇧🇪<br>belge / belge</div>
                <div><strong>la France</strong> 🇫🇷<br>français / française</div>
                <div><strong>l'Ukraine</strong> 🇺🇦<br>ukrainien / ukrainienne</div>
                <div><strong>l'Allemagne</strong> 🇩🇪<br>allemand / allemande</div>
                <div><strong>l'Italie</strong> 🇮🇹<br>italien / italienne</div>
                <div><strong>l'Espagne</strong> 🇪🇸<br>espagnol / espagnole</div>
                <div><strong>le Canada</strong> 🇨🇦<br>canadien / canadienne</div>
                <div><strong>les États-Unis</strong> 🇺🇸<br>américain / américaine</div>
            </div>

            <h3>2. 📏 Prepositions & Languages</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📍 "In / To" vs. "From"</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Feminine / vowel:</strong> <em>en Belgique / en Ukraine</em> — <em>de Belgique / d'Ukraine</em>.</li>
                        <li><strong>Masculine (consonant):</strong> <em>au Canada / au Japon</em> — <em>du Canada</em>.</li>
                        <li><strong>Plural:</strong> <em>aux États-Unis / aux Pays-Bas</em> — <em>des Pays-Bas</em>.</li>
                        <li><strong>Languages:</strong> always <strong>masculine & lowercase</strong>: <em>Je parle <strong>français</strong> et <strong>anglais</strong>.</em></li>
                    </ul>
                </div>
            </div>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Pays, nationalités et langues</h2>
            <div class="conjugation-grid">
                <div><strong>la Belgique</strong> 🇧🇪 — belge</div>
                <div><strong>la France</strong> 🇫🇷 — français(e)</div>
                <div><strong>l'Ukraine</strong> 🇺🇦 — ukrainien(ne)</div>
                <div><strong>l'Allemagne</strong> 🇩🇪 — allemand(e)</div>
                <div><strong>l'Italie</strong> 🇮🇹 — italien(ne)</div>
                <div><strong>le Canada</strong> 🇨🇦 — canadien(ne)</div>
                <div><strong>les États-Unis</strong> 🇺🇸 — américain(e)</div>
                <div><strong>les Pays-Bas</strong> 🇳🇱 — néerlandais(e)</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Prépositions et langues</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>en / de :</strong> pays féminins ou commençant par une voyelle (<em>en France, d'Ukraine</em>).</li>
                        <li><strong>au / du :</strong> pays masculins (<em>au Canada, du Japon</em>).</li>
                        <li><strong>aux / des :</strong> pays pluriels (<em>aux Pays-Bas, des États-Unis</em>).</li>
                        <li><strong>Langues :</strong> toujours masculines et sans majuscule (<em>Je parle français et néerlandais</em>).</li>
                    </ul>
                </div>
            </div>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную форму: « Anna est ___ (украинка). »",
                    "text_uk": "Оберіть правильну форму: « Anna est ___ (українка). »",
                    "text_en": "Choose the right form: 'Anna est ___ (Ukrainian).'",
                    "text_fr": "Complétez au féminin : « Anna est ___. »",
                    "choices": [
                        ("ukrainienne", "ukrainienne", "ukrainienne", "ukrainienne", True),
                        ("ukrainien", "ukrainien", "ukrainien", "ukrainien", False),
                        ("ukrainiene", "ukrainiene", "ukrainiene", "ukrainiene", False),
                        ("Ukraine", "Ukraine", "Ukraine", "Ukraine", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Je viens ___ Canada. »",
                    "text_uk": "Заповніть пропуск: « Je viens ___ Canada. »",
                    "text_en": "Fill in the blank: 'Je viens ___ Canada.'",
                    "text_fr": "Complétez : « Je viens ___ Canada. »",
                    "choices": [
                        ("du", "du", "du", "du", True),
                        ("de", "de", "de", "de", False),
                        ("au", "au", "au", "au", False),
                        ("en", "en", "en", "en", False),
                    ],
                },
                {
                    "text_ru": "Заполните пропуск: « Ils habitent ___ Pays-Bas (Нидерланды — мн. ч.). »",
                    "text_uk": "Заповніть пропуск: « Ils habitent ___ Pays-Bas (Нідерланди — мн.). »",
                    "text_en": "Fill in the blank: 'Ils habitent ___ Pays-Bas (plural).'",
                    "text_fr": "Complétez : « Ils habitent ___ Pays-Bas. »",
                    "choices": [
                        ("aux", "aux", "aux", "aux", True),
                        ("en", "en", "en", "en", False),
                        ("au", "au", "au", "au", False),
                        ("à", "à", "à", "à", False),
                    ],
                },
                {
                    "text_ru": "Как правильно написать «Она говорит по-французски»?",
                    "text_uk": "Як правильно написати «Вона розмовляє французькою»?",
                    "text_en": "Which sentence is spelled correctly?",
                    "text_fr": "Quelle phrase est correctement écrite ?",
                    "choices": [
                        ("Elle parle français.", "Elle parle français.", "Elle parle français.", "Elle parle français.", True),
                        ("Elle parle française.", "Elle parle française.", "Elle parle française.", "Elle parle française.", False),
                        ("Elle parle la France.", "Elle parle la France.", "Elle parle la France.", "Elle parle la France.", False),
                        ("Elle parle en Française.", "Elle parle en Française.", "Elle parle en Française.", "Elle parle en Française.", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 5: COLORS, ANTONYMS & ADJECTIVE POSITION
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 14,
            "data_lesson_id": "lesson-colors-antonyms",
            "title_uk": "🎨 Кольори, антоніми та місце прикметника",
            "title_ru": "🎨 Цвета, антонимы и место прилагательного",
            "title_en": "🎨 Colors, Antonyms & Adjective Position",
            "title_fr": "🎨 Les couleurs, les contraires et la place de l'adjectif",
            "content_html_ru": f"""
            <h2>Цвета, пары антонимов и куда ставить прилагательное</h2>
            <p>Большинство прилагательных во французском языке (включая <strong>все цвета</strong> и <strong>национальности</strong>) ставятся <strong>ПОСЛЕ существительного</strong>. Но самые короткие и частые — <strong>ДО существительного</strong>!</p>

            <h3>1. 🌈 Главные цвета (Les couleurs)</h3>
            <div class="conjugation-grid">
                <div><strong>rouge</strong> — красный</div>
                <div><strong>bleu / bleue</strong> — синий</div>
                <div><strong>vert / verte</strong> — зелёный</div>
                <div><strong>jaune</strong> — жёлтый</div>
                <div><strong>noir / noire</strong> — чёрный</div>
                <div><strong>blanc / blanche</strong> ⚠️ — белый</div>
                <div><strong>gris / grise</strong> — серый</div>
                <div><strong>rose / violet(te)</strong> — розовый / фиолетовый</div>
                <div><strong>marron</strong> ⚠️ — коричневый (не меняется!)</div>
                <div><strong>orange</strong> ⚠️ — оранжевый (не меняется!)</div>
            </div>

            <h3>2. ⚖️ Полезные антонимы A1</h3>
            <div class="conjugation-grid">
                <div><strong>grand</strong> ↔ <strong>petit</strong> (большой / маленький)</div>
                <div><strong>bon</strong> ↔ <strong>mauvais</strong> (хороший / плохой)</div>
                <div><strong>nouveau</strong> ↔ <strong>vieux</strong> (новый / старый)</div>
                <div><strong>beau</strong> ↔ <strong>laid / moche</strong> (красивый / некрасивый)</div>
                <div><strong>cher</strong> ↔ <strong>bon marché</strong> (дорогой / дешёвый)</div>
                <div><strong>chaud</strong> ↔ <strong>froid</strong> (горячий / холодный)</div>
                <div><strong>facile</strong> ↔ <strong>difficile</strong> (лёгкий / трудный)</div>
                <div><strong>rapide</strong> ↔ <strong>lent</strong> (быстрый / медленный)</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Правило BAGS: какие прилагательные стоят ДО существительного?</div>
                <div class="callout-content">
                    <p>Короткие частые прилагательные <strong>красоты, возраста, оценки и размера</strong> ставятся <strong>ПЕРЕД</strong> существительным:<br>
                    <em>beau/belle, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit, gros, long</em>.</p>
                    <p><strong>Пример:</strong> <em>Une <strong>petite</strong> maison <strong>blanche</strong></em> (маленький белый домик) — <em>petite</em> ДО, цвет <em>blanche</em> ПОСЛЕ!</p>
                </div>
            </div>
            {l5_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Кольори, пари антонімів та місце прикметника</h2>
            <p>Більшість прикметників у французькій мові (включно з <strong>усіма кольорами</strong> та <strong>національностями</strong>) ставляться <strong>ПІСЛЯ іменника</strong>. Але найкоротші й найчастіші — <strong>ДО іменника</strong>!</p>

            <h3>1. 🌈 Головні кольори (Les couleurs)</h3>
            <div class="conjugation-grid">
                <div><strong>rouge</strong> — червоний</div>
                <div><strong>bleu / bleue</strong> — синій</div>
                <div><strong>vert / verte</strong> — зелений</div>
                <div><strong>jaune</strong> — жовтий</div>
                <div><strong>noir / noire</strong> — чорний</div>
                <div><strong>blanc / blanche</strong> ⚠️ — білий</div>
                <div><strong>gris / grise</strong> — сірий</div>
                <div><strong>marron</strong> ⚠️ — коричневий (незмінний!)</div>
                <div><strong>orange</strong> ⚠️ — помаранчевий (незмінний!)</div>
            </div>

            <h3>2. ⚖️ Корисні антоніми A1</h3>
            <div class="conjugation-grid">
                <div><strong>grand</strong> ↔ <strong>petit</strong> (великий / малий)</div>
                <div><strong>bon</strong> ↔ <strong>mauvais</strong> (добрий / поганий)</div>
                <div><strong>nouveau</strong> ↔ <strong>vieux</strong> (новий / старий)</div>
                <div><strong>cher</strong> ↔ <strong>bon marché</strong> (дорогий / дешевий)</div>
                <div><strong>chaud</strong> ↔ <strong>froid</strong> (гарячий / холодний)</div>
                <div><strong>facile</strong> ↔ <strong>difficile</strong> (легкий / важкий)</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Правило BAGS: які прикметники стоять ДО іменника?</div>
                <div class="callout-content">
                    <p>Короткі прикметники <strong>краси, віку, оцінки та розміру</strong> ставляться <strong>ПЕРЕД</strong> іменником: <em>beau, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit</em>.<br>
                    <strong>Приклад:</strong> <em>Une <strong>petite</strong> maison <strong>blanche</strong></em> — <em>petite</em> ДО, колір <em>blanche</em> ПІСЛЯ!</p>
                </div>
            </div>
            {l5_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Colors, Antonyms & Where to Place Adjectives</h2>
            <p>Most French adjectives — including <strong>all colors</strong> and <strong>nationalities</strong> — go <strong>AFTER the noun</strong>. Short, frequent ones go <strong>BEFORE</strong>!</p>

            <h3>1. 🌈 Essential Colors</h3>
            <div class="conjugation-grid">
                <div><strong>rouge</strong> (red)</div><div><strong>bleu(e)</strong> (blue)</div>
                <div><strong>vert(e)</strong> (green)</div><div><strong>jaune</strong> (yellow)</div>
                <div><strong>noir(e)</strong> (black)</div><div><strong>blanc / blanche</strong> ⚠️ (white)</div>
                <div><strong>gris(e)</strong> (grey)</div><div><strong>marron</strong> ⚠️ (brown — invariable!)</div>
                <div><strong>orange</strong> ⚠️ (orange — invariable!)</div>
            </div>

            <h3>2. ⚖️ Key A1 Antonyms</h3>
            <div class="conjugation-grid">
                <div><strong>grand</strong> ↔ <strong>petit</strong></div><div><strong>bon</strong> ↔ <strong>mauvais</strong></div>
                <div><strong>nouveau</strong> ↔ <strong>vieux</strong></div><div><strong>cher</strong> ↔ <strong>bon marché</strong></div>
                <div><strong>chaud</strong> ↔ <strong>froid</strong></div><div><strong>facile</strong> ↔ <strong>difficile</strong></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 The BAGS Rule (Before the Noun)</div>
                <div class="callout-content">
                    <p><strong>B</strong>eauty (<em>beau, joli</em>), <strong>A</strong>ge (<em>jeune, vieux, nouveau</em>), <strong>G</strong>oodness (<em>bon, mauvais</em>), <strong>S</strong>ize (<em>grand, petit, gros</em>) go <strong>BEFORE</strong> the noun:<br>
                    <em>Une <strong>petite</strong> maison <strong>blanche</strong></em> (a small white house).</p>
                </div>
            </div>
            {l5_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Les couleurs, les contraires et la place de l'adjectif</h2>
            <div class="conjugation-grid">
                <div><strong>rouge, jaune, rose</strong> (invariables en genre)</div>
                <div><strong>bleu(e), vert(e), noir(e), gris(e)</strong></div>
                <div><strong>blanc / blanche</strong> ⚠️</div>
                <div><strong>marron, orange</strong> ⚠️ (toujours invariables !)</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Avant ou après le nom ?</div>
                <div class="callout-content">
                    <p>Les adjectifs courts très fréquents (<em>beau, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit</em>) se placent <strong>AVANT</strong> le nom. Les couleurs et les nationalités se placent <strong>APRÈS</strong> :<br>
                    <em>Une <strong>petite</strong> maison <strong>blanche</strong></em> / <em>Un <strong>bon</strong> chocolat <strong>belge</strong></em>.</p>
                </div>
            </div>
            {l5_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильную фразу «маленький белый домик»:",
                    "text_uk": "Оберіть правильне речення «маленький білий будиночок»:",
                    "text_en": "Choose the correct translation for 'a small white house':",
                    "text_fr": "Quelle phrase respecte la bonne place des adjectifs ?",
                    "choices": [
                        ("Une petite maison blanche", "Une petite maison blanche", "Une petite maison blanche", "Une petite maison blanche", True),
                        ("Une blanche maison petite", "Une blanche maison petite", "Une blanche maison petite", "Une blanche maison petite", False),
                        ("Une maison petite blanche", "Une maison petite blanche", "Une maison petite blanche", "Une maison petite blanche", False),
                        ("Une petite maison blanc", "Une petite maison blanc", "Une petite maison blanc", "Une petite maison blanc", False),
                    ],
                },
                {
                    "text_ru": "Какой цвет НЕ изменяется ни по роду, ни по числу?",
                    "text_uk": "Який колір НЕ змінюється ні за родом, ні за числом?",
                    "text_en": "Which color adjective is completely invariable?",
                    "text_fr": "Quel adjectif de couleur est invariable (jamais de -e ni de -s) ?",
                    "choices": [
                        ("marron (des chaussures marron)", "marron (des chaussures marron)", "marron (des chaussures marron)", "marron (des chaussures marron)", True),
                        ("vert (des pommes vertes)", "vert (des pommes vertes)", "vert (des pommes vertes)", "vert (des pommes vertes)", False),
                        ("blanc (des chemises blanches)", "blanc (des chemises blanches)", "blanc (des chemises blanches)", "blanc (des chemises blanches)", False),
                        ("noir (des chats noirs)", "noir (des chats noirs)", "noir (des chats noirs)", "noir (des chats noirs)", False),
                    ],
                },
                {
                    "text_ru": "Какой антоним у слова « cher » (дорогой)?",
                    "text_uk": "Який антонім до слова « cher » (дорогий)?",
                    "text_en": "What is the opposite of 'cher' (expensive)?",
                    "text_fr": "Quel est le contraire de « cher » ?",
                    "choices": [
                        ("bon marché (pas cher)", "bon marché (pas cher)", "bon marché (pas cher)", "bon marché (pas cher)", True),
                        ("mauvais", "mauvais", "mauvais", "mauvais", False),
                        ("lent", "lent", "lent", "lent", False),
                        ("froid", "froid", "froid", "froid", False),
                    ],
                },
                {
                    "text_ru": "Какая форма женского рода у цвета « blanc »?",
                    "text_uk": "Яка форма жіночого роду у кольору « blanc »?",
                    "text_en": "What is the feminine form of 'blanc'?",
                    "text_fr": "Quel est le féminin de « blanc » ?",
                    "choices": [
                        ("blanche", "blanche", "blanche", "blanche", True),
                        ("blance", "blance", "blance", "blance", False),
                        ("blanque", "blanque", "blanque", "blanque", False),
                        ("blancs", "blancs", "blancs", "blancs", False),
                    ],
                },
            ],
        },

        # =====================================================================
        # LESSON 6: FOOD, DRINKS, MEALS & TASTES
        # =====================================================================
        {
            "topic": t_vocab,
            "order": 18,
            "data_lesson_id": "lesson-food-tastes",
            "title_uk": "🥗 Їжа, продукти, напої та смаки",
            "title_ru": "🥗 Еда, продукты, напитки и вкусы",
            "title_en": "🥗 Food, Drinks, Meals & Tastes",
            "title_fr": "🥗 L'alimentation, les boissons et les goûts",
            "content_html_ru": f"""
            <h2>Базовый словарь еды, напитков и выражения вкусов</h2>
            <p>Этот урок собирает главную продуктовую лексику A1 и показывает, как говорить о своих предпочтениях за столом.</p>

            <h3>1. 🛒 Основные группы продуктов</h3>
            <div class="conjugation-grid">
                <div><strong>🍎 Фрукты (Les fruits)</strong><br><em>la pomme, la banane, l'orange, la fraise, le raisin</em></div>
                <div><strong>🥕 Овощи (Les légumes)</strong><br><em>la tomate, la carotte, la pomme de terre, la salade, l'oignon</em></div>
                <div><strong>🍗 Мясо и рыба</strong><br><em>la viande, le poulet, le bœuf, le poisson, les œufs</em></div>
                <div><strong>🧀 Молочные и хлеб</strong><br><em>le fromage, le beurre, le lait, le yaourt, le pain, les pâtes, le riz</em></div>
                <div><strong>🥤 Напитки (Les boissons)</strong><br><em>l'eau plate/gazeuse, le café, le thé, le jus d'orange, le vin, la bière</em></div>
            </div>

            <h3>2. ❤️ Как сказать, что вы любите (и что нет)</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 С глаголами вкуса ВСЕГДА определённый артикль (le, la, l', les)!</div>
                <div class="callout-content">
                    <ul>
                        <li>😍😍 <strong>J'adore</strong> <em>le fromage et les fraises</em>. (Я обожаю...)</li>
                        <li>😊 <strong>J'aime (beaucoup)</strong> <em>le poisson</em>. (Мне очень нравится...)</li>
                        <li>⭐ <strong>Je préfère</strong> <em>le thé au café</em>. (Я предпочитаю чай кофе.)</li>
                        <li>😐 <strong>Je n'aime pas (beaucoup)</strong> <em>les oignons</em>. (Я не люблю...)</li>
                        <li>😖 <strong>Je déteste</strong> <em>les brocolis</em>. (Я терпеть не могу...)</li>
                    </ul>
                    <p><strong>Но с глаголами manger / boire (есть / пить):</strong> частичный артикль! <em>Je mange <strong>du</strong> fromage et je bois <strong>de l'</strong>eau.</em></p>
                </div>
            </div>
            {l6_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Базовий словник їжі, напоїв та вираження смаків</h2>
            <p>Цей урок об'єднує головну продуктову лексику A1 і показує, як розповідати про свої вподобання.</p>

            <h3>1. 🛒 Основні групи продуктів</h3>
            <div class="conjugation-grid">
                <div><strong>🍎 Фрукти (Les fruits)</strong><br><em>la pomme, la banane, l'orange, la fraise, le raisin</em></div>
                <div><strong>🥕 Овочі (Les légumes)</strong><br><em>la tomate, la carotte, la pomme de terre, la salade, l'oignon</em></div>
                <div><strong>🍗 М'ясо та риба</strong><br><em>la viande, le poulet, le bœuf, le poisson, les œufs</em></div>
                <div><strong>🧀 Молочні продукти та хліб</strong><br><em>le fromage, le beurre, le lait, le yaourt, le pain, les pâtes, le riz</em></div>
                <div><strong>🥤 Напої (Les boissons)</strong><br><em>l'eau plate/gazeuse, le café, le thé, le jus d'orange, le vin, la bière</em></div>
            </div>

            <h3>2. ❤️ Як сказати про свої смаки</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 З дієсловами смаку ЗАВЖДИ означений артикль (le, la, l', les)!</div>
                <div class="callout-content">
                    <ul>
                        <li>😍😍 <strong>J'adore</strong> <em>le fromage et les fraises</em>.</li>
                        <li>😊 <strong>J'aime (beaucoup)</strong> <em>le poisson</em>.</li>
                        <li>⭐ <strong>Je préfère</strong> <em>le thé au café</em>.</li>
                        <li>😐 <strong>Je n'aime pas</strong> <em>les oignons</em>.</li>
                        <li>😖 <strong>Je déteste</strong> <em>les brocolis</em>.</li>
                    </ul>
                    <p><strong>Але з manger / boire:</strong> частковий артикль! <em>Je mange <strong>du</strong> fromage et je bois <strong>de l'</strong>eau.</em></p>
                </div>
            </div>
            {l6_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Essential Food, Drinks & Expressing Tastes</h2>
            <h3>1. 🛒 Main Food Categories</h3>
            <div class="conjugation-grid">
                <div><strong>🍎 Fruits (Les fruits)</strong><br><em>la pomme, la banane, l'orange, la fraise, le raisin</em></div>
                <div><strong>🥕 Vegetables (Les légumes)</strong><br><em>la tomate, la carotte, la pomme de terre, la salade, l'oignon</em></div>
                <div><strong>🍗 Meat & Fish</strong><br><em>la viande, le poulet, le bœuf, le poisson, les œufs</em></div>
                <div><strong>🧀 Dairy & Staples</strong><br><em>le fromage, le beurre, le lait, le yaourt, le pain, les pâtes, le riz</em></div>
                <div><strong>🥤 Drinks (Les boissons)</strong><br><em>l'eau plate/gazeuse, le café, le thé, le jus d'orange, le vin, la bière</em></div>
            </div>

            <h3>2. ❤️ Expressing Likes & Dislikes</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Preference Verbs ALWAYS Take Definite Articles (le, la, l', les)!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>J'adore</strong> <em>le fromage</em> / <strong>J'aime</strong> <em>les fraises</em> / <strong>Je préfère</strong> <em>le thé</em>.</li>
                        <li><strong>Je n'aime pas</strong> <em>les oignons</em> / <strong>Je déteste</strong> <em>les brocolis</em>.</li>
                        <li><strong>With manger / boire:</strong> use partitive articles: <em>Je mange <strong>du</strong> fromage et je bois <strong>de l'</strong>eau.</em></li>
                    </ul>
                </div>
            </div>
            {l6_cards_en}
            """,
            "content_html_fr": f"""
            <h2>L'alimentation, les boissons et les goûts</h2>
            <div class="conjugation-grid">
                <div><strong>🍎 Les fruits :</strong> la pomme, la banane, la fraise, le raisin</div>
                <div><strong>🥕 Les légumes :</strong> la tomate, la carotte, la pomme de terre, la salade</div>
                <div><strong>🍗 Viande & poisson :</strong> le poulet, le bœuf, le poisson, les œufs</div>
                <div><strong>🧀 Produits laitiers :</strong> le fromage, le beurre, le lait, le yaourt</div>
                <div><strong>🥤 Les boissons :</strong> l'eau plate/gazeuse, le café, le thé, le jus</div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Goûts vs Consommation</div>
                <div class="callout-content">
                    <p><strong>Aimer, adorer, préférer, détester</strong> + <strong>le / la / l' / les</strong> : <em>J'adore <strong>le</strong> fromage.</em><br>
                    <strong>Manger, boire, prendre</strong> + <strong>du / de la / de l' / des</strong> : <em>Je mange <strong>du</strong> fromage.</em></p>
                </div>
            </div>
            {l6_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Выберите правильный артикль: « J'adore ___ fromage, mais je mange ___ poisson ce soir. »",
                    "text_uk": "Оберіть правильний артикль: « J'adore ___ fromage, mais je mange ___ poisson ce soir. »",
                    "text_en": "Choose the right articles: 'J'adore ___ fromage, mais je mange ___ poisson ce soir.'",
                    "text_fr": "Complétez : « J'adore ___ fromage, mais je mange ___ poisson ce soir. »",
                    "choices": [
                        ("le / du", "le / du", "le / du", "le / du", True),
                        ("du / le", "du / le", "du / le", "du / le", False),
                        ("un / le", "un / le", "un / le", "un / le", False),
                        ("le / le", "le / le", "le / le", "le / le", False),
                    ],
                },
                {
                    "text_ru": "Как попросить в ресторане воду БЕЗ газа?",
                    "text_uk": "Як попросити в ресторані воду БЕЗ газу?",
                    "text_en": "How do you ask for still (non-sparkling) water?",
                    "text_fr": "Comment appelle-t-on l'eau sans bulles ?",
                    "choices": [
                        ("De l'eau plate", "De l'eau plate", "De l'eau plate", "De l'eau plate", True),
                        ("De l'eau gazeuse", "De l'eau gazeuse", "De l'eau gazeuse", "De l'eau gazeuse", False),
                        ("De l'eau froide", "De l'eau froide", "De l'eau froide", "De l'eau froide", False),
                        ("Du lait plat", "Du lait plat", "Du lait plat", "Du lait plat", False),
                    ],
                },
                {
                    "text_ru": "Что такое « la pomme de terre »?",
                    "text_uk": "Що таке « la pomme de terre »?",
                    "text_en": "What is 'la pomme de terre'?",
                    "text_fr": "Qu'est-ce que « la pomme de terre » ?",
                    "choices": [
                        ("Картофель", "Картопля", "Potato", "Un légume (avec lequel on fait des frites 🇧🇪 !)", True),
                        ("Яблоко", "Яблуко", "Apple", "Un fruit rouge ou vert", False),
                        ("Морковь", "Морква", "Carrot", "Un légume orange", False),
                        ("Клубника", "Полуниця", "Strawberry", "Un petit fruit rouge", False),
                    ],
                },
                {
                    "text_ru": "Какая фраза означает «Я терпеть не могу брокколи»?",
                    "text_uk": "Яке речення означає «Я ненавиджу броколі»?",
                    "text_en": "Which sentence means 'I hate broccoli'?",
                    "text_fr": "Comment exprimer qu'on n'aime vraiment pas les brocolis ?",
                    "choices": [
                        ("Je déteste les brocolis.", "Je déteste les brocolis.", "Je déteste les brocolis.", "Je déteste les brocolis.", True),
                        ("J'adore les brocolis.", "J'adore les brocolis.", "J'adore les brocolis.", "J'adore les brocolis.", False),
                        ("Je préfère les brocolis.", "Je préfère les brocolis.", "Je préfère les brocolis.", "Je préfère les brocolis.", False),
                        ("Je déteste des brocolis.", "Je déteste des brocolis.", "Je déteste des brocolis.", "Je déteste des brocolis.", False),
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
    seed_a1_vocab_pack()
    print("A1 Vocabulary Pack (6 lessons) seeded successfully!")
