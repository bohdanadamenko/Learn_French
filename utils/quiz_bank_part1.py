"""Curated 4-language (ru, uk, en, fr) quiz questions — Part 1 (Core A1-A2 Grammar & Verbs)."""

# Each entry: (question_dict, [(choice_str_or_dict, is_correct), ...])
QUIZ_BANK_PART1 = {
    'lesson2': [
        (
            {'ru': 'Как вежливо сказать «Добрый вечер» по-французски?', 'uk': 'Як ввічливо сказати «Добрий вечір» французькою?', 'en': 'How do you politely say “Good evening” in French?', 'fr': 'Comment dit-on poliment « Good evening » en français ?'},
            [('Bonsoir', True), ('Bonjour', False), ('Bonne nuit', False), ('Salut', False)],
        ),
        (
            {'ru': 'Какую фразу используют при прощании перед сном?', 'uk': 'Яку фразу використовують при прощанні перед сном?', 'en': 'Which phrase is used when saying goodbye before sleep?', 'fr': 'Quelle expression utilise-t-on avant d’aller dormir ?'},
            [('Bonne nuit', True), ('Bonne journée', False), ('À tout à l’heure', False), ('Enchanté', False)],
        ),
        (
            {'ru': 'Как вежливо попросить что-то (на «вы»)?', 'uk': 'Як ввічливо попросити щось (на «ви»)?', 'en': 'How do you say “please” formally (vous)?', 'fr': 'Comment dit-on « please » de manière polie (vous) ?'},
            [('S’il vous plaît', True), ('S’il te plaît', False), ('De rien', False), ('Excuse-moi', False)],
        ),
        (
            {'ru': 'Как ответить на «Merci beaucoup !»?', 'uk': 'Як відповісти на «Merci beaucoup !»?', 'en': 'How do you reply to “Merci beaucoup !”?', 'fr': 'Comment répond-on à « Merci beaucoup ! » ?'},
            [('Je vous en prie', True), ('Au revoir', False), ('À demain', False), ('Pardon', False)],
        ),
        (
            {'ru': 'Что означает фраза «Enchanté(e)»?', 'uk': 'Що означає фраза «Enchanté(e)»?', 'en': 'What does “Enchanté(e)” mean?', 'fr': 'Que signifie « Enchanté(e) » ?'},
            [
                ({'ru': 'Очень приятно (познакомиться)', 'uk': 'Дуже приємно (познайомитися)', 'en': 'Nice to meet you', 'fr': 'Ravi de faire votre connaissance'}, True),
                ({'ru': 'До скорой встречи', 'uk': 'До швидкої зустрічі', 'en': 'See you soon', 'fr': 'À très bientôt'}, False),
                ({'ru': 'Извините за опоздание', 'uk': 'Вибачте за запізнення', 'en': 'Sorry for being late', 'fr': 'Désolé pour le retard'}, False),
                ({'ru': 'Хорошего дня', 'uk': 'Гарного дня', 'en': 'Have a nice day', 'fr': 'Bonne journée'}, False),
            ],
        ),
        (
            {'ru': 'Как спросить «Как у вас дела?» в формальной ситуации?', 'uk': 'Як запитати «Як у вас справи?» у формальній ситуації?', 'en': 'How do you ask “How are you?” formally?', 'fr': 'Comment demande-t-on des nouvelles de manière formelle ?'},
            [('Comment allez-vous ?', True), ('Ça va toi ?', False), ('Quoi de neuf ?', False), ('Tu vas où ?', False)],
        ),
    ],
    'lesson-numbers-100': [
        (
            {'ru': 'Как в Бельгии говорят «70»?', 'uk': 'Як у Бельгії кажуть «70»?', 'en': 'How do you say “70” in Belgian French?', 'fr': 'Comment dit-on « 70 » en français de Belgique ?'},
            [('Septante', True), ('Soixante-dix', False), ('Nonante', False), ('Huitante', False)],
        ),
        (
            {'ru': 'Как в Бельгии говорят «90»?', 'uk': 'Як у Бельгії кажуть «90»?', 'en': 'How do you say “90” in Belgian French?', 'fr': 'Comment dit-on « 90 » en français de Belgique ?'},
            [('Nonante', True), ('Quatre-vingt-dix', False), ('Septante', False), ('Soixante-dix', False)],
        ),
        (
            {'ru': 'Как правильно пишется «80» и во Франции, и в Бельгии?', 'uk': 'Як правильно пишеться «80» і у Франції, і в Бельгії?', 'en': 'How is “80” said in both France and Belgium?', 'fr': 'Comment dit-on « 80 » en France et en Belgique ?'},
            [('Quatre-vingts', True), ('Huitante', False), ('Octante', False), ('Quatre-dix', False)],
        ),
        (
            {'ru': 'Какое число означает «vingt et un»?', 'uk': 'Яке число означає «vingt et un»?', 'en': 'Which number is “vingt et un”?', 'fr': 'Quel nombre correspond à « vingt et un » ?'},
            [('21', True), ('12', False), ('31', False), ('29', False)],
        ),
        (
            {'ru': 'Как по-бельгийски сказать «95»?', 'uk': 'Як по-бельгійськи сказати «95»?', 'en': 'How do you say “95” in Belgium?', 'fr': 'Comment dit-on « 95 » en Belgique ?'},
            [('Nonante-cinq', True), ('Septante-cinq', False), ('Quatre-vingt-cinq', False), ('Soixante-quinze', False)],
        ),
        (
            {'ru': 'Как по-французски «16»?', 'uk': 'Як французькою «16»?', 'en': 'How do you say “16” in French?', 'fr': 'Comment écrit-on « 16 » en français ?'},
            [('Seize', True), ('Six', False), ('Soixante', False), ('Quatorze', False)],
        ),
    ],
    'lesson-time': [
        (
            {'ru': 'Как спросить «Который час?» по-французски?', 'uk': 'Як запитати «Котра година?» французькою?', 'en': 'How do you ask “What time is it?” in French?', 'fr': 'Comment demande-t-on l’heure en français ?'},
            [('Quelle heure est-il ?', True), ('Quel temps fait-il ?', False), ('Combien d’heures ?', False), ('Où est l’heure ?', False)],
        ),
        (
            {'ru': 'Как сказать «Полдень» (12:00 дня)?', 'uk': 'Як сказати «Полудень» (12:00 дня)?', 'en': 'How do you say “noon” (12:00 PM)?', 'fr': 'Comment dit-on « 12h00 » en français ?'},
            [('Il est midi', True), ('Il est minuit', False), ('Il est douze', False), ('Il est demi', False)],
        ),
        (
            {'ru': 'Что означает «Il est huit heures et quart»?', 'uk': 'Що означає «Il est huit heures et quart»?', 'en': 'What time is “Il est huit heures et quart”?', 'fr': 'Quelle heure est-il quand on dit « Il est huit heures et quart » ?'},
            [('8:15', True), ('8:30', False), ('7:45', False), ('8:45', False)],
        ),
        (
            {'ru': 'Что означает «Il est dix heures moins le quart»?', 'uk': 'Що означає «Il est dix heures moins le quart»?', 'en': 'What time is “Il est dix heures moins le quart”?', 'fr': 'Quelle heure correspond à « dix heures moins le quart » ?'},
            [('9:45', True), ('10:15', False), ('9:30', False), ('10:45', False)],
        ),
        (
            {'ru': 'Как сказать «Полночь» (00:00)?', 'uk': 'Як сказати «Північ» (00:00)?', 'en': 'How do you say “midnight”?', 'fr': 'Comment dit-on « 00h00 » en français ?'},
            [('Il est minuit', True), ('Il est midi', False), ('Il est zéro heure', False), ('Il est tard', False)],
        ),
        (
            {'ru': 'Что означает «Il est cinq heures et demie»?', 'uk': 'Що означає «Il est cinq heures et demie»?', 'en': 'What time is “Il est cinq heures et demie”?', 'fr': 'Quelle heure correspond à « cinq heures et demie » ?'},
            [('5:30', True), ('5:15', False), ('4:30', False), ('5:45', False)],
        ),
    ],
    'lesson3': [
        (
            {'ru': 'Выберите правильную форму глагола être: «Nous ___ à Bruxelles.»', 'uk': 'Оберіть правильну форму дієслова être: «Nous ___ à Bruxelles.»', 'en': 'Choose the right form of être: “Nous ___ à Bruxelles.”', 'fr': 'Choisissez la bonne forme de être : « Nous ___ à Bruxelles. »'},
            [('sommes', True), ('êtes', False), ('sont', False), ('suis', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Vous ___ professeur ?»', 'uk': 'Оберіть правильну форму: «Vous ___ professeur ?»', 'en': 'Choose the right form: “Vous ___ professeur ?”', 'fr': 'Choisissez la bonne forme : « Vous ___ professeur ? »'},
            [('êtes', True), ('sommes', False), ('sont', False), ('es', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Ils ___ fatigués aujourd’hui.»', 'uk': 'Оберіть правильну форму: «Ils ___ fatigués aujourd’hui.»', 'en': 'Choose the right form: “Ils ___ fatigués aujourd’hui.”', 'fr': 'Choisissez la bonne forme : « Ils ___ fatigués aujourd’hui. »'},
            [('sont', True), ('ont', False), ('est', False), ('sommes', False)],
        ),
        (
            {'ru': 'Как сказать «Ты готов(а)?» с глаголом être?', 'uk': 'Як сказати «Ти готовий(а)?» з дієсловом être?', 'en': 'How do you say “Are you ready?” (tu) with être?', 'fr': 'Comment dit-on « Are you ready? » (tu) avec être ?'},
            [('Tu es prêt(e) ?', True), ('Tu est prêt(e) ?', False), ('Tu suis prêt(e) ?', False), ('Tu as prêt(e) ?', False)],
        ),
    ],
    'lesson-avoir': [
        (
            {'ru': 'Как сказать «Мне 25 лет» по-французски?', 'uk': 'Як сказати «Мені 25 років» французькою?', 'en': 'How do you say “I am 25 years old” in French?', 'fr': 'Comment dit-on son âge (25 ans) en français ?'},
            [('J’ai vingt-cinq ans', True), ('Je suis vingt-cinq ans', False), ('J’ai être vingt-cinq ans', False), ('Je fais vingt-cinq ans', False)],
        ),
        (
            {'ru': 'Выберите правильную форму avoir: «Ils ___ une voiture.»', 'uk': 'Оберіть правильну форму avoir: «Ils ___ une voiture.»', 'en': 'Choose the right form of avoir: “Ils ___ une voiture.”', 'fr': 'Choisissez la bonne forme d’avoir : « Ils ___ une voiture. »'},
            [('ont', True), ('sont', False), ('avons', False), ('avez', False)],
        ),
        (
            {'ru': 'Что означает выражение «avoir faim»?', 'uk': 'Що означає вираз «avoir faim»?', 'en': 'What does “avoir faim” mean?', 'fr': 'Que signifie « avoir faim » ?'},
            [
                ({'ru': 'Хотеть есть (быть голодным)', 'uk': 'Хотіти їсти (бути голодним)', 'en': 'To be hungry', 'fr': 'Avoir envie de manger'}, True),
                ({'ru': 'Хотеть пить', 'uk': 'Хотіти пити', 'en': 'To be thirsty', 'fr': 'Avoir envie de boire'}, False),
                ({'ru': 'Бояться', 'uk': 'Боятися', 'en': 'To be afraid', 'fr': 'Ressentir de la peur'}, False),
                ({'ru': 'Мёрзнуть', 'uk': 'Мерзнути', 'en': 'To be cold', 'fr': 'Sentir le froid'}, False),
            ],
        ),
        (
            {'ru': 'Выберите правильную форму: «Nous ___ un rendez-vous demain.»', 'uk': 'Оберіть правильну форму: «Nous ___ un rendez-vous demain.»', 'en': 'Choose the right form: “Nous ___ un rendez-vous demain.”', 'fr': 'Choisissez la bonne forme : « Nous ___ un rendez-vous demain. »'},
            [('avons', True), ('sommes', False), ('avez', False), ('ont', False)],
        ),
    ],
    'lesson4': [
        (
            {'ru': 'Какая форма женского рода у слова «un étudiant»?', 'uk': 'Яка форма жіночого роду у слова «un étudiant»?', 'en': 'What is the feminine form of “un étudiant”?', 'fr': 'Quel est le féminin de « un étudiant » ?'},
            [('une étudiante', True), ('une étudiant', False), ('un étudiante', False), ('une étudiantes', False)],
        ),
        (
            {'ru': 'Как образуется множественное число от «un journal»?', 'uk': 'Як утворюється множина від «un journal»?', 'en': 'What is the plural of “un journal”?', 'fr': 'Quel est le pluriel de « un journal » ?'},
            [('des journaux', True), ('des journals', False), ('des journales', False), ('les journal', False)],
        ),
        (
            {'ru': 'Какая форма женского рода у слова «un acteur»?', 'uk': 'Яка форма жіночого роду у слова «un acteur»?', 'en': 'What is the feminine form of “un acteur”?', 'fr': 'Quel est le féminin de « un acteur » ?'},
            [('une actrice', True), ('une acteure', False), ('une acteuse', False), ('une actrix', False)],
        ),
        (
            {'ru': 'Как будет во множественном числе «un gâteau»?', 'uk': 'Як буде у множині «un gâteau»?', 'en': 'What is the plural of “un gâteau”?', 'fr': 'Quel est le pluriel de « un gâteau » ?'},
            [('des gâteaux', True), ('des gâteaus', False), ('des gâteau', False), ('les gâteauxs', False)],
        ),
    ],
    'lesson-negation': [
        (
            {'ru': 'Как сказать «Я не говорю по-немецки»?', 'uk': 'Як сказати «Я не розмовляю німецькою»?', 'en': 'How do you say “I don’t speak German”?', 'fr': 'Comment met-on à la forme négative : « Je parle allemand » ?'},
            [('Je ne parle pas allemand', True), ('Je pas parle allemand', False), ('Je ne pas parle allemand', False), ('Ne je parle pas allemand', False)],
        ),
        (
            {'ru': 'Что происходит с «ne» перед гласной: «Je ___ aime pas le café»?', 'uk': 'Що відбувається з «ne» перед голосною: «Je ___ aime pas le café»?', 'en': 'What happens to “ne” before a vowel: “Je ___ aime pas le café”?', 'fr': 'Que devient « ne » devant une voyelle : « Je ___ aime pas le café » ?'},
            [('Je n’aime pas le café', True), ('Je ne aime pas le café', False), ('Je n’pas aime le café', False), ('J’ne aime pas le café', False)],
        ),
        (
            {'ru': 'Как меняется артикль «un» в отрицании: «J’ai un chat → Je n’ai pas ___ chat»?', 'uk': 'Як змінюється артикль «un» у запереченні: «J’ai un chat → Je n’ai pas ___ chat»?', 'en': 'How does “un” change in negation: “Je n’ai pas ___ chat”?', 'fr': 'Que devient « un » à la forme négative : « Je n’ai pas ___ chat » ?'},
            [('de', True), ('un', False), ('du', False), ('des', False)],
        ),
        (
            {'ru': 'Что означает «Je ne bois jamais de café»?', 'uk': 'Що означає «Je ne bois jamais de café»?', 'en': 'What does “Je ne bois jamais de café” mean?', 'fr': 'Que signifie « Je ne bois jamais de café » ?'},
            [
                ({'ru': 'Я никогда не пью кофе', 'uk': 'Я ніколи не п’ю каву', 'en': 'I never drink coffee', 'fr': 'Je ne bois en aucun cas du café'}, True),
                ({'ru': 'Я больше не пью кофе', 'uk': 'Я більше не п’ю каву', 'en': 'I no longer drink coffee', 'fr': 'J’ai arrêté de boire du café'}, False),
                ({'ru': 'Я ничего не пью', 'uk': 'Я нічого не п’ю', 'en': 'I drink nothing', 'fr': 'Je ne bois aucune boisson'}, False),
                ({'ru': 'Я пью кофе редко', 'uk': 'Я п’ю каву рідко', 'en': 'I rarely drink coffee', 'fr': 'Je bois rarement du café'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «Я больше не курю»?', 'uk': 'Як сказати «Я більше не курю»?', 'en': 'How do you say “I no longer smoke”?', 'fr': 'Comment dit-on « I no longer smoke » en français ?'},
            [('Je ne fume plus', True), ('Je ne fume jamais', False), ('Je ne fume rien', False), ('Je ne fume personne', False)],
        ),
        (
            {'ru': 'Выберите правильное отрицание с глаголом être: «Ce n’est pas ___ problème.»', 'uk': 'Оберіть правильне заперечення з дієсловом être: «Ce n’est pas ___ problème.»', 'en': 'Choose the right negation with être: “Ce n’est pas ___ problème.”', 'fr': 'Choisissez la bonne forme avec être : « Ce n’est pas ___ problème. »'},
            [('un', True), ('de', False), ('du', False), ('des', False)],
        ),
    ],
    'lesson-partitive': [
        (
            {'ru': 'Вставьте частичный артикль: «Je mange ___ pain.» (муж. род)', 'uk': 'Вставте частковий артикль: «Je mange ___ pain.» (чол. рід)', 'en': 'Fill in the partitive article: “Je mange ___ pain.” (masc.)', 'fr': 'Complétez avec l’article partitif : « Je mange ___ pain. »'},
            [('du', True), ('de la', False), ('des', False), ('de l’', False)],
        ),
        (
            {'ru': 'Вставьте частичный артикль: «Je bois ___ eau.» (перед гласной)', 'uk': 'Вставте частковий артикль: «Je bois ___ eau.» (перед голосною)', 'en': 'Fill in the partitive article: “Je bois ___ eau.” (before vowel)', 'fr': 'Complétez : « Je bois ___ eau. »'},
            [('de l’', True), ('du', False), ('de la', False), ('des', False)],
        ),
        (
            {'ru': 'Вставьте частичный артикль: «Elle achète ___ confiture.» (жен. род)', 'uk': 'Вставте частковий артикль: «Elle achète ___ confiture.» (жін. рід)', 'en': 'Fill in the partitive article: “Elle achète ___ confiture.” (fem.)', 'fr': 'Complétez : « Elle achète ___ confiture. »'},
            [('de la', True), ('du', False), ('des', False), ('de l’', False)],
        ),
        (
            {'ru': 'Как сливаются «à + le» в «Je vais ___ cinéma»?', 'uk': 'Як зливаються «à + le» у «Je vais ___ cinéma»?', 'en': 'How do “à + le” contract in “Je vais ___ cinéma”?', 'fr': 'Comment se contracte « à + le » dans « Je vais ___ cinéma » ?'},
            [('au', True), ('à le', False), ('aux', False), ('du', False)],
        ),
        (
            {'ru': 'Как сливаются «à + les» в «Je parle ___ étudiants»?', 'uk': 'Як зливаються «à + les» у «Je parle ___ étudiants»?', 'en': 'How do “à + les” contract in “Je parle ___ étudiants”?', 'fr': 'Comment se contracte « à + les » dans « Je parle ___ étudiants » ?'},
            [('aux', True), ('à les', False), ('au', False), ('des', False)],
        ),
    ],
    'lesson-possessives': [
        (
            {'ru': 'Выберите правильное притяжательное местоимение: «___ maison est grande.» (моя)', 'uk': 'Оберіть правильний присвійний займенник: «___ maison est grande.» (моя)', 'en': 'Choose the right possessive: “___ maison est grande.” (my)', 'fr': 'Choisissez le bon adjectif possessif : « ___ maison est grande. »'},
            [('Ma', True), ('Mon', False), ('Mes', False), ('Notre', False)],
        ),
        (
            {'ru': 'Что ставится перед существительным женского рода на гласную: «___ amie» (моя подруга)?', 'uk': 'Що ставиться перед іменником жіночого роду на голосну: «___ amie» (моя подруга)?', 'en': 'Which possessive is used before a feminine noun starting with a vowel: “___ amie”?', 'fr': 'Quel possessif utilise-t-on devant « amie » (féminin commençant par une voyelle) ?'},
            [('mon amie', True), ('ma amie', False), ('m’amie', False), ('mes amie', False)],
        ),
        (
            {'ru': 'Как сказать «мои ключи» (множественное число)?', 'uk': 'Як сказати «мої ключі» (множина)?', 'en': 'How do you say “my keys” (plural)?', 'fr': 'Comment dit-on « my keys » (pluriel) en français ?'},
            [('mes clés', True), ('ma clés', False), ('mon clés', False), ('nos clés', False)],
        ),
        (
            {'ru': 'Как сказать «наш город» (город — жен. род, la ville)?', 'uk': 'Як сказати «наше місто» (la ville)?', 'en': 'How do you say “our city” (la ville)?', 'fr': 'Comment dit-on « our city » en français ?'},
            [('notre ville', True), ('nos ville', False), ('votre ville', False), ('leur ville', False)],
        ),
        (
            {'ru': 'Как сказать «их дети» (множественное число)?', 'uk': 'Як сказати «їхні діти» (множина)?', 'en': 'How do you say “their children” (plural)?', 'fr': 'Comment dit-on « their children » en français ?'},
            [('leurs enfants', True), ('leur enfants', False), ('vos enfants', False), ('nos enfants', False)],
        ),
        (
            {'ru': 'Как сказать «твоя книга» (le livre — муж. род)?', 'uk': 'Як сказати «твоя книга» (le livre — чол. рід)?', 'en': 'How do you say “your book” (informal, le livre)?', 'fr': 'Comment dit-on « your book » (tu, le livre) ?'},
            [('ton livre', True), ('ta livre', False), ('tes livre', False), ('son livre', False)],
        ),
    ],
    'lesson-demonstratives': [
        (
            {'ru': 'Выберите указательное местоимение: «___ livre est intéressant.» (муж. род)', 'uk': 'Оберіть вказівний займенник: «___ livre est intéressant.» (чол. рід)', 'en': 'Choose the demonstrative: “___ livre est intéressant.” (masc.)', 'fr': 'Choisissez le démonstratif : « ___ livre est intéressant. »'},
            [('Ce', True), ('Cet', False), ('Cette', False), ('Ces', False)],
        ),
        (
            {'ru': 'Какую форму используют перед мужским родом на гласную/немую h: «___ hôtel»?', 'uk': 'Яку форму використовують перед чоловічим родом на голосну/німу h: «___ hôtel»?', 'en': 'Which form is used before masculine vowel/silent h: “___ hôtel”?', 'fr': 'Quelle forme utilise-t-on devant « hôtel » ?'},
            [('Cet hôtel', True), ('Ce hôtel', False), ('Cette hôtel', False), ('Ces hôtel', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «___ rue est très calme.» (жен. род)', 'uk': 'Оберіть правильну форму: «___ rue est très calme.» (жін. рід)', 'en': 'Choose the right form: “___ rue est très calme.” (fem.)', 'fr': 'Choisissez la bonne forme : « ___ rue est très calme. »'},
            [('Cette', True), ('Ce', False), ('Cet', False), ('Ces', False)],
        ),
        (
            {'ru': 'Выберите форму множественного числа: «___ croissants sont chauds.»', 'uk': 'Оберіть форму множини: «___ croissants sont chauds.»', 'en': 'Choose the plural demonstrative: “___ croissants sont chauds.”', 'fr': 'Choisissez la forme plurielle : « ___ croissants sont chauds. »'},
            [('Ces', True), ('Ce', False), ('Cet', False), ('Cette', False)],
        ),
        (
            {'ru': 'Выберите правильную форму перед «ami» (муж. род на гласную):', 'uk': 'Оберіть правильну форму перед «ami» (чол. рід на голосну):', 'en': 'Choose the right form before “ami” (masc. vowel):', 'fr': 'Choisissez la bonne forme devant « ami » :'},
            [('Cet ami', True), ('Ce ami', False), ('Cette ami', False), ('Ces ami', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «___ idée est excellente !» (жен. род)', 'uk': 'Оберіть правильну форму: «___ idée est excellente !» (жін. рід)', 'en': 'Choose the right form: “___ idée est excellente !” (fem.)', 'fr': 'Choisissez la bonne forme : « ___ idée est excellente ! »'},
            [('Cette', True), ('Cet', False), ('Ce', False), ('Ces', False)],
        ),
    ],
    'lesson-pronouns-cod-coi': [
        (
            {'ru': 'Замените прямое дополнение (COD): «Je vois Marie → Je ___ vois.»', 'uk': 'Замініть прямий додаток (COD): «Je vois Marie → Je ___ vois.»', 'en': 'Replace the direct object (COD): “Je vois Marie → Je ___ vois.”', 'fr': 'Remplacez le COD : « Je vois Marie → Je ___ vois. »'},
            [('la', True), ('lui', False), ('le', False), ('leur', False)],
        ),
        (
            {'ru': 'Замените косвенное дополнение (COI): «Je parle à Paul → Je ___ parle.»', 'uk': 'Замініть непрямий додаток (COI): «Je parle à Paul → Je ___ parle.»', 'en': 'Replace the indirect object (COI): “Je parle à Paul → Je ___ parle.”', 'fr': 'Remplacez le COI : « Je parle à Paul → Je ___ parle. »'},
            [('lui', True), ('le', False), ('la', False), ('les', False)],
        ),
        (
            {'ru': 'Замените косвенное дополнение во множественном числе: «Je téléphone à mes parents → Je ___ téléphone.»', 'uk': 'Замініть непрямий додаток у множині: «Je téléphone à mes parents → Je ___ téléphone.»', 'en': 'Replace the plural COI: “Je téléphone à mes parents → Je ___ téléphone.”', 'fr': 'Remplacez le COI pluriel : « Je téléphone à mes parents → Je ___ téléphone. »'},
            [('leur', True), ('les', False), ('lui', False), ('eux', False)],
        ),
        (
            {'ru': 'Замените COD во множественном числе: «J’achète ces billets → Je ___ achète.»', 'uk': 'Замініть COD у множині: «J’achète ces billets → Je ___ achète.»', 'en': 'Replace the plural COD: “J’achète ces billets → Je ___ achète.”', 'fr': 'Remplacez le COD pluriel : « J’achète ces billets → Je ___ achète. »'},
            [('les', True), ('leur', False), ('lui', False), ('le', False)],
        ),
        (
            {'ru': 'Как сказать «Он меня понимает»?', 'uk': 'Як сказати «Він мене розуміє»?', 'en': 'How do you say “He understands me”?', 'fr': 'Comment dit-on « He understands me » en français ?'},
            [('Il me comprend', True), ('Il moi comprend', False), ('Il comprend me', False), ('Il lui comprend', False)],
        ),
        (
            {'ru': 'Замените COD перед гласной: «J’aime ce film → Je ___ aime.»', 'uk': 'Замініть COD перед голосною: «J’aime ce film → Je ___ aime.»', 'en': 'Replace the COD before a vowel: “J’aime ce film → Je ___ aime.”', 'fr': 'Remplacez le COD devant une voyelle : « J’aime ce film → Je ___ aime. »'},
            [('Je l’aime', True), ('Je le aime', False), ('Je lui aime', False), ('Je y aime', False)],
        ),
    ],
    'lesson-pronouns-y-en': [
        (
            {'ru': 'Замените место: «Je vais à Bruges → J’___ vais.»', 'uk': 'Замініть місце: «Je vais à Bruges → J’___ vais.»', 'en': 'Replace the place: “Je vais à Bruges → J’___ vais.”', 'fr': 'Remplacez le lieu : « Je vais à Bruges → J’___ vais. »'},
            [('y', True), ('en', False), ('le', False), ('lui', False)],
        ),
        (
            {'ru': 'Замените количество с «de»: «Tu bois du café ? — Oui, j’___ bois.»', 'uk': 'Замініть кількість з «de»: «Tu bois du café ? — Oui, j’___ bois.»', 'en': 'Replace the quantity with “de”: “Tu bois du café ? — Oui, j’___ bois.”', 'fr': 'Remplacez la quantité : « Tu bois du café ? — Oui, j’___ bois. »'},
            [('en', True), ('y', False), ('le', False), ('la', False)],
        ),
        (
            {'ru': 'Замените с числом: «Vous avez des enfants ? — Oui, j’___ ai deux.»', 'uk': 'Замініть з числом: «Vous avez des enfants ? — Oui, j’___ ai deux.»', 'en': 'Complete with a number: “Vous avez des enfants ? — Oui, j’___ ai deux.”', 'fr': 'Complétez : « Vous avez des enfants ? — Oui, j’___ ai deux. »'},
            [('en', True), ('y', False), ('les', False), ('leur', False)],
        ),
        (
            {'ru': 'Замените «penser à quelque chose»: «Tu penses à ton examen ? — Oui, j’___ pense.»', 'uk': 'Замініть «penser à quelque chose»: «Tu penses à ton examen ? — Oui, j’___ pense.»', 'en': 'Replace “à ton examen”: “Tu penses à ton examen ? — Oui, j’___ pense.”', 'fr': 'Remplacez « à ton examen » : « Oui, j’___ pense. »'},
            [('y', True), ('en', False), ('le', False), ('lui', False)],
        ),
        (
            {'ru': 'Замените «parler de»: «Vous parlez de ce projet ? — Oui, nous ___ parlons.»', 'uk': 'Замініть «parler de»: «Vous parlez de ce projet ? — Oui, nous ___ parlons.»', 'en': 'Replace “de ce projet”: “Vous parlez de ce projet ? — Oui, nous ___ parlons.”', 'fr': 'Remplacez « de ce projet » : « Oui, nous ___ parlons. »'},
            [('en', True), ('y', False), ('le', False), ('lui', False)],
        ),
        (
            {'ru': 'Замените место с «chez»: «Elle reste chez elle → Elle ___ reste.»', 'uk': 'Замініть місце з «chez»: «Elle reste chez elle → Elle ___ reste.»', 'en': 'Replace “chez elle”: “Elle reste chez elle → Elle ___ reste.”', 'fr': 'Remplacez « chez elle » : « Elle ___ reste. »'},
            [('y', True), ('en', False), ('la', False), ('lui', False)],
        ),
    ],
    'lesson-aller': [
        (
            {'ru': 'Выберите правильную форму aller: «Je ___ à la gare.»', 'uk': 'Оберіть правильну форму aller: «Je ___ à la gare.»', 'en': 'Choose the right form of aller: “Je ___ à la gare.”', 'fr': 'Choisissez la bonne forme d’aller : « Je ___ à la gare. »'},
            [('vais', True), ('vas', False), ('va', False), ('allez', False)],
        ),
        (
            {'ru': 'Выберите правильную форму aller: «Ils ___ au cinéma ce soir.»', 'uk': 'Оберіть правильну форму aller: «Ils ___ au cinéma ce soir.»', 'en': 'Choose the right form of aller: “Ils ___ au cinéma ce soir.”', 'fr': 'Choisissez la bonne forme d’aller : « Ils ___ au cinéma ce soir. »'},
            [('vont', True), ('sont', False), ('allons', False), ('va', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Nous ___ à Gand samedi.»', 'uk': 'Оберіть правильну форму: «Nous ___ à Gand samedi.»', 'en': 'Choose the right form: “Nous ___ à Gand samedi.”', 'fr': 'Choisissez la bonne forme : « Nous ___ à Gand samedi. »'},
            [('allons', True), ('allez', False), ('vont', False), ('vais', False)],
        ),
        (
            {'ru': 'Как сказать «Я собираюсь поужинать» (Futur Proche)?', 'uk': 'Як сказати «Я збираюся повечеряти» (Futur Proche)?', 'en': 'How do you say “I am going to have dinner” (Futur Proche)?', 'fr': 'Comment forme-t-on le futur proche de « dîner » avec « je » ?'},
            [('Je vais dîner', True), ('Je vais dîne', False), ('J’ai dîner', False), ('Je suis dîner', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Vous ___ bien ?»', 'uk': 'Оберіть правильну форму: «Vous ___ bien ?»', 'en': 'Choose the right form: “Vous ___ bien ?”', 'fr': 'Choisissez la bonne forme : « Vous ___ bien ? »'},
            [('allez', True), ('allons', False), ('vont', False), ('vas', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Tu ___ où ?»', 'uk': 'Оберіть правильну форму: «Tu ___ où ?»', 'en': 'Choose the right form: “Tu ___ où ?”', 'fr': 'Choisissez la bonne forme : « Tu ___ où ? »'},
            [('vas', True), ('vais', False), ('va', False), ('allez', False)],
        ),
    ],
    'lesson-faire': [
        (
            {'ru': 'Выберите правильную форму faire: «Vous ___ du sport ?»', 'uk': 'Оберіть правильну форму faire: «Vous ___ du sport ?»', 'en': 'Choose the right form of faire: “Vous ___ du sport ?”', 'fr': 'Choisissez la bonne forme de faire : « Vous ___ du sport ? »'},
            [('faites', True), ('faisez', False), ('font', False), ('faisons', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Ils ___ les courses.»', 'uk': 'Оберіть правильну форму: «Ils ___ les courses.»', 'en': 'Choose the right form: “Ils ___ les courses.”', 'fr': 'Choisissez la bonne forme : « Ils ___ les courses. »'},
            [('font', True), ('vont', False), ('faites', False), ('fait', False)],
        ),
        (
            {'ru': 'Как сказать «Сегодня хорошая погода» с глаголом faire?', 'uk': 'Як сказати «Сьогодні гарна погода» з дієсловом faire?', 'en': 'How do you say “The weather is nice today” with faire?', 'fr': 'Comment dit-on qu’il y a du beau temps avec « faire » ?'},
            [('Il fait beau aujourd’hui', True), ('Il est beau aujourd’hui', False), ('Il a beau aujourd’hui', False), ('Il va beau aujourd’hui', False)],
        ),
        (
            {'ru': 'Что означает «faire la cuisine»?', 'uk': 'Що означає «faire la cuisine»?', 'en': 'What does “faire la cuisine” mean?', 'fr': 'Que signifie « faire la cuisine » ?'},
            [
                ({'ru': 'Готовить еду', 'uk': 'Готувати їжу', 'en': 'To cook', 'fr': 'Préparer les repas'}, True),
                ({'ru': 'Мыть посуду', 'uk': 'Мити посуд', 'en': 'To wash dishes', 'fr': 'Laver la vaisselle'}, False),
                ({'ru': 'Делать уборку', 'uk': 'Робити прибирання', 'en': 'To clean the house', 'fr': 'Nettoyer la maison'}, False),
                ({'ru': 'Ходить за покупками', 'uk': 'Ходити за покупками', 'en': 'To go grocery shopping', 'fr': 'Acheter des provisions'}, False),
            ],
        ),
        (
            {'ru': 'Выберите правильную форму: «Nous ___ une promenade.»', 'uk': 'Оберіть правильну форму: «Nous ___ une promenade.»', 'en': 'Choose the right form: “Nous ___ une promenade.”', 'fr': 'Choisissez la bonne forme : « Nous ___ une promenade. »'},
            [('faisons', True), ('faites', False), ('font', False), ('fais', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «Je ___ attention.»', 'uk': 'Оберіть правильну форму: «Je ___ attention.»', 'en': 'Choose the right form: “Je ___ attention.”', 'fr': 'Choisissez la bonne forme : « Je ___ attention. »'},
            [('fais', True), ('fait', False), ('faites', False), ('font', False)],
        ),
    ],
    'lesson-modals': [
        (
            {'ru': 'Как сказать «Я могу вам помочь» (pouvoir)?', 'uk': 'Як сказати «Я можу вам допомогти» (pouvoir)?', 'en': 'How do you say “I can help you” (pouvoir)?', 'fr': 'Comment conjugue-t-on « pouvoir » avec « je » ?'},
            [('Je peux vous aider', True), ('Je peut vous aider', False), ('Je veux vous aider', False), ('Je dois vous aider', False)],
        ),
        (
            {'ru': 'Как сказать «Я должен работать завтра» (devoir)?', 'uk': 'Як сказати «Я маю працювати завтра» (devoir)?', 'en': 'How do you say “I must work tomorrow” (devoir)?', 'fr': 'Comment conjugue-t-on « devoir » avec « je » ?'},
            [('Je dois travailler demain', True), ('Je doit travailler demain', False), ('Je peux travailler demain', False), ('Je veux travailler demain', False)],
        ),
        (
            {'ru': 'Выберите форму vouloir: «Ils ___ apprendre le français.»', 'uk': 'Оберіть форму vouloir: «Ils ___ apprendre le français.»', 'en': 'Choose the form of vouloir: “Ils ___ apprendre le français.”', 'fr': 'Choisissez la forme de vouloir : « Ils ___ apprendre le français. »'},
            [('veulent', True), ('voulent', False), ('peuvent', False), ('doivent', False)],
        ),
        (
            {'ru': 'Выберите форму pouvoir: «Nous ___ venir à 18h.»', 'uk': 'Оберіть форму pouvoir: «Nous ___ venir à 18h.»', 'en': 'Choose the form of pouvoir: “Nous ___ venir à 18h.”', 'fr': 'Choisissez la forme de pouvoir : « Nous ___ venir à 18h. »'},
            [('pouvons', True), ('peuvons', False), ('voulons', False), ('devons', False)],
        ),
        (
            {'ru': 'Выберите форму devoir: «Vous ___ signer ici.»', 'uk': 'Оберіть форму devoir: «Vous ___ signer ici.»', 'en': 'Choose the form of devoir: “Vous ___ signer ici.”', 'fr': 'Choisissez la forme de devoir : « Vous ___ signer ici. »'},
            [('devez', True), ('doivez', False), ('pouvez', False), ('voulez', False)],
        ),
        (
            {'ru': 'Какая вежливая форма «Я хотел бы...» используется в кафе?', 'uk': 'Яка ввічлива форма «Я хотів би...» використовується в кафе?', 'en': 'Which polite form of “I would like...” is used in a café?', 'fr': 'Quelle forme polie utilise-t-on au café ?'},
            [('Je voudrais', True), ('Je veux', False), ('Je dois', False), ('Je peux', False)],
        ),
    ],
    'lesson-futur-proche': [
        (
            {'ru': 'Как образуется Futur Proche?', 'uk': 'Як утворюється Futur Proche?', 'en': 'How is the Futur Proche formed?', 'fr': 'Comment forme-t-on le futur proche ?'},
            [('aller (présent) + infinitif', True), ('avoir + participe passé', False), ('être + participe passé', False), ('venir de + infinitif', False)],
        ),
        (
            {'ru': 'Выберите правильное предложение в Futur Proche:', 'uk': 'Оберіть правильне речення у Futur Proche:', 'en': 'Choose the correct Futur Proche sentence:', 'fr': 'Choisissez la phrase correcte au futur proche :'},
            [('Nous allons visiter Bruges demain.', True), ('Nous allons visitons Bruges demain.', False), ('Nous avons visiter Bruges demain.', False), ('Nous sommes visiter Bruges demain.', False)],
        ),
        (
            {'ru': 'Как поставить Futur Proche в отрицание: «Я не буду смотреть ТВ»?', 'uk': 'Як поставити Futur Proche у заперечення: «Я не буду дивитися ТБ»?', 'en': 'How do you negate Futur Proche: “I am not going to watch TV”?', 'fr': 'Comment met-on le futur proche à la forme négative ?'},
            [('Je ne vais pas regarder la télé', True), ('Je vais ne pas regarder la télé', False), ('Je ne regarder pas vais la télé', False), ('Je pas vais regarder la télé', False)],
        ),
        (
            {'ru': 'Дополните: «Elle ___ prendre le train à 9h.»', 'uk': 'Доповніть: «Elle ___ prendre le train à 9h.»', 'en': 'Complete: “Elle ___ prendre le train à 9h.”', 'fr': 'Complétez : « Elle ___ prendre le train à 9h. »'},
            [('va', True), ('vas', False), ('vais', False), ('vont', False)],
        ),
        (
            {'ru': 'Дополните: «Ils ___ déménager le mois prochain.»', 'uk': 'Доповніть: «Ils ___ déménager le mois prochain.»', 'en': 'Complete: “Ils ___ déménager le mois prochain.”', 'fr': 'Complétez : « Ils ___ déménager le mois prochain. »'},
            [('vont', True), ('allons', False), ('va', False), ('allez', False)],
        ),
        (
            {'ru': 'Дополните: «Tu ___ appeler le médecin ?»', 'uk': 'Доповніть: «Tu ___ appeler le médecin ?»', 'en': 'Complete: “Tu ___ appeler le médecin ?”', 'fr': 'Complétez : « Tu ___ appeler le médecin ? »'},
            [('vas', True), ('va', False), ('vais', False), ('allez', False)],
        ),
    ],
    'lesson-passe-compose': [
        (
            {'ru': 'Какой вспомогательный глагол нужен с «aller» в Passé Composé?', 'uk': 'Яке допоміжне дієслово потрібне з «aller» у Passé Composé?', 'en': 'Which auxiliary verb is used with “aller” in Passé Composé?', 'fr': 'Quel auxiliaire utilise-t-on avec « aller » au passé composé ?'},
            [('être (je suis allé)', True), ('avoir (j’ai allé)', False), ('faire (j’ai fait allé)', False), ('venir (je viens allé)', False)],
        ),
        (
            {'ru': 'Какое причастие (participe passé) у глагола «faire»?', 'uk': 'Який дієприкметник (participe passé) у дієслова «faire»?', 'en': 'What is the past participle of “faire”?', 'fr': 'Quel est le participe passé de « faire » ?'},
            [('fait', True), ('faisé', False), ('fais', False), ('faît', False)],
        ),
        (
            {'ru': 'Выберите правильную форму для девушки: «Marie ___ arrivée tôt.»', 'uk': 'Оберіть правильну форму для дівчини: «Marie ___ arrivée tôt.»', 'en': 'Choose the right auxiliary: “Marie ___ arrivée tôt.”', 'fr': 'Choisissez le bon auxiliaire : « Marie ___ arrivée tôt. »'},
            [('est', True), ('a', False), ('sont', False), ('ont', False)],
        ),
        (
            {'ru': 'Какое причастие у глагола «prendre»?', 'uk': 'Який дієприкметник у дієслова «prendre»?', 'en': 'What is the past participle of “prendre”?', 'fr': 'Quel est le participe passé de « prendre » ?'},
            [('pris', True), ('prendu', False), ('prendé', False), ('prit', False)],
        ),
        (
            {'ru': 'Выберите правильный Passé Composé от «manger»: «Hier, nous ___ au restaurant.»', 'uk': 'Оберіть правильний Passé Composé від «manger»: «Hier, nous ___ au restaurant.»', 'en': 'Choose the right Passé Composé: “Hier, nous ___ au restaurant.”', 'fr': 'Complétez au passé composé : « Hier, nous ___ au restaurant. »'},
            [('avons mangé', True), ('sommes mangé', False), ('avons manger', False), ('mangions', False)],
        ),
    ],
    'lesson-imparfait': [
        (
            {'ru': 'Для чего чаще всего используют L’Imparfait?', 'uk': 'Для чого найчастіше використовують L’Imparfait?', 'en': 'What is L’Imparfait mainly used for?', 'fr': 'À quoi sert principalement l’imparfait ?'},
            [
                ({'ru': 'Описания, привычки и фоновые действия в прошлом', 'uk': 'Описи, звички та фонові дії в минулому', 'en': 'Descriptions, habits, and background actions in the past', 'fr': 'Descriptions, habitudes et actions de fond dans le passé'}, True),
                ({'ru': 'Однократные завершённые события', 'uk': 'Одноразові завершені події', 'en': 'Single completed events', 'fr': 'Actions ponctuelles terminées'}, False),
                ({'ru': 'Планы на будущее', 'uk': 'Плани на майбутнє', 'en': 'Future plans', 'fr': 'Projets futurs'}, False),
                ({'ru': 'Приказы и просьбы', 'uk': 'Накази та прохання', 'en': 'Orders and requests', 'fr': 'Ordres et demandes'}, False),
            ],
        ),
        (
            {'ru': 'Выберите форму Imparfait от «être»: «Quand j’___ petit...»', 'uk': 'Оберіть форму Imparfait від «être»: «Quand j’___ petit...»', 'en': 'Choose the Imparfait of “être”: “Quand j’___ petit...”', 'fr': 'Complétez à l’imparfait : « Quand j’___ petit... »'},
            [('étais', True), ('suis', False), ('ai été', False), ('serai', False)],
        ),
        (
            {'ru': 'Выберите форму Imparfait: «Avant, nous ___ en Belgique.» (habiter)', 'uk': 'Оберіть форму Imparfait: «Avant, nous ___ en Belgique.» (habiter)', 'en': 'Choose the Imparfait: “Avant, nous ___ en Belgique.” (habiter)', 'fr': 'Complétez à l’imparfait : « Avant, nous ___ en Belgique. »'},
            [('habitions', True), ('habitons', False), ('avons habité', False), ('habiterons', False)],
        ),
        (
            {'ru': 'Выберите форму Imparfait: «Il ___ très froid hier soir.» (faire)', 'uk': 'Оберіть форму Imparfait: «Il ___ très froid hier soir.» (faire)', 'en': 'Choose the Imparfait: “Il ___ très froid hier soir.” (faire)', 'fr': 'Complétez à l’imparfait : « Il ___ très froid hier soir. »'},
            [('faisait', True), ('fait', False), ('a fait', False), ('fera', False)],
        ),
        (
            {'ru': 'Какое окончание Imparfait у местоимения «ils / elles»?', 'uk': 'Яке закінчення Imparfait у займенника «ils / elles»?', 'en': 'What is the Imparfait ending for “ils / elles”?', 'fr': 'Quelle est la terminaison de l’imparfait avec « ils / elles » ?'},
            [('-aient', True), ('-ais', False), ('-ions', False), ('-ont', False)],
        ),
        (
            {'ru': 'Выберите форму Imparfait: «Tous les dimanches, tu ___ du vélo.» (faire)', 'uk': 'Оберіть форму Imparfait: «Tous les dimanches, tu ___ du vélo.» (faire)', 'en': 'Choose the Imparfait: “Tous les dimanches, tu ___ du vélo.” (faire)', 'fr': 'Complétez à l’imparfait : « Tous les dimanches, tu ___ du vélo. »'},
            [('faisais', True), ('fais', False), ('as fait', False), ('feras', False)],
        ),
    ],
    'lesson-futur-simple': [
        (
            {'ru': 'Выберите форму Futur Simple от «parler»: «Demain, je ___ avec le directeur.»', 'uk': 'Оберіть форму Futur Simple від «parler»: «Demain, je ___ avec le directeur.»', 'en': 'Choose the Futur Simple of “parler”: “Demain, je ___ avec le directeur.”', 'fr': 'Complétez au futur simple : « Demain, je ___ avec le directeur. »'},
            [('parlerai', True), ('parlais', False), ('parle', False), ('ai parlé', False)],
        ),
        (
            {'ru': 'Какая неправильная основа в Futur Simple у глагола «être»?', 'uk': 'Яка неправильна основа у Futur Simple у дієслова «être»?', 'en': 'What is the irregular Futur Simple stem of “être”?', 'fr': 'Quel est le radical irrégulier de « être » au futur simple ?'},
            [('ser- (je serai)', True), ('êt- (j’êtrai)', False), ('aur- (j’aurai)', False), ('ir- (j’irai)', False)],
        ),
        (
            {'ru': 'Какая форма Futur Simple у глагола «avoir» с «nous»?', 'uk': 'Яка форма Futur Simple у дієслова «avoir» з «nous»?', 'en': 'What is the Futur Simple of “avoir” with “nous”?', 'fr': 'Conjuguez « avoir » au futur simple avec « nous » :'},
            [('nous aurons', True), ('nous avons', False), ('nous serons', False), ('nous avions', False)],
        ),
        (
            {'ru': 'Какая форма Futur Simple у глагола «aller» с «tu»?', 'uk': 'Яка форма Futur Simple у дієслова «aller» з «tu»?', 'en': 'What is the Futur Simple of “aller” with “tu”?', 'fr': 'Conjuguez « aller » au futur simple avec « tu » :'},
            [('tu iras', True), ('tu alleras', False), ('tu vas', False), ('tu allais', False)],
        ),
        (
            {'ru': 'Какая форма Futur Simple у глагола «faire» с «il»?', 'uk': 'Яка форма Futur Simple у дієслова «faire» з «il»?', 'en': 'What is the Futur Simple of “faire” with “il”?', 'fr': 'Conjuguez « faire » au futur simple avec « il » :'},
            [('il fera', True), ('il faira', False), ('il fait', False), ('il faisait', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «L’année prochaine, ils ___ en France.» (partir)', 'uk': 'Оберіть правильну форму: «L’année prochaine, ils ___ en France.» (partir)', 'en': 'Choose the right Futur Simple: “L’année prochaine, ils ___ en France.”', 'fr': 'Complétez au futur simple : « L’année prochaine, ils ___ en France. »'},
            [('partiront', True), ('partaient', False), ('partent', False), ('sont partis', False)],
        ),
    ],
    'lesson-conditionnel': [
        (
            {'ru': 'Как вежливо сказать «Я хотел бы забронировать столик»?', 'uk': 'Як ввічливо сказати «Я хотів би забронювати столик»?', 'en': 'How do you politely say “I would like to book a table”?', 'fr': 'Comment dit-on poliment « I would like to book a table » ?'},
            [('Je voudrais réserver une table', True), ('Je veux réserver une table', False), ('Je voudrai réserver une table', False), ('J’ai voulu réserver une table', False)],
        ),
        (
            {'ru': 'Как вежливо попросить: «Не могли бы вы повторить?»', 'uk': 'Як ввічливо попросити: «Чи не могли б ви повторити?»', 'en': 'How do you politely ask “Could you repeat?”?', 'fr': 'Comment demande-t-on poliment de répéter au conditionnel ?'},
            [('Pourriez-vous répéter ?', True), ('Pouvez-vous répéter ?', False), ('Pourrez-vous répéter ?', False), ('Pouviez-vous répéter ?', False)],
        ),
        (
            {'ru': 'Как дать мягкий совет: «Тебе следовало бы отдохнуть»?', 'uk': 'Як дати м’яку пораду: «Тобі варто було б відпочити»?', 'en': 'How do you give gentle advice: “You should rest”?', 'fr': 'Comment donne-t-on un conseil au conditionnel : « You should rest » ?'},
            [('Tu devrais te reposer', True), ('Tu dois te reposer', False), ('Tu devras te reposer', False), ('Tu as dû te reposer', False)],
        ),
        (
            {'ru': 'Выберите форму Conditionnel от «aimer»: «J’___ visiter Liège.»', 'uk': 'Оберіть форму Conditionnel від «aimer»: «J’___ visiter Liège.»', 'en': 'Choose the Conditionnel of “aimer”: “J’___ visiter Liège.”', 'fr': 'Complétez au conditionnel : « J’___ visiter Liège. »'},
            [('aimerais', True), ('aimerai', False), ('aimais', False), ('aime', False)],
        ),
        (
            {'ru': 'Как образуется Conditionnel Présent?', 'uk': 'Як утворюється Conditionnel Présent?', 'en': 'How is the Conditionnel Présent formed?', 'fr': 'Comment forme-t-on le conditionnel présent ?'},
            [
                ({'ru': 'Основа Futur Simple + окончания Imparfait', 'uk': 'Основа Futur Simple + закінчення Imparfait', 'en': 'Futur Simple stem + Imparfait endings', 'fr': 'Radical du futur simple + terminaisons de l’imparfait'}, True),
                ({'ru': 'Основа Présent + окончания Futur', 'uk': 'Основа Présent + закінчення Futur', 'en': 'Present stem + Future endings', 'fr': 'Radical du présent + terminaisons du futur'}, False),
                ({'ru': 'avoir + participe passé', 'uk': 'avoir + participe passé', 'en': 'avoir + past participle', 'fr': 'avoir + participe passé'}, False),
                ({'ru': 'aller + infinitif', 'uk': 'aller + infinitif', 'en': 'aller + infinitive', 'fr': 'aller + infinitif'}, False),
            ],
        ),
        (
            {'ru': 'Выберите форму Conditionnel: «Si j’avais le temps, je ___ plus.» (voyager)', 'uk': 'Оберіть форму Conditionnel: «Si j’avais le temps, je ___ plus.» (voyager)', 'en': 'Choose the Conditionnel: “Si j’avais le temps, je ___ plus.”', 'fr': 'Complétez : « Si j’avais le temps, je ___ plus. »'},
            [('voyagerais', True), ('voyagerai', False), ('voyage', False), ('ai voyagé', False)],
        ),
    ],
    'lesson-adjectives': [
        (
            {'ru': 'Выберите правильное согласование: «une ___ maison» (большой)', 'uk': 'Оберіть правильне узгодження: «une ___ maison» (великий)', 'en': 'Choose the right agreement: “une ___ maison” (big)', 'fr': 'Choisissez le bon accord : « une ___ maison »'},
            [('grande', True), ('grand', False), ('grands', False), ('grandes', False)],
        ),
        (
            {'ru': 'Где обычно стоят прилагательные цвета (rouge, bleu, vert)?', 'uk': 'Де зазвичай стоять прикметники кольору (rouge, bleu, vert)?', 'en': 'Where are color adjectives usually placed?', 'fr': 'Où place-t-on généralement les adjectifs de couleur ?'},
            [
                ({'ru': 'После существительного (une voiture rouge)', 'uk': 'Після іменника (une voiture rouge)', 'en': 'After the noun (une voiture rouge)', 'fr': 'Après le nom (une voiture rouge)'}, True),
                ({'ru': 'Перед существительным (une rouge voiture)', 'uk': 'Перед іменником (une rouge voiture)', 'en': 'Before the noun (une rouge voiture)', 'fr': 'Avant le nom (une rouge voiture)'}, False),
                ({'ru': 'В начале предложения', 'uk': 'На початку речення', 'en': 'At the start of the sentence', 'fr': 'En début de phrase'}, False),
                ({'ru': 'Только после глагола avoir', 'uk': 'Тільки після дієслова avoir', 'en': 'Only after avoir', 'fr': 'Uniquement après avoir'}, False),
            ],
        ),
        (
            {'ru': 'Какая форма женского рода у прилагательного «beau»?', 'uk': 'Яка форма жіночого роду у прикметника «beau»?', 'en': 'What is the feminine form of “beau”?', 'fr': 'Quel est le féminin de « beau » ?'},
            [('belle', True), ('beaue', False), ('bel', False), ('beaux', False)],
        ),
        (
            {'ru': 'Какая форма женского рода у прилагательного «nouveau»?', 'uk': 'Яка форма жіночого роду у прикметника «nouveau»?', 'en': 'What is the feminine form of “nouveau”?', 'fr': 'Quel est le féminin de « nouveau » ?'},
            [('nouvelle', True), ('nouveaue', False), ('nouvel', False), ('nouveaux', False)],
        ),
        (
            {'ru': 'Выберите правильную форму: «des livres ___» (интересные)', 'uk': 'Оберіть правильну форму: «des livres ___» (цікаві)', 'en': 'Choose the right agreement: “des livres ___” (interesting)', 'fr': 'Choisissez le bon accord : « des livres ___ »'},
            [('intéressants', True), ('intéressant', False), ('intéressante', False), ('intéressantes', False)],
        ),
        (
            {'ru': 'Какое прилагательное обычно ставится ПЕРЕД существительным?', 'uk': 'Який прикметник зазвичай ставиться ПЕРЕД іменником?', 'en': 'Which adjective is usually placed BEFORE the noun?', 'fr': 'Quel adjectif se place généralement AVANT le nom ?'},
            [('petit (un petit café)', True), ('belge (un café belge)', False), ('noir (un café noir)', False), ('chaud (un café chaud)', False)],
        ),
    ],
    'lesson-prepositions': [
        (
            {'ru': 'Как сказать «на столе»?', 'uk': 'Як сказати «на столі»?', 'en': 'How do you say “on the table”?', 'fr': 'Comment dit-on « on the table » en français ?'},
            [('sur la table', True), ('sous la table', False), ('dans la table', False), ('entre la table', False)],
        ),
        (
            {'ru': 'Что означает «en face de la gare»?', 'uk': 'Що означає «en face de la gare»?', 'en': 'What does “en face de la gare” mean?', 'fr': 'Que signifie « en face de la gare » ?'},
            [
                ({'ru': 'Напротив вокзала', 'uk': 'Навпроти вокзалу', 'en': 'Opposite / across from the station', 'fr': 'Juste devant, de l’autre côté de la gare'}, True),
                ({'ru': 'Позади вокзала', 'uk': 'Позаду вокзалу', 'en': 'Behind the station', 'fr': 'Derrière la gare'}, False),
                ({'ru': 'Внутри вокзала', 'uk': 'Всередині вокзалу', 'en': 'Inside the station', 'fr': 'À l’intérieur de la gare'}, False),
                ({'ru': 'Далеко от вокзала', 'uk': 'Далеко від вокзалу', 'en': 'Far from the station', 'fr': 'Loin de la gare'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «рядом с парком»?', 'uk': 'Як сказати «поруч із парком»?', 'en': 'How do you say “next to the park”?', 'fr': 'Comment dit-on « next to the park » ?'},
            [('à côté du parc', True), ('sous le parc', False), ('entre le parc', False), ('dans le parc', False)],
        ),
        (
            {'ru': 'Что означает предлог «sous»?', 'uk': 'Що означає прийменник «sous»?', 'en': 'What does the preposition “sous” mean?', 'fr': 'Que signifie la préposition « sous » ?'},
            [
                ({'ru': 'Под', 'uk': 'Під', 'en': 'Under', 'fr': 'En dessous de'}, True),
                ({'ru': 'Над / на', 'uk': 'Над / на', 'en': 'On / over', 'fr': 'Au-dessus de'}, False),
                ({'ru': 'Перед', 'uk': 'Перед', 'en': 'In front of', 'fr': 'Devant'}, False),
                ({'ru': 'Между', 'uk': 'Між', 'en': 'Between', 'fr': 'Au milieu de deux éléments'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «между банком и почтой»?', 'uk': 'Як сказати «між банком і поштою»?', 'en': 'How do you say “between the bank and the post office”?', 'fr': 'Comment dit-on « between the bank and the post office » ?'},
            [('entre la banque et la poste', True), ('devant la banque et la poste', False), ('derrière la banque et la poste', False), ('chez la banque et la poste', False)],
        ),
        (
            {'ru': 'Какой предлог нужен со страной женского рода: «J’habite ___ Belgique»?', 'uk': 'Який прийменник потрібен із країною жіночого роду: «J’habite ___ Belgique»?', 'en': 'Which preposition is used with a feminine country: “J’habite ___ Belgique”?', 'fr': 'Quelle préposition utilise-t-on devant « Belgique » ?'},
            [('en', True), ('au', False), ('à', False), ('aux', False)],
        ),
    ],
    'lesson-weather': [
        (
            {'ru': 'Как сказать «Идёт дождь» по-французски?', 'uk': 'Як сказати «Йде дощ» французькою?', 'en': 'How do you say “It is raining” in French?', 'fr': 'Comment dit-on « It is raining » en français ?'},
            [('Il pleut', True), ('Il neige', False), ('Il fait chaud', False), ('Il fait soleil', False)],
        ),
        (
            {'ru': 'Как сказать «Холодно»?', 'uk': 'Як сказати «Холодно»?', 'en': 'How do you say “It is cold”?', 'fr': 'Comment décrit-on une température basse ?'},
            [('Il fait froid', True), ('Il est froid', False), ('Il a froid', False), ('Il pleut froid', False)],
        ),
        (
            {'ru': 'Какое время года называется «le printemps»?', 'uk': 'Яка пора року називається «le printemps»?', 'en': 'Which season is “le printemps”?', 'fr': 'Quelle saison vient après l’hiver ?'},
            [
                ({'ru': 'Весна', 'uk': 'Весна', 'en': 'Spring', 'fr': 'Le printemps'}, True),
                ({'ru': 'Осень', 'uk': 'Осінь', 'en': 'Autumn', 'fr': 'L’automne'}, False),
                ({'ru': 'Лето', 'uk': 'Літо', 'en': 'Summer', 'fr': 'L’été'}, False),
                ({'ru': 'Зима', 'uk': 'Зима', 'en': 'Winter', 'fr': 'L’hiver'}, False),
            ],
        ),
        (
            {'ru': 'Какой предлог нужен с «printemps»: «___ printemps, il y a des fleurs»?', 'uk': 'Який прийменник потрібен із «printemps»: «___ printemps, il y a des fleurs»?', 'en': 'Which preposition goes with “printemps”?', 'fr': 'Quelle préposition utilise-t-on devant « printemps » ?'},
            [('Au printemps', True), ('En printemps', False), ('À printemps', False), ('Dans printemps', False)],
        ),
        (
            {'ru': 'Как сказать «Идёт снег»?', 'uk': 'Як сказати «Йде сніг»?', 'en': 'How do you say “It is snowing”?', 'fr': 'Comment dit-on « It is snowing » en français ?'},
            [('Il neige', True), ('Il pleut', False), ('Il vente', False), ('Il gèle', False)],
        ),
        (
            {'ru': 'Что означает «Il y a du vent»?', 'uk': 'Що означає «Il y a du vent»?', 'en': 'What does “Il y a du vent” mean?', 'fr': 'Que signifie « Il y a du vent » ?'},
            [
                ({'ru': 'Ветрено / дует ветер', 'uk': 'Вітряно / дме вітер', 'en': 'It is windy', 'fr': 'Le vent souffle'}, True),
                ({'ru': 'Туманно', 'uk': 'Туманно', 'en': 'It is foggy', 'fr': 'Il y a du brouillard'}, False),
                ({'ru': 'Солнечно', 'uk': 'Сонячно', 'en': 'It is sunny', 'fr': 'Il y a du soleil'}, False),
                ({'ru': 'Гроза', 'uk': 'Гроза', 'en': 'There is a storm', 'fr': 'Il y a un orage'}, False),
            ],
        ),
    ],
    'lesson-house-rooms': [
        (
            {'ru': 'Как по-французски «кухня»?', 'uk': 'Як французькою «кухня»?', 'en': 'How do you say “kitchen” in French?', 'fr': 'Comment appelle-t-on la pièce où l’on prépare les repas ?'},
            [('la cuisine', True), ('la chambre', False), ('le salon', False), ('le couloir', False)],
        ),
        (
            {'ru': 'Что означает «la salle de bains»?', 'uk': 'Що означає «la salle de bains»?', 'en': 'What does “la salle de bains” mean?', 'fr': 'Qu’est-ce que « la salle de bains » ?'},
            [
                ({'ru': 'Ванная комната', 'uk': 'Ванна кімната', 'en': 'Bathroom', 'fr': 'La pièce pour se laver'}, True),
                ({'ru': 'Спальня', 'uk': 'Спальня', 'en': 'Bedroom', 'fr': 'La pièce pour dormir'}, False),
                ({'ru': 'Гостиная', 'uk': 'Вітальня', 'en': 'Living room', 'fr': 'La pièce de séjour'}, False),
                ({'ru': 'Подвал', 'uk': 'Підвал', 'en': 'Basement', 'fr': 'La cave'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «кровать»?', 'uk': 'Як французькою «ліжко»?', 'en': 'How do you say “bed” in French?', 'fr': 'Sur quel meuble dort-on ?'},
            [('le lit', True), ('la chaise', False), ('l’armoire', False), ('le bureau', False)],
        ),
        (
            {'ru': 'Как по-французски «гостиная»?', 'uk': 'Як французькою «вітальня»?', 'en': 'How do you say “living room” in French?', 'fr': 'Comment appelle-t-on la pièce avec le canapé ?'},
            [('le salon', True), ('le grenier', False), ('la cave', False), ('l’entrée', False)],
        ),
        (
            {'ru': 'Что означает «le loyer»?', 'uk': 'Що означає «le loyer»?', 'en': 'What does “le loyer” mean?', 'fr': 'Que signifie « le loyer » ?'},
            [
                ({'ru': 'Арендная плата', 'uk': 'Орендна плата', 'en': 'Rent', 'fr': 'La somme payée chaque mois au propriétaire'}, True),
                ({'ru': 'Ключ от квартиры', 'uk': 'Ключ від квартири', 'en': 'Apartment key', 'fr': 'La clé de l’appartement'}, False),
                ({'ru': 'Этаж', 'uk': 'Поверх', 'en': 'Floor / story', 'fr': 'L’étage'}, False),
                ({'ru': 'Мебель', 'uk': 'Меблі', 'en': 'Furniture', 'fr': 'Les meubles'}, False),
            ],
        ),
        (
            {'ru': 'Как по-французски «окно»?', 'uk': 'Як французькою «вікно»?', 'en': 'How do you say “window” in French?', 'fr': 'Comment dit-on « window » en français ?'},
            [('la fenêtre', True), ('la porte', False), ('le mur', False), ('le toit', False)],
        ),
    ],
    'lesson-clothes': [
        (
            {'ru': 'Как по-французски «обувь / туфли»?', 'uk': 'Як французькою «взуття / туфлі»?', 'en': 'How do you say “shoes” in French?', 'fr': 'Comment dit-on « shoes » en français ?'},
            [('les chaussures', True), ('les chaussettes', False), ('les chemises', False), ('les chapeaux', False)],
        ),
        (
            {'ru': 'Что означает «un manteau»?', 'uk': 'Що означає «un manteau»?', 'en': 'What does “un manteau” mean?', 'fr': 'Qu’est-ce qu’un « manteau » ?'},
            [
                ({'ru': 'Пальто', 'uk': 'Пальто', 'en': 'Coat', 'fr': 'Un vêtement chaud porté en hiver'}, True),
                ({'ru': 'Рубашка', 'uk': 'Сорочка', 'en': 'Shirt', 'fr': 'Une chemise'}, False),
                ({'ru': 'Юбка', 'uk': 'Спідниця', 'en': 'Skirt', 'fr': 'Une jupe'}, False),
                ({'ru': 'Ремень', 'uk': 'Ремінь', 'en': 'Belt', 'fr': 'Une ceinture'}, False),
            ],
        ),
        (
            {'ru': 'Как спросить в магазине «Могу ли я это примерить?»', 'uk': 'Як запитати в магазині «Чи можу я це приміряти?»', 'en': 'How do you ask “Can I try this on?” in a shop?', 'fr': 'Comment demande-t-on d’essayer un vêtement en magasin ?'},
            [('Je peux l’essayer ?', True), ('Je peux l’acheter ?', False), ('Je peux le porter ?', False), ('Je peux le laver ?', False)],
        ),
        (
            {'ru': 'Как по-французски «платье»?', 'uk': 'Як французькою «сукня»?', 'en': 'How do you say “dress” in French?', 'fr': 'Comment dit-on « dress » en français ?'},
            [('une robe', True), ('une jupe', False), ('une veste', False), ('un pull', False)],
        ),
        (
            {'ru': 'Какой глагол используют, чтобы сказать «Я ношу куртку»?', 'uk': 'Яке дієслово використовують, щоб сказати «Я ношу куртку»?', 'en': 'Which verb is used for “I wear a jacket”?', 'fr': 'Quel verbe utilise-t-on pour dire « to wear » un vêtement ?'},
            [('porter (je porte une veste)', True), ('prendre', False), ('faire', False), ('aller', False)],
        ),
        (
            {'ru': 'Как спросить про размер одежды: «У вас есть размер M?»', 'uk': 'Як запитати про розмір одягу: «У вас є розмір M?»', 'en': 'How do you ask about clothing size?', 'fr': 'Quel mot désigne la taille des vêtements (S, M, L) ?'},
            [('la taille', True), ('la pointure', False), ('le prix', False), ('la couleur', False)],
        ),
    ],
    'lesson-market-bakery': [
        (
            {'ru': 'Как вежливо попросить багет в пекарне?', 'uk': 'Як ввічливо попросити багет у пекарні?', 'en': 'How do you politely ask for a baguette at the bakery?', 'fr': 'Comment commande-t-on poliment une baguette à la boulangerie ?'},
            [('Je voudrais une baguette, s’il vous plaît.', True), ('Donne-moi une baguette.', False), ('Je suis une baguette.', False), ('J’ai une baguette.', False)],
        ),
        (
            {'ru': 'Как в Бельгии часто называют «pain au chocolat»?', 'uk': 'Як у Бельгії часто називають «pain au chocolat»?', 'en': 'What is “pain au chocolat” often called in Belgium?', 'fr': 'Comment appelle-t-on souvent le « pain au chocolat » en Belgique ?'},
            [('une couque au chocolat', True), ('une tartelette', False), ('un sablé', False), ('un éclair', False)],
        ),
        (
            {'ru': 'Как спросить на рынке «Сколько стоит килограмм яблок?»', 'uk': 'Як запитати на ринку «Скільки коштує кілограм яблук?»', 'en': 'How do you ask “How much is a kilo of apples?”?', 'fr': 'Comment demande-t-on le prix d’un kilo de pommes ?'},
            [('Combien coûte un kilo de pommes ?', True), ('Où est un kilo de pommes ?', False), ('Quand est un kilo de pommes ?', False), ('Quel kilo de pommes ?', False)],
        ),
        (
            {'ru': 'Что означает «C’est tout, merci» на кассе?', 'uk': 'Що означає «C’est tout, merci» на касі?', 'en': 'What does “C’est tout, merci” mean at checkout?', 'fr': 'Que signifie « C’est tout, merci » chez le commerçant ?'},
            [
                ({'ru': 'Это всё, спасибо', 'uk': 'Це все, дякую', 'en': 'That’s all, thank you', 'fr': 'Je ne souhaite rien d’autre, merci'}, True),
                ({'ru': 'Слишком дорого', 'uk': 'Занадто дорого', 'en': 'Too expensive', 'fr': 'C’est trop cher'}, False),
                ({'ru': 'Дайте пакет', 'uk': 'Дайте пакет', 'en': 'Give me a bag', 'fr': 'Je voudrais un sac'}, False),
                ({'ru': 'Можно картой?', 'uk': 'Можна карткою?', 'en': 'Can I pay by card?', 'fr': 'Je peux payer par carte ?'}, False),
            ],
        ),
        (
            {'ru': 'Как сказать «500 граммов клубники»?', 'uk': 'Як сказати «500 грамів полуниці»?', 'en': 'How do you say “500 grams of strawberries”?', 'fr': 'Comment dit-on « 500 grams of strawberries » ?'},
            [('cinq cents grammes de fraises', True), ('cinq cents grammes des fraises', False), ('cinq cents grammes les fraises', False), ('cinq cents grammes aux fraises', False)],
        ),
        (
            {'ru': 'Как сказать «У вас есть свежий хлеб?»', 'uk': 'Як сказати «У вас є свіжий хліб?»', 'en': 'How do you ask “Do you have fresh bread?”?', 'fr': 'Comment demande-t-on si le pain est frais ?'},
            [('Vous avez du pain frais ?', True), ('Vous êtes du pain frais ?', False), ('Vous faites du pain frais ?', False), ('Vous allez du pain frais ?', False)],
        ),
    ],
}
