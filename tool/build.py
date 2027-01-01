"""Builds the Cat & Duck Studio site (EN at /, RU at /ru/) into the given folder.

Game pages and privacy policies stay on https://wobqqq.github.io/<slug>/."""
import json
import pathlib
import sys
import urllib.request

SITE = pathlib.Path(sys.argv[1])

LOGO = '''<svg class="logo" viewBox="0 0 120 120" role="img" aria-label="Cat &amp; Duck Studio">
  <circle cx="60" cy="60" r="58" fill="var(--logo-bg)"/>
  <path d="M30 60 L28 30 L50 46 Z" fill="#f2994a"/>
  <path d="M90 60 L92 30 L70 46 Z" fill="#f2994a"/>
  <path d="M33 54 L32 37 L45 47 Z" fill="#ffc9a8"/>
  <path d="M87 54 L88 37 L75 47 Z" fill="#ffc9a8"/>
  <ellipse cx="60" cy="72" rx="35" ry="28" fill="#f2994a"/>
  <path d="M44 66 q4 -5 8 0" stroke="#3a2a1e" stroke-width="3.2" fill="none" stroke-linecap="round"/>
  <path d="M68 66 q4 -5 8 0" stroke="#3a2a1e" stroke-width="3.2" fill="none" stroke-linecap="round"/>
  <path d="M57 74 h6 l-3 3.5 z" fill="#c2553a"/>
  <path d="M60 77.5 q-4 5 -8 2 M60 77.5 q4 5 8 2" stroke="#3a2a1e" stroke-width="2.4" fill="none" stroke-linecap="round"/>
  <circle cx="41" cy="77" r="4.5" fill="#ff8f7a" opacity=".55"/>
  <circle cx="79" cy="77" r="4.5" fill="#ff8f7a" opacity=".55"/>
  <path d="M30 76 h-12 M31 82 h-11 M90 76 h12 M89 82 h11" stroke="#3a2a1e" stroke-width="1.8" stroke-linecap="round" opacity=".55"/>
  <g transform="translate(60 26) rotate(-6)">
    <ellipse cx="0" cy="10" rx="17" ry="11" fill="#ffd25a"/>
    <circle cx="-4" cy="-4" r="10" fill="#ffd25a"/>
    <path d="M-14 -4 q-9 1 -10 4 q6 2 11 0 z" fill="#f28c28"/>
    <circle cx="-6" cy="-6" r="2" fill="#3a2a1e"/>
    <path d="M6 6 q8 -6 12 2 q-6 4 -12 2 z" fill="#f5bf2e"/>
  </g>
</svg>'''

GAMES = [
    ('vkusnyj-kruiz', 'game', {
        'ru': ('Вкусный Круиз: Игра Ресторан', 'Старый лайнер «Ложка» идёт вокруг света, и в каждом порту на борт поднимаются новая кухня и очередь голодных гостей. Жарь котлеты, вовремя поворачивай пиццу, встряхивай вок, скручивай роллы и подавай в ритм, чтобы комбо звенело, а колокол готовил всё мгновенно. 480 смен, 12 кухонь, 130 блюд, 14 характеров гостей, одна очень наглая чайка, улучшения, наряды Лолы и книга рецептов, которые можно приготовить дома. Без интернета.'),
        'en': ('Tasty Cruise: Restaurant Game', "The old liner Spoon sails round the world, and every port brings aboard a new kitchen and a line of hungry guests. Grill patties, turn the pizza in time, toss the wok, roll sushi and serve in rhythm until the combos ring and the bell cooks everything at once. 480 shifts, 12 kitchens, 130 dishes, 14 guest personalities, one very bold seagull, upgrades, Lola's outfits and a book of recipes to cook at home. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.tastycruise', '#1E5F8C'),
    ('zvezda-ekrana', 'game', {
        'ru': ('Звезда Экрана: История Славы', 'Автобус высадил тебя в Аврора-Бей с ролью «третья прохожая» в кармане. Проходи пробы, играй сцены пальцем от улыбки к слезам, спасай платье за минуту до выхода, отвечай журналистам и решай, кому доверять. Из твоих сцен складываются фильмы с трейлерами, а из поступков — слава. 96 сцен с выборами, 48 фильмов, 400 вещей, 24 причёски, макияж руками, красная дорожка, свой бренд и четыре дома. Без интернета.'),
        'en': ('Movie Star Story: Rise to Fame', "The bus drops you in Aurora Bay with the part of 'third passer-by' in your pocket. Go to auditions, act with your finger from a smile to tears, save a dress a minute before the entrance, answer reporters and decide whom to trust. Your scenes become movies with trailers, and your choices become fame. 96 scenes with choices, 48 movies, 400 outfits, 24 hairstyles, hands-on makeup, the red carpet, a brand of your own and four homes. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.moviestarstory', '#F0388F'),
    ('modnyj-poedinok', 'game', {
        'ru': ('Модный Поединок: Одевалка', 'Тема объявлена, на часах две спокойные минуты, а соперница уже выбирает туфли. Собери образ под тему и бюджет, сделай макияж и причёску, выйди на подиум и смотри, как голосует зал. После показа видно, за что дали каждый балл. 160 поединков в четырёх столицах моды, 500 вещей, 60 причёсок, 24 соперницы с характером, невеста, обложка, судья и своё ателье. Без интернета.'),
        'en': ('Fashion Duel: Dress Up Queen', "The theme is set, two calm minutes are on the clock, and your rival is already picking shoes. Build a look for the theme and the budget, do makeup and hair, step on the runway and watch the crowd vote. Then see where every point came from. 160 duels in four fashion capitals, 500 items, 60 hairstyles, 24 rivals with a temper, a bride, a magazine cover, a judge and an atelier of your own. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.fashionduel', '#E0287F'),
    ('edinorozhek-zefirka', 'game', {
        'ru': ('Единорожек Зефирка: Уход', 'На балкон упало яйцо из облака, и появилась Зефирка: крошечный единорог, который чихает блёстками. Искупай её в пене или в тягучей слизи, угости лимоном и посмотри, какую рожицу она состроит, спой колыбельную, наряди и позови друзей на торт. От заботы пустое облако превращается в цветущий остров. 12 занятий, 36 рожиц, 60 нарядов, 48 мягких игрушек, 6 мини-игр и 20 раскрасок. Читать не нужно. Без интернета.'),
        'en': ('Baby Unicorn Marshy: Pet Care', 'An egg made of cloud landed on the balcony, and out came Marshy, a tiny unicorn who sneezes glitter. Bathe her in foam or stretchy slime, offer a lemon and watch her face, sing a lullaby, dress her up and invite friends for cake. With your care an empty cloud becomes a blooming island. 12 activities, 36 faces, 60 outfits, 48 squishy toys, 6 mini-games and 20 coloring pages. No reading needed. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.catduck.babyunicornmarshy', '#E0559A'),
    ('salon-krasoty-spa', 'game', {
        'ru': ('Салон Красоты: Спа Подружки', 'Три подруги получили в наследство маленький салон у моря, и клиентки уже ждут: перед свиданием, перед экзаменом, перед золотой свадьбой. Сними золотую маску одним движением, накрась губы пальцем, подстриги прядь за прядью и сдвинь шторку «до и после». 28 процедур, 20 масок, 120 оттенков, 30 причёсок, 60 узоров для ногтей и 300 нарядов, 60 клиенток со своими историями и показы на набережной. Без интернета.'),
        'en': ('Beauty Salon: Spa Makeover', 'Three friends inherit a small salon by the sea, and clients are already waiting: before a date, an exam, a golden wedding. Peel the golden mask off in one move, paint lips with your finger, cut hair lock by lock and slide the before and after curtain. 28 treatments, 20 masks, 120 shades, 30 hairstyles, 60 nail patterns and 300 outfits, 60 clients with their own stories and fashion shows on the promenade. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.catduck.beautysalonspa', '#EE3A90'),
    ('govoryashchaya-koshka', 'game', {
        'ru': ('Говорящая Кошка Бьянка', 'Она приехала в большой город с одним чемоданом и мечтает о своём ателье. Скажи слово — она повторит смешным голосом, проведи помадой — чмокнет в зеркало. Макияж пальцем, 180 вещей с перекраской, 20 причёсок, раскрой и строчка на швейной машинке, 8 занятий в городе, 10 городов с наклейками, 7 мини-игр и письма от бабушки. Без интернета.'),
        'en': ('Talking Cat Bianca: City Style', "She came to the big city with one suitcase and dreams of a fashion studio of her own. Say a word and she repeats it in a funny voice, paint her lips and she kisses the mirror. Finger-painted makeup, 180 items to dye, 20 hairstyles, a sewing machine to stitch on, 8 activities in town, 10 cities with stickers, 7 mini-games and letters from grandmother. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.talkingbianca', '#FF7DB0'),
    ('moj-kotenok', 'game', {
        'ru': ('Мой Котёнок: Живой Питомец', 'Он делает то, что хочет сам: спит вверх лапами, гоняется за солнечным зайчиком, лезет в коробку и роняет кружку со стола. Гладь, чеши за ушком и слушай, как он мурчит в руке. 8 пород со своими характерами, 120 повадок в дневнике, 3 комнаты и 60 вещей, игрушки, забота, приют «Тёплые лапы», 12 трюков, 5 мини-игр и котёнок в твоей комнате через камеру. Без интернета.'),
        'en': ('My Kitten: Real Cat Life', "It does what it wants: sleeps belly up, chases the light dot, climbs into a box and pushes a mug off the table. Pet it, scratch behind the ear and feel it purr in your hand. 8 breeds with characters of their own, 120 habits in the diary, 3 rooms and 60 things, toys, care, the Warm Paws shelter, 12 tricks, 5 mini-games and a kitten in your own room through the camera. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.mykitten', '#FF6FAE'),
    ('istoriya-very', 'game', {
        'ru': ('История Веры: Взрыв Кубиков', 'Утром у Веры были дом, муж и своя кондитерская, вечером — чемодан, две дочки и письмо от незнакомца с тростью. Взрывай кубики, соединяй ракеты и бомбы, пеки пирожные-силы и шаг за шагом возвращай дом. 720 уровней, 12 серий с выборами и тремя концовками, особняк и кондитерская на твой вкус, 150 нарядов и стена правды с уликами. Без интернета.'),
        'en': ('Vera’s Story: Blast Makeover', "In the morning Vera had a home, a husband and her own pastry shop, by night a suitcase, two daughters and a letter from a stranger with a cane. Blast cubes, combine rockets and bombs, bake power-up pastries and win the house back step by step. 720 levels, 12 episodes with choices and three endings, a mansion and a pastry shop to renovate, 150 outfits and a wall of clues. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.verastory', '#F0397E'),
    ('studiya-stilya', 'game', {
        'ru': ('Преображение: Студия Стиля', 'Рита идёт на пробы, Гена на свадьбу дочери, а Инна в шестьдесят восемь решила стать диджеем: все они приходят в студию Сони, чтобы увидеть себя по-новому. Взрывай группы фишек, соединяй ножницы, фен и зеркало и выбирай причёску, цвет, макияж, наряд и комнату. 1000 уровней, 20 клиентов и 60 журнальных обложек, своя студия и гардероб, преображение дня. Без интернета.'),
        'en': ('Makeover Studio: Style Puzzle', "Rita has an audition, Gene has his daughter's wedding, and Inna decided to become a DJ at sixty-eight: they all come to Sonya's studio to see themselves anew. Blast groups of pieces, combine scissors, dryer and mirror, and choose the hair, color, makeup, outfit and room. 1000 levels, 20 clients and 60 magazine covers, a studio and a wardrobe of your own, a daily makeover. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.catduck.makeoverstudio', '#D01C68'),
    ('uborka-i-dekor', 'game', {
        'ru': ('Уборка и Декор: Три в Ряд', 'Зелёная раковина, чёрный матрас и ковёр, про который забыли, какого он цвета. Проведи струёй, и под грязью загорится узор. Доведи до скрипа, собери три в ряд на поле, которое тоже отмывается, и обставь комнату на свой вкус. 190 сцен уборки, 14 инструментов, 1200 уровней, 24 комнаты от кухни до маяка, находки с историями и новый вызов каждый день. Без интернета.'),
        'en': ('Clean and Decor: Match 3 Home', 'A green sink, a black mattress and a rug nobody remembers the color of. One stroke of the washer and a pattern lights up under the dirt. Clean until it squeaks, match three on a board that gets washed too and furnish the room to your taste. 190 cleaning scenes, 14 tools, 1200 levels, 24 rooms from a kitchen to a lighthouse, finds with stories and a new call every day. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.catduck.cleandecor', '#D9607A'),
    ('mini-doma', 'game', {
        'ru': ('Мини Дома: Дизайн и Плитки', 'Целый дом в восемнадцати метрах: собирай плитки по три и обставляй розовый домик, маяк, баржу, трамвай и ещё восемь крошечных домов. Лестница станет шкафом, стол выедет из ступени, кровать спустится с потолка: 72 трансформации раскрываются пальцем. 1000 уровней с хитрыми плитками, три стиля и шесть цветов, у каждого дома свой хозяин и питомец, дождь за окном и вечерний свет. Без интернета.'),
        'en': ('Tiny Homes: Tile Match Design', 'A whole home in eighteen square metres: match three tiles and furnish a pink cottage, a lighthouse, a boat, a tram and eight more tiny homes. Stairs become a wardrobe, a table slides out of a step, the bed comes down from the ceiling: 72 transformations unfold under your finger. 1000 levels with clever tiles, three styles and six colors, an owner and a pet in every home, rain at the window and evening light. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.catduck.tinyhousetiles', '#E0347F'),
    ('kolka-drov', 'game', {
        'ru': ('Колка Дров: Таёжный Мастер', 'Сочная аркада про топор и тайгу: брёвна взлетают, взмах пальца — и две половинки кувыркаются в щепках. Вдоль волокон дерево колется чисто и звонко, поперёк — только мягкое, дуб упирается, а валун лучше обходить. 300 уровней на 12 делянках, 18 пород дерева, «Классика», «Ярмарка» и спокойная «Тихая заимка», Заказ дня, кузница и заимка медведя Потапыча. Без интернета.'),
        'en': ('Wood Chop: Taiga Master', "A juicy arcade about an axe and the taiga: logs fly up, one swipe and two halves tumble through the chips. Along the grain wood splits clean and loud, across it only soft wood gives in, oak fights back, and boulders are to keep off. 300 levels in 12 clearings, 18 kinds of wood, Classic, the Fair and the calm Quiet Camp, an Order of the Day, a smithy and Potapych the bear's camp. Plays offline.")},
     'https://www.rustore.ru/catalog/app/com.woodchop.taigamaster', '#B5481A'),
    ('pobeg-iz-tyurmy', 'game', {
        'ru': ('Побег из Тюрьмы: Паркур СССР', 'Энск, 1983 год. Гимнастку цирка Нику Ветрову подставили, и этой ночью она бежит. Прыгай через нары, проскальзывай под решётками, забегай по стенам и уходи по крышам от прожекторов, а за стеной ждут поезда, милиция и вертолёт. 150 уровней в 10 местах, 30 трюков, 12 образов, 150 улик, комиксы, побег дня и погоня без конца. Без оружия и без интернета.'),
        'en': ('Prison Escape: Parkour Run', 'A Soviet town, 1983. Circus acrobat Nika Vetrova was framed, and tonight she runs. Vault bunks, slide under closing gates, run up walls and cross the roofs between searchlights; trains, police and a helicopter wait beyond the wall. 150 levels in 10 places, 30 tricks, 12 outfits, 150 clues, comics, a daily escape and an endless chase. No weapons, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.prisonescape.parkourrun', '#C8242B'),
    ('anime-raskraska-3d', 'game', {
        'ru': ('Аниме Раскраска по Номерам 3D', 'Аниме-раскраска, в которую можно заглянуть: каждый кадр стоит на световом столе объёмной диорамой. Поворачивай сцену, бери маркер с номером и закрашивай области, хитрые прячутся за героями. Последняя область, и кадр оживает: зажигаются огни, ложатся тени. 100 кадров в 10 сериях, каст героев, своя студия с котом Суми, кадр дня и свободная мастерская. Без интернета.'),
        'en': ('Anime Color by Number 3D', 'An anime coloring game you can look into: every frame stands on a light table as a layered diorama. Turn the scene, pick a numbered marker and fill the areas; the tricky ones hide behind the characters. Fill the last one and the frame comes alive with lights and shading. 100 frames in 10 episodes, a cast of characters, your own studio with Sumi the cat, a daily frame and a free workshop. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.animecolor3d.diorama', '#E0563F'),
    ('slova-torty', 'game', {
        'ru': ('Слова из Букв 3D: Торты', 'Кроссворд, который хочется съесть: веди пальцем по шоколадным буквам на блюдце, и слово ложится на 3D-торт прямо в крем. Крути торт, ищи слова на другой стороне и заполняй ярус за ярусом. 300 уровней и 300 разных тортов, 12 берегов молочной реки с новыми правилами, пеликан Батон, «Торт до небес», торт дня и свой торт. Проиграть нельзя, играть можно без интернета.'),
        'en': ('Word Cakes 3D: Crossword', 'A crossword you want to eat: swipe the chocolate letters on the saucer and the word lands on a 3D cake, right in the cream. Spin the cake, find the words on the far side and fill it tier by tier. 300 levels and 300 different cakes, 12 shores of the Milk River with new rules, Baton the pelican, Cake to the Sky, a cake of the day and a cake of your own. You cannot lose, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.wordcakes3d.game', '#B3202F'),
    ('anime-pazly-3d', 'game', {
        'ru': ('Аниме Пазлы 3D: Куб Сакуры', 'Пазл, который можно покрутить в пальцах: одна аниме-сцена обходит куб со всех сторон, спереди героиня, сзади тот, кого она ждёт, а сверху небо в лепестках. Тащи кусочки на грани, заполняй полку светящимися кубами и собирай карточки героев. 50 сцен в пяти томах, башни, домики и фонари, ночные грани, куб дня и свободный стол, без интернета.'),
        'en': ('Anime Jigsaw 3D: Sakura Cube', 'A jigsaw you can spin in your fingers: one anime scene runs all the way round a cube, the heroine in front, the one she waits for behind and a sky of petals on top. Drag pieces onto the sides, fill a shelf with glowing cubes and collect hero cards. 50 scenes in five volumes, towers, little houses and lanterns, night sides, a cube of the day and a free table, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.animejigsaw3d.sakuracube', '#D9367B'),
    ('skanvordy-detektiv', 'game', {
        'ru': ('Сканворды 3D: Детектив', 'Сканворд на гранях латунного куба-сейфа: поворачивайте его пальцем, слова бегут по кругу и переходят через рёбра, а буквы в кружках складываются в код. Открытый сейф даёт улику, улики называют вора. 12 дел сыщицы Варвары Крутовой и бассета Протокола, 300 сейфов, кабинет, музей диковин и сейф дня. Без интернета.'),
        'en': ('Crossword Cube 3D: Detective', 'A Russian arrow crossword on the faces of a brass cube safe: turn it with your finger, words run right round it and over its edges, and the ringed letters make the code. Every open safe gives a clue, and the clues name the thief. 12 cases, 300 safes, an office to furnish, a museum of curiosities and a safe of the day. The puzzles are in Russian. Plays offline.')},
     'https://www.rustore.ru/catalog/app/com.scanword3d.detective', '#6B4A94'),
    ('robozveri-3d', 'game', {
        'ru': ('Открути Болт 3D: Робозвери', 'Головоломка с винтами в настоящем 3D: крути робозверя пальцем, откручивай цветные винты по кассетам и узнай, что у него внутри. Панели качаются на последнем винте и падают, а вылеченный зверь собирается обратно и уходит жить на остров-зоопарк. 240 пациентов от щенка до дракона, 120 смешных находок, «Скорая» и пациент дня. Без интернета.'),
        'en': ('Screw Puzzle 3D: Robo Zoo', 'A screw puzzle in real 3D: turn a robot animal with your finger, sort its coloured screws into cases and find out what is inside. Panels swing on their last screw and fall off, and the cured animal puts itself back together and moves to an island zoo. 240 patients from a puppy to a dragon, 120 funny finds, an Ambulance mode and a patient of the day. No internet needed.')},
     'https://www.rustore.ru/catalog/app/com.screw3d.robozoo', '#19B5B0'),
    ('tanki-tri-v-ryad', 'game', {
        'ru': ('Танки Три в Ряд: Битвы ВОВ', 'Танковые бои «три в ряд»: ты и соперница ходите на одном поле, танковые фишки заряжают твой отряд из четырёх машин, а снаряды в ряд сразу дают выстрел. Четыре в ряд — лишний ход, пять — ящик со снарядами или авианалёт. 300 боёв в исторических сражениях за СССР или США, 64 машины, 100 разных танков-фишек, ангар, модули, экипаж и камуфляж, без интернета.'),
        'en': ('Tank Match 3: WW2 Battles', 'Match-3 tank battles: you and your rival move on one board, tank tiles charge your squad of four, and shells in a row fire at once. Four in a row give an extra turn, five make a shell crate or an air raid. 300 battles in historic operations for the USSR or the USA, 64 vehicles, 100 different tank tiles, a hangar, modules, crew and camouflage, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.tankmatch3.ww2', '#5B7A2E'),
    ('ritm-pryzhok', 'game', {
        'ru': ('Ритм Прыжок: Барабан Бум', 'Ритм-платформер одним пальцем: барабан Бум в наушниках бежит по Музыкальной стране — по клавишам рояля, струнам арфы и трубам органа. Тапни, чтобы прыгнуть, держи, чтобы лететь: каждое препятствие стоит точно на бит своей музыки. На порталах Бум становится трубой-ракетой, пластинкой, бубном, смычком и тарелкой. 120 уровней в 12 мирах, бесконечный бит, трек дня, гримёрка с 12 барабанами и 60 карточек, без интернета.'),
        'en': ('Rhythm Dash: Drum Cube', 'A one-finger rhythm platformer: Boom the drum, in his headphones, runs across Music Land over piano keys, harp strings and organ pipes. Tap to jump, hold to fly: every obstacle sits right on the beat of its own music. Portals turn Boom into a trumpet rocket, a record, a tambourine, a bow and a cymbal. 120 levels in 12 worlds, an endless beat, a daily track, a dressing room of 12 drums and 60 cards, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.rhythmdash.drumcube', '#E0322B'),
    ('cvetochnaya-dolina', 'game', {
        'ru': ('Заливка 3D: Цветочная Долина', 'Головоломка-заливка на цветочной грядке: свайпни, и божья коровка Пятнышко ползёт по голой земле, оставляя полоску ростков. Замкни петлю, и всё внутри вырастает объёмными кустами цветов, складываясь в картину. Запирай гусениц, жуков и ос в загоны, пока они не перешли тебе дорогу. 240 картин в 12 главах, клумба дня, бесконечный луг, своя долина и 36 друзей, без интернета.'),
        'en': ('Fill It 3D: Flower Valley', 'A fill puzzle on a flower bed: swipe and Spotty the ladybug crawls over bare soil, leaving a line of sprouts. Close a loop and everything inside grows into 3D flower bushes that form a picture. Pen in caterpillars, beetles and wasps before they cross your path. 240 pictures in 12 chapters, a daily flower bed, an endless meadow, your own valley and 36 friends, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.fillit3d.flowervalley', '#43A047'),
    ('krossvordy-elektrichka', 'game', {
        'ru': ('Кроссворды 3D: Электричка', 'Классический кроссворд на 3D-шаре из старой газеты: крути шар, читай вопросы по номерам и вписывай ответы карандашом, а слова бегут кольцами вокруг шара. За окном электрички плывут пейзажи, рядом дремлет Аркадий Палыч. 300 выпусков на 12 маршрутах, вопросы для взрослых, газета дня, перегон на время, счастливые билеты, значки и дача Палыча, без интернета.'),
        'en': ('Crossword 3D: Retro Train', 'A classic crossword on a 3D globe of old newspaper: spin it, read the numbered clues and pencil in the answers as words run in rings around the globe. Landscapes drift past the commuter-train window while Arkady Palych dozes beside you. 300 issues on 12 lines, clues for grown-ups, a daily paper, a timed run, lucky tickets, pins and Palych\'s dacha, plays offline. The puzzles are in Russian.')},
     'https://www.rustore.ru/catalog/app/com.crossword3d.elektrichka', '#178A6A'),
    ('slova-savanna', 'game', {
        'ru': ('Слова из Букв 3D: Саванна', 'Слова из букв в 3D: веди пальцем по бусинам на плетёной тарелке, и найденное слово улетит в объёмный кроссворд из деревянных кубиков акации. Крути кроссворд, заглядывай вглубь, а лишние слова собирай в калебас. 300 уровней в 12 главах, стадо из 60 фигурок зверей, Книга саванны, Сафари на время и Слово дня, без интернета.'),
        'en': ('Word Savanna 3D: Crossword', 'Words from letters in 3D: swipe across the beads of a woven plate and each word you find flies into a 3D crossword of wooden acacia cubes. Spin the crossword, look into its depth and keep extra words in the calabash. 300 levels in 12 chapters, a herd of 60 animal figures, the Savanna Book, a timed Safari and a word of the day, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.wordsavanna3d.game', '#E8732C'),
    ('krestiki-noliki-3d', 'game', {
        'ru': ('Крестики Нолики 3D: Неон', 'Крестики-нолики в 3D на неоновой арене: ставь нолики на клетки куба, цилиндра, бублика или глобуса, крути фигуру и собирай линию раньше соперника-голограммы. Линии огибают рёбра и замыкаются в кольцо, и лазер бежит по кругу через всю фигуру. 21 вид фигур: от тетраэдра, ромба и икосаэдра до мегакуба 10×10×10 и ленты Мёбиуса, 300 уровней в 12 главах с боссами, игра вдвоём на одном телефоне, задачи «Выиграй за N ходов», рейтинг лиги и задача дня, без интернета.'),
        'en': ('Tic Tac Toe 3D: Neon Glow', 'Tic tac toe in 3D in a neon arena: place noughts on a cube, a cylinder, a donut or a globe, spin the shape and complete a line before your hologram rival does. Lines wrap over edges and close into rings, and a laser races all the way round the shape. 21 kinds of shapes, from a tetrahedron, a diamond and an icosahedron to a 10×10×10 megacube and a Möbius strip, 300 levels in 12 chapters with bosses, two players on one phone, "win in N" puzzles, a League rating and a daily puzzle, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.tictactoe3d.neonglow', '#1A0F3D'),
    ('ezhik-v-listyah', 'game', {
        'ru': ('Катись Шарик: Ёжик в Листьях', 'Лабиринт-головоломка в осеннем лесу: свайпни, и ёжик Фыр, свернувшись клубком, катится до первой коряги, насаживая листья на колючки, а за ним остаётся зелёный мох. Остановиться посреди дороги нельзя: найди порядок, при котором пройден каждый тупик, и уложись в наименьшее число перекатов. 240 полян в 12 главах, поляна дня, бесконечная Лесная тропа, нора Фыра и 48 лесных друзей, без интернета.'),
        'en': ('Roll the Ball: Leafy Hedgehog', 'A maze puzzle in an autumn forest: swipe and Fyr the hedgehog curls up and rolls to the next snag, spearing leaves on his spines and leaving green moss behind. You cannot stop halfway: find the order that reaches every dead end in the fewest rolls. 240 glades in 12 chapters, a daily glade, the endless Forest Trail, Fyr\'s burrow and 48 forest friends, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.rollhedgehog.leafmaze', '#C8622A'),
    ('planeta-fonarej', 'game', {
        'ru': ('Слова 3D: Планета Фонарей', 'Филворд на 3D-планете: маленькая ночная планета сложена из шестиугольных плиток с буквами. Веди пальцем по соседним буквам и находи слова, и на плитках зажигаются фонари и вырастают домики. Крути шар: длинные слова уходят за горизонт, а у некоторых есть ложный путь. 300 планет в 12 созвездиях, планета дня, Звездопад на время, словарь фонарщика и своя планетка, без интернета.'),
        'en': ('Word Globe 3D: Lantern Planet', 'A word search on a 3D globe: a tiny night planet is made of hexagon tiles with letters. Trace adjacent letters to find the words, and the tiles light up with lanterns and little houses. Spin the globe: long words go over the horizon, and some have a false path. 300 planets in 12 constellations, a daily planet, timed Starfall, a lamplighter\'s dictionary and your own planet, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.wordglobe3d.lanternplanet', '#2A1F5C'),
    ('raspisnoj-kub', 'game', {
        'ru': ('Блоки 3D: Расписной Куб', 'Блок-пазл на 3D-кубе: на столе мастерской стоит белая шкатулка. Клади плитки-блоки на её грани и поворачивай куб в руках: полный ряд или столбец сгорает, и под ним проступает народная роспись — синие птицы, золотые травы, букеты на чёрном лаке. Гнутые плитки закрывают ряды сразу на двух гранях. 240 шкатулок в 12 главах росписи, шкатулка дня, классический режим, музей и мастерская сороки Пеструшки, без интернета.'),
        'en': ('Block Puzzle 3D: Painted Cube', 'A block puzzle on a 3D cube: a white box sits on the workshop table. Place blocks on its faces and turn the cube in your hands: a full row or column clears and a folk painting shows through — blue birds, golden grass, flowers on black lacquer. Bent tiles clear rows on two faces at once. 240 boxes in 12 painting chapters, a daily box, a classic mode, a museum and Pestrushka the magpie\'s workshop, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.blockpuzzle3d.paintedcube', '#1E3F86'),
    ('pinyaty-3d', 'game', {
        'ru': ('Взрыв Кубиков 3D: Пиньяты', '3D-головоломка на празднике: на площади висят огромные пиньяты из бумажных кубиков. Ставь на прилавок хлопушки нужного цвета, они палят конфетти и лопают свои кубики, а ты крути пиньяту, подставляя нужный бок, пока прилавок не забился. Лопни последний кубик, и выпадет сюрприз. 200 пиньят в 10 главах, пиньята дня, бесконечная Фиеста, 200 сюрпризов и праздничный городок, без интернета.'),
        'en': ('Cube Pop 3D: Pinata Party', 'A festive 3D puzzle: giant pinatas made of paper cubes hang over the square. Put poppers of the right color on the counter, they fire confetti and pop their cubes, and you spin the pinata to show them the right side before the counter fills up. Pop the last cube and a surprise falls out. 200 pinatas in 10 chapters, a daily pinata, the endless Fiesta, 200 surprises and a festive town, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.cubepop3d.pinataparty', '#A81E4E'),
    ('podarochnyj-kub', 'game', {
        'ru': ('Стрелки на Кубе: Подарки', 'Головоломка со стрелками на 3D-кубе: на лесную почту пришли посылки, перевязанные десятками лент. Крути коробку пальцем и тапни ленту, которой ничто не мешает: она побежит по стрелке через рёбра и улетит бантиком. 240 посылок в 12 отделах почты, посылка дня, Ночная сортировка, лесная деревня и 264 подарка, без интернета.'),
        'en': ('Cube Arrows: Gift Unwrap', 'An arrow puzzle on a 3D cube: parcels tied with dozens of ribbons have come to the forest post office. Spin the box with a finger and tap a ribbon nothing blocks: it runs along its arrow over the edges and flies off as a bow. 240 parcels in 12 post office rooms, a daily parcel, Night Sorting, a forest village and 264 gifts, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.unwrapcubegifts.game', '#B5481A'),
    ('ostrova-3d', 'game', {
        'ru': ('3D Раскраска по Номерам', 'Раскраска по номерам в 3D: белые острова из кубиков ждут красок в тёплом море. Выбери краску и веди пальцем, кубики с этим номером вспыхнут цветом. Крути остров, поднимай готовую крышу и раскрашивай комнаты с секретами. 200 островов: маяки, мельницы, деревни и замки, ярмарки на время и шторма, свой архипелаг, без интернета.'),
        'en': ('3D Color by Number: Islands', 'Color by number in 3D: white islands built of cubes wait for paint in a warm sea. Pick a paint and swipe, and the cubes with its number light up in colour. Spin the island, lift the finished roof and paint the rooms with their secrets. 200 islands of lighthouses, mills, villages and castles, timed fairs and storms, your own archipelago, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.voxelislands3d.game', '#2A8BA6'),
    ('tanki-kreposti', 'game', {
        'ru': ('Танки Крафт: Война Блоков', 'Танковая разрушалка в кубическом мире: веди пальцем, поднимай ствол и стреляй по крепостям из блоков. Выбей опору, и башня рухнет на спрятанные пушки Жестяной армии. 23 настоящих танка, 250 боёв в 10 землях, боссы, бой дня, полигон и бонус-зомби, без интернета.'),
        'en': ('Tank Craft: Block War', 'A tank destruction game in a blocky world: drag to aim, raise the barrel and shell fortresses built of blocks. Knock out a support and the tower crashes onto the Tin Army\'s hidden guns. 23 real tanks, 250 battles in 10 lands, bosses, a daily battle, a range and bonus zombies, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.tankblast.cubefortress', '#3E5A2A'),
    ('kosmicheskij-musor', 'game', {
        'ru': ('Разбери 3D: Космическая Свалка', '3D-головоломка на орбите: над Землёй висят спутники, ракеты и роботы из кубиков со стрелками. Крути фигуру, тапни кубик, и он улетит по стрелке в сачок робота Шуши, если путь свободен; на пути сосед — сгорит предохранитель. Загляни за спину и внутрь фигуры. 240 уровней, 200 моделей, вылазка дня, дальний рейс, своя станция и музей, без интернета.'),
        'en': ('Take Apart 3D: Space Junk', 'A 3D puzzle in orbit: satellites, rockets and robots built of cubes with arrows hang over the Earth. Spin the model, tap a cube and it flies off along its arrow into the net of Shusha the robot if the way is clear; a neighbour in the way burns a fuse. Look behind and inside the model. 240 levels, 200 models, a daily run, the far run, your own station and museum, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.spacejunk3d.game', '#14213D'),
    ('snezhki-ldinki', 'game', {
        'ru': ('Шарики и Кирпичи: Пингвины', 'Аркада со снежками: пингвин Пиня целится снежной пушкой, и залп из десятков снежков скачет по полю, раскалывая ледяные глыбы с цифрами. Спаси пингвинят, вмёрзших в лёд, пока льдина не сползла к воде. 240 ледяных рисунков в 12 главах, льдина дня, бесконечная Полярная ночь, своя колония и 60 пингвинят, без интернета.'),
        'en': ('Balls vs Bricks: Ice Penguins', 'A snowball arcade: Pinya the penguin aims his snow cannon, and a volley of dozens of snowballs bounces across the field, cracking numbered blocks of ice. Rescue the penguin chicks frozen inside before the floe slides into the water. 240 ice pictures in 12 chapters, a daily floe, the endless Polar Night, your own colony and 60 chicks, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.iceballspenguins.game', '#16305C'),
    ('shelkovyj-put', 'game', {
        'ru': ('Градиенты Цвета: Шёлковый Путь', 'Цветовая головоломка на Шёлковом пути: переставляй цветные лоскуты, пока платок не ляжет ровным переливом от заката к индиго. Собранный платок становится шёлком и ложится на тюки верблюжонка Финика. 240 уровней в 12 главах, фигурные и сотовые платки, караван дня, бескрайние дюны, свой караван-сарай и 60 красителей, без интернета.'),
        'en': ('Color Gradient: Silk Road', 'A colour puzzle on the Silk Road: swap the colour tiles until the scarf flows smoothly from sunset to indigo. A finished scarf turns into silk and lands on the packs of Finik the camel calf. 240 levels in 12 chapters, shaped and hex scarves, a daily caravan, endless dunes, your own caravanserai and 60 dyes, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.huegradientsilk.game', '#B5273A'),
    ('pchelinye-soty', 'game', {
        'ru': ('Стрелки Соты: Пчёлы', 'Головоломка со стрелками на летней пасеке: в каждой ячейке сот сидит пчела и смотрит в свою сторону. Тапни, и если путь до края свободен, она вылетит к цветам; на пути соседка — ход пропал. 240 уровней на 12 медоносных полях, медовый день, Дикий луг, своя пасека и гербарий, без интернета.'),
        'en': ('Hexa Arrows: Honey Bees', 'An arrow puzzle on a summer apiary: a bee sits in every honeycomb cell, looking her own way. Tap, and if the way to the edge is clear she flies off to the flowers; a neighbour in the way costs the move. 240 levels across 12 honey meadows, a daily honeycomb, the Wild meadow, your own apiary and herbarium, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.hexbeesarrows.game', '#F4A422'),
    ('syrnyj-labirint', 'game', {
        'ru': ('Лабиринты: Сырный Замок', 'Лабиринты, прорезанные в сырных головах: веди пальцем красную нить, и мышонок-рыцарь Сырник побежит по ней мимо сонных котов-сторожей к сырной зале. Мир живёт по тактам: мостики поднимаются, кольца башни поворачиваются. 240 уровней в 12 главах, квадратные, круглые и сотовые лабиринты, дозор дня, подземелья, свой замок, без интернета.'),
        'en': ('Mazes: Cheese Castle', 'Mazes cut into giant cheese wheels: draw a red thread with your finger and Sir Cheesy the mouse knight runs along it past sleepy guard cats to the cheese hall. The world moves in beats: bridges rise, tower rings turn. 240 levels in 12 chapters, square, round and honeycomb mazes, a daily patrol, dungeons, a castle of your own, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.cheesemazemouse.game', '#3A2C6B'),
    ('zheleynyy-zator', 'game', {
        'ru': ('Желейный Затор: Блоки', 'Головоломка с цветными блоками: тяни пальцем дрожащее желе, и каждый блок проскальзывает в ворота своего цвета. Найди порядок и разгрузи затор: 250 уровней в 10 цехах кондитерской, витрина подарков, 36 мармеладных мишек, подарок дня, без таймера и без интернета.'),
        'en': ('Jelly Jam: Block Escape', 'A colour block puzzle: drag wobbly jelly and each block squeezes out through the gate of its colour. Find the order and clear the jam: 250 levels in 10 candy workshops, a gift shop window, 36 jelly bears, a daily gift, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.jellyjamescape.game', '#FF8A2A'),
    ('almaznaya-mozaika', 'game', {
        'ru': ('Алмазная Мозаика: Клад Дракона', 'Алмазная мозаика в уютной пещере дракончика Огонька: выбирай мешочек и веди пальцем по картине, самоцветы сами ложатся на свои значки. Порядок цветов решает, уложишься ли в мазки. 200 картин в 10 залах, свободная кладка больших картин, мозаика дня, сокровищница растёт с каждой картиной, без интернета.'),
        'en': ('Diamond Painting: Dragon Hoard', 'Diamond painting in the cosy cave of Ogonyok the little dragon: pick a pouch and swipe across the picture, the gems land on their numbers by themselves. The order of colours decides whether you fit the strokes. 200 pictures in 10 halls, free painting of big pictures, a daily mosaic, a hoard that grows with every picture, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.diamonddragonhoard.game', '#E0892A'),
    ('muravinye-tropy', 'game', {
        'ru': ('Соедини Точки: Муравейник', 'Соедини гнёзда одного цвета подземными ходами: ходы не пересекаются, а вся земля должна быть прокопана, и по готовым ходам побегут муравьи своих семей. 200 уровней на 10 этажах муравейника, ровно одно решение у каждого, ход дня, свой растущий муравейник, бригадир Кузя с подсказками, без интернета.'),
        'en': ('Connect Dots: Ant Trails', 'Link the nests of one colour with underground tunnels: tunnels never cross, every cell of soil is dug, and the ants of each family run along their tunnels. 200 levels on 10 floors of the anthill, exactly one solution each, a daily dig, an anthill of your own that grows, hints from Kuzya the foreman, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.anttrailsconnect.game', '#5B8C3A'),
    ('tangram-origami', 'game', {
        'ru': ('Танграм: Оригами', 'Танграм из треугольников: заполни силуэт журавлика, лисы или лягушки кусочками цветной бумаги, точно, без пустот, и он сложится в настоящую фигурку оригами для твоего бумажного сада. 200 уровней в десяти зонах сада, поворот, переворот и двусторонняя бумага, фигурка дня, журавлик Юки с подсказками, без интернета.'),
        'en': ('Tangram: Origami', 'A triangle tangram: fill the silhouette of a crane, a fox or a frog with pieces of coloured paper, exactly, no gaps, and it folds into real origami for your paper garden. 200 levels in ten garden areas, turning, flipping and two-sided paper, a daily figure, hints from Yuki the paper crane, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.tangramorigami.game', '#1D2A4D'),
    ('albom-naklejek', 'game', {
        'ru': ('Пиксель Пазл: Альбом Наклеек', 'Собирай пиксельные картинки из цветных кусочков, подбирая их по форме и по цвету: когда встанет последний, картинка заблестит, отклеится и прилипнет в альбом. 200 наклеек на 10 страницах, страница оживает и становится голографической, наклейка дня, хомяк Бусик с подсказками, без интернета.'),
        'en': ('Pixel Puzzle: Sticker Album', 'Build pixel pictures from coloured pieces, matching shape and colour: when the last one clicks in, the picture shines, peels off and sticks into your album. 200 stickers on 10 pages, full pages come alive and turn holographic, a daily sticker, Busik the hamster with hints, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.pixelstickeralbum.game', '#FF5FA2'),
    ('siluety', 'game', {
        'ru': ('Силуэты из Блоков: Игрушки', 'Собери силуэт деревянной игрушки из брусков разной формы, точно, без пустот и лишнего, и игрушка оживёт: медведь стучит молотом, курочки клюют, конь качается. 300 уровней в 15 ярмарках, своя ярмарка с каруселью, заказ дня, без таймера и без интернета.'),
        'en': ('Silhouette Blocks: Wooden Toys', 'Fill a wooden toy\'s silhouette with blocks of different shapes, exactly, no gaps and nothing sticking out, and the toy comes alive: the bear hits the anvil, the hens peck, the horse rocks. 300 levels in 15 fairs, a fair of your own with a carousel, a daily order, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.silhouettetoys.game', '#C8322B'),
    ('teatr-skazok', 'game', {
        'ru': ('Японские Кроссворды: Сказки', 'Японские кроссворды, в которых числа превращаются в картинку. Чёрно-белые становятся фигурами теневого театра, цветные — расписными декорациями, а собранный альбом сказки мышонок Тиша играет как спектакль. 40 сказок и больше тысячи головоломок от 5×5 до 30×30, суфлёр с подсказками, афиша дня, без интернета.'),
        'en': ('Nonograms: Fairy Tale Theater', 'Nonograms where numbers turn into a picture. Black and white ones become shadow theater figures, color ones become painted scenery, and a finished fairy tale album is staged as a play by Tisha the mouse. 40 fairy tales and over a thousand puzzles from 5×5 to 30×30, a prompter with hints, a daily poster, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.nonogramtheater.game', '#8E1B2E'),
    ('koralovye-linii', 'game', {
        'ru': ('Линии Красок: Коралловый Риф', 'Поставь свои точки на ветви побелевших кораллов и пусти краску: она бежит по линиям, делится на развилках и останавливается, встретив краску соседа. Займи нужную долю, и риф оживёт. 240 уровней в 12 главах, течение дня, свой риф и 60 обитателей, морской конёк Гоша с подсказками, без интернета.'),
        'en': ('Paint Lines: Coral Reef', 'Place your dots on bleached coral branches and let the paint go: it runs along the lines, splits at forks and stops where it meets a rival\'s paint. Claim enough of the lines and the reef comes alive. 240 levels in 12 chapters, a daily current, your own reef and 60 sea creatures, hints from Gosha the seahorse, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.paintlinescoral.game', '#1FA2B8'),
    ('kalejdoskop', 'game', {
        'ru': ('Залей Цветом: Калейдоскоп', 'Загляни в латунный калейдоскоп: выбери стекло, тапни кусок узора, и он перекрасится и сольётся с соседями. Залей узор одним цветом за наименьшее число ходов: 300 узоров в 15 трубках, зеркальный и тройной ход, узор дня, лупа лиса Фрола, без таймера и без интернета.'),
        'en': ('Color Flood: Kaleidoscope', 'Look into a brass kaleidoscope: pick a glass, tap a piece of the pattern, and it changes colour and merges with its neighbours. Flood the pattern with one colour in the fewest moves: 300 patterns in 15 tubes, mirror and triple moves, a daily pattern, Frol the fox\'s loupe, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.colorfloodkaleido.game', '#8A3F9C'),
    ('chislovoj-krossvord', 'game', {
        'ru': ('Числовой Кроссворд: Бобёр', 'Кроссворд из примеров: они пересекаются по числам, как слова. Расставь плашки, чтобы сошлись все равенства, от сложения до порядка действий. Бобёр Боря строит деревню на реке: 240 чертежей в 12 постройках, свободная стройка, чертёж дня, подсказки с объяснением, без интернета.'),
        'en': ('Math Crossword: Beaver Builder', 'A crossword of equations that cross at numbers like words. Place the tiles so every equation works out, from addition to the order of operations. Bory the beaver builds a river village: 240 blueprints in 12 buildings, free build, a blueprint of the day, hints that explain, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.mathcrossbeaver.game', '#1F4E8C'),
    ('matem-zagadki', 'game', {
        'ru': ('Математические Загадки: Пираты', 'Загадки на логику, как в журналах головоломок: в треугольнике, штурвале или на весах числа связаны одним правилом, а одно пропущено. Найди закономерность и открой сундук пиратов. 300 загадок на островах, попугай Флинт с подсказками, корабль и команда, загадка дня, без интернета.'),
        'en': ('Math Riddles: Pirate Island', 'Logic math riddles like in puzzle magazines: in a triangle, a ship\'s wheel or on scales the numbers follow one rule and one is missing. Find the pattern and open the pirate chest. 300 riddles on the islands, Flint the parrot with hints, a ship and a crew, a riddle of the day, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.mathriddlespirates.game', '#1E7C82'),
    ('tajnye-pisma', 'game', {
        'ru': ('Криптограмма: Тайные Письма', 'Каждая буква письма стала числом: угадай букву, и она встанет во все свои клетки. Голубь Ефим везёт по старому почтовому тракту 2000 писем: пословицы и строки классиков, 100 станций, письмо дня, крупные буквы, без интернета.'),
        'en': ('Cryptogram: Sealed Letters', 'Every letter of a message became a number: guess one and it fills all its cells. Yefim the pigeon carries 1000 letters along an old post road: proverbs and classic lines, 50 stations, a letter of the day, large letters, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.cryptogramletters.game', '#1F4D3A'),
    ('pary-chisel', 'game', {
        'ru': ('Пары Чисел: Морские Камушки', 'Знакомые с детства «семечки» на тёплом морском берегу: убирай пары одинаковых чисел или дающих 10, зови прилив, когда пары кончились. 300 уровней в 15 бухтах, шкатулка пляжных камней, бухта дня, без интернета.'),
        'en': ('Number Match: Sea Pebbles', 'The classic number pairs game on a warm seashore: clear pairs of equal numbers or numbers that make 10, call the tide when pairs run out. 300 levels in 15 bays, a box of beach stones, a Bay of the day, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.numbermatchpebbles.game', '#2FA7A0'),
    ('pasyans-piramida', 'game', {
        'ru': ('Пасьянс Пирамида: Вокруг Света', 'Классический пасьянс «Пирамида»: убирай пары карт с суммой 13, король уходит один. Енот Тимофей летит на воздушном шаре через 15 стран, 600 раскладов по силуэтам местных построек, крупные карты, рейс дня, без таймера и без интернета.'),
        'en': ('Pyramid Solitaire: World Trip', 'Classic pyramid solitaire: remove pairs of cards that add up to 13, kings go alone. Timothy the raccoon flies a balloon through 15 countries, 600 deals shaped like local landmarks, big cards, a daily flight, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.pyramidworldtrip.game', '#2E6FB5'),
    ('neonovye-strelki', 'game', {
        'ru': ('Неоновые Стрелки: Лабиринт', 'Тапни неоновую трубку, и она уедет по своей стрелке, если путь свободен. Найди правильный порядок, очисти лабиринт и зажги силуэт неоновой вывеской: 200 уровней в 10 районах ночного города, вывеска дня, без таймера и без интернета.'),
        'en': ('Neon Arrows: Escape Maze', 'Tap a neon tube and it slides out along its arrow if the way is clear. Find the right order, clear the maze and light the shape up as a neon sign: 200 levels in 10 night-city districts, a daily sign, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.neonarrows.game', '#FF3EA5'),
    ('slova-iz-bukv', 'game', {
        'ru': ('Слова из Букв: Кроссворд', 'Проведи пальцем по буквам на венке из листьев, и слово встанет в мини-кроссворд. Путешествие по природе России от берёзовой рощи до Байкала и Камчатки, 200 уровней, Слово дня, акварельный Полевой дневник, без таймера и без интернета.'),
        'en': ('Words from Letters: Nature', 'Swipe the letters on a wreath of leaves and the word drops into a mini crossword. A journey through wild nature from a birch grove to Lake Baikal and Kamchatka, 200 levels, a daily puzzle, a watercolour field journal, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.wordsfromletters.game', '#3A7CA5'),
    ('sudoku-sova', 'game', {
        'ru': ('Судоку: Мудрая Сова', 'Классическое судоку с крупными цифрами в ночной библиотеке совы: подсказка показывает, где смотреть, и объясняет приём. Шесть уровней от новичка до мудреца, башня из 200 головоломок с уроками, задача луны каждый день, без интернета.'),
        'en': ('Sudoku: Wise Owl', 'Classic sudoku with big numbers in a wise owl\'s night library: the hint shows where to look and explains the technique. Six levels from beginner to sage, a tower of 200 puzzles with lessons, a moon puzzle every day, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.sudokuwiseowl.game', '#3A2E5C'),
    ('kotiki-na-plede', 'game', {
        'ru': ('Котики на Пледе: Логика', 'Уютная логическая головоломка: уложи спящих котиков на лоскутный плед, по одному в каждый ряд, столбец и лоскут, чтобы они не касались друг друга. 200 пледов, 40 котиков, бабушкины подсказки, без интернета.'),
        'en': ('Cats on a Quilt: Logic', 'A cosy logic puzzle: lay sleeping cats on a patchwork quilt, one per row, column and patch, never touching. 200 quilts, 40 cats, Granny explains every hint, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.catsquilt.game', '#d9734e'),
    ('yashcherki-domoy', 'game', {
        'ru': ('Ящерки Домой: Лабиринт', 'Логическая головоломка-лабиринт: тяни ящерку за нос или за хвост, и она ползёт за пальцем по древнему храму в норку своего цвета. 200 уровней в 10 залах, бесконечные тропы, поляна с 40 породами ящерок, без таймера и без интернета.'),
        'en': ('Lizard Home: Maze Escape', 'A maze escape puzzle: pull a lizard by its nose or tail and it crawls after your finger through an ancient temple to the burrow of its colour. 200 levels in 10 halls, endless trails, a glade of 40 lizard breeds, no timer, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.lizardhome.game', '#3a9a4c'),
    ('otkruti-bolt', 'game', {
        'ru': ('Открути Болт: Часовщик', 'Головоломка с болтами в мастерской часовщика: откручивай винты, и эмалевые пластины качаются, повисают и со звоном падают в ящик. 200 уровней, 20 старинных часов оживают на витрине, без таймеров и без интернета.'),
        'en': ('Screw Puzzle: Clockmaker', 'A screw puzzle in a clockmaker\'s workshop: unscrew the bolts and enamel plates swing, hang and drop into the box with a ring. 200 levels, 20 antique clocks come to life on your shelf, no timers, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.screwclockmaker.game', '#127C7A'),
    ('piksel-utki', 'game', {
        'ru': ('Пиксель Утки: Головоломка', 'Резиновые уточки плывут по кругу ванны и брызгают краской в пиксельную картинку: выбирай, кого выпустить первым. 200 картинок в десяти комнатах, галерея панно, уточки в костюмах, без таймеров и без интернета.'),
        'en': ('Pixel Ducks: Shooter Puzzle', 'Rubber ducks float around the bathtub and squirt paint at a pixel picture: pick who goes first. 200 pictures in ten rooms, a gallery of murals, ducks in costumes, no timers, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.pixelducks.game', '#3ec7e8'),
    ('kotiki-madzhong', 'game', {
        'ru': ('Маджонг Котики: Три в ряд', 'Уютный маджонг с котиками: собирай три одинаковые плитки на лежанке, и коты сладко засыпают, а раскладка в форме кота тает на глазах. 48 котов, 200 уровней, без таймеров и без интернета.'),
        'en': ('Kitty Tiles: Triple Match', 'A cosy cat mahjong: match three tiles on the cat bed and the cats curl up to sleep while the cat-shaped layout melts away. 48 cats, 200 levels, no timers, plays offline.')},
     'https://www.rustore.ru/catalog/app/com.kittytiles.game', '#f28c38'),
    ('izraztsy', 'game', {
        'ru': ('Изразцы: Блок Головоломка', 'Блок головоломка 9х9 с фарфоровыми изразцами: ставь фигуры, собирай строки, столбцы и квадраты 3х3 и восстанавливай печи старинного дворца. 200 уровней с целями, Классика и узор дня.'),
        'en': ('Block Puzzle: Blue Tiles', 'A 9x9 block puzzle with porcelain tiles: fit the pieces, clear rows, columns and 3x3 squares and restore the stoves of an old palace. 200 levels with goals, Classic mode and a daily pattern.')},
     'https://www.rustore.ru/catalog/app/com.bluetileblocks.game', '#1e4ba8'),
    ('pikselnye-valkirii', 'game', {
        'ru': ('Пиксельные валькирии', 'Раннер с толпой и слияние: веди пиксельных валькирий через ворота с числами, расстреливай орды монстров и побеждай боссов. Между забегами сливай воительниц на острове-цитадели. 60 этапов, 8 героинь.'),
        'en': ('Pixel Valkyries', 'A crowd runner with merging: lead pixel valkyries through number gates, shoot down monster hordes and beat the bosses. Between runs, merge warriors on your citadel island. 60 stages, 8 heroines.')},
     'https://www.rustore.ru/catalog/app/com.pixelvalkyries.game', '#e0a526'),
    ('kurer-rush', 'game', {
        'ru': ('Курьер Раш: Доставка на районе', 'Раннер по пиксельному району 90-х: беги с курьером Дашей, перепрыгивай машины из арок и доставляй заказы горячими. Бесконечный бег, 300 маршрутов в 10 районах, самокат, мопед и ракетный велосипед.'),
        'en': ('Courier Rush: Delivery Runner', 'A runner through a pixel 90s neighbourhood: run with Dasha the courier, jump the cars out of the arches and deliver orders hot. An endless run, 300 routes in 10 districts, a scooter, a moped and a rocket bike.')},
     'https://www.rustore.ru/catalog/app/com.courierrush.game', '#f2672e'),
    ('kult', 'game', {
        'ru': ('Культ: Мировое господство', 'Стратегия-симулятор и кликер: нелепый тайный орден расползается по ночной Земле. Вербуй адептов, покупай догматы, отправляй агентов и держи Тревогу Бюро ниже 100 %. 300 сценариев.'),
        'en': ('Cult: Global Domination', 'A strategy simulator and clicker: a silly hidden order spreads over the night Earth. Recruit adepts, buy dogmas, send agents and keep the Bureau\'s Alarm under 100 %. 300 scenarios.')},
     'https://www.rustore.ru/catalog/app/com.cultdomination.game', '#8b5cff'),
    ('kotopulta', 'game', {
        'ru': ('Котопульта', 'Запускай пушистых котиков из катапульты в злых начальников, пока злость не растает в сердечках. Честная физика, 10 пород со своими умениями, 200 уровней в 16 местах и боссы.'),
        'en': ('Catapult Cats', 'Launch fluffy cats from a catapult at grumpy bosses until their anger melts into hearts. Honest physics, 10 breeds with their own skills, 200 levels in 16 places and bosses.')},
     'https://www.rustore.ru/catalog/app/com.catapultcats.game', '#e08a3c'),
    ('kosmo-shchupaltsa', 'game', {
        'ru': ('Космо Щупальца', 'Космическая физическая аркада: стреляй цветными щупальцами, раскачивайся между астероидами, круши станции Роя и вырывай генераторы реакторов. 10 секторов с боссами и бесконечный полёт.'),
        'en': ('Cosmo Tentacles', 'A space physics arcade: shoot coloured tentacles, swing between asteroids, smash Swarm stations and rip out reactor generators. 10 sectors with bosses and an endless flight.')},
     'https://www.rustore.ru/catalog/app/com.cosmotentacles.game', '#2a8fd6'),
    ('epokha-znamen', 'game', {
        'ru': ('Эпоха знамён', 'Пошаговая стратегия о войне 1812 года: веди русскую армию от Немана до Парижа. Колонна, линия и каре, картечь и штыковой удар, 52 исторических боя.'),
        'en': ('Epoch of Banners', 'A turn-based strategy of 1812: lead the Russian army from the Niemen to Paris. Column, line and square, canister and the bayonet, 52 historic battles.')},
     'https://www.rustore.ru/catalog/app/com.epochofbanners.game', '#8c2a1c'),
    ('stalnoy-front', 'game', {
        'ru': ('Стальной фронт', 'Пошаговая стратегия Второй мировой: веди СССР от Москвы к победе, тактические бои на гексах, туман войны и ветераны.'),
        'en': ('Steel Front', 'A turn-based WWII strategy game: lead the USSR from Moscow to victory with tactical hex battles, fog of war and veterans.')},
     'https://www.rustore.ru/catalog/app/com.steelfront.game', '#b22222'),
    ('okopnyy-front', 'game', {
        'ru': ('Окопный фронт', 'Пошаговая стратегия Первой мировой: прорви окопы за Россию, Францию или Британию. Огневой вал, проволока, газ, первые танки и конница на гексах.'),
        'en': ('Trench Front', 'A turn-based WW1 strategy game: break the trench lines for Russia, France or Britain with creeping barrages, wire, gas, the first tanks and cavalry on hexes.')},
     'https://www.rustore.ru/catalog/app/com.trenchfront.game', '#c98a2e'),
    ('klass-13', 'game', {
        'ru': ('Класс №13', 'Стелс-хоррор в советской школе ночью: прячься в шкафах и под партами, дыши тише, чини щитки и найди класс, которого нет на плане. 7 глав, 42 локации, ночные дежурства без конца.'),
        'en': ('Classroom 13', 'A stealth horror in an old Soviet school at night: hide in lockers and under desks, hold your breath, fix fuse boxes and find the classroom that is on no plan. 7 chapters, 42 locations, endless night shifts.')},
     'https://www.rustore.ru/catalog/app/com.classroom13.game', '#e2b45a'),
    ('peremotka-90', 'game', {
        'ru': ('Перемотка девяностых', 'Ламповая ASMR-головоломка из 90-х: распутай зажёванную плёнку, смотай её карандашом и включи магнитофон. 300 кассет и своя музыка в духе 90-х.'),
        'en': ('90s Rewind', 'A cozy 90s ASMR puzzle: untangle the chewed tape, wind it back with a pencil and press Play. 300 cassettes and original 90s-style music.')},
     'https://www.rustore.ru/catalog/app/com.rewind90s.game', '#7a1f2b'),
    ('kot-na-klave', 'game', {
        'ru': ('Кот на клаве', 'Уютная головоломка: пушистый кот уснул на клавиатуре — уложи его лапки и перенеси на подушку, не разбудив. 300 уровней, 40 окрасов и десятки клавиатур.'),
        'en': ('Cat on Keyboard', 'A cosy puzzle: a fluffy cat fell asleep on your keyboard. Fold its paws and carry it to a cushion without waking it. 300 levels, 40 coats and dozens of keyboards.')},
     'https://www.rustore.ru/catalog/app/com.catonkeyboard.game', '#5b4bb8'),
    ('lift-v-panelke', 'game', {
        'ru': ('Лифт в панельке', 'Головоломка про лифтёра панельки: развези соседей по этажам, следи за весами и не перегрузи старый лифт. 300 уровней, до 16 этажей и четырёх подъездов, баба Зина с рассадой и поломки «ЖЭК-хардкор».'),
        'en': ('Panel House Lift', 'A lift operator puzzle in a Soviet panel block: take the neighbours to their floors, watch the weight needle and never overload the old lift. 300 levels, up to 16 floors and four entrances, Granny Zina with her seedlings and plenty of breakdowns.')},
     'https://www.rustore.ru/catalog/app/com.panelhouselift.game', '#2fa37f'),
    ('po-pogode', 'game', {
        'ru': ('По погоде', 'Головоломка-одевалка: выгляни в окно и одень героя по погоде, чтобы было тепло, сухо и не жарко. 200 уровней, 20 городов от −40 до +38, 76 вещей в 15 слоях и 9 соседей.'),
        'en': ('Weather Dress Up', 'A dress-up puzzle: look out of the window and dress the hero for the weather so they stay warm, dry and not too hot. 200 levels, 20 cities from −40 to +38, 76 items in 15 layers and 9 neighbours.')},
     'https://www.rustore.ru/catalog/app/com.weatherdressup.game', '#c0603a'),
    ('zatyazhnoy-pryzhok', 'game', {
        'ru': ('Затяжной прыжок', 'Затяжной прыжок с объёмным парашютистом: кольца, четырнадцать трюков, круги из друзей и мягкая посадка в цель. 300 прыжков над 30 местами, днём и ночью.'),
        'en': ('Skydive Hero', 'A freefall with a skydiver in full 3D: rings, fourteen tricks, circles of friends and a soft landing on target. 300 jumps over 30 places, by day and night.')},
     'https://www.rustore.ru/catalog/app/com.skydivehero.game', '#38c6f4'),
    ('tihaya-ohota', 'game', {
        'ru': ('Тихая Охота', 'Уютная грибная головоломка: собирай настоящие грибы лесов России и Беларуси в корзину и не перепутай с ядовитыми двойниками. 300 полян, 150 видов и справочник грибника.'),
        'en': ('Mushroom Picker', 'A cosy mushroom puzzle: pick real mushrooms of Russian and Belarusian forests into the basket and leave the poisonous look-alikes alone. 300 glades, 150 species and a mushroom guide.')},
     'https://www.rustore.ru/catalog/app/com.tihayaohota.game', '#4e7a34'),
    ('dveri-zakryvayutsya', 'game', {
        'ru': ('Осторожно, двери закрываются!', 'Поезд подъезжает к станции: проведи выходящих пассажиров к дверям. 300 станций.'),
        'en': ('Mind the Doors!', 'The train is pulling in: get the passengers to the doors. 300 stations.')},
     'https://www.rustore.ru/catalog/app/com.mindthedoors.game', '#d3263a'),
    ('garazh-deda', 'game', {
        'ru': ('Гараж деда', 'Уютная головоломка: разложи дедовский хлам по полкам так, чтобы всё влезло — банки в ряд, ключи от большого к малому, тяжёлое вниз. 300 уровней в шести местах и 150 вещей.'),
        'en': ('Grandpa’s Garage', 'A cosy puzzle: sort grandpa\'s junk onto his shelves so everything fits: jars in a row, wrenches big to small, heavy things low. 300 levels in six places and 150 things.')},
     'https://www.rustore.ru/catalog/app/com.grandpasgarage.game', '#5e6b3a'),
    ('skanvordy-kukhnya', 'game', {
        'ru': ('Кулинарные сканворды', 'Уютные сканворды только про еду: блюда, продукты, специи и напитки на тёплой деревянной кухне шефа Тимофея. 300 сканвордов, 300 филвордов и книга рецептов.'),
        'en': ('Food Scanwords', 'Cosy scanwords only about food: dishes, groceries, spices and drinks in Chef Timofey\'s warm wooden kitchen. 300 scanwords, word searches and a recipe book.')},
     'https://www.rustore.ru/catalog/app/com.foodscanwords.game', '#d4553a'),
    ('skanvordy-avto', 'game', {
        'ru': ('Авто Сканворды', 'Сканворды и филворды для водителей: устройство авто, марки, ПДД и дорога. За каждый выпуск — деталь в виртуальный гараж на 50 машин. Ведёт механик дядя Миша.'),
        'en': ('Car Scanwords', 'Scanwords and word searches for drivers: car parts, makes, road rules and the road. Every puzzle adds a part to a Virtual Garage of 50 cars.')},
     'https://www.rustore.ru/catalog/app/com.carscanwords.game', '#ffc21a'),
    ('banny-den', 'game', {
        'ru': ('Банный день', 'Уютная игра про русскую баню: поддай парку на раскалённые камни, направь облако на гостя, отпарь веником, окуни в купель и напои чаем. 300 смен от баньки у речки до Царской бани.'),
        'en': ('Bathhouse Master', 'A cosy Russian bathhouse game: splash water on red-hot stones, steer the steam onto your guests, whisk them with a birch broom, dunk them in the icy pool and pour them tea. 300 shifts up to the Tsar\'s bathhouse.')},
     'https://www.rustore.ru/catalog/app/com.bathhousemaster.game', '#c8743a'),
    ('bag-of-bags', 'game', {
        'ru': ('Пакет с пакетами', 'Сложи все пакеты в один: складывай, поворачивай, вкладывай. 240 уровней.'),
        'en': ('Bag of Bags', 'Fit every bag into one bag: fold, turn and nest. 240 levels.')},
     'https://www.rustore.ru/catalog/app/com.bagofbags.game', '#ffd25a'),
    ('zakatki', 'game', {
        'ru': ('Закатки', 'Разложи огурцы, помидоры и варенье по банкам и закатай крышку. 1000 уровней.'),
        'en': ('Pickle Sort', 'Sort pickles, tomatoes and jam into jars and seal the lid. 1000 levels.')},
     'https://www.rustore.ru/catalog/app/com.picklesort.game', '#f6b93b'),
    ('kto-menya-zaper', 'game', {
        'ru': ('Кто меня запер?', 'Выпусти все машины со двора без единой царапины. 300 уровней.'),
        'en': ('Who Blocked Me?', 'Get every car out of the yard without a scratch. 300 levels.')},
     'https://www.rustore.ru/catalog/app/com.whoblockedme.game', '#ff8a3d'),
    ('dacha', 'game', {
        'ru': ('Дача', 'Посади, собери, продай: огород, теплица, курятник и кот на крыльце.'),
        'en': ('My Dacha', 'Plant, harvest, sell: garden beds, a greenhouse, hens and a cat on the porch.')},
     'https://www.rustore.ru/catalog/app/com.mydacha.game', '#5b9a3c'),
    ('skanvordy', 'game', {
        'ru': ('Уютные Сканворды и Филворды', 'Сканворды со стрелками и филворды на каждый день, крупные буквы.'),
        'en': ('Cozy Scanwords and Word Search', 'Arrow-word puzzles and word searches for every day, large letters.')},
     'https://www.rustore.ru/catalog/app/com.scanwordgames.words', '#c0392b'),
    ('fabrika-ulybok', 'game', {
        'ru': ('Фабрика улыбок', 'Собери идеальную улыбку из зубов-пазлов: выступ в выемку, зуб в лунку. 300 уровней.'),
        'en': ('Smile Factory', 'Build the perfect smile from puzzle teeth: bump into dent, tooth into gap. 300 levels.')},
     'https://www.rustore.ru/catalog/app/com.smilefactory.game', '#14a38b'),
    ('kholodilnik-po-polochkam', 'game', {
        'ru': ('Холодильник по полочкам', 'Разложи продукты по полочкам: одна полка — один вид, без щелей, испорченное — в ведро. 300 уровней.'),
        'en': ('Tidy Fridge', 'Put the groceries away: one kind per shelf, no gaps, spoiled food in the bin. 300 levels.')},
     'https://www.rustore.ru/catalog/app/com.tidyfridge.game', '#3e8fd8'),
    ('florist', 'game', {
        'ru': ('Флорист', 'Поверни стебли, чтобы каждый цветок дотянулся до ленты, — и букет расцветёт. 40 букетов в портфолио.'),
        'en': ('Florist', 'Turn the stems until every flower reaches the ribbon, and the bouquet blooms. 40 bouquets to collect.')},
     'https://www.rustore.ru/catalog/app/com.florist.game', '#ff6f91'),
    ('skanvordy-sssr', 'game', {
        'ru': ('Сканворды из СССР', 'Сканворды и филворды о советской жизни: кино, мультики, гастроном, космос. Ведёт дядя Миша из киоска.'),
        'en': ('Scanwords from the USSR', 'Scanwords and word searches about everyday Soviet life: films, cartoons, the grocery, space.')},
     'https://www.rustore.ru/catalog/app/com.sovietscanwords.game', '#d42a1f'),
    ('skanvordy-18', 'game', {
        'ru': ('Сканворды для взрослых', 'Сканворды и филворды 18+ с пикантными вопросами: флирт, застолье, казино. Вечер ведёт мадам Роза.'),
        'en': ('Scanwords for Adults', 'Scanwords and word searches 18+ with cheeky clues: flirting, bars, casino. Hosted by Madame Rosa.')},
     'https://www.rustore.ru/catalog/app/com.adultscanwords.game', '#8e1f4f'),
    ('slova-otaku', 'game', {
        'ru': ('Слова Отаку', 'Аниме филворды: найди слова из любимых тайтлов и мира отаку вместе с лисичкой Юки.'),
        'en': ('Otaku Words', 'Anime word search: find words from your favourite shows and otaku culture with Yuki the fox girl.')},
     'https://www.rustore.ru/catalog/app/com.otakuwords.game', '#ff6fae'),
    ('kanalizatsiya', 'game', {
        'ru': ('Канализация', 'Поверни трубы, чтобы вода из квартиры утекла в канализацию, а зелёная химия — в свой сток. Крыса-сантехник и граффити.'),
        'en': ('Sewer Pipes', 'Turn the pipes so the water runs into the sewer and the green chemicals into their own drain. A plumber rat and graffiti.')},
     'https://www.rustore.ru/catalog/app/com.sewerpipes.game', '#f2c230'),
    ('aviadispetcher', 'game', {
        'ru': ('Авиадиспетчер: Посадка', 'Посади самолёты и вертолёты, пока не кончилось топливо: 300 уровней в 12 аэропортах, ветер, грозы и ночные смены.'),
        'en': ('Air Dispatcher: Landing', 'Land every plane and helicopter before fuel runs out: 300 levels at 12 airports, wind, storms and night shifts.')},
     'https://www.rustore.ru/catalog/app/com.airdispatcher.game', '#4fb3ff'),
    ('sortirovochnaya', 'game', {
        'ru': ('Сортировочная', 'Головоломка про советскую железную дорогу: собери поезд по натурному листу, 300 составов в шести эпохах, от паровозов до ЭР200.'),
        'en': ('Sorting Yard', 'A Soviet railway puzzle: build the train by the waybill, 300 trains over six eras, from steam to the ER200.')},
     'https://www.rustore.ru/catalog/app/com.sortingyard.game', '#1f4d3a'),
]

# The real AppGallery pages of the games published there (each game's APPGALLERY_URL in tool/game.env);
# the rest fall back to the package link until they are published.
APPGALLERY = {
    'krestiki-noliki-3d': 'https://appgallery.huawei.com/app/C120394335',
    'planeta-fonarej': 'https://appgallery.huawei.com/app/C120392361',
    'ostrova-3d': 'https://appgallery.huawei.com/app/C120370537',
    'podarochnyj-kub': 'https://appgallery.huawei.com/app/C120360367',
    'ezhik-v-listyah': 'https://appgallery.huawei.com/app/C120407223',
    'krossvordy-elektrichka': 'https://appgallery.huawei.com/app/C120410991',
    'pinyaty-3d': 'https://appgallery.huawei.com/app/C120411329',
    'raspisnoj-kub': 'https://appgallery.huawei.com/app/C120411097',
    'slova-savanna': 'https://appgallery.huawei.com/app/C120377037',
    'kosmicheskij-musor': 'https://appgallery.huawei.com/app/C120347949',
    'snezhki-ldinki': 'https://appgallery.huawei.com/app/C120348211',
    'kurer-rush': 'https://appgallery.huawei.com/app/C120050699',
    'pikselnye-valkirii': 'https://appgallery.huawei.com/app/C120051401',
    'kult': 'https://appgallery.huawei.com/app/C120052145',
    'kotopulta': 'https://appgallery.huawei.com/app/C120007403',
    'piksel-utki': 'https://appgallery.huawei.com/app/C120071493',
    'zakatki': 'https://appgallery.huawei.com/app/C119428039',
    'skanvordy': 'https://appgallery.huawei.com/app/C119427985',
    'dveri-zakryvayutsya': 'https://appgallery.huawei.com/app/C119428067',
    'fabrika-ulybok': 'https://appgallery.huawei.com/app/C119428149',
    'kholodilnik-po-polochkam': 'https://appgallery.huawei.com/app/C119428199',
    'bag-of-bags': 'https://appgallery.huawei.com/app/C119427897',
    'kto-menya-zaper': 'https://appgallery.huawei.com/app/C119427693',
    'dacha': 'https://appgallery.huawei.com/app/C119427941',
    'skanvordy-sssr': 'https://appgallery.huawei.com/app/C119605979',
    'sortirovochnaya': 'https://appgallery.huawei.com/app/C119630507',
    'aviadispetcher': 'https://appgallery.huawei.com/app/C119605867',
    'florist': 'https://appgallery.huawei.com/app/C119605691',
    'slova-otaku': 'https://appgallery.huawei.com/app/C119605815',
    'kanalizatsiya': 'https://appgallery.huawei.com/app/C119605581',
    'stalnoy-front': 'https://appgallery.huawei.com/app/C119720981',
    'epokha-znamen': 'https://appgallery.huawei.com/app/C119871607',
    'garazh-deda': 'https://appgallery.huawei.com/app/C119835181',
    'banny-den': 'https://appgallery.huawei.com/app/C119831133',
    'po-pogode': 'https://appgallery.huawei.com/app/C119830089',
    'peremotka-90': 'https://appgallery.huawei.com/app/C119829613',
    'lift-v-panelke': 'https://appgallery.huawei.com/app/C119830785',
    'kot-na-klave': 'https://appgallery.huawei.com/app/C119830293',
    'skanvordy-avto': 'https://appgallery.huawei.com/app/C119835957',
    'skanvordy-kukhnya': 'https://appgallery.huawei.com/app/C119835571',
    'zatyazhnoy-pryzhok': 'https://appgallery.huawei.com/app/C119605755',
    'tihaya-ohota': 'https://appgallery.huawei.com/app/C119721615',
    'kosmo-shchupaltsa': 'https://appgallery.huawei.com/app/C119935443',
    'klass-13': 'https://appgallery.huawei.com/app/C119828585',
    'okopnyy-front': 'https://appgallery.huawei.com/app/C119927777',
    'skanvordy-18': 'https://appgallery.huawei.com/app/C119606009',
    'kotiki-madzhong': 'https://appgallery.huawei.com/app/C120068283',
    'izraztsy': 'https://appgallery.huawei.com/app/C120067905',
    'kotiki-na-plede': 'https://appgallery.huawei.com/app/C120187551',
    'neonovye-strelki': 'https://appgallery.huawei.com/app/C120188367',
    'sudoku-sova': 'https://appgallery.huawei.com/app/C120201151',
    'slova-iz-bukv': 'https://appgallery.huawei.com/app/C120201339',
    'otkruti-bolt': 'https://appgallery.huawei.com/app/C120150531',
    'yashcherki-domoy': 'https://appgallery.huawei.com/app/C120164121',
    'pary-chisel': 'https://appgallery.huawei.com/app/C120259135',
    'siluety': 'https://appgallery.huawei.com/app/C120275805',
    'teatr-skazok': 'https://appgallery.huawei.com/app/C120275545',
    'matem-zagadki': 'https://appgallery.huawei.com/app/C120260189',
    'kalejdoskop': 'https://appgallery.huawei.com/app/C120260957',
    'chislovoj-krossvord': 'https://appgallery.huawei.com/app/C120261481',
    'pasyans-piramida': 'https://appgallery.huawei.com/app/C120259409',
    'tajnye-pisma': 'https://appgallery.huawei.com/app/C120259755',
    'koralovye-linii': 'https://appgallery.huawei.com/app/C120261799',
    'pchelinye-soty': 'https://appgallery.huawei.com/app/C120295865',
    'shelkovyj-put': 'https://appgallery.huawei.com/app/C120296113',
    'albom-naklejek': 'https://appgallery.huawei.com/app/C120292715',
    'tangram-origami': 'https://appgallery.huawei.com/app/C120292029',
    'almaznaya-mozaika': 'https://appgallery.huawei.com/app/C120293695',
    'zheleynyy-zator': 'https://appgallery.huawei.com/app/C120294043',
    'muravinye-tropy': 'https://appgallery.huawei.com/app/C120294403',
    'syrnyj-labirint': 'https://appgallery.huawei.com/app/C120294681',
}

CATALOG = 'https://wobqqq.github.io/catalog/v1/'


def live_slugs():
    """{store: slugs live there}: the published "Other games" catalog (PUBLISHED.md of the
    orchestrator), read from the wobqqq.github.io clone next to this repo, else from the web.
    A store where a game is not live yet gets a "Coming soon" badge instead of its button."""
    out = {}
    for store in ('rustore', 'appgallery'):
        local = SITE.resolve().parent / 'wobqqq.github.io/catalog/v1' / f'{store}.json'
        if local.exists():
            doc = json.loads(local.read_text(encoding='utf-8'))
        else:
            req = urllib.request.Request(CATALOG + f'{store}.json', headers={'User-Agent': 'CatDuckStudioBuild'})
            with urllib.request.urlopen(req, timeout=20) as r:
                doc = json.loads(r.read())
        out[store] = {g['slug'] for g in doc['games']}
    return out


LIVE = live_slugs()

T = {
    'ru': {
        'title': 'Cat & Duck Studio — уютные игры и приложения',
        'desc': 'Cat & Duck Studio: уютные игры для Android. Без интернета, без регистрации, на русском.',
        'tag': 'Уютные игры и приложения',
        'lead': 'Делаем спокойные игры, в которые приятно возвращаться: головоломки, слова и дачу. Играть можно без интернета и без регистрации.',
        'all': 'Все', 'android': 'Android', 'web': 'Веб',
        'games': 'Игры', 'soon': 'скоро',
        'store': 'Скачать в RuStore', 'gallery': 'Скачать в AppGallery',
        'store_soon': 'Скоро в RuStore', 'gallery_soon': 'Скоро в AppGallery', 'more': 'Подробнее',
        'privacy': 'Конфиденциальность',
        'web_title': 'Скоро в браузере',
        'web_text': 'Наши игры появятся в вебе: открыл страницу — и играешь, ничего не устанавливая.',
        'f1': ('Без интернета', 'Все игры работают офлайн.'),
        'f2': ('Без регистрации', 'Никаких аккаунтов и паролей.'),
        'f3': ('Бережно к вам', 'Не собираем личные данные.'),
        'contact': 'Связаться с нами',
        'game': 'Игра', 'count': 'игр',
        'empty': 'Здесь пока пусто — но скоро будет.',
        'pages': 'Страницы', 'prev': 'Предыдущая страница', 'next': 'Следующая страница',
        'vk_kicker': 'Наш канал', 'vk_title': 'Смотрите нас на VK Видео',
        'vk_text': 'Трейлеры и геймплей наших игр: посмотрите, как играется, прежде чем скачать.',
        'vk_btn': 'Смотреть канал', 'vk_pill': 'VK Видео', 'rs_dev': 'Все игры в RuStore', 'ag_dev': 'Все игры в AppGallery',
        'yt_kicker': 'Наш канал', 'yt_title': 'Мы на YouTube', 'yt_text': 'Трейлеры, геймплей и новости о новых играх студии. Подписывайтесь!', 'yt_btn': 'Открыть YouTube', 'yt_pill': 'YouTube',
        'tt_kicker': 'Наш канал', 'tt_title': 'Мы в TikTok', 'tt_text': 'Короткие ролики из наших игр: залипательные уровни и новинки студии.', 'tt_btn': 'Открыть TikTok', 'tt_pill': 'TikTok',
    },
    'en': {
        'title': 'Cat & Duck Studio — cozy games and apps',
        'desc': 'Cat & Duck Studio: cozy games for Android. Offline, no sign-up.',
        'tag': 'Cozy games and apps',
        'lead': 'We make calm games you like coming back to: puzzles, words and a country garden. Play offline, no sign-up.',
        'all': 'All', 'android': 'Android', 'web': 'Web',
        'games': 'Games', 'soon': 'soon',
        'store': 'Get it on RuStore', 'gallery': 'Get it on AppGallery',
        'store_soon': 'Coming soon to RuStore', 'gallery_soon': 'Coming soon to AppGallery', 'more': 'Details',
        'privacy': 'Privacy',
        'web_title': 'Coming to the browser',
        'web_text': 'Our games are coming to the web: open the page and play, nothing to install.',
        'f1': ('Offline', 'Every game works without the internet.'),
        'f2': ('No sign-up', 'No accounts, no passwords.'),
        'f3': ('Respectful', 'We do not collect personal data.'),
        'contact': 'Contact us',
        'game': 'Game', 'count': 'games',
        'empty': 'Nothing here yet — but soon.',
        'pages': 'Pages', 'prev': 'Previous page', 'next': 'Next page',
        'vk_kicker': 'Our channel', 'vk_title': 'Watch us on VK Video',
        'vk_text': 'Trailers and gameplay of our games: see how they play before you download.',
        'vk_btn': 'Watch the channel', 'vk_pill': 'VK Video', 'rs_dev': 'All games on RuStore', 'ag_dev': 'All games on AppGallery',
        'yt_kicker': 'Our channel', 'yt_title': 'We are on YouTube', 'yt_text': 'Trailers, gameplay and news about our new games. Subscribe!', 'yt_btn': 'Open YouTube', 'yt_pill': 'YouTube',
        'tt_kicker': 'Our channel', 'tt_title': 'We are on TikTok', 'tt_text': 'Short clips from our games: satisfying levels and new studio releases.', 'tt_btn': 'Open TikTok', 'tt_pill': 'TikTok',
    },
}

CSS = '''
:root {
  --bg: #fff8ec; --bg2: #ffeccc; --card: #ffffff; --ink: #2d241c; --soft: #6b5d50;
  --accent: #b5481a; --accent-ink: #ffffff; --edge: #eadcc4; --chip: #fff1da; --logo-bg: #fff1da;
  --shadow: 0 2px 0 var(--edge), 0 10px 24px rgba(90, 55, 20, .08);
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1d1712; --bg2: #2a2018; --card: #2a221b; --ink: #f6ebdc; --soft: #c2b29f;
    --accent: #ff9a5c; --accent-ink: #1d1712; --edge: #3a2f25; --chip: #33291f; --logo-bg: #3a2e22;
    --shadow: 0 2px 0 #120e0a, 0 10px 24px rgba(0, 0, 0, .3);
  }
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.55 "Nunito", system-ui, sans-serif; }
a { color: var(--accent); }
.wrap { max-width: 1120px; margin: 0 auto; padding: 0 16px; }
header.top { display: flex; align-items: center; justify-content: space-between; padding: 18px 0; }
.brand { display: flex; align-items: center; gap: 10px; color: var(--ink); text-decoration: none; font-weight: 800; font-size: 19px; }
.brand .logo { width: 40px; height: 40px; }
.switch { display: flex; gap: 2px; background: var(--chip); padding: 4px; border-radius: 999px; }
.switch a { color: var(--soft); text-decoration: none; font-weight: 800; font-size: 14px; padding: 5px 12px; border-radius: 999px; }
.switch a[aria-current="page"] { background: var(--card); color: var(--ink); box-shadow: 0 1px 0 var(--edge); }
.hero { position: relative; overflow: hidden; border-radius: 32px; padding: 48px 28px 40px; margin: 6px 0 28px;
  background: radial-gradient(circle at 85% 20%, rgba(255, 210, 90, .55), transparent 45%),
              radial-gradient(circle at 10% 90%, rgba(242, 153, 74, .35), transparent 50%), var(--bg2);
  display: grid; grid-template-columns: 1fr auto; gap: 28px; align-items: center; }
.hero h1 { font-size: clamp(34px, 6vw, 58px); line-height: 1.05; margin: 0 0 6px; letter-spacing: -.02em; font-weight: 900; }
.hero .tag { font-size: clamp(19px, 2.6vw, 24px); font-weight: 700; color: var(--accent); margin: 0 0 14px; }
.hero p.lead { max-width: 560px; margin: 0; color: var(--soft); font-size: 18px; }
.hero .logo { width: clamp(140px, 22vw, 230px); height: auto; filter: drop-shadow(0 12px 18px rgba(90, 55, 20, .18)); animation: bob 6s ease-in-out infinite; }
@keyframes bob { 50% { transform: translateY(-6px) rotate(-2deg); } }
@media (prefers-reduced-motion: reduce) { .hero .logo { animation: none; } }
.platforms { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 20px; }
.pill { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 999px; background: var(--card); font-size: 14px; font-weight: 700; box-shadow: 0 1px 0 var(--edge); }
.pill small { font-weight: 600; color: var(--soft); }
.bar { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin: 8px 0 16px; }
.bar h2 { margin: 0; font-size: 28px; font-weight: 900; }
.tabs { display: flex; gap: 6px; background: var(--chip); padding: 4px; border-radius: 999px; }
.tabs button { border: 0; background: transparent; color: var(--soft); font: inherit; font-size: 15px; font-weight: 700; padding: 7px 14px; border-radius: 999px; cursor: pointer; }
.tabs button[aria-pressed="true"] { background: var(--card); color: var(--ink); box-shadow: 0 1px 0 var(--edge); }
.grid { scroll-margin-top: 16px; list-style: none; padding: 0; margin: 0; display: grid; gap: 18px; grid-template-columns: repeat(4, minmax(0, 1fr)); }
.card { position: relative; min-width: 0; background: var(--card); border-radius: 24px; padding: 18px 16px 16px; box-shadow: var(--shadow); display: grid; grid-row: span 3; grid-template-rows: subgrid; grid-template-columns: minmax(0, 1fr); row-gap: 12px; transition: transform .18s ease, box-shadow .18s ease; }
.card::before { content: ""; position: absolute; inset: 0 0 auto 0; height: 80px; border-radius: 24px 24px 0 0; background: linear-gradient(180deg, var(--c), transparent); opacity: .24; pointer-events: none; }
.card:hover { transform: translateY(-4px); box-shadow: 0 2px 0 var(--edge), 0 18px 32px rgba(90, 55, 20, .14); }
.card .head { position: relative; display: flex; gap: 12px; align-items: center; color: var(--ink); text-decoration: none; }
.card img { display: block; width: 72px; height: 72px; border-radius: 18px; flex: none; box-shadow: 0 6px 14px rgba(90, 55, 20, .2); background: var(--chip); }
.card .head > div { min-width: 0; flex: 1; align-self: stretch; display: flex; flex-direction: column; justify-content: flex-end; }
.card h3 { margin: 0; font-size: 18px; line-height: 1.22; font-weight: 800; overflow-wrap: break-word; text-wrap: pretty; }
.card .badges { display: flex; gap: 6px; margin-top: 6px; flex-wrap: wrap; }
.badge { font-size: 12px; font-weight: 800; padding: 2px 8px; border-radius: 999px; background: var(--chip); color: var(--soft); }
.badge.soon { opacity: .75; }
.card p { margin: 0; color: var(--soft); font-size: 15px; line-height: 1.45; flex: 1; overflow-wrap: break-word; text-wrap: pretty; }
.card .actions { display: flex; flex-direction: column; gap: 10px; align-items: stretch; text-align: center; }
.btn { display: flex; align-items: center; justify-content: center; text-align: center; padding: 9px 12px; border-radius: 14px; background: var(--accent); color: var(--accent-ink); font-weight: 800; font-size: 14px; line-height: 1.25; text-decoration: none; }
.btn:hover { filter: brightness(1.08); }
.card .stores { display: flex; flex-direction: column; gap: 8px; }
.btn.soon { position: relative; overflow: hidden; cursor: default; background: var(--chip); color: var(--ink);
  outline: 2px dashed color-mix(in srgb, var(--c, var(--accent)) 60%, transparent); outline-offset: -5px; }
.btn.soon:hover { filter: none; }
.btn.soon .spark { display: inline-block; margin-right: .35em; animation: spark 2.4s ease-in-out infinite; }
.btn.soon::after { content: ""; position: absolute; inset: 0; pointer-events: none; transform: translateX(-110%);
  background: linear-gradient(110deg, transparent 35%, rgba(255, 255, 255, .55) 50%, transparent 65%); animation: shine 3.8s ease-in-out infinite; }
@keyframes shine { 55%, 100% { transform: translateX(110%); } }
@keyframes spark { 50% { transform: scale(1.25) rotate(12deg); } }
@media (prefers-reduced-motion: reduce) { .btn.soon::after { display: none; } .btn.soon .spark { animation: none; } }
.btn.ghost { background: var(--chip); color: var(--ink); }
.card .legal { font-size: 13px; color: var(--soft); }
.pager { display: flex; justify-content: center; align-items: center; gap: 6px; flex-wrap: wrap; margin: 28px 0 0; }
.pager button { min-width: 42px; height: 42px; padding: 0 12px; border: 0; border-radius: 14px; background: var(--card); color: var(--ink); font: inherit; font-size: 16px; font-weight: 800; cursor: pointer; box-shadow: 0 2px 0 var(--edge); }
.pager button:hover:not(:disabled):not([aria-current="page"]) { color: var(--accent); background: var(--chip); }
.pager button[aria-current="page"] { background: var(--accent); color: var(--accent-ink); box-shadow: none; }
.pager button:disabled { opacity: .4; cursor: default; }
.pager .gap { color: var(--soft); padding: 0 4px; font-weight: 800; }
.card.web { display: flex; flex-direction: column; gap: 12px; border: 2px dashed var(--edge); background: transparent; box-shadow: none; justify-content: center; text-align: center; align-items: center; min-height: 200px; }
.card.web p { flex: none; }
.card.web::before { display: none; }
.card.web .big { font-size: 44px; line-height: 1; }
.empty { color: var(--soft); padding: 24px 0; }
.features { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 44px 0 24px; }
.feature { background: var(--card); border-radius: 22px; padding: 18px; box-shadow: var(--shadow); }
.feature b { display: block; font-size: 17px; margin-bottom: 2px; }
.feature span { color: var(--soft); font-size: 15px; }
.feature i { font-style: normal; font-size: 26px; display: block; margin-bottom: 6px; }
footer { padding: 28px 0 48px; color: var(--soft); font-size: 15px; display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; border-top: 1px solid var(--edge); margin-top: 28px; }
a.pill { color: var(--ink); text-decoration: none; }
a.pill:hover { color: var(--vk); }
.vk { --vk: #0077ff; position: relative; overflow: hidden; display: grid; grid-template-columns: auto 1fr auto; gap: 24px; align-items: center;
  margin: 44px 0 0; padding: 28px; border-radius: 28px; color: #fff;
  background: radial-gradient(circle at 92% 10%, rgba(255, 210, 90, .45), transparent 40%),
              radial-gradient(circle at 0% 100%, rgba(255, 120, 200, .35), transparent 45%),
              linear-gradient(120deg, #0a5cff, #0077ff 45%, #5b3cff); box-shadow: 0 14px 34px rgba(0, 80, 220, .25); }
.vk::after { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .14;
  background: repeating-linear-gradient(90deg, #fff 0 10px, transparent 10px 22px) top / 100% 8px no-repeat,
              repeating-linear-gradient(90deg, #fff 0 10px, transparent 10px 22px) bottom / 100% 8px no-repeat; }
.vk .play { width: 92px; height: 92px; border-radius: 26px; background: rgba(255, 255, 255, .16); display: grid; place-items: center;
  box-shadow: inset 0 0 0 2px rgba(255, 255, 255, .35); animation: pulse 2.8s ease-in-out infinite; }
.vk .play svg { width: 46px; height: 46px; margin-left: 6px; filter: drop-shadow(0 4px 8px rgba(0, 0, 0, .2)); }
@keyframes pulse { 50% { transform: scale(1.06); box-shadow: inset 0 0 0 2px rgba(255, 255, 255, .55), 0 0 0 10px rgba(255, 255, 255, .08); } }
@media (prefers-reduced-motion: reduce) { .vk .play { animation: none; } }
.vk small { display: block; font-size: 13px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; opacity: .85; }
.vk h2 { margin: 2px 0 6px; font-size: clamp(24px, 3.4vw, 32px); line-height: 1.1; font-weight: 900; }
.vk p { margin: 0; opacity: .92; max-width: 560px; }
.vk .btn { background: #fff; color: #0a4fd6; padding: 13px 22px; border-radius: 16px; font-size: 16px; white-space: nowrap; position: relative; z-index: 1;
  box-shadow: 0 6px 16px rgba(0, 0, 0, .18); transition: transform .15s ease; }
.vk .btn:hover { transform: translateY(-2px); filter: none; }
.vk.yt { margin-top: 18px; box-shadow: 0 14px 34px rgba(200, 0, 40, .25);
  background: radial-gradient(circle at 92% 10%, rgba(255, 210, 90, .45), transparent 40%),
              radial-gradient(circle at 0% 100%, rgba(255, 120, 200, .35), transparent 45%),
              linear-gradient(120deg, #e0002a, #ff0033 45%, #ff5a36); }
.vk.yt .btn { color: #c4001f; }
.vk.tt { margin-top: 18px; box-shadow: 0 14px 34px rgba(0, 0, 0, .3);
  background: radial-gradient(circle at 92% 10%, rgba(37, 244, 238, .45), transparent 40%),
              radial-gradient(circle at 0% 100%, rgba(254, 44, 85, .45), transparent 45%),
              linear-gradient(120deg, #111, #1f1f24 50%, #2a1530); }
.vk.tt .btn { color: #111; }
[hidden], .hidden { display: none !important; }
.crumbs { font-size: 14px; color: var(--soft); margin: 0 0 10px; }
.crumbs ol { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; }
.crumbs li + li::before { content: "›"; margin: 0 8px; opacity: .6; }
.crumbs a { color: inherit; text-decoration: none; }
.crumbs a:hover { color: var(--accent); }
.crumbs [aria-current] { color: var(--ink); font-weight: 700; }
@media (max-width: 720px) {
  .hero { grid-template-columns: 1fr; padding: 30px 20px 28px; border-radius: 26px; text-align: left; }
  .hero .logo { order: -1; width: 120px; }
  .features { grid-template-columns: 1fr; }
  .bar h2 { font-size: 24px; }
  .vk { grid-template-columns: 1fr; padding: 24px 20px; gap: 16px; }
  .vk .play { width: 72px; height: 72px; border-radius: 22px; }
  .vk .play svg { width: 36px; height: 36px; }
  .vk .btn { justify-content: center; }
}
@media (max-width: 1000px) { .grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 760px) { .grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; } }
@media (max-width: 520px) {
  .grid { grid-template-columns: minmax(0, 1fr); }
  .card { padding: 18px 16px 16px; }
}
'''

JS = '''
(function () {
  var buttons = document.querySelectorAll('.tabs button');
  var cards = document.querySelectorAll('.grid > li');
  var empty = document.querySelector('.empty');
  function show(f) {
    var shown = 0;
    cards.forEach(function (c) {
      var ok = f === 'all' || (' ' + c.dataset.p + ' ').indexOf(' ' + f + ' ') >= 0;
      c.hidden = !ok;
      if (ok) shown++;
    });
    empty.hidden = shown > 0;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.f === f)); });
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { show(b.dataset.f); }); });
})();
'''


# Numbered pages: every tile is in the HTML (search engines, no JS), the script
# shows PAGE_SIZE of them per page with a 1 2 3 … pager under the grid; the page
# number lives in the URL hash (#page-2), so back/forward and shared links work.
PAGE_SIZE = 36
PAGER = '''
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll('.grid > li'));
  var nav = document.querySelector('.pager');
  var grid = document.querySelector('.grid');
  var size = %d, pages = Math.ceil(cards.length / size);
  if (pages < 2) return;
  var label = nav.dataset;
  function current() {
    var m = /^#page-(\\d+)$/.exec(location.hash);
    var n = m ? parseInt(m[1], 10) : 1;
    return Math.min(Math.max(n, 1), pages);
  }
  function list(cur) {
    // 1 … 4 5 6 … 12: first, last and two around the current one.
    var out = [], last = 0;
    for (var i = 1; i <= pages; i++) {
      if (i === 1 || i === pages || Math.abs(i - cur) <= 1 || pages <= 7) {
        if (last && i - last > 1) out.push(0);
        out.push(i); last = i;
      }
    }
    return out;
  }
  function button(text, n, cur, aria) {
    var b = document.createElement('button');
    b.type = 'button'; b.textContent = text;
    if (aria) b.setAttribute('aria-label', aria);
    if (n === cur && !aria) b.setAttribute('aria-current', 'page');
    if (n < 1 || n > pages || (aria && n === cur)) b.disabled = true;
    b.addEventListener('click', function () { go(n, true); });
    return b;
  }
  function render(cur) {
    cards.forEach(function (c, i) { c.hidden = Math.floor(i / size) + 1 !== cur; });
    nav.textContent = '';
    nav.appendChild(button('‹', cur - 1, cur, label.prev));
    list(cur).forEach(function (n) {
      if (n) { nav.appendChild(button(String(n), n, cur)); }
      else { var s = document.createElement('span'); s.className = 'gap'; s.textContent = '…'; nav.appendChild(s); }
    });
    nav.appendChild(button('›', cur + 1, cur, label.next));
    nav.hidden = false;
  }
  function go(n, scroll) {
    var hash = n === 1 ? '' : '#page-' + n;
    if (location.hash !== hash) history.pushState(null, '', hash || location.pathname + location.search);
    render(n);
    if (scroll) grid.scrollIntoView({behavior: 'smooth', block: 'start'});
  }
  window.addEventListener('popstate', function () { render(current()); });
  render(current());
})();
''' % PAGE_SIZE


VK_VIDEO = 'https://vkvideo.ru/@club242343168'
# YouTube and TikTok stay in the page with class="hidden" (not shown; owner, 2026-12-11): drop the class to show them.
YOUTUBE = 'https://www.youtube.com/@CatAndDuckGames'
TIKTOK = 'https://www.tiktok.com/@catduckstudio'
APPGALLERY_DEV = 'https://appgallery.huawei.com/tab/appdetailCommon%7CC119427897%7Cautomore%7Cdoublecolumncardwithstar%7C903547'
RUSTORE_DEV = 'https://www.rustore.ru/catalog/developer/56wj6b'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>'


def page(lang):
    t = T[lang]
    # English is the main page (/), Russian lives in /ru/; game pages are
    # Russian at /<slug>/ and English at /<slug>/en/.
    up = '' if lang == 'en' else '../'
    games = 'https://wobqqq.github.io/'
    priv = 'privacy.html' if lang == 'ru' else 'en/privacy.html'
    home = '' if lang == 'ru' else 'en/'
    en_href, ru_href = ('./', 'ru/') if lang == 'en' else ('../', './')
    switch = (f'<nav class="switch" aria-label="Language"><a href="{en_href}" hreflang="en"'
              f'{" aria-current=\"page\"" if lang == "en" else ""}>EN</a><a href="{ru_href}" hreflang="ru"'
              f'{" aria-current=\"page\"" if lang == "ru" else ""}>RU</a></nav>')
    def store_btn(slug, store, url, text, soon):
        if slug in LIVE[store]:
            return f'<a class="btn" href="{url}">{text}</a>'
        return f'<span class="btn soon" title="{soon}"><span class="spark" aria-hidden="true">✨</span>{soon}</span>'

    cards = []
    for slug, _kind, names, store, color in GAMES:
        name, text = names[lang]
        # AppGallery button on every game, even before the game is published there (owner, 2026-10-17).
        gallery = APPGALLERY.get(slug, 'https://appgallery.huawei.com/app/detail?id=' + store.rsplit('/', 1)[1])
        cards.append(f'''<li class="card" data-p="android" style="--c:{color}">
  <a class="head" href="{games}{slug}/{home}"><img src="{games}{slug}/icon_512.png" alt="" width="72" height="72" loading="lazy"><div><h3>{name}</h3><div class="badges"><span class="badge">Android</span></div></div></a>
  <p>{text}</p>
  <div class="actions"><span class="stores">{store_btn(slug, 'rustore', store, t['store'], t['store_soon'])}{store_btn(slug, 'appgallery', gallery, t['gallery'], t['gallery_soon'])}</span><a class="legal" href="{games}{slug}/{priv}">{t['privacy']}</a></div>
</li>''')
    home_url = 'https://wobqqq.github.io/cat-and-duck-studio/'
    alt = (f'<link rel="alternate" hreflang="en" href="{home_url}">'
           f'<link rel="alternate" hreflang="ru" href="{home_url}ru/">'
           f'<link rel="alternate" hreflang="x-default" href="{home_url}">')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="icon" href="{up}favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="{up}favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{up}favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="{up}apple-touch-icon.png">
<link rel="manifest" href="{up}site.webmanifest">
<meta name="theme-color" content="#f2994a">
<meta property="og:title" content="Cat &amp; Duck Studio">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="https://wobqqq.github.io/cat-and-duck-studio/icon-512.png">
{alt}
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"wobqqq","item":"https://wobqqq.github.io/"}},{{"@type":"ListItem","position":2,"name":"Cat & Duck Studio","item":"{home_url}{'ru/' if lang == 'ru' else ''}"}}]}}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Cat & Duck Studio","url":"{home_url}","logo":"{home_url}icon-512.png","sameAs":["{VK_VIDEO}","{RUSTORE_DEV}","{APPGALLERY_DEV}"]}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top"><a class="brand" href="./">{LOGO}<span>Cat &amp; Duck Studio</span></a>{switch}</header>
<nav class="crumbs" aria-label="{'Навигация' if lang == 'ru' else 'Breadcrumb'}"><ol><li><a href="https://wobqqq.github.io/">wobqqq</a></li><li><span aria-current="page">Cat &amp; Duck Studio</span></li></ol></nav>
<section class="hero">
  <div>
    <h1>Cat &amp; Duck Studio</h1>
    <p class="tag">{t['tag']}</p>
    <p class="lead">{t['lead']}</p>
    <div class="platforms"><span class="pill">🤖 Android</span><span class="pill">🎮 {len(GAMES)} {t['count']}</span><a class="pill" href="{VK_VIDEO}" style="--vk:#0077ff">▶️ {t['vk_pill']}</a><a class="pill hidden" href="{YOUTUBE}" style="--vk:#ff0033">📺 {t['yt_pill']}</a><a class="pill hidden" href="{TIKTOK}" style="--vk:#fe2c55">🎵 {t['tt_pill']}</a><a class="pill" href="{RUSTORE_DEV}" style="--vk:#0077ff">🛒 {t['rs_dev']}</a><a class="pill" href="{APPGALLERY_DEV}" style="--vk:#cf0a2c">🛍️ {t['ag_dev']}</a></div>
  </div>
  {LOGO}
</section>
<main>
<div class="bar"><h2>{t['games']}</h2></div>
<ul class="grid">
{chr(10).join(cards)}
</ul>
<nav class="pager" aria-label="{t['pages']}" data-prev="{t['prev']}" data-next="{t['next']}" hidden></nav>
<section class="vk" aria-labelledby="vk-title">
  <div class="play">{PLAY}</div>
  <div><small>{t['vk_kicker']}</small><h2 id="vk-title">{t['vk_title']}</h2><p>{t['vk_text']}</p></div>
  <a class="btn" href="{VK_VIDEO}" target="_blank" rel="noopener">{t['vk_btn']} →</a>
</section>
<section class="vk yt hidden" aria-labelledby="yt-title">
  <div class="play">{PLAY}</div>
  <div><small>{t['yt_kicker']}</small><h2 id="yt-title">{t['yt_title']}</h2><p>{t['yt_text']}</p></div>
  <a class="btn" href="{YOUTUBE}" target="_blank" rel="noopener">{t['yt_btn']} →</a>
</section>
<section class="vk tt hidden" aria-labelledby="tt-title">
  <div class="play">{PLAY}</div>
  <div><small>{t['tt_kicker']}</small><h2 id="tt-title">{t['tt_title']}</h2><p>{t['tt_text']}</p></div>
  <a class="btn" href="{TIKTOK}" target="_blank" rel="noopener">{t['tt_btn']} →</a>
</section>
<section class="features">
  <div class="feature"><i>📴</i><b>{t['f1'][0]}</b><span>{t['f1'][1]}</span></div>
  <div class="feature"><i>🙅</i><b>{t['f2'][0]}</b><span>{t['f2'][1]}</span></div>
  <div class="feature"><i>🛡️</i><b>{t['f3'][0]}</b><span>{t['f3'][1]}</span></div>
</section>
</main>
<footer><span>© <span class="year">2026</span> Cat &amp; Duck Studio</span><span><a href="{VK_VIDEO}">{t['vk_pill']}</a> · <span class="hidden"><a href="{YOUTUBE}">YouTube</a> · <a href="{TIKTOK}">TikTok</a> · </span><a href="{RUSTORE_DEV}">RuStore</a> · <a href="{APPGALLERY_DEV}">AppGallery</a> · {t['contact']}: <a href="mailto:serzakharevich@yandex.by">serzakharevich@yandex.by</a></span></footer>
</div>
<script>{PAGER}</script>
<script>document.querySelectorAll(".year").forEach(function (e) {{ e.textContent = new Date().getFullYear(); }});</script>
</body>
</html>
'''


(SITE / 'index.html').write_text(page('en'))
(SITE / 'ru').mkdir(exist_ok=True)
(SITE / 'ru' / 'index.html').write_text(page('ru'))
(SITE / 'tool' / 'logo.svg').write_text(
    LOGO.replace('class="logo" ', 'xmlns="http://www.w3.org/2000/svg" width="512" height="512" ')
        .replace('var(--logo-bg)', '#fff1da'))
manifest = {
    'name': 'Cat & Duck Studio', 'short_name': 'Cat & Duck', 'start_url': './', 'scope': './',
    'display': 'browser', 'background_color': '#fff8ec', 'theme_color': '#f2994a',
    'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
              {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}],
}
(SITE / 'site.webmanifest').write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
