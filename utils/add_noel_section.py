"""
Script to create the 'Noël' section (Topic 8) with 4 comprehensive multilingual lessons,
embedded YouTube video (https://www.youtube.com/watch?v=7gtjgnRS_Ts - La prof Elisabeth),
interactive flip-cards, and quizzes in UK, RU, EN, and FR.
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
                    <strong style="font-size:1.2rem; color:var(--accent-blue);">{front}</strong>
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


def seed_noel_section():
    topic_noel, created = Topic.objects.update_or_create(
        order=8,
        defaults={
            "title": "Noël : Різдво та святковий словник",
            "title_uk": "Noël : Різдво та святковий словник",
            "title_ru": "Noël : Рождество и праздничный словарь",
            "title_en": "Noël: Christmas & Holiday Vocabulary",
            "title_fr": "Noël : Traditions et vocabulaire des fêtes",
            "emoji": "🎄",
        },
    )
    print(f"Topic {'created' if created else 'updated'}: {topic_noel.emoji} {topic_noel.title_ru}")

    # -------------------------------------------------------------------------
    # LESSON 1: Video + Decorations & Christmas Tree
    # -------------------------------------------------------------------------
    l1_cards_ru = make_flip_cards(
        [
            ("Рождественская ёлка", "Le sapin (de Noël)", "[лё сапэн]"),
            ("Ёлочные шары", "Les boules (de Noël)", "[ле буль]"),
            ("Гирлянда", "La guirlande", "[ля гирлянд]"),
            ("Венок из омелы / падуба", "La couronne de gui / de houx", "[ля курон дё ги / дё у]"),
            ("Рождественские носки", "Les chaussettes de Noël", "[ле шосэт дё ноэль]"),
            ("Звезда и подарки", "L'étoile / Les cadeaux", "[летуаль / ле кадо]"),
        ],
        "Карточки для запоминания: Украшения",
        "Нажмите на карточку, чтобы перевернуть её и проверить французский перевод:",
        "Нажмите для перевода",
    )
    l1_cards_uk = make_flip_cards(
        [
            ("Різдвяна ялинка", "Le sapin (de Noël)", "[льо сапен]"),
            ("Ялинкові кульки", "Les boules (de Noël)", "[ле буль]"),
            ("Гірлянда", "La guirlande", "[ля гірлянд]"),
            ("Вінок з омели / падуба", "La couronne de gui / de houx", "[ля курон дьо гі / дьо у]"),
            ("Різдвяні шкарпетки", "Les chaussettes de Noël", "[ле шосет дьо ноель]"),
            ("Зірка та подарунки", "L'étoile / Les cadeaux", "[летуаль / ле кадо]"),
        ],
        "Картки для запам'ятовування: Прикраси",
        "Натисніть на картку, щоб перевернути її та перевірити переклад:",
        "Натисніть для перекладу",
    )
    l1_cards_en = make_flip_cards(
        [
            ("Christmas pine tree", "Le sapin (de Noël)", "[lə sapɛ̃]"),
            ("Christmas baubles / balls", "Les boules (de Noël)", "[le bul]"),
            ("Garland / tinsel", "La guirlande", "[la ɡiʁlɑ̃d]"),
            ("Mistletoe / holly wreath", "La couronne de gui / de houx", "[la kuʁɔn də ɡi / də u]"),
            ("Christmas stockings", "Les chaussettes de Noël", "[le ʃosɛt də nɔɛl]"),
            ("The star & presents", "L'étoile / Les cadeaux", "[letwal / le kado]"),
        ],
        "Flashcards: Christmas Decorations",
        "Click a card to flip it and check the French word:",
        "Click to flip",
    )
    l1_cards_fr = make_flip_cards(
        [
            ("🎄 L'arbre qu'on décore à Noël", "Le sapin de Noël", "Un sapin vert décoré"),
            ("🔴 Les décorations rondes", "Les boules de Noël", "Accrochées aux branches"),
            ("✨ Le ruban lumineux ou coloré", "La guirlande", "Autour du sapin"),
            ("🌿 Décoration ronde sur la porte", "La couronne de gui / de houx", "Plantes d'hiver porte-bonheur"),
            ("🧦 Accrochées près de la cheminée", "Les chaussettes de Noël", "Pour les petits cadeaux"),
            ("⭐ Tout en haut du sapin", "L'étoile", "Féminin : une étoile"),
        ],
        "Cartes mémoire : Les décorations",
        "Cliquez sur une carte pour vérifier le vocabulaire :",
        "Cliquer pour retourner",
    )

    # -------------------------------------------------------------------------
    # LESSON 2: Le réveillon de Noël (24 décembre) & Le repas traditionnel
    # -------------------------------------------------------------------------
    l2_cards_ru = make_flip_cards(
        [
            ("Сочельник (вечер 24 декабря)", "Le réveillon de Noël", "[лё ревейон дё ноэль]"),
            ("Индейка с каштанами", "La dinde aux marrons", "[ля дэнд о марон]"),
            ("Устрицы и омар", "Les huîtres et le homard", "[лез-юитр э лё омар]"),
            ("Шампанское", "Le champagne", "[лё шампань]"),
            ("Рождественское полено (торт)", "La bûche de Noël", "[ля бюш дё ноэль]"),
            ("Имбирный пряник", "Le pain d'épices", "[лё пэн депис]"),
        ],
        "Карточки для запоминания: Праздничный стол",
        "Проверьте названия традиционных блюд французского и бельгийского Рождества:",
        "Нажмите для перевода",
    )
    l2_cards_uk = make_flip_cards(
        [
            ("Святвечір (вечір 24 грудня)", "Le réveillon de Noël", "[льо ревейон дьо ноель]"),
            ("Індичка з каштанами", "La dinde aux marrons", "[ля денд о марон]"),
            ("Устриці та омар", "Les huîtres et le homard", "[лез-юітр е льо омар]"),
            ("Шампанське", "Le champagne", "[льо шампань]"),
            ("Різдвяне поліно (десерт)", "La bûche de Noël", "[ля бюш дьо ноель]"),
            ("Імбирний пряник", "Le pain d'épices", "[льо пен депіс]"),
        ],
        "Картки для запам'ятовування: Святковий стіл",
        "Перевірте назви традиційних страв різдвяної вечері:",
        "Натисніть для перекладу",
    )
    l2_cards_en = make_flip_cards(
        [
            ("Christmas Eve dinner (Dec 24)", "Le réveillon de Noël", "[lə ʁevɛjɔ̃ də nɔɛl]"),
            ("Turkey with chestnuts", "La dinde aux marrons", "[la dɛ̃d o maʁɔ̃]"),
            ("Oysters and lobster", "Les huîtres et le homard", "[lezɥitʁ e lə omaʁ]"),
            ("Champagne", "Le champagne", "[lə ʃɑ̃paɲ]"),
            ("Yule log cake", "La bûche de Noël", "[la byʃ də nɔɛl]"),
            ("Gingerbread", "Le pain d'épices", "[lə pɛ̃ depis]"),
        ],
        "Flashcards: Christmas Eve Feast",
        "Click a card to review traditional Réveillon dishes:",
        "Click to flip",
    )
    l2_cards_fr = make_flip_cards(
        [
            ("🌙 Le repas du 24 décembre au soir", "Le réveillon de Noël", "Un grand repas de famille"),
            ("🦃 La volaille traditionnelle", "La dinde (aux marrons)", "Plat principal classique"),
            ("🦪 Fruits de mer très appréciés", "Les huîtres", "Souvent servies en entrée"),
            ("🦞 Grand crustacé de fête", "Le homard", "H aspiré : le homard"),
            ("🍰 Le gâteau roulé traditionnel", "La bûche de Noël", "Au chocolat, café ou fruits"),
            ("🍪 Gâteau au miel et aux épices", "Le pain d'épices", "Spécialité d'hiver et d'Alsace"),
        ],
        "Cartes mémoire : Le repas du réveillon",
        "Cliquez sur une carte pour réviser les plats de Noël :",
        "Cliquer pour retourner",
    )

    # -------------------------------------------------------------------------
    # LESSON 3: Le Père Noël et la nuit magique
    # -------------------------------------------------------------------------
    l3_cards_ru = make_flip_cards(
        [
            ("Дед Мороз / Санта-Клаус", "Le Père Noël", "[лё пэр ноэль]"),
            ("Северный олень", "Le renne", "[лё рэн]"),
            ("Сани", "Le traîneau", "[лё трэно]"),
            ("Камин / дымоход", "La cheminée", "[ля шёмине]"),
            ("Мешок (корзина) для подарков", "La hotte", "[ля от] (H aspiré)"),
            ("Эльф и колокольчик", "Le lutin / La cloche", "[лё лютэн / ля клёш]"),
        ],
        "Карточки для запоминания: Мир Пэр-Ноэля",
        "Запомните главных героев и предметы рождественской ночи:",
        "Нажмите для перевода",
    )
    l3_cards_uk = make_flip_cards(
        [
            ("Санта-Клаус / Пер-Ноель", "Le Père Noël", "[льо пер ноель]"),
            ("Північний олень", "Le renne", "[льо рен]"),
            ("Сани", "Le traîneau", "[льо трено]"),
            ("Камін / димохід", "La cheminée", "[ля шьоміне]"),
            ("Мішок (кошик) із подарунками", "La hotte", "[ля от] (H aspiré)"),
            ("Ельф та дзвіночок", "Le lutin / La cloche", "[льо лютен / ля кльош]"),
        ],
        "Картки для запам'ятовування: Світ Пер-Ноеля",
        "Запам'ятайте головні слова різдвяної ночі:",
        "Натисніть для перекладу",
    )
    l3_cards_en = make_flip_cards(
        [
            ("Santa Claus / Father Christmas", "Le Père Noël", "[lə pɛʁ nɔɛl]"),
            ("The reindeer", "Le renne", "[lə ʁɛn]"),
            ("The sleigh", "Le traîneau", "[lə tʁɛno]"),
            ("The chimney / fireplace", "La cheminée", "[la ʃəmine]"),
            ("Santa's gift sack / basket", "La hotte", "[la ɔt] (aspirated H)"),
            ("The elf & the bell", "Le lutin / La cloche", "[lə lytɛ̃ / la klɔʃ]"),
        ],
        "Flashcards: Santa Claus & Christmas Night",
        "Click a card to review Santa Claus vocabulary:",
        "Click to flip",
    )
    l3_cards_fr = make_flip_cards(
        [
            ("🎅 Il apporte les cadeaux la nuit", "Le Père Noël", "Dans la nuit du 24 au 25"),
            ("🦌 L'animal qui tire le traîneau", "Le renne", "Attention : la reine ≠ le renne !"),
            ("🛷 Le véhicule du Père Noël", "Le traîneau", "Il glisse sur la neige"),
            ("🏠 Par où entre le Père Noël", "La cheminée", "...ou par la porte !"),
            ("🎒 Le grand sac sur son dos", "La hotte", "Remplie de jouets et cadeaux"),
            ("🧝 Le petit assistant + 🔔", "Le lutin / La cloche", "Les aides du Père Noël"),
        ],
        "Cartes mémoire : Autour du Père Noël",
        "Cliquez sur une carte pour réviser le vocabulaire :",
        "Cliquer pour retourner",
    )

    # -------------------------------------------------------------------------
    # LESSON 4: Le 25 décembre, les cadeaux et les vœux
    # -------------------------------------------------------------------------
    l4_cards_ru = make_flip_cards(
        [
            ("Государственный выходной", "Un jour férié", "[эн жур ферье]"),
            ("Навещать свою семью", "Rendre visite à sa famille", "[рандр визит а са фамий]"),
            ("Обедать вместе", "Déjeuner ensemble", "[дежёне ансамбль]"),
            ("Дарить подарки", "Offrir des cadeaux", "[офрир де кадо]"),
            ("Счастливого Рождества!", "Joyeux Noël !", "[жуайё ноэль]"),
            ("Хороших праздников!", "Bonnes fêtes de fin d'année !", "[бон фэт дё фэн дане]"),
        ],
        "Карточки для запоминания: Поздравления и действия",
        "Потренируйте ключевые выражения для 25 декабря и праздничных открыток:",
        "Нажмите для перевода",
    )
    l4_cards_uk = make_flip_cards(
        [
            ("Державний вихідний день", "Un jour férié", "[ен жур фер'є]"),
            ("Провідувати свою родину", "Rendre visite à sa famille", "[рандр візіт а са фамій]"),
            ("Обідати разом", "Déjeuner ensemble", "[дежьоне ансамбль]"),
            ("Дарувати подарунки", "Offrir des cadeaux", "[офрір де кадо]"),
            ("Щасливого Різдва!", "Joyeux Noël !", "[жуайо ноель]"),
            ("Веселих свят!", "Bonnes fêtes de fin d'année !", "[бон фет дьо фен дане]"),
        ],
        "Картки для запам'ятовування: Привітання та дії",
        "Потренуйте головні вирази для 25 грудня та різдвяних привітань:",
        "Натисніть для перекладу",
    )
    l4_cards_en = make_flip_cards(
        [
            ("A public / bank holiday", "Un jour férié", "[œ̃ ʒuʁ feʁje]"),
            ("To visit one's family", "Rendre visite à sa famille", "[ʁɑ̃dʁ vizit a sa famij]"),
            ("To have lunch together", "Déjeuner ensemble", "[deʒœne ɑ̃sɑ̃bl]"),
            ("To give / offer gifts", "Offrir des cadeaux", "[ɔfʁiʁ de kado]"),
            ("Merry Christmas!", "Joyeux Noël !", "[ʒwajø nɔɛl]"),
            ("Happy Holidays!", "Bonnes fêtes de fin d'année !", "[bɔn fɛt də fɛ̃ dane]"),
        ],
        "Flashcards: December 25th & Holiday Wishes",
        "Click a card to practice holiday verbs and greetings:",
        "Click to flip",
    )
    l4_cards_fr = make_flip_cards(
        [
            ("📅 Un jour où on ne travaille pas", "Un jour férié", "Le 25 décembre est férié"),
            ("👨‍👩‍👧‍👦 Aller voir des personnes", "Rendre visite à quelqu'un", "On rend visite à sa famille"),
            ("🍽️ Partager le repas de midi", "Déjeuner ensemble", "En Belgique : dîner à midi 🇧🇪"),
            ("🎁 Donner un présent", "Offrir un cadeau", "J'offre, tu offres, on offre"),
            ("🎄 Le souhait du 25 décembre", "Joyeux Noël !", "À dire à ses proches"),
            ("✨ Souhait pour Noël et Nouvel An", "Bonnes fêtes !", "Bon réveillon et bonnes fêtes !"),
        ],
        "Cartes mémoire : Le 25 décembre et les souhaits",
        "Cliquez sur une carte pour réviser les expressions clés :",
        "Cliquer pour retourner",
    )

    lessons_data = [
        # =====================================================================
        # LESSON 54: Video + Decorations
        # =====================================================================
        {
            "order": 54,
            "data_lesson_id": "lesson-noel-decorations",
            "topic": topic_noel,
            "title_uk": "🎄 Свято Різдва (Noël) та різдвяні прикраси",
            "title_ru": "🎄 Праздник Рождества (Noël) и украшения",
            "title_en": "🎄 Christmas (Noël) & Holiday Decorations",
            "title_fr": "🎄 La fête de Noël et les décorations",
            "content_html_ru": f"""
            <h2>Рождество во Франции и Бельгии (La fête de Noël)</h2>
            <p><strong>Noël</strong> — это христианский праздник, посвящённый рождению Иисуса (<em>une fête chrétienne qui célèbre la naissance de Jésus</em>). Во Франции и Бельгии Рождество всегда отмечают <strong>25 декабря</strong> (<em>le 25 décembre</em>).</p>

            <h3>🎬 Видеоурок (Niveau A1 — La prof Elisabeth)</h3>
            <p>Посмотрите короткое учебное видео на простом французском языке, а в конце ролика проверьте себя по картинкам без подписей:</p>
            <div class="video-container">
                <iframe src="https://www.youtube.com/embed/7gtjgnRS_Ts" title="La fête de Noël en France. Explications et vocabulaire. Niveau A1 de FLE" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
            </div>

            <h3>1. 🌲 Как украшают ёлку и дом (Les décorations de Noël)</h3>
            <div class="example-box">
                <p><strong>« À Noël, on décore un sapin avec des boules et des guirlandes. Sous le sapin, on met les cadeaux. »</strong><br>
                <em>На Рождество украшают ёлку шарами и гирляндами. Под ёлку кладут подарки.</em></p>
            </div>

            <div class="conjugation-grid">
                <div><strong>🌲 Le sapin (de Noël)</strong><br><em>рождественская ёлка</em></div>
                <div><strong>🔴 Les boules (f.)</strong><br><em>ёлочные шары</em></div>
                <div><strong>✨ La guirlande</strong><br><em>гирлянда</em></div>
                <div><strong>🌿 La couronne de gui / de houx</strong><br><em>венок из омелы / остролиста (падуба)</em></div>
                <div><strong>🧦 Les chaussettes de Noël</strong><br><em>рождественские носки</em></div>
                <div><strong>⭐ L'étoile (f.) & 🎁 Les cadeaux</strong><br><em>звезда и подарки</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Культурная заметка: Эльзас и Бельгия 🇧🇪</div>
                <div class="callout-content">
                    <p>Во Франции особенно славится украшением целых домов регион <strong>Эльзас</strong> (<em>l'Alsace, dans l'est de la France</em> — Страсбург и Кольмар). А в Бельгии 🇧🇪 главные рождественские ярмарки (<em>les marchés de Noël</em>) проходят в Брюсселе (знаменитый фестиваль <strong>Plaisirs d'Hiver</strong> на Гран-Плас) и в Льеже (<em>le Village de Noël de Liège</em>).</p>
                </div>
            </div>
            {l1_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Різдво у Франції та Бельгії (La fête de Noël)</h2>
            <p><strong>Noël</strong> — це християнське свято, яке вшановує народження Ісуса (<em>une fête chrétienne qui célèbre la naissance de Jésus</em>). У Франції та Бельгії Різдво завжди святкують <strong>25 грудня</strong> (<em>le 25 décembre</em>).</p>

            <h3>🎬 Відеоурок (Niveau A1 — La prof Elisabeth)</h3>
            <p>Перегляньте навчальне відео простою французькою мовою, а наприкінці ролика потренуйте словниковий запас за малюнками без підписів:</p>
            <div class="video-container">
                <iframe src="https://www.youtube.com/embed/7gtjgnRS_Ts" title="La fête de Noël en France. Explications et vocabulaire. Niveau A1 de FLE" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
            </div>

            <h3>1. 🌲 Як прикрашають ялинку та дім (Les décorations de Noël)</h3>
            <div class="example-box">
                <p><strong>« À Noël, on décore un sapin avec des boules et des guirlandes. Sous le sapin, on met les cadeaux. »</strong><br>
                <em>На Різдво прикрашають ялинку кульками та гірляндами. Під ялинку кладуть подарунки.</em></p>
            </div>

            <div class="conjugation-grid">
                <div><strong>🌲 Le sapin (de Noël)</strong><br><em>різдвяна ялинка</em></div>
                <div><strong>🔴 Les boules (f.)</strong><br><em>ялинкові кульки</em></div>
                <div><strong>✨ La guirlande</strong><br><em>гірлянда</em></div>
                <div><strong>🌿 La couronne de gui / de houx</strong><br><em>вінок з омели / падуба (гостролисту)</em></div>
                <div><strong>🧦 Les chaussettes de Noël</strong><br><em>різдвяні шкарпетки</em></div>
                <div><strong>⭐ L'étoile (f.) & 🎁 Les cadeaux</strong><br><em>зірка та подарунки</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Культурна замітка: Ельзас та Бельгія 🇧🇪</div>
                <div class="callout-content">
                    <p>У Франції ілюмінацією цілих будинків особливо славиться <strong>Ельзас</strong> (<em>l'Alsace, dans l'est de la France</em>). А в Бельгії 🇧🇪 найвідоміші різдвяні ярмарки (<em>les marchés de Noël</em>) — це <strong>Plaisirs d'Hiver</strong> у Брюсселі та різдвяне містечко в Льєжі (<em>le Village de Noël de Liège</em>).</p>
                </div>
            </div>
            {l1_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Christmas in France & Belgium (La fête de Noël)</h2>
            <p><strong>Noël</strong> is a Christian holiday celebrating the birth of Jesus (<em>une fête chrétienne qui célèbre la naissance de Jésus</em>). In France and Belgium, Christmas is always celebrated on <strong>December 25th</strong> (<em>le 25 décembre</em>).</p>

            <h3>🎬 Video Lesson (A1 Level — La prof Elisabeth)</h3>
            <p>Watch this clear A1 French video lesson—at the end of the video, test yourself with the unlabeled vocabulary pictures:</p>
            <div class="video-container">
                <iframe src="https://www.youtube.com/embed/7gtjgnRS_Ts" title="La fête de Noël en France. Explications et vocabulaire. Niveau A1 de FLE" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
            </div>

            <h3>1. 🌲 Decorating the Tree & House (Les décorations de Noël)</h3>
            <div class="example-box">
                <p><strong>« À Noël, on décore un sapin avec des boules et des guirlandes. Sous le sapin, on met les cadeaux. »</strong><br>
                <em>At Christmas, we decorate a pine tree with baubles and garlands. Under the tree, we put the presents.</em></p>
            </div>

            <div class="conjugation-grid">
                <div><strong>🌲 Le sapin (de Noël)</strong><br><em>the Christmas pine tree</em></div>
                <div><strong>🔴 Les boules (f.)</strong><br><em>Christmas balls / baubles</em></div>
                <div><strong>✨ La guirlande</strong><br><em>garland / tinsel</em></div>
                <div><strong>🌿 La couronne de gui / de houx</strong><br><em>mistletoe / holly wreath</em></div>
                <div><strong>🧦 Les chaussettes de Noël</strong><br><em>Christmas stockings</em></div>
                <div><strong>⭐ L'étoile (f.) & 🎁 Les cadeaux</strong><br><em>the star & the gifts</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Cultural Note: Alsace & Belgium 🇧🇪</div>
                <div class="callout-content">
                    <p>Sometimes the entire house is decorated, especially in <strong>Alsace</strong> (<em>dans l'est de la France</em>). In Belgium 🇧🇪, magical Christmas markets light up Brussels (<strong>Plaisirs d'Hiver / Winter Wonders</strong>) and Liège (<em>le Village de Noël</em>).</p>
                </div>
            </div>
            {l1_cards_en}
            """,
            "content_html_fr": f"""
            <h2>La fête de Noël et les décorations</h2>
            <p><strong>Noël</strong> est une fête chrétienne qui célèbre la naissance de Jésus. En France comme en Belgique, Noël est toujours célébré <strong>le 25 décembre</strong>.</p>

            <h3>🎬 Vidéo d'apprentissage (Niveau A1 — La prof Elisabeth)</h3>
            <p>Regardez la vidéo et entraînez-vous à la fin grâce aux images sans texte :</p>
            <div class="video-container">
                <iframe src="https://www.youtube.com/embed/7gtjgnRS_Ts" title="La fête de Noël en France. Explications et vocabulaire. Niveau A1 de FLE" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
            </div>

            <h3>1. 🌲 Vocabulaire des décorations</h3>
            <div class="example-box">
                <p><strong>« À Noël, on décore un sapin avec des boules et des guirlandes. Sous le sapin, on met les cadeaux. »</strong></p>
            </div>

            <div class="conjugation-grid">
                <div><strong>🌲 Le sapin</strong><br><em>l'arbre de Noël</em></div>
                <div><strong>🔴 Les boules</strong><br><em>décorations rondes</em></div>
                <div><strong>✨ La guirlande</strong><br><em>lumineuse ou colorée</em></div>
                <div><strong>🌿 La couronne de gui / de houx</strong><br><em>accrochée sur la porte</em></div>
                <div><strong>🧦 Les chaussettes de Noël</strong><br><em>près de la cheminée</em></div>
                <div><strong>⭐ L'étoile & 🎁 Les cadeaux</strong><br><em>en haut et sous le sapin</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">💡 Tradition en Alsace et en Belgique 🇧🇪</div>
                <div class="callout-content">
                    <p>Parfois, toute la maison est illuminée, surtout en <strong>Alsace</strong> (dans l'est de la France). En Belgique 🇧🇪, les marchés de Noël comme les <strong>Plaisirs d'Hiver</strong> à Bruxelles et le <em>Village de Noël</em> à Liège sont incontournables !</p>
                </div>
            </div>
            {l1_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как по-французски называется рождественская ёлка?",
                    "text_uk": "Як французькою мовою називається різдвяна ялинка?",
                    "text_en": "What is the French word for a Christmas tree?",
                    "text_fr": "Comment appelle-t-on l'arbre qu'on décore à Noël ?",
                    "choices": [
                        ("Le sapin", "Le sapin", "Le sapin", "Le sapin", True),
                        ("La bûche", "La bûche", "La bûche", "La bûche", False),
                        ("La cheminée", "La cheminée", "La cheminée", "La cheminée", False),
                        ("Le traîneau", "Le traîneau", "Le traîneau", "Le traîneau", False),
                    ],
                },
                {
                    "text_ru": "Куда кладут подарки согласно видео (« ... on met les cadeaux »)?",
                    "text_uk": "Куди кладуть подарунки згідно з відео (« ... on met les cadeaux »)?",
                    "text_en": "Where do we put the presents according to the video ('... on met les cadeaux')?",
                    "text_fr": "Où met-on les cadeaux de Noël ?",
                    "choices": [
                        ("Sous le sapin (под ёлку)", "Sous le sapin (під ялинку)", "Sous le sapin (under the tree)", "Sous le sapin", True),
                        ("Sur le toit (на крышу)", "Sur le toit (на дах)", "Sur le toit (on the roof)", "Sur le toit", False),
                        ("Dans la rue (на улицу)", "Dans la rue (на вулицю)", "Dans la rue (in the street)", "Dans la rue", False),
                        ("Dans le frigo (в холодильник)", "Dans le frigo (у холодильник)", "Dans le frigo (in the fridge)", "Dans le frigo", False),
                    ],
                },
                {
                    "text_ru": "Какой регион на востоке Франции особенно известен рождественским украшением домов?",
                    "text_uk": "Який регіон на сході Франції особливо відомий різдвяним декором будинків?",
                    "text_en": "Which region in eastern France is especially famous for decorating entire houses at Christmas?",
                    "text_fr": "Dans quelle région de l'est de la France décore-t-on souvent toute la maison ?",
                    "choices": [
                        ("L'Alsace (Эльзас)", "L'Alsace (Ельзас)", "L'Alsace (Alsace)", "L'Alsace", True),
                        ("La Bretagne (Бретань)", "La Bretagne (Бретань)", "La Bretagne (Brittany)", "La Bretagne", False),
                        ("La Corse (Корсика)", "La Corse (Корсика)", "La Corse (Corsica)", "La Corse", False),
                        ("La Normandie (Нормандия)", "La Normandie (Нормандія)", "La Normandie (Normandy)", "La Normandie", False),
                    ],
                },
            ],
        },
        # =====================================================================
        # LESSON 55: Le réveillon de Noël & Traditional Dishes
        # =====================================================================
        {
            "order": 55,
            "data_lesson_id": "lesson-noel-reveillon",
            "topic": topic_noel,
            "title_uk": "🍽️ Святвечір (Le réveillon) та традиційні страви",
            "title_ru": "🍽️ Сочельник (Le réveillon) и праздничный стол",
            "title_en": "🍽️ Christmas Eve (Le réveillon) & Festive Dishes",
            "title_fr": "🍽️ Le réveillon de Noël et les plats traditionnels",
            "content_html_ru": f"""
            <h2>Вечер 24 декабря: Le réveillon de Noël</h2>
            <p>Вечер накануне Рождества — <strong>24 декабря</strong> — во французском языке называется <strong>le réveillon de Noël</strong> (от глагола <em>réveiller</em> — бодрствовать, не спать допоздна).</p>

            <div class="example-box">
                <p><strong>« Le soir du 24 décembre, c'est le réveillon de Noël. C'est un repas de famille avec des plats traditionnels. »</strong><br>
                <em>Вечер 24 декабря — это рождественский Сочельник. Это семейный ужин с традиционными блюдами.</em></p>
            </div>

            <h3>1. 🥂 Традиционные блюда рождественского ужина</h3>
            <div class="conjugation-grid">
                <div><strong>🥂 Le champagne</strong><br><em>шампанское</em></div>
                <div><strong>🦃 La dinde</strong><br><em>индейка (часто с каштанами)</em></div>
                <div><strong>🌰 Les marrons (m.)</strong><br><em>съедобные каштаны</em></div>
                <div><strong>🦪 Les huîtres (f.)</strong><br><em>устрицы</em></div>
                <div><strong>🦞 Le homard</strong><br><em>омар / лобстер (H придыхательный!)</em></div>
                <div><strong>🍰 La bûche (de Noël)</strong><br><em>«рождественское полено» (десерт)</em></div>
                <div><strong>🍪 Le pain d'épices</strong><br><em>пряник / медовая коврижка со специями</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Обратите внимание на произношение и артикли</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Les huîtres</strong> [лез-юитр] — буква <em>h</em> немая, поэтому делается связывание (<em>liaison</em>).</li>
                        <li><strong>Le homard</strong> [лё омар] — здесь <em>h aspiré</em> (придыхательный), поэтому говорим <strong>le homard</strong> (НЕ <em>l'homard</em>!) и без связывания во множественном числе: <em>les homards</em> [ле омар].</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгийская рождественская выпечка: Le cougnou</div>
                <div class="callout-content">
                    <p>В Валлонии и Брюсселе, помимо <em>la bûche de Noël</em> и <em>le pain d'épices</em>, на Рождество обязательно едят <strong>le cougnou</strong> (или <em>la cougnole</em>) — сладкую сдобную бриошь с изюмом или кусочками сахара в форме запелёнатого младенца Иисуса, которую запивают горячим какао!</p>
                </div>
            </div>
            {l2_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Вечір 24 грудня: Le réveillon de Noël</h2>
            <p>Вечір напередодні Різдва — <strong>24 грудня</strong> — французькою називається <strong>le réveillon de Noël</strong>.</p>

            <div class="example-box">
                <p><strong>« Le soir du 24 décembre, c'est le réveillon de Noël. C'est un repas de famille avec des plats traditionnels. »</strong><br>
                <em>Вечір 24 грудня — це різдвяний Святвечір. Це сімейна вечеря з традиційними стравами.</em></p>
            </div>

            <h3>1. 🥂 Традиційні страви різдвяного столу</h3>
            <div class="conjugation-grid">
                <div><strong>🥂 Le champagne</strong><br><em>шампанське</em></div>
                <div><strong>🦃 La dinde</strong><br><em>індичка (часто з каштанами)</em></div>
                <div><strong>🌰 Les marrons (m.)</strong><br><em>їстівні каштани</em></div>
                <div><strong>🦪 Les huîtres (f.)</strong><br><em>устриці</em></div>
                <div><strong>🦞 Le homard</strong><br><em>омар / лобстер (H придиховий!)</em></div>
                <div><strong>🍰 La bûche (de Noël)</strong><br><em>«різдвяне поліно» (торт-рулет)</em></div>
                <div><strong>🍪 Le pain d'épices</strong><br><em>імбирно-медовий пряник</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Вимова та артиклі: H muet vs H aspiré</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Les huîtres</strong> [лез-юітр] — <em>h</em> німий, тому робимо зв'язування (<em>liaison</em>).</li>
                        <li><strong>Le homard</strong> [льо омар] — тут <em>h aspiré</em>, тому кажемо <strong>le homard</strong> (а НЕ <em>l'homard</em>!).</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Бельгійська традиція: Le cougnou</div>
                <div class="callout-content">
                    <p>У Бельгії (особливо у Валлонії та Брюсселі) на Різдво окрім <em>la bûche</em> печуть <strong>le cougnou</strong> (або <em>la cougnole</em>) — традиційну солодку булочку-бріош із родзинками чи перлинним цукром!</p>
                </div>
            </div>
            {l2_cards_uk}
            """,
            "content_html_en": f"""
            <h2>Evening of December 24th: Le réveillon de Noël</h2>
            <p>The festive evening and late dinner on <strong>December 24th</strong> is called <strong>le réveillon de Noël</strong> (Christmas Eve dinner).</p>

            <div class="example-box">
                <p><strong>« Le soir du 24 décembre, c'est le réveillon de Noël. C'est un repas de famille avec des plats traditionnels. »</strong><br>
                <em>The evening of December 24th is Christmas Eve. It is a family meal with traditional dishes.</em></p>
            </div>

            <h3>1. 🥂 Traditional Réveillon Menu</h3>
            <div class="conjugation-grid">
                <div><strong>🥂 Le champagne</strong><br><em>champagne</em></div>
                <div><strong>🦃 La dinde</strong><br><em>roast turkey</em></div>
                <div><strong>🌰 Les marrons (m.)</strong><br><em>chestnuts</em></div>
                <div><strong>🦪 Les huîtres (f.)</strong><br><em>oysters</em></div>
                <div><strong>🦞 Le homard</strong><br><em>lobster (aspirated H!)</em></div>
                <div><strong>🍰 La bûche (de Noël)</strong><br><em>Christmas Yule log cake</em></div>
                <div><strong>🍪 Le pain d'épices</strong><br><em>gingerbread / spice bread</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Pronunciation Tip: Les huîtres vs Le homard</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Les huîtres</strong> [lezɥitʁ] — silent <em>h</em>, so link the <em>s</em> sound (liaison).</li>
                        <li><strong>Le homard</strong> [lə omaʁ] — aspirated <em>h</em>, so never contract to <em>l'homard</em>!</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Belgian Christmas Specialty: Le cougnou</div>
                <div class="callout-content">
                    <p>Across Wallonia and Brussels, families also enjoy <strong>le cougnou</strong> (or <em>la cougnole</em>)—a traditional sweet Christmas brioche shaped like baby Jesus, studded with pearl sugar or raisins and served with hot chocolate!</p>
                </div>
            </div>
            {l2_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le soir du 24 décembre : Le réveillon de Noël</h2>
            <p>La soirée du <strong>24 décembre</strong> s'appelle <strong>le réveillon de Noël</strong>. C'est un grand repas de famille autour de plats festifs.</p>

            <div class="example-box">
                <p><strong>« Le soir du 24 décembre, c'est le réveillon de Noël. C'est un repas de famille avec des plats traditionnels. »</strong></p>
            </div>

            <h3>1. 🥂 Les plats traditionnels de Noël</h3>
            <div class="conjugation-grid">
                <div><strong>🥂 Le champagne</strong><br><em>vin pétillant de fête</em></div>
                <div><strong>🦃 La dinde</strong><br><em>souvent farcie aux marrons</em></div>
                <div><strong>🌰 Les marrons</strong><br><em>accompagnement d'hiver</em></div>
                <div><strong>🦪 Les huîtres</strong><br><em>fruits de mer en entrée</em></div>
                <div><strong>🦞 Le homard</strong><br><em>attention : « le » homard</em></div>
                <div><strong>🍰 La bûche de Noël</strong><br><em>le dessert traditionnel</em></div>
                <div><strong>🍪 Le pain d'épices</strong><br><em>gâteau au miel et aux épices</em></div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Spécialité belge : Le cougnou</div>
                <div class="callout-content">
                    <p>En Belgique francophone, on déguste aussi <strong>le cougnou</strong> (ou <em>la cougnole</em>), une délicieuse brioche de Noël au sucre perlé ou aux raisins secs, souvent accompagnée d'un chocolat chaud !</p>
                </div>
            </div>
            {l2_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Как по-французски называется праздничный ужин вечером 24 декабря?",
                    "text_uk": "Як французькою називається святкова вечеря ввечері 24 грудня?",
                    "text_en": "What do French speakers call the festive meal on the evening of December 24th?",
                    "text_fr": "Comment s'appelle le repas de fête du 24 décembre au soir ?",
                    "choices": [
                        ("Le réveillon de Noël", "Le réveillon de Noël", "Le réveillon de Noël", "Le réveillon de Noël", True),
                        ("Le petit-déjeuner", "Le petit-déjeuner", "Le petit-déjeuner", "Le petit-déjeuner", False),
                        ("Le goûter", "Le goûter", "Le goûter", "Le goûter", False),
                        ("La rentrée", "La rentrée", "La rentrée", "La rentrée", False),
                    ],
                },
                {
                    "text_ru": "Что такое « la bûche de Noël » на праздничном столе?",
                    "text_uk": "Що таке « la bûche de Noël » на святковому столі?",
                    "text_en": "What is 'la bûche de Noël' on the Christmas table?",
                    "text_fr": "Qu'est-ce que « la bûche de Noël » lors du repas ?",
                    "choices": [
                        ("Традиционный торт-рулет в виде полена", "Традиційний торт-рулет у вигляді поліна", "A traditional Yule log cake", "Un gâteau traditionnel en forme de bûche", True),
                        ("Запечённая рыба", "Запечена риба", "A baked fish dish", "Un plat de poisson", False),
                        ("Бокал шампанского", "Келих шампанського", "A glass of champagne", "Un verre de champagne", False),
                        ("Луковый суп", "Цибулевий суп", "French onion soup", "Une soupe à l'oignon", False),
                    ],
                },
                {
                    "text_ru": "Какой артикль правильно используется со словом « homard » (омар)?",
                    "text_uk": "Який артикль правильно вживається зі словом « homard » (омар)?",
                    "text_en": "Which definite article is correctly used with 'homard' (lobster)?",
                    "text_fr": "Quel article défini utilise-t-on devant « homard » ?",
                    "choices": [
                        ("Le homard", "Le homard", "Le homard", "Le homard", True),
                        ("L'homard", "L'homard", "L'homard", "L'homard", False),
                        ("La homard", "La homard", "La homard", "La homard", False),
                        ("Une homard", "Une homard", "Une homard", "Une homard", False),
                    ],
                },
            ],
        },
        # =====================================================================
        # LESSON 56: Le Père Noël & Christmas Night
        # =====================================================================
        {
            "order": 56,
            "data_lesson_id": "lesson-noel-pere-noel",
            "topic": topic_noel,
            "title_uk": "🎅 Пер-Ноель (Le Père Noël) та різдвяна ніч",
            "title_ru": "🎅 Пэр-Ноэль (Le Père Noël) и рождественская ночь",
            "title_en": "🎅 Father Christmas (Le Père Noël) & Christmas Night",
            "title_fr": "🎅 Le Père Noël et la nuit du 24 au 25 décembre",
            "content_html_ru": f"""
            <h2>Волшебная ночь с 24 на 25 декабря</h2>
            <p>Во франкоязычных странах рождественские подарки детям приносит <strong>le Père Noël</strong> (буквально «Отец Рождество»).</p>

            <div class="example-box">
                <p><strong>« La nuit, quand les enfants dorment, le Père Noël entre par la cheminée (ou par la porte...) et apporte des cadeaux aux enfants. Le matin du 25 décembre, les enfants trouvent les cadeaux sous le sapin. »</strong><br>
                <em>Ночью, когда дети спят, Пэр-Ноэль входит через камин (или через дверь...) и приносит подарки детям. Утром 25 декабря дети находят подарки под ёлкой.</em></p>
            </div>

            <h3>1. 🦌 Словарь Пэр-Ноэля</h3>
            <div class="conjugation-grid">
                <div><strong>🎅 Le Père Noël</strong><br><em>Дед Мороз / Санта-Клаус</em></div>
                <div><strong>🦌 Le renne</strong><br><em>северный олень</em></div>
                <div><strong>🛷 Le traîneau</strong><br><em>сани</em></div>
                <div><strong>🔔 La cloche</strong><br><em>колокольчик / колокол</em></div>
                <div><strong>🏠 La cheminée</strong><br><em>камин / дымоход</em></div>
                <div><strong>🎒 La hotte</strong><br><em>большой заплечный мешок/корзина для подарков</em></div>
                <div><strong>🧝 Le lutin</strong><br><em>эльф / гном-помощник</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">⚠️ Полезные слова и ложные друзья переводчика</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>La hotte (du Père Noël)</strong> — заплечная корзина или мешок с подарками (не путайте с <em>l'hôte</em> — хозяин/гость!). Здесь тоже <em>H aspiré</em>: говорим <strong>la hotte</strong>.</li>
                        <li><strong>Le renne</strong> [рэн] (олень) произносится точно так же, как <em>la reine</em> (королева) — различаем по роду артикля!</li>
                        <li>Полезные глаголы из видео: <strong>dormir</strong> (спать — <em>les enfants dorment</em>), <strong>entrer par</strong> (входить через), <strong>apporter</strong> (приносить), <strong>trouver</strong> (находить).</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 А как же Saint-Nicolas в Бельгии?</div>
                <div class="callout-content">
                    <p>В Бельгии дети ждут подарков дважды! Сначала <strong>6 декабря</strong> приходит <strong>Saint-Nicolas</strong> (Святой Николай) со своим осликом, а в ночь на <strong>25 декабря</strong> — <strong>le Père Noël</strong> на санях с оленями (<em>le traîneau et les rennes</em>).</p>
                </div>
            </div>
            {l3_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>Чарівна ніч з 24 на 25 грудня</h2>
            <p>У франкомовних країнах різдвяні подарунки дітям приносить <strong>le Père Noël</strong>.</p>

            <div class="example-box">
                <p><strong>« La nuit, quand les enfants dorment, le Père Noël entre par la cheminée (ou par la porte...) et apporte des cadeaux aux enfants. Le matin du 25 décembre, les enfants trouvent les cadeaux sous le sapin. »</strong><br>
                <em>Вночі, коли діти сплять, Пер-Ноель заходить через камін (або через двері...) і приносить дітям подарунки. Вранці 25 грудня діти знаходять подарунки під ялинкою.</em></p>
            </div>

            <h3>1. 🦌 Словник Пер-Ноеля</h3>
            <div class="conjugation-grid">
                <div><strong>🎅 Le Père Noël</strong><br><em>Пер-Ноель / Санта-Клаус</em></div>
                <div><strong>🦌 Le renne</strong><br><em>північний олень</em></div>
                <div><strong>🛷 Le traîneau</strong><br><em>сани</em></div>
                <div><strong>🔔 La cloche</strong><br><em>дзвіночок / дзвін</em></div>
                <div><strong>🏠 La cheminée</strong><br><em>камін / димохід</em></div>
                <div><strong>🎒 La hotte</strong><br><em>великий мішок / кошик для подарунків за спиною</em></div>
                <div><strong>🧝 Le lutin</strong><br><em>ельф-помічник</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">⚠️ Важливі нюанси лексики</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>La hotte</strong> — мішок або плетений кошик Пер-Ноеля (не плутайте з <em>l'hôte</em> — господар/гість!). Має <em>H aspiré</em>: кажемо <strong>la hotte</strong>.</li>
                        <li><strong>Le renne</strong> [рен] (олень) звучить так само, як <em>la reine</em> (королева) — звертайте увагу на артикль!</li>
                        <li>Дієслова з відео: <strong>dormir</strong> (спати — <em>les enfants dorment</em>), <strong>entrer par</strong> (заходити через), <strong>apporter</strong> (приносити), <strong>trouver</strong> (знаходити).</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 А як же Saint-Nicolas у Бельгії?</div>
                <div class="callout-content">
                    <p>У Бельгії діти отримують солодощі та іграшки двічі в грудні: спочатку <strong>6 грудня</strong> приходить <strong>Saint-Nicolas</strong> (Святий Миколай), а в ніч на <strong>25 грудня</strong> — <strong>le Père Noël</strong>!</p>
                </div>
            </div>
            {l3_cards_uk}
            """,
            "content_html_en": f"""
            <h2>The Magical Night of December 24th–25th</h2>
            <p>In French-speaking countries, Christmas gifts are brought by <strong>le Père Noël</strong> (Father Christmas / Santa Claus).</p>

            <div class="example-box">
                <p><strong>« La nuit, quand les enfants dorment, le Père Noël entre par la cheminée (ou par la porte...) et apporte des cadeaux aux enfants. Le matin du 25 décembre, les enfants trouvent les cadeaux sous le sapin. »</strong><br>
                <em>At night, when the children are sleeping, Santa Claus comes in through the chimney (or through the door...) and brings presents to the children. On the morning of December 25th, the children find the gifts under the tree.</em></p>
            </div>

            <h3>1. 🦌 Père Noël Vocabulary</h3>
            <div class="conjugation-grid">
                <div><strong>🎅 Le Père Noël</strong><br><em>Santa Claus / Father Christmas</em></div>
                <div><strong>🦌 Le renne</strong><br><em>reindeer</em></div>
                <div><strong>🛷 Le traîneau</strong><br><em>sleigh</em></div>
                <div><strong>🔔 La cloche</strong><br><em>bell</em></div>
                <div><strong>🏠 La cheminée</strong><br><em>chimney / fireplace</em></div>
                <div><strong>🎒 La hotte</strong><br><em>Santa's big gift sack / back basket</em></div>
                <div><strong>🧝 Le lutin</strong><br><em>elf</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">⚠️ Watch Out for Lookalikes & Homophones!</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>La hotte</strong> means Santa's gift sack/basket carried on his back (don't confuse it with <em>l'hôte</em> = host/guest!). It starts with an aspirated H: <strong>la hotte</strong>.</li>
                        <li><strong>Le renne</strong> (reindeer) sounds identical to <em>la reine</em> (the queen)—the masculine article <strong>le</strong> tells them apart!</li>
                        <li>Key verbs from the video: <strong>dormir</strong> (<em>les enfants dorment</em>), <strong>entrer par</strong>, <strong>apporter</strong>, <strong>trouver</strong>.</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Belgium's Double Celebration: Saint-Nicolas & Père Noël</div>
                <div class="callout-content">
                    <p>In Belgium, children celebrate twice in December: first <strong>Saint-Nicolas</strong> visits on <strong>December 6th</strong>, followed by <strong>le Père Noël</strong> on Christmas Eve!</p>
                </div>
            </div>
            {l3_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le Père Noël et la nuit magique</h2>
            <div class="example-box">
                <p><strong>« La nuit, quand les enfants dorment, le Père Noël entre par la cheminée (ou par la porte...) et apporte des cadeaux aux enfants. Le matin du 25 décembre, les enfants trouvent les cadeaux sous le sapin. »</strong></p>
            </div>

            <h3>1. 🦌 Le vocabulaire du Père Noël</h3>
            <div class="conjugation-grid">
                <div><strong>🎅 Le Père Noël</strong><br><em>le personnage emblématique</em></div>
                <div><strong>🦌 Le renne</strong><br><em>il tire le traîneau</em></div>
                <div><strong>🛷 Le traîneau</strong><br><em>glisse dans le ciel et la neige</em></div>
                <div><strong>🔔 La cloche</strong><br><em>sonne à Noël</em></div>
                <div><strong>🏠 La cheminée</strong><br><em>passage du Père Noël</em></div>
                <div><strong>🎒 La hotte</strong><br><em>grand sac rempli de cadeaux</em></div>
                <div><strong>🧝 Le lutin</strong><br><em>fabrique et prépare les jouets</em></div>
            </div>

            <div class="callout-box callout-rule">
                <div class="callout-title">⚠️ Astuces d'orthographe et de prononciation</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>La hotte</strong> (H aspiré, pas d'élision) est le grand sac du Père Noël, à ne pas confondre avec <em>l'hôte</em> !</li>
                        <li><strong>Le renne</strong> (l'animal) se prononce comme <em>la reine</em>.</li>
                    </ul>
                </div>
            </div>
            {l3_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Через что традиционно входит в дом Пэр-Ноэль ночью?",
                    "text_uk": "Через що традиційно заходить у дім Пер-Ноель вночі?",
                    "text_en": "How does Père Noël traditionally enter the house at night?",
                    "text_fr": "Par où le Père Noël entre-t-il traditionnellement dans la maison ?",
                    "choices": [
                        ("Par la cheminée (через камин / дымоход)", "Par la cheminée (через камін / димохід)", "Par la cheminée (through the chimney)", "Par la cheminée", True),
                        ("Par la cave (через подвал)", "Par la cave (через підвал)", "Par la cave (through the cellar)", "Par la cave", False),
                        ("Par le garage (через гараж)", "Par le garage (через гараж)", "Par le garage (through the garage)", "Par le garage", False),
                        ("Par le jardin (через сад)", "Par le jardin (через сад)", "Par le jardin (through the garden)", "Par le jardin", False),
                    ],
                },
                {
                    "text_ru": "Что означает слово « la hotte » в рождественском словаре?",
                    "text_uk": "Що означає слово « la hotte » у різдвяному словнику?",
                    "text_en": "What does 'la hotte' mean in Christmas vocabulary?",
                    "text_fr": "Qu'est-ce que « la hotte » du Père Noël ?",
                    "choices": [
                        ("Большой заплечный мешок / корзина для подарков", "Великий мішок / кошик для подарунків за спиною", "Santa's large gift sack / basket", "Le grand sac sur son dos pour porter les cadeaux", True),
                        ("Рождественская свеча", "Різдвяна свічка", "A Christmas candle", "Une bougie de Noël", False),
                        ("Зимняя шапка", "Зимова шапка", "A winter hat", "Un bonnet d'hiver", False),
                        ("Снежинка", "Сніжинка", "A snowflake", "Un flocon de neige", False),
                    ],
                },
                {
                    "text_ru": "Как по-французски называются сани и северный олень Пэр-Ноэля?",
                    "text_uk": "Як французькою називаються сани та північний олень Пер-Ноеля?",
                    "text_en": "How do you say Santa's sleigh and reindeer in French?",
                    "text_fr": "Quels mots désignent le véhicule du Père Noël et l'animal qui le tire ?",
                    "choices": [
                        ("Le traîneau et le renne", "Le traîneau et le renne", "Le traîneau et le renne", "Le traîneau et le renne", True),
                        ("Le vélo et le cheval", "Le vélo et le cheval", "Le vélo et le cheval", "Le vélo et le cheval", False),
                        ("Le bateau et le chien", "Le bateau et le chien", "Le bateau et le chien", "Le bateau et le chien", False),
                        ("La voiture et la reine", "La voiture et la reine", "La voiture et la reine", "La voiture et la reine", False),
                    ],
                },
            ],
        },
        # =====================================================================
        # LESSON 57: Le 25 décembre, les cadeaux & Joyeux Noël !
        # =====================================================================
        {
            "order": 57,
            "data_lesson_id": "lesson-noel-voeux",
            "topic": topic_noel,
            "title_uk": "🎁 25 грудня, подарунки та привітання (Joyeux Noël !)",
            "title_ru": "🎁 25 декабря, подарки и поздравления (Joyeux Noël !)",
            "title_en": "🎁 December 25th, Gifts & Holiday Wishes (Joyeux Noël!)",
            "title_fr": "🎁 Le 25 décembre, les cadeaux et les vœux de Noël",
            "content_html_ru": f"""
            <h2>25 декабря — праздничный выходной день</h2>
            <p>Заключительная часть видео посвящена самому дню Рождества — <strong>le 25 décembre</strong> — и главным праздничным выражениям.</p>

            <div class="example-box">
                <p><strong>« Le 25 décembre est un jour férié. En général, on rend visite à sa famille et on déjeune ensemble. On offre aussi des cadeaux. Joyeux Noël ! »</strong><br>
                <em>25 декабря — государственный выходной. Обычно навещают свою семью и обедают вместе. Также дарят подарки. Счастливого Рождества!</em></p>
            </div>

            <h3>1. 🔑 Три важнейшие грамматические конструкции из видео</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Говорим правильно на уровне A1–A2</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Rendre visite à quelqu'un</strong> — навещать кого-то, ходить в гости к людям: <em>On rend visite à sa famille / à ses grands-parents</em>. (Глагол <em>visiter</em> используется только для городов и музеев: <em>visiter Bruxelles</em>!).</li>
                        <li><strong>Offrir des cadeaux</strong> — дарить подарки. Глагол 3-й группы <strong>offrir</strong> в настоящем времени спрягается <strong>точно как глагол 1-й группы (-ER)</strong>: <em>j'offre, tu offres, il/elle/on offre, nous offrons, vous offrez, ils offrent</em>!</li>
                        <li><strong>Un jour férié</strong> — официальный праздничный нерабочий день (магазины и учреждения в Бельгии и Франции 25 декабря закрыты).</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Франция vs Бельгия: « on déjeune ensemble »</div>
                <div class="callout-content">
                    <p>В видео из Франции говорится: <em>« on déjeune ensemble »</em> (мы обедаем вместе днём). Помните о бельгийском отличии 🇧🇪: во Франции <strong>déjeuner</strong> = обедать, а в Бельгии дневной обед часто называют <strong>dîner</strong> (тогда как <em>déjeuner</em> в Бельгии — это завтракать)!</p>
                </div>
            </div>

            <h3>2. 💌 Как поздравить с Рождеством и праздниками</h3>
            <div class="conjugation-grid">
                <div><strong>🎄 Joyeux Noël !</strong><br><em>Счастливого Рождества!</em></div>
                <div><strong>🥂 Bon réveillon !</strong><br><em>Хорошего Сочельника / праздничного вечера!</em></div>
                <div><strong>✨ Bonnes fêtes (de fin d'année) !</strong><br><em>Хороших праздников!</em></div>
                <div><strong>🎁 Ce cadeau est pour toi / vous !</strong><br><em>Этот подарок для тебя / для вас!</em></div>
            </div>
            {l4_cards_ru}
            """,
            "content_html_uk": f"""
            <h2>25 грудня — святковий вихідний день</h2>
            <p>Заключна частина відео присвячена самому дню Різдва — <strong>le 25 décembre</strong> — та головним святковим виразам.</p>

            <div class="example-box">
                <p><strong>« Le 25 décembre est un jour férié. En général, on rend visite à sa famille et on déjeune ensemble. On offre aussi des cadeaux. Joyeux Noël ! »</strong><br>
                <em>25 грудня — державний вихідний. Зазвичай провідують свою родину та обідають разом. Також дарують подарунки. Щасливого Різдва!</em></p>
            </div>

            <h3>1. 🔑 Три важливі конструкції з відео</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Говоримо правильно на рівні A1–A2</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Rendre visite à quelqu'un</strong> — провідувати когось, ходити в гості до людей: <em>On rend visite à sa famille</em>. (Дієслово <em>visiter</em> вживається лише для місць і музеїв: <em>visiter Bruxelles</em>!).</li>
                        <li><strong>Offrir des cadeaux</strong> — дарувати подарунки. Дієслово <strong>offrir</strong> у теперішньому часі відмінюється <strong>як дієслово 1-ї групи (-ER)</strong>: <em>j'offre, tu offres, il/elle/on offre, nous offrons, vous offrez, ils offrent</em>!</li>
                        <li><strong>Un jour férié</strong> — офіційний святковий вихідний день (більшість магазинів і установ 25 грудня зачинені).</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Франція vs Бельгія: « on déjeune ensemble »</div>
                <div class="callout-content">
                    <p>У французькому відео звучить: <em>« on déjeune ensemble »</em> (ми обідаємо разом). Пам'ятайте про бельгійську особливість 🇧🇪: у Франції <strong>déjeuner</strong> = обідати, тоді як у Бельгії денний обід називають <strong>dîner</strong> (а <em>déjeuner</em> — це снідати)!</p>
                </div>
            </div>

            <h3>2. 💌 Як привітати з Різдвом та святами</h3>
            <div class="conjugation-grid">
                <div><strong>🎄 Joyeux Noël !</strong><br><em>Щасливого Різдва!</em></div>
                <div><strong>🥂 Bon réveillon !</strong><br><em>Гарного Святвечора!</em></div>
                <div><strong>✨ Bonnes fêtes (de fin d'année) !</strong><br><em>Веселих свят!</em></div>
                <div><strong>🎁 Ce cadeau est pour toi / vous !</strong><br><em>Цей подарунок для тебе / для вас!</em></div>
            </div>
            {l4_cards_uk}
            """,
            "content_html_en": f"""
            <h2>December 25th — Public Holiday & Family Time</h2>
            <p>The final part of the video explains what happens on <strong>December 25th</strong> and how to wish people a Merry Christmas.</p>

            <div class="example-box">
                <p><strong>« Le 25 décembre est un jour férié. En général, on rend visite à sa famille et on déjeune ensemble. On offre aussi des cadeaux. Joyeux Noël ! »</strong><br>
                <em>December 25th is a public holiday. Usually, we visit our family and have lunch together. We also give presents. Merry Christmas!</em></p>
            </div>

            <h3>1. 🔑 Three Essential Expressions from the Video</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 A1–A2 Grammar & Vocabulary Highlights</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Rendre visite à quelqu'un</strong> — to visit a person: <em>On rend visite à sa famille</em>. (Never say <em>visiter sa famille</em>—<em>visiter</em> is only for places like museums or cities!).</li>
                        <li><strong>Offrir des cadeaux</strong> — to give/offer gifts. Even though <strong>offrir</strong> ends in <em>-ir</em>, it conjugates in the present tense just like regular <em>-er</em> verbs: <em>j'offre, tu offres, il/on offre, nous offrons, vous offrez, ils offrent</em>!</li>
                        <li><strong>Un jour férié</strong> — an official public/bank holiday.</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 France vs. Belgium: 'on déjeune ensemble'</div>
                <div class="callout-content">
                    <p>In the French video, Elisabeth says <em>« on déjeune ensemble »</em> (we have lunch together). Remember in Belgium 🇧🇪, midday lunch is called <strong>le dîner</strong> (<em>on dîne ensemble</em>), while <em>le déjeuner</em> is breakfast!</p>
                </div>
            </div>

            <h3>2. 💌 Holiday Wishes</h3>
            <div class="conjugation-grid">
                <div><strong>🎄 Joyeux Noël !</strong><br><em>Merry Christmas!</em></div>
                <div><strong>🥂 Bon réveillon !</strong><br><em>Enjoy your Christmas Eve dinner!</em></div>
                <div><strong>✨ Bonnes fêtes (de fin d'année) !</strong><br><em>Happy Holidays!</em></div>
                <div><strong>🎁 Ce cadeau est pour toi / vous !</strong><br><em>This gift is for you!</em></div>
            </div>
            {l4_cards_en}
            """,
            "content_html_fr": f"""
            <h2>Le 25 décembre et les vœux de Noël</h2>
            <div class="example-box">
                <p><strong>« Le 25 décembre est un jour férié. En général, on rend visite à sa famille et on déjeune ensemble. On offre aussi des cadeaux. Joyeux Noël ! »</strong></p>
            </div>

            <h3>1. 🔑 Expressions clés à retenir</h3>
            <div class="callout-box callout-rule">
                <div class="callout-title">📏 Bien parler français</div>
                <div class="callout-content">
                    <ul>
                        <li><strong>Rendre visite à quelqu'un :</strong> <em>On rend visite à sa famille / à ses amis</em> (on « visite » une ville ou un musée, mais on « rend visite » à une personne !).</li>
                        <li><strong>Offrir des cadeaux :</strong> au présent, le verbe <strong>offrir</strong> se conjugue comme un verbe en <em>-ER</em> : <em>j'offre, tu offres, il/elle/on offre, nous offrons, vous offrez, ils offrent</em>.</li>
                        <li><strong>Un jour férié :</strong> un jour de fête officielle où les écoles et la plupart des commerces sont fermés.</li>
                    </ul>
                </div>
            </div>

            <div class="callout-box callout-tip">
                <div class="callout-title">🇧🇪 Petit rappel franco-belge</div>
                <div class="callout-content">
                    <p>En France, <em>« on déjeune ensemble »</em> à midi. En Belgique 🇧🇪, le repas de midi s'appelle <strong>le dîner</strong> (<em>on dîne en famille</em>) !</p>
                </div>
            </div>

            <h3>2. 💌 Souhaiter de bonnes fêtes</h3>
            <div class="conjugation-grid">
                <div><strong>🎄 Joyeux Noël !</strong><br><em>Le souhait incontournable</em></div>
                <div><strong>🥂 Bon réveillon !</strong><br><em>Pour le soir du 24 (ou du 31) décembre</em></div>
                <div><strong>✨ Bonnes fêtes de fin d'année !</strong><br><em>Pour Noël et le Nouvel An</em></div>
                <div><strong>🎁 Ce cadeau est pour vous !</strong><br><em>En offrant un présent</em></div>
            </div>
            {l4_cards_fr}
            """,
            "questions": [
                {
                    "text_ru": "Что означает выражение « Le 25 décembre est un jour férié »?",
                    "text_uk": "Що означає вираз « Le 25 décembre est un jour férié »?",
                    "text_en": "What does 'Le 25 décembre est un jour férié' mean?",
                    "text_fr": "Que signifie « Le 25 décembre est un jour férié » ?",
                    "choices": [
                        ("25 декабря — официальный праздничный выходной", "25 грудня — офіційний святковий вихідний", "December 25th is an official public holiday", "C'est un jour de fête officiel où on ne travaille pas", True),
                        ("25 декабря — рабочий понедельник", "25 грудня — робочий понеділок", "December 25th is a regular working day", "C'est un jour de travail obligatoire", False),
                        ("25 декабря — первый день школы", "25 грудня — перший день навчання", "December 25th is the first day of school", "C'est le jour de la rentrée scolaire", False),
                        ("25 декабря — летний отпуск", "25 грудня — літня відпустка", "December 25th is summer vacation", "Ce sont les vacances d'été", False),
                    ],
                },
                {
                    "text_ru": "Как правильно сказать по-французски «навещать свою семью»?",
                    "text_uk": "Як правильно сказати французькою «провідувати свою родину»?",
                    "text_en": "How do you correctly say 'to visit one's family' in French?",
                    "text_fr": "Quelle est l'expression correcte pour dire qu'on va voir sa famille ?",
                    "choices": [
                        ("Rendre visite à sa famille", "Rendre visite à sa famille", "Rendre visite à sa famille", "Rendre visite à sa famille", True),
                        ("Visiter sa famille", "Visiter sa famille", "Visiter sa famille", "Visiter sa famille", False),
                        ("Regarder sa famille", "Regarder sa famille", "Regarder sa famille", "Regarder sa famille", False),
                        ("Habiter sa famille", "Habiter sa famille", "Habiter sa famille", "Habiter sa famille", False),
                    ],
                },
                {
                    "text_ru": "Как поздравить друзей по-французски: «Счастливого Рождества!»?",
                    "text_uk": "Як привітати друзів французькою: «Щасливого Різдва!»?",
                    "text_en": "How do you say 'Merry Christmas!' in French?",
                    "text_fr": "Que dit-on le 25 décembre pour souhaiter une bonne fête de Noël ?",
                    "choices": [
                        ("Joyeux Noël !", "Joyeux Noël !", "Joyeux Noël !", "Joyeux Noël !", True),
                        ("Joyeux anniversaire !", "Joyeux anniversaire !", "Joyeux anniversaire !", "Joyeux anniversaire !", False),
                        ("Bon voyage !", "Bon voyage !", "Bon voyage !", "Bon voyage !", False),
                        ("Bonne rentrée !", "Bonne rentrée !", "Bonne rentrée !", "Bonne rentrée !", False),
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
        print(f"  Lesson {'created' if l_created else 'updated'}: [{lesson.order}] {lesson.data_lesson_id}")

        # Replace quiz questions cleanly so re-running is idempotent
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
    seed_noel_section()
    print("Noël section seeded successfully!")
