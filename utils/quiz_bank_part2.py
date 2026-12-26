"""Curated 4-language (ru, uk, en, fr) quiz questions — Part 2 (Daily Life, Belgium & Culture)."""

QUIZ_BANK_PART2 = {
    'lesson-cafe': [
        (
            {'ru': 'Как попросить счёт в ресторане?', 'uk': 'Як попросити рахунок у ресторані?', 'en': 'How do you ask for the bill in a restaurant?', 'fr': 'Comment demande-t-on la note au restaurant ?'},
            [('L’addition, s’il vous plaît.', True), ('La carte, s’il vous plaît.', False), ('Le menu, s’il vous plaît.', False), ('La table, s’il vous plaît.', False)],
        ),
        (
            {'ru': 'Как попросить бесплатный графин воды из-под крана?', 'uk': 'Як попросити безкоштовний графин води з-під крана?', 'en': 'How do you ask for a carafe of tap water?', 'fr': 'Comment demande-t-on de l’eau du robinet au restaurant ?'},
            [('Une carafe d’eau, s’il vous plaît.', True), ('Un verre de vin, s’il vous plaît.', False), ('Une eau gazeuse, s’il vous plaît.', False), ('Un café allongé, s’il vous plaît.', False)],
        ),
        (
            {'ru': 'Что означает «le plat du jour»?', 'uk': 'Що означає «le plat du jour»?', 'en': 'What does “le plat du jour” mean?', 'fr': 'Qu’est-ce que « le plat du jour » ?'},
            [
                ({'ru': 'Блюдо дня', 'uk': 'Страва дня', 'en': 'Dish of the day', 'fr': 'Le plat spécial proposé ce jour-là'}, True),
                ({'ru': 'Десерт', 'uk': 'Десерт', 'en': 'Dessert', 'fr': 'Le dessert'}, False),
                ({'ru': 'Завтрак', 'uk': 'Сніданок', 'en': 'Breakfast', 'fr': 'Le petit-déjeuner'}, False),
                ({'ru': 'Чаевые', 'uk': 'Чайові', 'en': 'Tip', 'fr': 'Le pourboire'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Я вегетарианец / вегетарианка»?', 'uk': 'Як сказати «Я вегетаріанець / вегетаріанка»?', 'en': 'How do you say “I am vegetarian”?', 'fr': 'Comment dit-on « I am vegetarian » en français ?'},
            [('Je suis végétarien(ne).', True), ('J’ai végétarien(ne).', False), ('Je fais végétarien(ne).', False), ('Je mange végétarien(ne).', False)],
        ),
        (
            {'ru': 'Как сказать официанту «Было очень вкусно!»?', 'uk': 'Як сказати офіціанту «Було дуже смачно!»?', 'en': 'How do you tell the waiter “It was delicious!”?', 'fr': 'Comment complimenter le repas au restaurant ?'},
            [('C’était délicieux !', True), ('C’est fermé !', False), ('C’est loin !', False), ('C’est froid !', False)],
        ),
        (
            {'ru': 'Что подают на «l’entrée» во французском меню?', 'uk': 'Що подають на «l’entrée» у французькому меню?', 'en': 'What is “l’entrée” on a French menu?', 'fr': 'À quel moment du repas sert-on « l’entrée » ?'},
            [
                ({'ru': 'Закуска (первое блюдо)', 'uk': 'Закуска (перша страва)', 'en': 'Starter / appetizer', 'fr': 'Au début du repas, avant le plat principal'}, True),
                ({'ru': 'Основное блюдо', 'uk': 'Основна страва', 'en': 'Main course', 'fr': 'Le plat principal'}, False),
                ({'ru': 'Сладкий десерт', 'uk': 'Солодкий десерт', 'en': 'Sweet dessert', 'fr': 'À la fin du repas'}, False),
                ({'ru': 'Кофе после еды', 'uk': 'Кава після їжі', 'en': 'After-dinner coffee', 'fr': 'Le café après le dessert'}, False),
            ],
        ),
    ],
    'lesson-shopping': [
        (
            {'ru': 'Как спросить «Сколько это стоит?»', 'uk': 'Як запитати «Скільки це коштує?»', 'en': 'How do you ask “How much does it cost?”?', 'fr': 'Comment demande-t-on le prix d’un article ?'},
            [('Combien ça coûte ?', True), ('Où ça coûte ?', False), ('Qui ça coûte ?', False), ('Quand ça coûte ?', False)],
        ),
        (
            {'ru': 'Что означает слово «les soldes»?', 'uk': 'Що означає слово «les soldes»?', 'en': 'What does “les soldes” mean?', 'fr': 'Que signifie « les soldes » ?'},
            [
                ({'ru': 'Сезонные распродажи', 'uk': 'Сезонні розпродажі', 'en': 'Seasonal sales', 'fr': 'Période officielle de réductions en magasin'}, True),
                ({'ru': 'Примерочная', 'uk': 'Примірочна', 'en': 'Fitting room', 'fr': 'La cabine d’essayage'}, False),
                ({'ru': 'Кассовый чек', 'uk': 'Касовий чек', 'en': 'Receipt', 'fr': 'Le ticket de caisse'}, False),
                ({'ru': 'Витрина', 'uk': 'Вітрина', 'en': 'Shop window', 'fr': 'La vitrine'}, False),
            ],
        ),
        (
            {'ru': 'Как называется кассовый чек по-французски?', 'uk': 'Як називається касовий чек французькою?', 'en': 'What is a receipt called in French?', 'fr': 'Comment appelle-t-on le reçu remis à la caisse ?'},
            [('le ticket de caisse', True), ('la carte bancaire', False), ('le sac plastique', False), ('le panier', False)],
        ),
        (
            {'ru': 'Как сказать «Я просто смотрю, спасибо»?', 'uk': 'Як сказати «Я просто дивлюся, дякую»?', 'en': 'How do you say “I’m just looking, thank you”?', 'fr': 'Comment dit-on au vendeur qu’on regarde seulement ?'},
            [('Je regarde seulement, merci.', True), ('Je paie seulement, merci.', False), ('Je sors seulement, merci.', False), ('J’achète tout, merci.', False)],
        ),
        (
            {'ru': 'Как сказать «Я заплачу картой»?', 'uk': 'Як сказати «Я заплачу карткою»?', 'en': 'How do you say “I will pay by card”?', 'fr': 'Comment dit-on « I will pay by card » ?'},
            [('Je vais payer par carte.', True), ('Je vais payer en espèces.', False), ('Je vais payer sur carte.', False), ('Je vais payer avec chèque.', False)],
        ),
        (
            {'ru': 'Где находится «la cabine d’essayage»?', 'uk': 'Що таке «la cabine d’essayage»?', 'en': 'What is “la cabine d’essayage”?', 'fr': 'À quoi sert « la cabine d’essayage » ?'},
            [
                ({'ru': 'Примерочная', 'uk': 'Примірочна', 'en': 'Fitting room', 'fr': 'À essayer des vêtements'}, True),
                ({'ru': 'Касса', 'uk': 'Каса', 'en': 'Checkout counter', 'fr': 'À payer ses achats'}, False),
                ({'ru': 'Вход в магазин', 'uk': 'Вхід у магазин', 'en': 'Store entrance', 'fr': 'À entrer dans le magasin'}, False),
                ({'ru': 'Склад', 'uk': 'Склад', 'en': 'Storage room', 'fr': 'À ranger les cartons'}, False),
            ],
        ),
    ],
    'lesson-directions': [
        (
            {'ru': 'Что означает «Allez tout droit»?', 'uk': 'Що означає «Allez tout droit»?', 'en': 'What does “Allez tout droit” mean?', 'fr': 'Que signifie « Allez tout droit » ?'},
            [
                ({'ru': 'Идите прямо', 'uk': 'Ідіть прямо', 'en': 'Go straight ahead', 'fr': 'Continuez sans tourner'}, True),
                ({'ru': 'Поверните направо', 'uk': 'Поверніть праворуч', 'en': 'Turn right', 'fr': 'Tournez à droite'}, False),
                ({'ru': 'Поверните налево', 'uk': 'Поверніть ліворуч', 'en': 'Turn left', 'fr': 'Tournez à gauche'}, False),
                ({'ru': 'Вернитесь назад', 'uk': 'Поверніться назад', 'en': 'Go back', 'fr': 'Faites demi-tour'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Поверните налево»?', 'uk': 'Як сказати «Поверніть ліворуч»?', 'en': 'How do you say “Turn left”?', 'fr': 'Comment dit-on « Turn left » en français ?'},
            [('Tournez à gauche', True), ('Tournez à droite', False), ('Allez tout droit', False), ('Traversez le pont', False)],
        ),
        (
            {'ru': 'Как спросить «Где находится станция метро?»', 'uk': 'Як запитати «Де знаходиться станція метро?»', 'en': 'How do you ask “Where is the metro station?”?', 'fr': 'Comment demande-t-on où se trouve le métro ?'},
            [('Où est la station de métro ?', True), ('Quand est la station de métro ?', False), ('Combien est la station de métro ?', False), ('Qui est la station de métro ?', False)],
        ),
        (
            {'ru': 'Что означает «le carrefour»?', 'uk': 'Що означає «le carrefour»?', 'en': 'What does “le carrefour” mean?', 'fr': 'Qu’est-ce qu’un « carrefour » ?'},
            [
                ({'ru': 'Перекрёсток', 'uk': 'Перехрестя', 'en': 'Crossroads / intersection', 'fr': 'Un croisement de rues'}, True),
                ({'ru': 'Мост', 'uk': 'Міст', 'en': 'Bridge', 'fr': 'Un pont'}, False),
                ({'ru': 'Светофор', 'uk': 'Світлофор', 'en': 'Traffic light', 'fr': 'Un feu rouge'}, False),
                ({'ru': 'Площадь', 'uk': 'Площа', 'en': 'Square', 'fr': 'Une place'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Это далеко пешком?»', 'uk': 'Як сказати «Це далеко пішки?»', 'en': 'How do you ask “Is it far on foot?”?', 'fr': 'Comment demande-t-on si un lieu est loin à pied ?'},
            [('C’est loin à pied ?', True), ('C’est près en avion ?', False), ('C’est grand à pied ?', False), ('C’est cher à pied ?', False)],
        ),
        (
            {'ru': 'Что означает «Traversez la rue»?', 'uk': 'Що означає «Traversez la rue»?', 'en': 'What does “Traversez la rue” mean?', 'fr': 'Que signifie « Traversez la rue » ?'},
            [
                ({'ru': 'Перейдите улицу', 'uk': 'Перейдіть вулицю', 'en': 'Cross the street', 'fr': 'Passez de l’autre côté de la rue'}, True),
                ({'ru': 'Остановитесь на углу', 'uk': 'Зупиніться на розі', 'en': 'Stop at the corner', 'fr': 'Arrêtez-vous au coin'}, False),
                ({'ru': 'Спуститесь по лестнице', 'uk': 'Спустіться сходами', 'en': 'Go down the stairs', 'fr': 'Descendez l’escalier'}, False),
                ({'ru': 'Подождите автобус', 'uk': 'Почекайте автобус', 'en': 'Wait for the bus', 'fr': 'Attendez le bus'}, False),
            ],
        ),
    ],
    'lesson-transport': [
        (
            {'ru': 'Как сказать «билет туда и обратно»?', 'uk': 'Як сказати «квиток туди й назад»?', 'en': 'How do you say “round-trip ticket”?', 'fr': 'Comment appelle-t-on un billet pour partir et revenir ?'},
            [('un aller-retour', True), ('un aller simple', False), ('un abonnement', False), ('une correspondance', False)],
        ),
        (
            {'ru': 'Что означает слово «la correspondance» в транспорте?', 'uk': 'Що означає слово «la correspondance» у транспорті?', 'en': 'What does “la correspondance” mean in transit?', 'fr': 'Que signifie « une correspondance » dans les transports ?'},
            [
                ({'ru': 'Пересадка', 'uk': 'Пересадка', 'en': 'Transfer / connection', 'fr': 'Un changement de ligne ou de train'}, True),
                ({'ru': 'Задержка поезда', 'uk': 'Затримка потяга', 'en': 'Train delay', 'fr': 'Un retard'}, False),
                ({'ru': 'Платформа', 'uk': 'Платформа', 'en': 'Platform', 'fr': 'Un quai'}, False),
                ({'ru': 'Багаж', 'uk': 'Багаж', 'en': 'Luggage', 'fr': 'Les valises'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «платформа / перрон» на вокзале?', 'uk': 'Як французькою «платформа / перон» на вокзалі?', 'en': 'What is “platform” at a train station in French?', 'fr': 'Où attend-on le train à la gare ?'},
            [('le quai', True), ('le guichet', False), ('le wagon', False), ('le vol', False)],
        ),
        (
            {'ru': 'Какой предлог нужен с закрытым транспортом: «Je voyage ___ train»?', 'uk': 'Який прийменник потрібен із закритим транспортом: «Je voyage ___ train»?', 'en': 'Which preposition is used with “train”: “Je voyage ___ train”?', 'fr': 'Quelle préposition utilise-t-on devant « train » ?'},
            [('en train', True), ('à train', False), ('sur train', False), ('par train', False)],
        ),
    ],
    'lesson-movies': [
        (
            {'ru': 'Что означает «VOST» на афише кинотеатра в Бельгии?', 'uk': 'Що означає «VOST» на афіші кінотеатру в Бельгії?', 'en': 'What does “VOST” mean at a Belgian cinema?', 'fr': 'Que signifie « VOST » au cinéma ?'},
            [
                ({'ru': 'Оригинальная озвучка с субтитрами', 'uk': 'Оригінальна озвучка із субтитрами', 'en': 'Original version with subtitles', 'fr': 'Version originale sous-titrée'}, True),
                ({'ru': 'Дубляж на французский', 'uk': 'Дубляж французькою', 'en': 'French dubbing', 'fr': 'Version française doublée'}, False),
                ({'ru': 'Только для детей', 'uk': 'Тільки для дітей', 'en': 'Children only', 'fr': 'Séance jeunesse'}, False),
                ({'ru': 'Билет со скидкой', 'uk': 'Квиток зі знижкою', 'en': 'Discounted ticket', 'fr': 'Tarif réduit'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «режиссёр фильма»?', 'uk': 'Як французькою «режисер фільму»?', 'en': 'How do you say “film director” in French?', 'fr': 'Comment appelle-t-on la personne qui dirige un film ?'},
            [('le réalisateur', True), ('le spectateur', False), ('le billet', False), ('l’écran', False)],
        ),
        (
            {'ru': 'Как сказать «Мне очень понравился этот фильм»?', 'uk': 'Як сказати «Мені дуже сподобався цей фільм»?', 'en': 'How do you say “I really liked this movie”?', 'fr': 'Comment dit-on qu’on a beaucoup aimé un film ?'},
            [('J’ai adoré ce film !', True), ('Je suis adoré ce film !', False), ('J’ai détesté ce film !', False), ('Je fais ce film !', False)],
        ),
        (
            {'ru': 'Как по-французски «сеанс» в кинотеатре?', 'uk': 'Як французькою «сеанс» у кінотеатрі?', 'en': 'How do you say “screening / showtime” in French?', 'fr': 'Quel mot désigne l’horaire de projection d’un film ?'},
            [('la séance', True), ('la scène', False), ('la bande-annonce', False), ('la salle', False)],
        ),
        (
            {'ru': 'Что означает «la bande-annonce»?', 'uk': 'Що означає «la bande-annonce»?', 'en': 'What does “la bande-annonce” mean?', 'fr': 'Qu’est-ce que « la bande-annonce » ?'},
            [
                ({'ru': 'Трейлер фильма', 'uk': 'Трейлер фільму', 'en': 'Movie trailer', 'fr': 'Un court extrait pour présenter un film'}, True),
                ({'ru': 'Титры в конце', 'uk': 'Титри в кінці', 'en': 'End credits', 'fr': 'Le générique de fin'}, False),
                ({'ru': 'Саундтрек', 'uk': 'Саундтрек', 'en': 'Soundtrack', 'fr': 'La musique du film'}, False),
                ({'ru': 'Сценарий', 'uk': 'Сценарій', 'en': 'Screenplay', 'fr': 'Le scénario'}, False),
            ],
        ),
    ],
    'lesson-video': [
        (
            {'ru': 'Как сказать «включить субтитры» по-французски?', 'uk': 'Як сказати «увімкнути субтитри» французькою?', 'en': 'How do you say “turn on subtitles” in French?', 'fr': 'Comment dit-on « turn on subtitles » en français ?'},
            [('activer les sous-titres', True), ('couper le son', False), ('changer de chaîne', False), ('éteindre l’écran', False)],
        ),
        (
            {'ru': 'Что означает «écouter attentivement»?', 'uk': 'Що означає «écouter attentivement»?', 'en': 'What does “écouter attentivement” mean?', 'fr': 'Que signifie « écouter attentivement » ?'},
            [
                ({'ru': 'Слушать внимательно', 'uk': 'Слухати уважно', 'en': 'To listen carefully', 'fr': 'Prêter toute son attention à l’audio'}, True),
                ({'ru': 'Говорить быстро', 'uk': 'Говорити швидко', 'en': 'To speak quickly', 'fr': 'Parler très vite'}, False),
                ({'ru': 'Писать диктант', 'uk': 'Писати диктант', 'en': 'To write dictation', 'fr': 'Écrire sous la dictée'}, False),
                ({'ru': 'Смотреть без звука', 'uk': 'Дивитися без звуку', 'en': 'To watch muted', 'fr': 'Regarder sans le son'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «повторить фразу вслух»?', 'uk': 'Як сказати «повторити фразу вголос»?', 'en': 'How do you say “repeat the phrase aloud”?', 'fr': 'Comment dit-on « repeat the phrase aloud » ?'},
            [('répéter la phrase à voix haute', True), ('oublier la phrase', False), ('lire en silence', False), ('traduire mot à mot', False)],
        ),
        (
            {'ru': 'Что означает «la compréhension orale»?', 'uk': 'Що означає «la compréhension orale»?', 'en': 'What does “la compréhension orale” mean?', 'fr': 'Que désigne « la compréhension orale » ?'},
            [
                ({'ru': 'Понимание речи на слух (аудирование)', 'uk': 'Розуміння мови на слух (аудіювання)', 'en': 'Listening comprehension', 'fr': 'La capacité à comprendre le français parlé'}, True),
                ({'ru': 'Чтение текстов', 'uk': 'Читання текстів', 'en': 'Reading comprehension', 'fr': 'La compréhension écrite'}, False),
                ({'ru': 'Письменная речь', 'uk': 'Письмове мовлення', 'en': 'Writing', 'fr': 'La production écrite'}, False),
                ({'ru': 'Грамматика', 'uk': 'Граматика', 'en': 'Grammar', 'fr': 'Les règles de grammaire'}, False),
            ],
        ),
        (
            {'ru': 'Какая фраза поможет попросить говорить медленнее?', 'uk': 'Яка фраза допоможе попросити говорити повільніше?', 'en': 'Which phrase asks someone to speak more slowly?', 'fr': 'Quelle phrase demande de parler moins vite ?'},
            [('Pouvez-vous parler plus lentement ?', True), ('Pouvez-vous parler plus fort ?', False), ('Pouvez-vous écrire plus grand ?', False), ('Pouvez-vous partir plus tôt ?', False)],
        ),
    ],
    'lesson-be': [
        (
            {'ru': 'Что в Бельгии означает «déjeuner»?', 'uk': 'Що в Бельгії означає «déjeuner»?', 'en': 'What does “déjeuner” mean in Belgium?', 'fr': 'Que signifie « déjeuner » en Belgique ?'},
            [
                ({'ru': 'Завтрак (утром)', 'uk': 'Сніданок (вранці)', 'en': 'Breakfast', 'fr': 'Le repas du matin (petit-déjeuner en France)'}, True),
                ({'ru': 'Ужин', 'uk': 'Вечеря', 'en': 'Dinner', 'fr': 'Le repas du soir'}, False),
                ({'ru': 'Полдник', 'uk': 'Полуденок', 'en': 'Afternoon snack', 'fr': 'Le goûter'}, False),
                ({'ru': 'Аперитив', 'uk': 'Аперитив', 'en': 'Aperitif', 'fr': 'L’apéritif'}, False),
            ],
        ),
        (
            {'ru': 'Как в Бельгии называют «обед» (в полдень)?', 'uk': 'Як у Бельгії називають «обід» (опівдні)?', 'en': 'What is “lunch” (at noon) called in Belgium?', 'fr': 'Comment appelle-t-on le repas de midi en Belgique ?'},
            [('le dîner', True), ('le souper', False), ('le petit-déjeuner', False), ('le goûter', False)],
        ),
        (
            {'ru': 'Что в Бельгии означает слово «un GSM»?', 'uk': 'Що в Бельгії означає слово «un GSM»?', 'en': 'What does “un GSM” mean in Belgium?', 'fr': 'Qu’est-ce qu’un « GSM » en Belgique ?'},
            [
                ({'ru': 'Мобильный телефон', 'uk': 'Мобільний телефон', 'en': 'Mobile phone', 'fr': 'Un téléphone portable'}, True),
                ({'ru': 'Банковская карта', 'uk': 'Банківська картка', 'en': 'Bank card', 'fr': 'Une carte bancaire'}, False),
                ({'ru': 'Проездной на метро', 'uk': 'Проїзний на метро', 'en': 'Metro pass', 'fr': 'Une carte de transport'}, False),
                ({'ru': 'Почтовый ящик', 'uk': 'Поштова скринька', 'en': 'Mailbox', 'fr': 'Une boîte aux lettres'}, False),
            ],
        ),
        (
            {'ru': 'Что означает бельгицизм «s’il vous plaît» при передаче предмета в руки?', 'uk': 'Що означає бельгіцизм «s’il vous plaît» при передачі предмета в руки?', 'en': 'In Belgium, what does “s’il vous plaît” mean when handing something over?', 'fr': 'En Belgique, quand utilise-t-on aussi « s’il vous plaît » ?'},
            [
                ({'ru': '«Вот, пожалуйста» (вместо «voilà»)', 'uk': '«Ось, будь ласка» (замість «voilà»)', 'en': '“Here you go” (instead of “voilà”)', 'fr': 'En tendant un objet (à la place de « voilà »)'}, True),
                ({'ru': '«До свидания»', 'uk': '«До побачення»', 'en': '“Goodbye”', 'fr': 'Pour dire au revoir'}, False),
                ({'ru': '«Извините»', 'uk': '«Вибачте»', 'en': '“Excuse me”', 'fr': 'Pour s’excuser'}, False),
                ({'ru': '«Не за что»', 'uk': '«Нема за що»', 'en': '“You’re welcome”', 'fr': 'Pour répondre à merci'}, False),
            ],
        ),
        (
            {'ru': 'Как в Бельгии называют вечерний ужин?', 'uk': 'Як у Бельгії називають вечірню вечерю?', 'en': 'What is the evening meal (dinner) called in Belgium?', 'fr': 'Comment appelle-t-on le repas du soir en Belgique ?'},
            [('le souper', True), ('le déjeuner', False), ('le dîner', False), ('le quatre-heures', False)],
        ),
        (
            {'ru': 'Что в Бельгии означает «un kot»?', 'uk': 'Що в Бельгії означає «un kot»?', 'en': 'What does “un kot” mean in Belgium?', 'fr': 'Qu’est-ce qu’un « kot » en Belgique ?'},
            [
                ({'ru': 'Студенческая комната / общежитие', 'uk': 'Студентська кімната / гуртожиток', 'en': 'Student room / dorm', 'fr': 'Un logement étudiant'}, True),
                ({'ru': 'Пекарня', 'uk': 'Пекарня', 'en': 'Bakery', 'fr': 'Une boulangerie'}, False),
                ({'ru': 'Билет на поезд', 'uk': 'Квиток на потяг', 'en': 'Train ticket', 'fr': 'Un billet de train'}, False),
                ({'ru': 'Зонтик', 'uk': 'Парасолька', 'en': 'Umbrella', 'fr': 'Un parapluie'}, False),
            ],
        ),
    ],
    'lesson-friterie': [
        (
            {'ru': 'Как в Бельгии называется киоск с картошкой фри?', 'uk': 'Як у Бельгії називається кіоск із картоплею фрі?', 'en': 'What is a Belgian fries stand called?', 'fr': 'Comment appelle-t-on un kiosque à frites en Belgique ?'},
            [('une friterie / un fritkot', True), ('une boulangerie', False), ('une boucherie', False), ('une épicerie', False)],
        ),
        (
            {'ru': 'Что такое «une mitraillette» в бельгийской фритюрне?', 'uk': 'Що таке «une mitraillette» у бельгійській фритюрні?', 'en': 'What is “une mitraillette” at a Belgian friterie?', 'fr': 'Qu’est-ce qu’une « mitraillette » dans une friterie belge ?'},
            [
                ({'ru': 'Сэндвич в полбагета с мясом, фри и соусом', 'uk': 'Сендвіч у півбагета з м’ясом, фрі та соусом', 'en': 'Half-baguette sandwich with meat, fries, and sauce', 'fr': 'Une demi-baguette garnie de viande, frites et sauce'}, True),
                ({'ru': 'Сладкая вафля', 'uk': 'Солодка вафля', 'en': 'Sweet waffle', 'fr': 'Une gaufre sucrée'}, False),
                ({'ru': 'Вид пива', 'uk': 'Вид пива', 'en': 'A type of beer', 'fr': 'Une bière locale'}, False),
                ({'ru': 'Овощной салат', 'uk': 'Овочевий салат', 'en': 'Vegetable salad', 'fr': 'Une salade verte'}, False),
            ],
        ),
        (
            {'ru': 'Какой соус считается одним из самых культовых в Бельгии?', 'uk': 'Який соус вважається одним із найкультовіших у Бельгії?', 'en': 'Which sauce is an iconic Belgian friterie classic?', 'fr': 'Quelle sauce est un grand classique des friteries belges ?'},
            [('la sauce andalouse', True), ('la sauce soja', False), ('le pesto', False), ('le guacamole', False)],
        ),
        (
            {'ru': 'Как заказать «среднюю порцию фри с майонезом»?', 'uk': 'Як замовити «середню порцію фрі з майонезом»?', 'en': 'How do you order “a medium fries with mayonnaise”?', 'fr': 'Comment commande-t-on une moyenne portion de frites avec mayonnaise ?'},
            [('Une moyenne frite avec de la mayonnaise, s’il vous plaît.', True), ('Une moyenne frite sans sel.', False), ('Un café avec mayonnaise.', False), ('Une grande gaufre.', False)],
        ),
        (
            {'ru': 'Как спросить «На месте или с собой?»', 'uk': 'Як запитати «На місці чи з собою?»', 'en': 'How do you say “Eat in or take away?”?', 'fr': 'Que demande le serveur : « Sur place ou ___ ? »'},
            [('Sur place ou à emporter ?', True), ('Sur place ou à dormir ?', False), ('Ici ou demain ?', False), ('Chaud ou froid ?', False)],
        ),
    ],
    'lesson-commune': [
        (
            {'ru': 'Что такое «la commune» в Бельгии?', 'uk': 'Що таке «la commune» у Бельгії?', 'en': 'What is “la commune” in Belgium?', 'fr': 'Qu’est-ce que « la commune » en Belgique ?'},
            [
                ({'ru': 'Местная администрация / муниципалитет (мэрия)', 'uk': 'Місцева адміністрація / муніципалітет (мерія)', 'en': 'Local municipality / town hall', 'fr': 'L’administration communale (mairie)'}, True),
                ({'ru': 'Налоговая служба', 'uk': 'Податкова служба', 'en': 'Tax office', 'fr': 'Le service des impôts'}, False),
                ({'ru': 'Почтовое отделение', 'uk': 'Поштове відділення', 'en': 'Post office', 'fr': 'Le bureau de poste'}, False),
                ({'ru': 'Железнодорожный вокзал', 'uk': 'Залізничний вокзал', 'en': 'Train station', 'fr': 'La gare'}, False),
            ],
        ),
        (
            {'ru': 'Что означает «la domiciliation» в Бельгии?', 'uk': 'Що означає «la domiciliation» у Бельгії?', 'en': 'What does “la domiciliation” mean in Belgium?', 'fr': 'Que signifie « se domicilier » en Belgique ?'},
            [
                ({'ru': 'Регистрация по месту жительства', 'uk': 'Реєстрація за місцем проживання', 'en': 'Registering your home address', 'fr': 'Enregistrer son adresse officielle à la commune'}, True),
                ({'ru': 'Покупка мебели', 'uk': 'Купівля меблів', 'en': 'Buying furniture', 'fr': 'Acheter des meubles'}, False),
                ({'ru': 'Запись к врачу', 'uk': 'Запис до лікаря', 'en': 'Booking a doctor', 'fr': 'Prendre rendez-vous chez le médecin'}, False),
                ({'ru': 'Подача на визу', 'uk': 'Подача на візу', 'en': 'Applying for a visa', 'fr': 'Demander un visa'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Я хочу записаться на приём»?', 'uk': 'Як сказати «Я хочу записатися на прийом»?', 'en': 'How do you say “I would like to make an appointment”?', 'fr': 'Comment dit-on « to make an appointment » ?'},
            [('Je voudrais prendre rendez-vous.', True), ('Je voudrais faire un voyage.', False), ('Je voudrais acheter un billet.', False), ('Je voudrais ouvrir un compte.', False)],
        ),
        (
            {'ru': 'Что такое «le numéro national» (numéro de registre national)?', 'uk': 'Що таке «le numéro national»?', 'en': 'What is “le numéro national” in Belgium?', 'fr': 'Qu’est-ce que le « numéro de registre national » en Belgique ?'},
            [
                ({'ru': 'Персональный идентификационный номер жителя Бельгии', 'uk': 'Персональний ідентифікаційний номер жителя Бельгії', 'en': 'Personal national identification number in Belgium', 'fr': 'Numéro d’identification personnel unique en Belgique'}, True),
                ({'ru': 'Номер телефона экстренной службы', 'uk': 'Номер телефону екстреної служби', 'en': 'Emergency phone number', 'fr': 'Numéro d’urgence'}, False),
                ({'ru': 'Почтовый индекс', 'uk': 'Поштовий індекс', 'en': 'Postal code', 'fr': 'Le code postal'}, False),
                ({'ru': 'Номер квартиры', 'uk': 'Номер квартири', 'en': 'Apartment number', 'fr': 'Le numéro de boîte'}, False),
            ],
        ),
        (
            {'ru': 'Кто приходит проверить адрес после подачи на domiciliation?', 'uk': 'Хто приходить перевірити адресу після подачі на domiciliation?', 'en': 'Who visits to verify your address after domiciliation?', 'fr': 'Qui passe vérifier votre adresse après une demande de domiciliation ?'},
            [('l’agent de quartier (la police locale)', True), ('le facteur', False), ('le médecin', False), ('le banquier', False)],
        ),
        (
            {'ru': 'Как называется вид на жительство / карта резидента?', 'uk': 'Як називається посвідка на проживання / карта резидента?', 'en': 'What is a residence permit called in French?', 'fr': 'Comment appelle-t-on le document officiel de séjour ?'},
            [('le titre de séjour', True), ('le permis de conduire', False), ('la carte de fidélité', False), ('le contrat de travail', False)],
        ),
    ],
    'lesson-belgian-expressions': [
        (
            {'ru': 'Что означает бельгийское выражение «Avoir une brique dans le ventre»?', 'uk': 'Що означає бельгійський вираз «Avoir une brique dans le ventre»?', 'en': 'What does the Belgian expression “Avoir une brique dans le ventre” mean?', 'fr': 'Que signifie l’expression belge « Avoir une brique dans le ventre » ?'},
            [
                ({'ru': 'Мечтать построить или купить собственный дом', 'uk': 'Мріяти побудувати або купити власний будинок', 'en': 'To dream of building or owning your own house', 'fr': 'Rêver de construire ou d’acheter sa propre maison'}, True),
                ({'ru': 'Сильно переесть', 'uk': 'Сильно переїсти', 'en': 'To overeat', 'fr': 'Avoir trop mangé'}, False),
                ({'ru': 'Быть очень упрямым', 'uk': 'Бути дуже впертим', 'en': 'To be very stubborn', 'fr': 'Être très têtu'}, False),
                ({'ru': 'Много работать', 'uk': 'Багато працювати', 'en': 'To work hard', 'fr': 'Travailler dur'}, False),
            ],
        ),
        (
            {'ru': 'Что означает слово «dracher» (il drache) в Бельгии?', 'uk': 'Що означає слово «dracher» (il drache) у Бельгії?', 'en': 'What does “il drache” mean in Belgium?', 'fr': 'Que signifie « il drache » en Belgique ?'},
            [
                ({'ru': 'Льёт сильный проливной дождь', 'uk': 'Ллє сильна злива', 'en': 'It is pouring with rain', 'fr': 'Il pleut très fort (à verse)'}, True),
                ({'ru': 'Идёт снег', 'uk': 'Йде сніг', 'en': 'It is snowing', 'fr': 'Il neige'}, False),
                ({'ru': 'Очень жарко', 'uk': 'Дуже спекотно', 'en': 'It is very hot', 'fr': 'Il fait très chaud'}, False),
                ({'ru': 'Сильный ветер', 'uk': 'Сильний вітер', 'en': 'Strong wind', 'fr': 'Il y a beaucoup de vent'}, False),
            ],
        ),
        (
            {'ru': 'Что в Бельгии означает «s’il te plaît / une fois» в разговорной речи?', 'uk': 'Що в Бельгії означає «une fois» у розмовній мові?', 'en': 'In Belgian French, what is “une fois” often used for?', 'fr': 'En français de Belgique, à quoi sert souvent « une fois » ?'},
            [
                ({'ru': 'Смягчает просьбу («скажи-ка», «посмотри-ка»)', 'uk': 'Пом’якшує прохання («скажи-но», «подивися»)', 'en': 'Softens a request or suggestion', 'fr': 'Adoucir une demande ou une invitation (ex: « viens une fois »)'}, True),
                ({'ru': 'Означает «ровно один раз» всегда', 'uk': 'Означає «рівно один раз» завжди', 'en': 'Always means strictly once', 'fr': 'Signifie toujours strictement 1 fois'}, False),
                ({'ru': 'Означает «никогда»', 'uk': 'Означає «ніколи»', 'en': 'Means “never”', 'fr': 'Signifie « jamais »'}, False),
                ({'ru': 'Означает «до свидания»', 'uk': 'Означає «до побачення»', 'en': 'Means “goodbye”', 'fr': 'Signifie « au revoir »'}, False),
            ],
        ),
        (
            {'ru': 'Что означает бельгийское «être à l’aise / ça va aller»?', 'uk': 'Що означає бельгійське «ça va aller»?', 'en': 'What does “ça va aller” mean?', 'fr': 'Que signifie « ça va aller » ?'},
            [
                ({'ru': 'Всё будет хорошо / всё получится', 'uk': 'Усе буде добре / усе вийде', 'en': 'It will be fine / it will work out', 'fr': 'Tout va bien se passer'}, True),
                ({'ru': 'Я ухожу домой', 'uk': 'Я йду додому', 'en': 'I am going home', 'fr': 'Je rentre chez moi'}, False),
                ({'ru': 'Ничего не работает', 'uk': 'Нічого не працює', 'en': 'Nothing works', 'fr': 'Rien ne fonctionne'}, False),
                ({'ru': 'Слишком поздно', 'uk': 'Занадто пізно', 'en': 'Too late', 'fr': 'Il est trop tard'}, False),
            ],
        ),
        (
            {'ru': 'Что в Бельгии называют «un pistolet» на завтрак?', 'uk': 'Що в Бельгії називають «un pistolet» на сніданок?', 'en': 'What is “un pistolet” at a Belgian breakfast?', 'fr': 'Qu’est-ce qu’un « pistolet » au petit-déjeuner en Belgique ?'},
            [
                ({'ru': 'Круглая хрустящая булочка', 'uk': 'Кругла хрустка булочка', 'en': 'A small crusty round bread roll', 'fr': 'Un petit pain rond et croustillant'}, True),
                ({'ru': 'Чашка эспрессо', 'uk': 'Чашка еспресо', 'en': 'A cup of espresso', 'fr': 'Une tasse d’expresso'}, False),
                ({'ru': 'Бутерброд с рыбой', 'uk': 'Бутерброд із рибою', 'en': 'Fish sandwich', 'fr': 'Un sandwich au poisson'}, False),
                ({'ru': 'Сырная тарелка', 'uk': 'Сирна тарілка', 'en': 'Cheese plate', 'fr': 'Une assiette de fromage'}, False),
            ],
        ),
        (
            {'ru': 'Что означает «savoir» в бельгийской фразе «Tu sais m’aider ?»?', 'uk': 'Що означає «savoir» у бельгійській фразі «Tu sais m’aider ?»?', 'en': 'In Belgian French, what does “Tu sais m’aider ?” mean?', 'fr': 'En Belgique, que signifie « Tu sais m’aider ? » ?'},
            [
                ({'ru': '«Ты можешь мне помочь?» (вместо pouvoir)', 'uk': '«Ти можеш мені допомогти?» (замість pouvoir)', 'en': '“Can you help me?” (instead of pouvoir)', 'fr': '« Peux-tu m’aider ? » (à la place de pouvoir)'}, True),
                ({'ru': '«Ты знаешь моё имя?»', 'uk': '«Ти знаєш моє ім’я?»', 'en': '“Do you know my name?”', 'fr': '« Connais-tu mon nom ? »'}, False),
                ({'ru': '«Ты хочешь уйти?»', 'uk': '«Ти хочеш піти?»', 'en': '“Do you want to leave?”', 'fr': '« Veux-tu partir ? »'}, False),
                ({'ru': '«Ты должен заплатить»', 'uk': '«Ти маєш заплатити»', 'en': '“You must pay”', 'fr': '« Tu dois payer »'}, False),
            ],
        ),
    ],
    'lesson-transport-be': [
        (
            {'ru': 'Как называется общественный транспорт Брюсселя (метро, трамваи, автобусы)?', 'uk': 'Як називається громадський транспорт Брюсселя (метро, трамваї, автобуси)?', 'en': 'What is Brussels’ public transport operator called?', 'fr': 'Comment s’appelle la société des transports en commun de Bruxelles ?'},
            [('STIB / MIVB', True), ('RATP', False), ('SNCF', False), ('Eurostar', False)],
        ),
        (
            {'ru': 'Как называется национальная железная дорога Бельгии?', 'uk': 'Як називається національна залізниця Бельгії?', 'en': 'What is Belgium’s national railway company called?', 'fr': 'Comment s’appelle la société nationale des chemins de fer belges ?'},
            [('SNCB / NMBS', True), ('STIB', False), ('TEC', False), ('De Lijn', False)],
        ),
        (
            {'ru': 'Что такое карта «MOBIB» в Бельгии?', 'uk': 'Що таке картка «MOBIB» у Бельгії?', 'en': 'What is a “MOBIB” card in Belgium?', 'fr': 'Qu’est-ce que la carte « MOBIB » en Belgique ?'},
            [
                ({'ru': 'Электронный проездной для транспорта (STIB, SNCB, TEC, De Lijn)', 'uk': 'Електронний проїзний для транспорту (STIB, SNCB, TEC, De Lijn)', 'en': 'Smart travel card for Belgian public transit', 'fr': 'Carte de transport électronique rechargeable'}, True),
                ({'ru': 'Медицинская страховка', 'uk': 'Медичне страхування', 'en': 'Health insurance card', 'fr': 'Carte de mutuelle'}, False),
                ({'ru': 'Банковская карта', 'uk': 'Банківська картка', 'en': 'Bank debit card', 'fr': 'Carte bancaire'}, False),
                ({'ru': 'Читательский билет', 'uk': 'Читацький квиток', 'en': 'Library card', 'fr': 'Carte de bibliothèque'}, False),
            ],
        ),
        (
            {'ru': 'Что нужно обязательно сделать при входе в автобус/трамвай STIB?', 'uk': 'Що потрібно обов’язково зробити при вході в автобус/трамвай STIB?', 'en': 'What must you do when boarding a STIB bus or tram?', 'fr': 'Que faut-il faire obligatoirement en montant dans un bus ou tram STIB ?'},
            [('Valider sa carte MOBIB ou sa carte bancaire', True), ('Montrer son passeport', False), ('Acheter un timbre', False), ('Rester près du chauffeur', False)],
        ),
        (
            {'ru': 'Какой оператор обслуживает автобусы и трамваи в Валлонии?', 'uk': 'Який оператор обслуговує автобуси й трамваї у Валлонії?', 'en': 'Which operator runs buses in Wallonia?', 'fr': 'Quel opérateur gère les bus en Wallonie ?'},
            [('TEC', True), ('De Lijn', False), ('STIB', False), ('SNCF', False)],
        ),
        (
            {'ru': 'Какой оператор обслуживает автобусы и трамваи во Фландрии?', 'uk': 'Який оператор обслуговує автобуси й трамваї у Фландрії?', 'en': 'Which operator runs buses and trams in Flanders?', 'fr': 'Quel opérateur gère les bus et trams en Flandre ?'},
            [('De Lijn', True), ('TEC', False), ('STIB', False), ('RATP', False)],
        ),
    ],
    'lesson-supermarket-be': [
        (
            {'ru': 'Какая платёжная система является самой популярной в бельгийских магазинах?', 'uk': 'Яка платіжна система є найпопулярнішою в бельгійських магазинах?', 'en': 'Which debit payment network is most widely used in Belgium?', 'fr': 'Quel système de paiement par carte est le plus utilisé en Belgique ?'},
            [('Bancontact', True), ('Amex', False), ('Chèque', False), ('PayPal', False)],
        ),
        (
            {'ru': 'Как называется тележка в супермаркете по-французски?', 'uk': 'Як називається візок у супермаркеті французькою?', 'en': 'What is a shopping cart called in French?', 'fr': 'Comment appelle-t-on le chariot de supermarché ?'},
            [('un caddie / un chariot', True), ('un rayon', False), ('une caisse', False), ('un ticket', False)],
        ),
        (
            {'ru': 'Что означает вопрос кассира «Vous avez la carte du magasin ?»?', 'uk': 'Що означає питання касира «Vous avez la carte du magasin ?»?', 'en': 'What does “Vous avez la carte du magasin ?” mean?', 'fr': 'Que demande le caissier avec « Vous avez la carte du magasin ? » ?'},
            [
                ({'ru': 'У вас есть карта лояльности магазина?', 'uk': 'У вас є картка лояльності магазину?', 'en': 'Do you have the store loyalty card?', 'fr': 'Avez-vous la carte de fidélité ?'}, True),
                ({'ru': 'Вы платите наличными?', 'uk': 'Ви платите готівкою?', 'en': 'Are you paying in cash?', 'fr': 'Payez-vous en espèces ?'}, False),
                ({'ru': 'Вам нужен пакет?', 'uk': 'Вам потрібен пакет?', 'en': 'Do you need a bag?', 'fr': 'Voulez-vous un sac ?'}, False),
                ({'ru': 'Вам нужен чек?', 'uk': 'Вам потрібен чек?', 'en': 'Do you want the receipt?', 'fr': 'Voulez-vous le ticket ?'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Без контакта» (бесконтактная оплата)?', 'uk': 'Як сказати «Безконтактно» (оплата карткою)?', 'en': 'How do you say “contactless payment” in French?', 'fr': 'Comment appelle-t-on le paiement en approchant la carte ?'},
            [('sans contact', True), ('en espèces', False), ('par virement', False), ('en promotion', False)],
        ),
        (
            {'ru': 'Что такое «le rayon boulangerie» в супермаркете?', 'uk': 'Що таке «le rayon boulangerie» у супермаркеті?', 'en': 'What is “le rayon boulangerie” in a supermarket?', 'fr': 'Qu’est-ce que « le rayon boulangerie » ?'},
            [
                ({'ru': 'Отдел выпечки и хлеба', 'uk': 'Відділ випічки та хліба', 'en': 'Bakery aisle / section', 'fr': 'Le secteur du pain et des viennoiseries'}, True),
                ({'ru': 'Касса самообслуживания', 'uk': 'Каса самообслуговування', 'en': 'Self-checkout', 'fr': 'La caisse automatique'}, False),
                ({'ru': 'Парковка', 'uk': 'Парковка', 'en': 'Parking lot', 'fr': 'Le parking'}, False),
                ({'ru': 'Отдел бытовой химии', 'uk': 'Відділ побутової хімії', 'en': 'Cleaning supplies aisle', 'fr': 'Le rayon entretien'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Мне нужен многоразовый пакет»?', 'uk': 'Як сказати «Мені потрібен багаторазовий пакет»?', 'en': 'How do you ask for a reusable bag?', 'fr': 'Comment demande-t-on un sac réutilisable à la caisse ?'},
            [('Je voudrais un sac réutilisable, s’il vous plaît.', True), ('Je voudrais un ticket de caisse.', False), ('Je voudrais un caddie.', False), ('Je voudrais une réduction.', False)],
        ),
    ],
    'lesson-doctor-be': [
        (
            {'ru': 'Что такое «la mutuelle» в Бельгии?', 'uk': 'Що таке «la mutuelle» у Бельгії?', 'en': 'What is “la mutuelle” in Belgium?', 'fr': 'Qu’est-ce que « la mutuelle » en Belgique ?'},
            [
                ({'ru': 'Обязательная медицинская страховая касса (возмещает расходы)', 'uk': 'Обов’язкова медична страхова каса (відшкодовує витрати)', 'en': 'Health insurance fund that reimburses medical costs', 'fr': 'L’organisme d’assurance maladie qui rembourse les soins'}, True),
                ({'ru': 'Ночная аптека', 'uk': 'Нічна аптека', 'en': 'Night pharmacy', 'fr': 'La pharmacie de garde'}, False),
                ({'ru': 'Больница скорой помощи', 'uk': 'Лікарня швидкої допомоги', 'en': 'Emergency hospital', 'fr': 'Les urgences'}, False),
                ({'ru': 'Рецепт на лекарства', 'uk': 'Рецепт на ліки', 'en': 'Prescription', 'fr': 'L’ordonnance'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «рецепт от врача»?', 'uk': 'Як французькою «рецепт від лікаря»?', 'en': 'What is a doctor’s prescription called in French?', 'fr': 'Comment appelle-t-on le document du médecin pour la pharmacie ?'},
            [('une ordonnance', True), ('une vignette', False), ('un certificat', False), ('un pansement', False)],
        ),
        (
            {'ru': 'Как сказать «У меня болит голова»?', 'uk': 'Як сказати «У мене болить голова»?', 'en': 'How do you say “I have a headache”?', 'fr': 'Comment dit-on « I have a headache » ?'},
            [('J’ai mal à la tête.', True), ('Je suis mal à la tête.', False), ('J’ai mal dans la tête.', False), ('Je fais mal à la tête.', False)],
        ),
        (
            {'ru': 'Что такое «une pharmacie de garde»?', 'uk': 'Що таке «une pharmacie de garde»?', 'en': 'What is “une pharmacie de garde”?', 'fr': 'Qu’est-ce qu’une « pharmacie de garde » ?'},
            [
                ({'ru': 'Дежурная аптека (ночью и в выходные)', 'uk': 'Чергова аптека (вночі та у вихідні)', 'en': 'On-duty pharmacy (nights & weekends)', 'fr': 'Une pharmacie ouverte la nuit, le week-end ou les jours fériés'}, True),
                ({'ru': 'Ветеринарная клиника', 'uk': 'Ветеринарна клініка', 'en': 'Vet clinic', 'fr': 'Une clinique vétérinaire'}, False),
                ({'ru': 'Оптика', 'uk': 'Оптика', 'en': 'Optician', 'fr': 'Un opticien'}, False),
                ({'ru': 'Стоматология', 'uk': 'Стоматологія', 'en': 'Dental clinic', 'fr': 'Un cabinet dentaire'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «терапевт / семейный врач»?', 'uk': 'Як французькою «терапевт / сімейний лікар»?', 'en': 'What is a general practitioner (GP) called in French?', 'fr': 'Comment appelle-t-on le médecin de famille ?'},
            [('le médecin généraliste', True), ('le pharmacien', False), ('le dentiste', False), ('l’infirmier', False)],
        ),
        (
            {'ru': 'Как называется больничный лист для работодателя?', 'uk': 'Як називається лікарняний лист для роботодавця?', 'en': 'What is a sick-leave medical certificate called?', 'fr': 'Quel document remet-on à l’employeur en cas de maladie ?'},
            [('un certificat médical', True), ('une ordonnance', False), ('une facture', False), ('un billet', False)],
        ),
    ],
    'lesson-work-be': [
        (
            {'ru': 'Как называется служба занятости в Брюсселе?', 'uk': 'Як називається служба зайнятості в Брюсселі?', 'en': 'What is the public employment service in Brussels called?', 'fr': 'Comment s’appelle le service public de l’emploi à Bruxelles ?'},
            [('Actiris', True), ('Forem', False), ('VDAB', False), ('Pôle Emploi', False)],
        ),
        (
            {'ru': 'Как называется служба занятости в Валлонии?', 'uk': 'Як називається служба зайнятості у Валлонії?', 'en': 'What is the employment service in Wallonia called?', 'fr': 'Comment s’appelle le service de l’emploi en Wallonie ?'},
            [('Le Forem', True), ('Actiris', False), ('STIB', False), ('Bpost', False)],
        ),
        (
            {'ru': 'Что означает аббревиатура «CDI»?', 'uk': 'Що означає абревіатура «CDI»?', 'en': 'What does “CDI” stand for?', 'fr': 'Que signifie « CDI » ?'},
            [
                ({'ru': 'Бессрочный трудовой контракт', 'uk': 'Безстроковий трудовий контракт', 'en': 'Permanent employment contract', 'fr': 'Contrat à durée indéterminée'}, True),
                ({'ru': 'Временный контракт', 'uk': 'Тимчасовий контракт', 'en': 'Fixed-term contract', 'fr': 'Contrat à durée déterminée'}, False),
                ({'ru': 'Стажировка', 'uk': 'Стажування', 'en': 'Internship', 'fr': 'Un stage'}, False),
                ({'ru': 'Неполная занятость', 'uk': 'Неповна зайнятість', 'en': 'Part-time work', 'fr': 'Temps partiel'}, False),
            ],
        ),
        (
            {'ru': 'Что такое «les chèques-repas» в Бельгии?', 'uk': 'Що таке «les chèques-repas» у Бельгії?', 'en': 'What are “chèques-repas” in Belgium?', 'fr': 'Qu’est-ce que les « chèques-repas » en Belgique ?'},
            [
                ({'ru': 'Карта/талоны на питание от работодателя', 'uk': 'Картка/талони на харчування від роботодавця', 'en': 'Meal vouchers / card provided by employer', 'fr': 'Avantage salarial pour acheter de la nourriture'}, True),
                ({'ru': 'Проездной на поезд', 'uk': 'Проїзний на потяг', 'en': 'Train pass', 'fr': 'Abonnement SNCB'}, False),
                ({'ru': 'Оплачиваемый отпуск', 'uk': 'Оплачувана відпустка', 'en': 'Paid vacation', 'fr': 'Congés payés'}, False),
                ({'ru': 'Пособие по безработице', 'uk': 'Допомога з безробіття', 'en': 'Unemployment benefit', 'fr': 'Allocations de chômage'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «собеседование при приёме на работу»?', 'uk': 'Як французькою «співбесіда при прийомі на роботу»?', 'en': 'How do you say “job interview” in French?', 'fr': 'Comment appelle-t-on la rencontre avec un recruteur ?'},
            [('un entretien d’embauche', True), ('une lettre de motivation', False), ('une fiche de paie', False), ('un préavis', False)],
        ),
        (
            {'ru': 'Что означает «un CDD»?', 'uk': 'Що означає «un CDD»?', 'en': 'What does “un CDD” mean?', 'fr': 'Que signifie « CDD » ?'},
            [
                ({'ru': 'Срочный трудовой договор (на определённый срок)', 'uk': 'Строковий трудовий договір (на певний термін)', 'en': 'Fixed-term contract', 'fr': 'Contrat à durée déterminée'}, True),
                ({'ru': 'Бессрочный договор', 'uk': 'Безстроковий договір', 'en': 'Permanent contract', 'fr': 'Contrat à durée indéterminée'}, False),
                ({'ru': 'Индивидуальный предприниматель', 'uk': 'Підприємець', 'en': 'Self-employed', 'fr': 'Travailleur indépendant'}, False),
                ({'ru': 'Больничный', 'uk': 'Лікарняний', 'en': 'Sick leave', 'fr': 'Congé maladie'}, False),
            ],
        ),
    ],
    'lesson-recycling-be': [
        (
            {'ru': 'Какого цвета мешок в Брюсселе для пластиковых бутылок, металла и тетрапаков (PMC)?', 'uk': 'Якого кольору мішок у Брюсселі для пластику, металу та тетрапаків (PMC)?', 'en': 'What color is the PMC bag (plastic bottles, metal, cartons) in Belgium?', 'fr': 'De quelle couleur est le sac PMC en Belgique ?'},
            [('Le sac bleu', True), ('Le sac jaune', False), ('Le sac blanc', False), ('Le sac vert', False)],
        ),
        (
            {'ru': 'Какого цвета мешок в Брюсселе для бумаги и картона?', 'uk': 'Якого кольору мішок у Брюсселі для паперу та картону?', 'en': 'What color is the bag for paper and cardboard in Brussels?', 'fr': 'De quelle couleur est le sac pour le papier et le carton à Bruxelles ?'},
            [('Le sac jaune', True), ('Le sac bleu', False), ('Le sac orange', False), ('Le sac blanc', False)],
        ),
        (
            {'ru': 'Для чего предназначен оранжевый мешок (sac orange) в Брюсселе?', 'uk': 'Для чого призначений помаранчевий мішок (sac orange) у Брюсселі?', 'en': 'What is the orange bag (sac orange) used for in Brussels?', 'fr': 'À quoi sert le sac orange à Bruxelles ?'},
            [
                ({'ru': 'Пищевые / органические отходы', 'uk': 'Харчові / органічні відходи', 'en': 'Food / organic waste', 'fr': 'Les déchets alimentaires'}, True),
                ({'ru': 'Стеклянные бутылки', 'uk': 'Скляні пляшки', 'en': 'Glass bottles', 'fr': 'Les bouteilles en verre'}, False),
                ({'ru': 'Батарейки и электроника', 'uk': 'Батарейки та електроніка', 'en': 'Batteries and electronics', 'fr': 'Les piles et appareils'}, False),
                ({'ru': 'Одежда', 'uk': 'Одяг', 'en': 'Clothes', 'fr': 'Les vêtements'}, False),
            ],
        ),
        (
            {'ru': 'Куда в Бельгии нужно выбрасывать стеклянные бутылки и банки?', 'uk': 'Куди в Бельгії потрібно викидати скляні пляшки та банки?', 'en': 'Where should glass bottles and jars be disposed of in Belgium?', 'fr': 'Où jette-t-on les bouteilles et bocaux en verre en Belgique ?'},
            [('Dans les bulles à verre', True), ('Dans le sac blanc', False), ('Dans le sac bleu', False), ('Dans le sac jaune', False)],
        ),
        (
            {'ru': 'Как по-французски «сортировать мусор»?', 'uk': 'Як французькою «сортувати сміття»?', 'en': 'How do you say “to sort waste” in French?', 'fr': 'Quel verbe signifie séparer les déchets par catégorie ?'},
            [('trier les déchets', True), ('jeter par terre', False), ('nettoyer la rue', False), ('acheter un sac', False)],
        ),
        (
            {'ru': 'Как называется пункт приёма крупногабаритного мусора в Бельгии?', 'uk': 'Як називається пункт прийому великогабаритного сміття в Бельгії?', 'en': 'What is a recycling center called in Belgium?', 'fr': 'Comment appelle-t-on le centre où déposer les encombrants ?'},
            [('le recyparc / la déchèterie', True), ('la commune', False), ('le supermarché', False), ('la poste', False)],
        ),
    ],
    'lesson-rent-housing-be': [
        (
            {'ru': 'Как по-французски называется договор аренды жилья?', 'uk': 'Як французькою називається договір оренди житла?', 'en': 'What is a rental lease contract called in French?', 'fr': 'Comment appelle-t-on le contrat de location ?'},
            [('le bail', True), ('le loyer', False), ('le reçu', False), ('le devis', False)],
        ),
        (
            {'ru': 'Что такое «l’état des lieux» при въезде в квартиру?', 'uk': 'Що таке «l’état des lieux» при в’їзді в квартиру?', 'en': 'What is “l’état des lieux” when moving in?', 'fr': 'Qu’est-ce que « l’état des lieux » ?'},
            [
                ({'ru': 'Подробная опись состояния квартиры', 'uk': 'Детальний опис стану квартири', 'en': 'Detailed inventory / inspection report of the apartment', 'fr': 'Le constat détaillé de l’état du logement à l’entrée et à la sortie'}, True),
                ({'ru': 'Счёт за электричество', 'uk': 'Рахунок за електрику', 'en': 'Electricity bill', 'fr': 'La facture d’électricité'}, False),
                ({'ru': 'Ключи от почтового ящика', 'uk': 'Ключі від поштової скриньки', 'en': 'Mailbox keys', 'fr': 'Les clés de la boîte aux lettres'}, False),
                ({'ru': 'Объявление об аренде', 'uk': 'Оголошення про оренду', 'en': 'Rental listing', 'fr': 'Une annonce immobilière'}, False),
            ],
        ),
        (
            {'ru': 'Что означает «la garantie locative»?', 'uk': 'Що означає «la garantie locative»?', 'en': 'What does “la garantie locative” mean?', 'fr': 'Qu’est-ce que « la garantie locative » ?'},
            [
                ({'ru': 'Арендный залог (обычно 2 месяца на блокированном счёте)', 'uk': 'Орендна застава (зазвичай 2 місяці на заблокованому рахунку)', 'en': 'Security deposit (usually 2 months on a blocked account)', 'fr': 'La caution déposée sur un compte bloqué'}, True),
                ({'ru': 'Ежемесячные коммунальные платежи', 'uk': 'Щомісячні комунальні платежі', 'en': 'Monthly utilities', 'fr': 'Les charges mensuelles'}, False),
                ({'ru': 'Страховка автомобиля', 'uk': 'Страховка автомобіля', 'en': 'Car insurance', 'fr': 'L’assurance auto'}, False),
                ({'ru': 'Комиссия риелтора', 'uk': 'Комісія рієлтора', 'en': 'Agent fee', 'fr': 'Les frais d’agence'}, False),
            ],
        ),
        (
            {'ru': 'Кто такой «le locataire»?', 'uk': 'Хто такий «le locataire»?', 'en': 'Who is “le locataire”?', 'fr': 'Qui est « le locataire » ?'},
            [
                ({'ru': 'Арендатор (съёмщик)', 'uk': 'Орендар', 'en': 'Tenant', 'fr': 'La personne qui loue le logement'}, True),
                ({'ru': 'Владелец жилья', 'uk': 'Власник житла', 'en': 'Landlord / owner', 'fr': 'Le propriétaire'}, False),
                ({'ru': 'Сосед', 'uk': 'Сусід', 'en': 'Neighbor', 'fr': 'Le voisin'}, False),
                ({'ru': 'Консьерж', 'uk': 'Консьєрж', 'en': 'Concierge', 'fr': 'Le concierge'}, False),
            ],
        ),
        (
            {'ru': 'Что входит в «les charges»?', 'uk': 'Що входить у «les charges»?', 'en': 'What are “les charges” in a rental?', 'fr': 'Que désigne le mot « les charges » ?'},
            [
                ({'ru': 'Коммунальные расходы (вода, отопление, уборка подъезда)', 'uk': 'Комунальні витрати (вода, опалення, прибирання під’їзду)', 'en': 'Utility & building maintenance fees', 'fr': 'Les frais communs et consommations (eau, chauffage, entretien)'}, True),
                ({'ru': 'Мебель в квартире', 'uk': 'Меблі в квартирі', 'en': 'Furniture', 'fr': 'Les meubles'}, False),
                ({'ru': 'Налог на авто', 'uk': 'Податок на авто', 'en': 'Car tax', 'fr': 'La taxe auto'}, False),
                ({'ru': 'Интернет-подписка', 'uk': 'Інтернет-підписка', 'en': 'Internet subscription', 'fr': 'L’abonnement internet'}, False),
            ],
        ),
        (
            {'ru': 'Как называется уведомление о расторжении аренды заранее?', 'uk': 'Як називається завчасне повідомлення про розірвання оренди?', 'en': 'What is the advance notice to end a lease called?', 'fr': 'Comment appelle-t-on le délai d’avertissement avant de quitter un logement ?'},
            [('le préavis', True), ('le bail', False), ('le loyer', False), ('l’acompte', False)],
        ),
    ],
    'lesson-banking-be': [
        (
            {'ru': 'Как называется банковский перевод в Бельгии?', 'uk': 'Як називається банківський переказ у Бельгії?', 'en': 'What is a bank transfer called in French?', 'fr': 'Comment appelle-t-on un transfert d’argent de compte à compte ?'},
            [('un virement bancaire', True), ('un retrait', False), ('un découvert', False), ('un reçu', False)],
        ),
        (
            {'ru': 'Что такое «la communication structurée» (+++.../..../+++++) при оплате счетов в Бельгии?', 'uk': 'Що таке «la communication structurée» при оплаті рахунків у Бельгії?', 'en': 'What is “la communication structurée” on Belgian invoices?', 'fr': 'À quoi sert « la communication structurée » sur une facture belge ?'},
            [
                ({'ru': 'Специальный цифровой код для автоматического распознавания платежа', 'uk': 'Спеціальний цифровий код для автоматичного розпізнавання платежу', 'en': 'Structured 12-digit reference code so your payment is matched automatically', 'fr': 'Référence numérique permettant d’identifier automatiquement votre paiement'}, True),
                ({'ru': 'Пароль от банкомата', 'uk': 'Пароль від банкомата', 'en': 'ATM PIN code', 'fr': 'Le code PIN'}, False),
                ({'ru': 'Номер карты', 'uk': 'Номер картки', 'en': 'Card number', 'fr': 'Le numéro de carte'}, False),
                ({'ru': 'Телефон банка', 'uk': 'Телефон банку', 'en': 'Bank phone number', 'fr': 'Le téléphone de la banque'}, False),
            ],
        ),
        (
            {'ru': 'Как называется текущий расчётный счёт в банке?', 'uk': 'Як називається поточний розрахунковий рахунок у банку?', 'en': 'What is a checking / current account called in French?', 'fr': 'Comment appelle-t-on le compte bancaire pour les dépenses courantes ?'},
            [('un compte à vue / compte courant', True), ('un compte épargne', False), ('un prêt hypothécaire', False), ('une assurance', False)],
        ),
        (
            {'ru': 'Что такое «Payconiq» в Бельгии?', 'uk': 'Що таке «Payconiq» у Бельгії?', 'en': 'What is “Payconiq” in Belgium?', 'fr': 'Qu’est-ce que « Payconiq » en Belgique ?'},
            [
                ({'ru': 'Мобильное приложение для мгновенной оплаты по QR-коду', 'uk': 'Мобільний додаток для миттєвої оплати за QR-кодом', 'en': 'Mobile app for instant QR-code payments', 'fr': 'Application mobile pour payer instantanément par QR code'}, True),
                ({'ru': 'Почтовая служба', 'uk': 'Поштова служба', 'en': 'Postal service', 'fr': 'Service postal'}, False),
                ({'ru': 'Страховая компания', 'uk': 'Страхова компанія', 'en': 'Insurance company', 'fr': 'Compagnie d’assurance'}, False),
                ({'ru': 'Сеть супермаркетов', 'uk': 'Мережа супермаркетів', 'en': 'Supermarket chain', 'fr': 'Chaîne de supermarchés'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «снять наличные в банкомате»?', 'uk': 'Як сказати «зняти готівку в банкоматі»?', 'en': 'How do you say “withdraw cash at an ATM”?', 'fr': 'Comment dit-on « withdraw cash » en français ?'},
            [('retirer de l’argent au distributeur', True), ('déposer une lettre', False), ('signer un bail', False), ('ouvrir une fenêtre', False)],
        ),
        (
            {'ru': 'Что означает «la domiciliation bancaire»?', 'uk': 'Що означає «la domiciliation bancaire»?', 'en': 'What does “la domiciliation bancaire” mean?', 'fr': 'Qu’est-ce qu’une « domiciliation bancaire » en Belgique ?'},
            [
                ({'ru': 'Автоматическое списание регулярных счетов (Direct Debit)', 'uk': 'Автоматичне списання регулярних рахунків (Direct Debit)', 'en': 'Automatic direct debit for recurring bills', 'fr': 'Le prélèvement automatique de factures récurrentes'}, True),
                ({'ru': 'Прописка в коммуне', 'uk': 'Прописка в комуні', 'en': 'City registration', 'fr': 'L’inscription à la commune'}, False),
                ({'ru': 'Блокировка карты', 'uk': 'Блокування картки', 'en': 'Card blocking', 'fr': 'Bloquer sa carte'}, False),
                ({'ru': 'Кредитный лимит', 'uk': 'Кредитний ліміт', 'en': 'Credit limit', 'fr': 'La limite de crédit'}, False),
            ],
        ),
    ],
    'lesson-post-office-be': [
        (
            {'ru': 'Как называется национальная почта Бельгии?', 'uk': 'Як називається національна пошта Бельгії?', 'en': 'What is Belgium’s national postal service called?', 'fr': 'Comment s’appelle la poste nationale en Belgique ?'},
            [('bpost', True), ('La Poste FR', False), ('DHL', False), ('STIB', False)],
        ),
        (
            {'ru': 'Как по-французски «заказное письмо» (часто нужно для аренды и работы)?', 'uk': 'Як французькою «рекомендований лист» (часто потрібен для оренди й роботи)?', 'en': 'How do you say “registered letter” in French?', 'fr': 'Comment appelle-t-on une lettre avec preuve légale d’envoi ?'},
            [('une lettre recommandée', True), ('une carte postale', False), ('un timbre', False), ('un colis', False)],
        ),
        (
            {'ru': 'Как по-французски «посылка»?', 'uk': 'Як французькою «посилка»?', 'en': 'How do you say “parcel / package” in French?', 'fr': 'Comment appelle-t-on un paquet envoyé par la poste ?'},
            [('un colis', True), ('une enveloppe', False), ('un timbre', False), ('un guichet', False)],
        ),
        (
            {'ru': 'Как попросить почтовую марку?', 'uk': 'Як попросити поштову марку?', 'en': 'How do you ask for a postage stamp?', 'fr': 'Comment demande-t-on un timbre à la poste ?'},
            [('Je voudrais un timbre pour la Belgique, s’il vous plaît.', True), ('Je voudrais un billet de train.', False), ('Je voudrais une ordonnance.', False), ('Je voudrais un caddie.', False)],
        ),
        (
            {'ru': 'Что такое «un point poste»?', 'uk': 'Що таке «un point poste»?', 'en': 'What is “un point poste”?', 'fr': 'Qu’est-ce qu’un « point poste » ?'},
            [
                ({'ru': 'Пункт выдачи/приёма посылок (часто в магазине или киоске)', 'uk': 'Пункт видачі/прийому посилок (часто в магазині або кіоску)', 'en': 'Parcel pickup/drop-off point (often inside a shop)', 'fr': 'Un commerce partenaire pour déposer ou retirer des colis'}, True),
                ({'ru': 'Почтовый ящик дома', 'uk': 'Поштова скринька вдома', 'en': 'Home mailbox', 'fr': 'Votre boîte aux lettres'}, False),
                ({'ru': 'Таможня', 'uk': 'Митниця', 'en': 'Customs', 'fr': 'La douane'}, False),
                ({'ru': 'Почтовый индекс', 'uk': 'Поштовий індекс', 'en': 'Zip code', 'fr': 'Le code postal'}, False),
            ],
        ),
        (
            {'ru': 'Что такое «le code postal»?', 'uk': 'Що таке «le code postal»?', 'en': 'What is “le code postal”?', 'fr': 'Qu’est-ce que « le code postal » (ex. 1000 pour Bruxelles) ?'},
            [
                ({'ru': 'Почтовый индекс (в Бельгии — 4 цифры)', 'uk': 'Поштовий індекс (у Бельгії — 4 цифри)', 'en': 'Postal code (4 digits in Belgium)', 'fr': 'Le code à 4 chiffres identifiant une commune'}, True),
                ({'ru': 'Номер дома', 'uk': 'Номер будинку', 'en': 'House number', 'fr': 'Le numéro de rue'}, False),
                ({'ru': 'Вес посылки', 'uk': 'Вага посилки', 'en': 'Parcel weight', 'fr': 'Le poids du colis'}, False),
                ({'ru': 'Цена доставки', 'uk': 'Ціна доставки', 'en': 'Shipping cost', 'fr': 'Le tarif d’envoi'}, False),
            ],
        ),
    ],
    'lesson-self-presentation': [
        (
            {'ru': 'Как сказать «Меня зовут Анна»?', 'uk': 'Як сказати «Мене звати Анна»?', 'en': 'How do you say “My name is Anna”?', 'fr': 'Comment se présente-t-on en donnant son prénom ?'},
            [('Je m’appelle Anna.', True), ('J’appelle Anna.', False), ('Je suis m’appelle Anna.', False), ('Mon nom appelle Anna.', False)],
        ),
        (
            {'ru': 'Как сказать «Я живу в Брюсселе уже два года»?', 'uk': 'Як сказати «Я живу в Брюсселі вже два роки»?', 'en': 'How do you say “I have lived in Brussels for two years”?', 'fr': 'Comment exprime-t-on la durée depuis laquelle on habite quelque part ?'},
            [('J’habite à Bruxelles depuis deux ans.', True), ('J’habite à Bruxelles pour deux ans.', False), ('J’habite en Bruxelles depuis deux ans.', False), ('Je suis habiter à Bruxelles.', False)],
        ),
        (
            {'ru': 'Как вежливо спросить «Чем вы занимаетесь?» (профессия)?', 'uk': 'Як ввічливо запитати «Чим ви займаєтеся?» (професія)?', 'en': 'How do you politely ask “What do you do for a living?”?', 'fr': 'Comment demande-t-on la profession de quelqu’un ?'},
            [('Que faites-vous dans la vie ?', True), ('Où allez-vous dans la vie ?', False), ('Quel âge avez-vous ?', False), ('Comment allez-vous ?', False)],
        ),
        (
            {'ru': 'Нужен ли артикль перед профессией после «Je suis...»?', 'uk': 'Чи потрібен артикль перед професією після «Je suis...»?', 'en': 'Do you use an article before a profession after “Je suis...”?', 'fr': 'Met-on un article devant une profession après « Je suis » ?'},
            [('Нет: Je suis ingénieur.', True), ('Да: Je suis un ingénieur.', False), ('Да: Je suis le ingénieur.', False), ('Да: Je suis du ingénieur.', False)],
        ),
        (
            {'ru': 'Как сказать «Я родом из Украины»?', 'uk': 'Як сказати «Я родом з України»?', 'en': 'How do you say “I come from Ukraine”?', 'fr': 'Comment indique-t-on son pays d’origine ?'},
            [('Je viens d’Ukraine.', True), ('Je viens à Ukraine.', False), ('Je vais d’Ukraine.', False), ('Je suis d’Ukraine viens.', False)],
        ),
        (
            {'ru': 'Как сказать «Я изучаю французский для работы»?', 'uk': 'Як сказати «Я вивчаю французьку для роботи»?', 'en': 'How do you say “I am learning French for work”?', 'fr': 'Comment dit-on « I am learning French for work » ?'},
            [('J’apprends le français pour le travail.', True), ('J’apprends de français pour travail.', False), ('Je sais le français pour le travail.', False), ('Je fais le français pour travail.', False)],
        ),
    ],
    'lesson-phone-calls': [
        (
            {'ru': 'Каким словом французы и бельгийцы отвечают на телефонный звонок?', 'uk': 'Яким словом французи й бельгійці відповідають на телефонний дзвінок?', 'en': 'What word is used to answer the phone in French?', 'fr': 'Quel mot prononce-t-on en décrochant le téléphone ?'},
            [('Allô ?', True), ('Salut !', False), ('Quoi ?', False), ('Oui monsieur ?', False)],
        ),
        (
            {'ru': 'Как сказать по телефону «Не вешайте трубку, одну секунду»?', 'uk': 'Як сказати по телефону «Не кладіть слухавку, одну секунду»?', 'en': 'How do you say “Hold on, don’t hang up”?', 'fr': 'Comment demande-t-on à son interlocuteur de rester en ligne ?'},
            [('Ne quittez pas, un instant.', True), ('Raccrochez vite.', False), ('Rappelez demain.', False), ('Parlez plus vite.', False)],
        ),
        (
            {'ru': 'Как сказать «Перезвоните мне позже, пожалуйста»?', 'uk': 'Як сказати «Передзвоніть мені пізніше, будь ласка»?', 'en': 'How do you say “Call me back later, please”?', 'fr': 'Comment dit-on « Call me back later » ?'},
            [('Rappelez-moi plus tard, s’il vous plaît.', True), ('Écrivez-moi hier.', False), ('Quittez-moi plus tard.', False), ('Téléphonez pas.', False)],
        ),
        (
            {'ru': 'Что означает «Je suis sur messagerie» / «laisser un message»?', 'uk': 'Що означає «laisser un message»?', 'en': 'What does “laisser un message” mean?', 'fr': 'Que signifie « laisser un message » ?'},
            [
                ({'ru': 'Оставить сообщение (на автоответчике)', 'uk': 'Залишити повідомлення (на автовідповідачі)', 'en': 'To leave a voicemail / message', 'fr': 'Enregistrer un message sur le répondeur'}, True),
                ({'ru': 'Отключить телефон', 'uk': 'Вимкнути телефон', 'en': 'To turn off the phone', 'fr': 'Éteindre son GSM'}, False),
                ({'ru': 'Сменить номер', 'uk': 'Змінити номер', 'en': 'To change numbers', 'fr': 'Changer de numéro'}, False),
                ({'ru': 'Положить трубку', 'uk': 'Покласти слухавку', 'en': 'To hang up', 'fr': 'Raccrocher'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Я вас плохо слышу»?', 'uk': 'Як сказати «Я вас погано чую»?', 'en': 'How do you say “I can’t hear you well”?', 'fr': 'Comment dit-on « I can’t hear you well » au téléphone ?'},
            [('Je vous entends mal.', True), ('Je vous vois mal.', False), ('Je vous écoute bien.', False), ('Je vous parle mal.', False)],
        ),
        (
            {'ru': 'Как представиться в начале делового звонка?', 'uk': 'Як представитися на початку ділового дзвінка?', 'en': 'How do you introduce yourself on a formal call?', 'fr': 'Comment se présente-t-on au début d’un appel formel ?'},
            [('Bonjour, c’est ... à l’appareil.', True), ('Salut, devine qui c’est.', False), ('Allô, tu es qui ?', False), ('Bonjour, je suis téléphone.', False)],
        ),
    ],
    'lesson-invitations': [
        (
            {'ru': 'Как пригласить друга на кофе?', 'uk': 'Як запросити друга на каву?', 'en': 'How do you invite a friend for coffee?', 'fr': 'Comment invite-t-on un ami à boire un café ?'},
            [('Ça te dit de prendre un café ?', True), ('Tu dois prendre un café.', False), ('Prends un café maintenant.', False), ('Tu as un café ?', False)],
        ),
        (
            {'ru': 'Как с радостью принять приглашение?', 'uk': 'Як із радістю прийняти запрошення?', 'en': 'How do you gladly accept an invitation?', 'fr': 'Comment accepte-t-on une invitation avec enthousiasme ?'},
            [('Avec grand plaisir !', True), ('Malheureusement non.', False), ('Je suis occupé.', False), ('Peut-être jamais.', False)],
        ),
        (
            {'ru': 'Как вежливо отказаться от приглашения?', 'uk': 'Як ввічливо відмовитися від запрошення?', 'en': 'How do you politely decline an invitation?', 'fr': 'Comment décline-t-on poliment une invitation ?'},
            [('Désolé(e), je ne suis pas libre ce soir.', True), ('Non, je ne veux pas.', False), ('C’est nul.', False), ('Jamais de la vie.', False)],
        ),
        (
            {'ru': 'Как поздравить с днём рождения?', 'uk': 'Як привітати з днем народження?', 'en': 'How do you say “Happy birthday” in French?', 'fr': 'Que dit-on le jour de l’anniversaire de quelqu’un ?'},
            [('Joyeux anniversaire !', True), ('Bonne année !', False), ('Bon appétit !', False), ('Bon courage !', False)],
        ),
        (
            {'ru': 'Как предложить перенести встречу на другой день?', 'uk': 'Як запропонувати перенести зустріч на інший день?', 'en': 'How do you suggest rescheduling to another day?', 'fr': 'Comment propose-t-on de reporter un rendez-vous ?'},
            [('On peut remettre ça à la semaine prochaine ?', True), ('On annule tout pour toujours.', False), ('C’est trop tard.', False), ('Je suis déjà là.', False)],
        ),
        (
            {'ru': 'Что означает «Félicitations !»?', 'uk': 'Що означає «Félicitations !»?', 'en': 'What does “Félicitations !” mean?', 'fr': 'Quand dit-on « Félicitations ! » ?'},
            [
                ({'ru': 'Поздравляю!', 'uk': 'Вітаю!', 'en': 'Congratulations!', 'fr': 'Pour féliciter quelqu’un d’une réussite ou d’une bonne nouvelle'}, True),
                ({'ru': 'Приятного аппетита!', 'uk': 'Смачного!', 'en': 'Enjoy your meal!', 'fr': 'Avant de manger'}, False),
                ({'ru': 'Счастливого пути!', 'uk': 'Щасливої дороги!', 'en': 'Have a safe trip!', 'fr': 'Avant un voyage'}, False),
                ({'ru': 'Будьте здоровы!', 'uk': 'Будьте здорові!', 'en': 'Bless you!', 'fr': 'Quand quelqu’un éternue'}, False),
            ],
        ),
    ],
    'lesson-emergencies': [
        (
            {'ru': 'Какой единый номер экстренной помощи работает в Бельгии и по всему ЕС?', 'uk': 'Який єдиний номер екстреної допомоги працює в Бельгії та по всьому ЄС?', 'en': 'What is the universal emergency number across Belgium and the EU?', 'fr': 'Quel est le numéro d’urgence européen valable en Belgique ?'},
            [('112', True), ('911', False), ('999', False), ('104', False)],
        ),
        (
            {'ru': 'Какой номер полиции в Бельгии?', 'uk': 'Який номер поліції в Бельгії?', 'en': 'What is the direct police number in Belgium?', 'fr': 'Quel est le numéro direct de la police en Belgique ?'},
            [('101', True), ('100', False), ('115', False), ('108', False)],
        ),
        (
            {'ru': 'Как крикнуть «Помогите!» в экстренной ситуации?', 'uk': 'Як крикнути «Допоможіть!» в екстреній ситуації?', 'en': 'How do you shout “Help!” in an emergency?', 'fr': 'Que crie-t-on en cas de danger urgent ?'},
            [('Au secours ! / À l’aide !', True), ('Pardon !', False), ('Merci beaucoup !', False), ('Enchanté !', False)],
        ),
        (
            {'ru': 'Как сказать «Вызовите скорую помощь!»?', 'uk': 'Як сказати «Викличте швидку допомогу!»?', 'en': 'How do you say “Call an ambulance!”?', 'fr': 'Comment demande-t-on d’appeler les secours médicaux ?'},
            [('Appelez une ambulance !', True), ('Appelez un taxi !', False), ('Appelez la commune !', False), ('Appelez le serveur !', False)],
        ),
        (
            {'ru': 'Как сказать «У меня украли кошелёк»?', 'uk': 'Як сказати «У мене вкрали гаманець»?', 'en': 'How do you say “My wallet was stolen”?', 'fr': 'Comment signale-t-on le vol de son portefeuille ?'},
            [('On m’a volé mon portefeuille.', True), ('J’ai acheté un portefeuille.', False), ('J’ai trouvé un portefeuille.', False), ('Je cherche un magasin.', False)],
        ),
        (
            {'ru': 'Как по-французски «пожарные»?', 'uk': 'Як французькою «пожежники»?', 'en': 'How do you say “firefighters” in French?', 'fr': 'Qui appelle-t-on en cas d’incendie ?'},
            [('les pompiers', True), ('les policiers', False), ('les médecins', False), ('les facteurs', False)],
        ),
    ],
    'lesson-chocolate-beer': [
        (
            {'ru': 'Как в Бельгии называют знаменитые шоколадные конфеты с начинкой?', 'uk': 'Як у Бельгії називають знамениті шоколадні цукерки з начинкою?', 'en': 'What are famous Belgian filled chocolates called?', 'fr': 'Comment appelle-t-on les célèbres chocolats fourrés belges ?'},
            [('les pralines', True), ('les macarons', False), ('les croissants', False), ('les crêpes', False)],
        ),
        (
            {'ru': 'Какое пиво варят монахи в монастырях Бельгии?', 'uk': 'Яке пиво варять монахи в монастирях Бельгії?', 'en': 'What is the famous beer brewed by monks in Belgian abbeys?', 'fr': 'Quelle bière célèbre est brassée dans des monastères belges ?'},
            [('la bière trappiste', True), ('le cidre', False), ('le champagne', False), ('le pastis', False)],
        ),
        (
            {'ru': 'Какое традиционное бельгийское блюдо подают с картофелем фри?', 'uk': 'Яку традиційну бельгійську страву подають із картоплею фрі?', 'en': 'Which traditional Belgian dish is served with fries?', 'fr': 'Quel plat emblématique belge est servi avec des frites ?'},
            [('les moules-frites', True), ('la ratatouille', False), ('la paella', False), ('le risotto', False)],
        ),
        (
            {'ru': 'Чем отличается льежская вафля (gaufre de Liège) от брюссельской?', 'uk': 'Чим відрізняється льєзька вафля (gaufre de Liège) від брюссельської?', 'en': 'How does a Liège waffle differ from a Brussels waffle?', 'fr': 'Quelle est la particularité de la gaufre de Liège ?'},
            [
                ({'ru': 'Она плотнее и с карамелизированным жемчужным сахаром', 'uk': 'Вона щільніша і з карамелізованим перлинним цукром', 'en': 'It is denser and made with caramelized pearl sugar', 'fr': 'Elle est plus dense et contient du sucre perlé caramélisé'}, True),
                ({'ru': 'Она всегда солёная с сыром', 'uk': 'Вона завжди солона з сиром', 'en': 'It is always savory with cheese', 'fr': 'Elle est toujours salée au fromage'}, False),
                ({'ru': 'Она подаётся только холодной', 'uk': 'Вона подається лише холодною', 'en': 'It is only served cold', 'fr': 'Elle se mange uniquement glacée'}, False),
                ({'ru': 'Она круглая и тонкая как блин', 'uk': 'Вона кругла й тонка як млинець', 'en': 'It is round and thin like a crêpe', 'fr': 'Elle est fine comme une crêpe'}, False),
            ],
        ),
        (
            {'ru': 'Что такое «le spéculoos»?', 'uk': 'Що таке «le spéculoos»?', 'en': 'What is “le spéculoos”?', 'fr': 'Qu’est-ce que « le spéculoos » ?'},
            [
                ({'ru': 'Бельгийское пряное печенье с корицей и карамельным сахаром', 'uk': 'Бельгійське пряне печиво з корицею та карамельним цукром', 'en': 'Belgian spiced cinnamon biscuit', 'fr': 'Un biscuit belge traditionnel aux épices et à la cassonade'}, True),
                ({'ru': 'Вид тёмного пива', 'uk': 'Вид темного пива', 'en': 'A dark beer', 'fr': 'Une bière brune'}, False),
                ({'ru': 'Бельгийский сыр', 'uk': 'Бельгійський сир', 'en': 'Belgian cheese', 'fr': 'Un fromage belge'}, False),
                ({'ru': 'Фруктовый соус', 'uk': 'Фруктовий соус', 'en': 'Fruit sauce', 'fr': 'Une sauce aux fruits'}, False),
            ],
        ),
        (
            {'ru': 'Какая бельгийская тушёная говядина готовится в тёмном пиве?', 'uk': 'Яка бельгійська тушкована яловичина готується в темному пиві?', 'en': 'Which Belgian beef stew is cooked in dark beer?', 'fr': 'Quel plat belge est un ragoût de bœuf mijoté à la bière brune ?'},
            [('la carbonnade flamande', True), ('le waterzooi', False), ('la bouillabaisse', False), ('la quiche lorraine', False)],
        ),
    ],
    'lesson-belgian-comics': [
        (
            {'ru': 'Как по-французски сокращённо называют комиксы?', 'uk': 'Як французькою скорочено називають комікси?', 'en': 'What is the French abbreviation for comic books?', 'fr': 'Quelle abréviation désigne la bande dessinée ?'},
            [('la BD (bande dessinée)', True), ('le CD', False), ('la TV', False), ('le CV', False)],
        ),
        (
            {'ru': 'Кто создал знаменитого репортёра Тинтина (Tintin)?', 'uk': 'Хто створив знаменитого репортера Тінтіна (Tintin)?', 'en': 'Who created the famous reporter Tintin?', 'fr': 'Qui est le créateur de Tintin ?'},
            [('Hergé', True), ('Peyo', False), ('Morris', False), ('Franquin', False)],
        ),
        (
            {'ru': 'Как зовут маленькую белую собаку Тинтина?', 'uk': 'Як звати маленького білого собаку Тінтіна?', 'en': 'What is the name of Tintin’s little white dog?', 'fr': 'Comment s’appelle le chien de Tintin ?'},
            [('Milou', True), ('Idéfix', False), ('Rantanplan', False), ('Bill', False)],
        ),
        (
            {'ru': 'Как по-французски называются Смурфики (созданы бельгийцем Peyo)?', 'uk': 'Як французькою називаються Смурфики (створені бельгійцем Peyo)?', 'en': 'What are The Smurfs called in French?', 'fr': 'Comment s’appellent les petits personnages bleus créés par Peyo ?'},
            [('Les Schtroumpfs', True), ('Les Dalton', False), ('Les Gaulois', False), ('Les Minions', False)],
        ),
        (
            {'ru': 'Какой известный бельгийский ковбой «стреляет быстрее своей тени»?', 'uk': 'Який відомий бельгійський ковбой «стріляє швидше за свою тінь»?', 'en': 'Which famous Belgian comic cowboy “shoots faster than his shadow”?', 'fr': 'Quel célèbre cow-boy de BD belge « tire plus vite que son ombre » ?'},
            [('Lucky Luke', True), ('Astérix', False), ('Spirou', False), ('Gaston Lagaffe', False)],
        ),
        (
            {'ru': 'Где в Брюсселе можно увидеть гигантские фрески с героями комиксов прямо на домах?', 'uk': 'Де в Брюсселі можна побачити гігантські фрески з героями коміксів прямо на будинках?', 'en': 'What is the famous comic-strip mural trail in Brussels called?', 'fr': 'Comment s’appelle l’itinéraire des fresques de BD sur les murs de Bruxelles ?'},
            [('Le Parcours BD', True), ('Le Parcours Metro', False), ('La Route du Vin', False), ('Le Tour de France', False)],
        ),
    ],
    'lesson-festivals-folklore': [
        (
            {'ru': 'Кто является главными персонажами знаменитого карнавала в Бинше (Binche, ЮНЕСКО)?', 'uk': 'Хто є головними персонажами знаменитого карнавалу в Бінші (Binche, ЮНЕСКО)?', 'en': 'Who are the iconic characters of the Carnival of Binche (UNESCO)?', 'fr': 'Qui sont les personnages emblématiques du Carnaval de Binche ?'},
            [('Les Gilles de Binche', True), ('Les Schtroumpfs', False), ('Les Mousquetaires', False), ('Les Vikings', False)],
        ),
        (
            {'ru': 'Что раздают (бросают в толпу на удачу) Жилли на карнавале в Бинше?', 'uk': 'Що кидають у натовп на удачу Жіллі на карнавалі в Бінші?', 'en': 'What do the Gilles throw to the crowd for good luck in Binche?', 'fr': 'Que lancent les Gilles de Binche à la foule pour porter bonheur ?'},
            [('des oranges sanguines', True), ('des chocolats', False), ('des pièces d’or', False), ('des fleurs', False)],
        ),
        (
            {'ru': 'Какого числа отмечается Национальный день Бельгии?', 'uk': 'Якого числа відзначається Національний день Бельгії?', 'en': 'On which date is Belgian National Day celebrated?', 'fr': 'À quelle date célèbre-t-on la fête nationale belge ?'},
            [('le 21 juillet', True), ('le 14 juillet', False), ('le 1er mai', False), ('le 11 novembre', False)],
        ),
        (
            {'ru': 'Кто приносит подарки бельгийским детям 6 декабря?', 'uk': 'Хто приносить подарунки бельгійським дітям 6 грудня?', 'en': 'Who brings gifts to Belgian children on December 6?', 'fr': 'Qui apporte des cadeaux aux enfants en Belgique le 6 décembre ?'},
            [('Saint-Nicolas', True), ('Le Lapin de Pâques', False), ('Le Père Fouettard', False), ('Le Roi', False)],
        ),
        (
            {'ru': 'Как называется знаменитый цветочный ковёр на Гран-Плас в Брюсселе (раз в 2 года)?', 'uk': 'Як називається знаменитий квітковий килим на Гран-Плас у Брюсселі?', 'en': 'What is the famous biennial flower display on Brussels’ Grand-Place called?', 'fr': 'Comment s’appelle l’événement floral sur la Grand-Place de Bruxelles ?'},
            [('Le Tapis de Fleurs', True), ('Le Jardin Secret', False), ('La Fête des Roses', False), ('Le Carnaval Floral', False)],
        ),
        (
            {'ru': 'В каком городе проходит знаменитый праздник «Doudou» (бой с драконом)?', 'uk': 'У якому місті проходить знамените свято «Doudou» (бій із драконом)?', 'en': 'In which Belgian city does the famous “Doudou” (dragon fight) take place?', 'fr': 'Dans quelle ville belge se déroule la Ducasse de Mons (« le Doudou ») ?'},
            [('Mons', True), ('Anvers', False), ('Bruges', False), ('Ostende', False)],
        ),
    ],
    'lesson-belgian-cities': [
        (
            {'ru': 'Какой город называют «Северной Венецией» Бельгии благодаря его каналам?', 'uk': 'Яке місто називають «Північною Венецією» Бельгії завдяки його каналам?', 'en': 'Which Belgian city is called the “Venice of the North” for its canals?', 'fr': 'Quelle ville belge est surnommée la « Venise du Nord » ?'},
            [('Bruges', True), ('Liège', False), ('Charleroi', False), ('Namur', False)],
        ),
        (
            {'ru': 'Какая площадь в Брюсселе входит в список Всемирного наследия ЮНЕСКО?', 'uk': 'Яка площа в Брюсселі входить до списку Світової спадщини ЮНЕСКО?', 'en': 'Which Brussels square is a UNESCO World Heritage Site?', 'fr': 'Quelle place de Bruxelles est classée au patrimoine mondial de l’UNESCO ?'},
            [('La Grand-Place', True), ('La Place Rouge', False), ('La Concorde', False), ('La Place Vendôme', False)],
        ),
        (
            {'ru': 'Какой бельгийский город знаменит как мировая столица бриллиантов и крупнейший порт?', 'uk': 'Яке бельгійське місто відоме як світова столиця діамантів і найбільший порт?', 'en': 'Which Belgian city is famous as the world diamond capital and major port?', 'fr': 'Quelle ville belge est célèbre pour son port et le commerce du diamant ?'},
            [('Anvers (Antwerpen)', True), ('Namur', False), ('Dinant', False), ('Louvain', False)],
        ),
        (
            {'ru': 'Какой город является столицей Валлонии?', 'uk': 'Яке місто є столицею Валлонії?', 'en': 'Which city is the capital of Wallonia?', 'fr': 'Quelle ville est la capitale de la Wallonie ?'},
            [('Namur', True), ('Liège', False), ('Bruges', False), ('Gand', False)],
        ),
        (
            {'ru': 'Какой знаменитый монумент в форме кристалла железа построили в Брюсселе к Expo 1958?', 'uk': 'Який знаменитий монумент у формі кристала заліза побудували в Брюсселі до Expo 1958?', 'en': 'Which iconic iron-crystal monument was built in Brussels for Expo 1958?', 'fr': 'Quel monument emblématique a été construit à Bruxelles pour l’Expo 58 ?'},
            [('L’Atomium', True), ('La Tour Eiffel', False), ('Le Manneken-Pis', False), ('Le Beffroi', False)],
        ),
        (
            {'ru': 'В каком городе расположен знаменитый средневековый замок графов (Gravensteen)?', 'uk': 'У якому місті розташований знаменитий середньовічний замок графів (Gravensteen)?', 'en': 'In which Belgian city is the medieval Castle of the Counts (Gravensteen) located?', 'fr': 'Dans quelle ville belge se trouve le château des Comtes (Gravensteen) ?'},
            [('Gand (Gent)', True), ('Charleroi', False), ('Ostende', False), ('Arlon', False)],
        ),
    ],
}
