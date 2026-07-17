# front/pages/articles.py
import streamlit as st
import pandas as pd
st.markdown("""
    <style>
        /* Основной фон */
        .main { background: #FFFFFF; }
        body { background: #; }
        background: white

        /* Верхнее меню */
        .menu-container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.5rem 2rem;
            background: white;
            border-bottom: 1px solid #e9ecef;
            margin-bottom: 1.5rem;
        }
        .menu-logo {
            font-size: 1.8rem;
            font-weight: 700;
            color: #8E1717;
        }
        .menu-links {
            display: flex;
            gap: 2rem;
            font-size: 1.1rem;
            font-weight: 500;
        }
        .menu-links a {
            text-decoration: none;
            color: black;
            transition: 0.2s;
            cursor: pointer;
        }
        .menu-links a:hover {
            color: #8E1717 ;  /* основной цвет при наведении */
        }
        .menu-links .active {
            color: #8E1717;
            border-bottom: 2px solid #8E1717;
        }

        /* Заголовок вопроса */
        .time-question {
            text-align: center;
            font-size: 1.3rem;
            font-weight: 500;
            margin: 1.5rem 0 2rem 0;
            color: black;
        }

        /* Сетка книг */
        .book-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 2rem;
            padding: 0 1rem;
            margin-top: 1rem;
        }
        .book-card {
            background: #8E1717;
            border-radius: 16px;
            padding: 1.2rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            transition: 0.3s;
            border: 1px solid #f1f3f5;
        }
        .book-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 24px rgba(0,0,0,0.1);
        }
        .book-cover {
            width: 100%;
            height: 200px;
            object-fit: cover;
            border-radius: 12px;
            margin-bottom: 0.8rem;
        }
        .book-title {
            font-size: 1.2rem;
            font-weight: 700;
            color: #FFFFFF;
            margin-bottom: 0.2rem;
        }
        .book-author {
            font-size: 0.95rem;
            color: #FFFFFF;
            margin-bottom: 0.4rem;
        }
        .book-rating {
            display: flex;
            align-items: center;
            gap: 0.3rem;
            margin: 0.4rem 0;
        }
        .book-rating span {
            font-weight: 600;
            color: #f39c12;  /* звёзды оставим жёлтыми */
        }
        .book-desc {
            font-size: 0.9rem;
            color: #FFFFFF;
            margin: 0.5rem 0;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            height: 2.8rem;
        }
        /* Кнопка "Читать" - цвет #8E1717 */
        .book-read-btn {
            background: #FFFFFF;
            color: #8E1717 !important;
            border: none;
            border-radius: 30px;
            padding: 0.4rem 1.2rem;
            font-weight: 500;
            width: 100%;
            transition: 0.2s;
            margin-top: 0.5rem;
            cursor: pointer;
        }
        .book-read-btn:hover {
            background: #FFFFFF;  /* темнее при наведении */
        }
        /* Стили для всех кнопок Streamlit (если будут) */
        .stButton button {
            background: #8E1717 !important;
            color: white !important;
            border-radius: 30px !important;
            border: none !important;
            font-weight: 500 !important;
        }
        .stButton button:hover {
            background: #6b1111 !important;
        }
        
        .stRadio label {
            color: #8E1717 !important;
        }
        /* Адаптив */
        @media (max-width: 768px) {
            .book-grid { grid-template-columns: 1fr; }
            .menu-container { flex-direction: column; gap: 0.5rem; }
        }
    </style>
""", unsafe_allow_html=True)
# ------------------ НАСТРОЙКА СТРАНИЦЫ ------------------
st.set_page_config(
    page_title="Статьи | Онлайн-библиотека",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Каталог статей")
st.markdown("Интересные материалы на самые разные темы – читайте и узнавайте новое!")

# ------------------ ДАННЫЕ СТАТЕЙ (30 шт.) ------------------
articles_data = [
    # 5-минутные статьи (10 шт.)
    {
        "id": 101,
        "title": "Как медитация меняет мозг",
        "author": "Анна Смирнова",
        "category": "Психология",
        "reading_time": 5,
        "description": "Научные факты о влиянии медитации на структуру и работу мозга.",
        "cover": "https://picsum.photos/seed/101/300/400",
        "rating": 4.6,
        "content": "Медитация не просто расслабляет – она физически изменяет мозг. Исследования показывают увеличение серого вещества в областях, отвечающих за память, эмпатию и регуляцию стресса. Всего 10 минут в день способны улучшить когнитивные функции."
    },
    {
        "id": 102,
        "title": "5 правил продуктивного утра",
        "author": "Игорь Петров",
        "category": "Саморазвитие",
        "reading_time": 5,
        "description": "Простые привычки, которые сделают ваше утро энергичным и эффективным.",
        "cover": "https://picsum.photos/seed/102/300/400",
        "rating": 4.3,
        "content": "Вставайте без телефона, выпейте стакан воды, сделайте лёгкую зарядку, запишите три цели на день и съешьте полезный завтрак. Эти привычки запускают правильные гормональные реакции."
    },
    {
        "id": 103,
        "title": "Краткая история письменности",
        "author": "Елена Захарова",
        "category": "История",
        "reading_time": 5,
        "description": "От клинописи до смартфона – как люди учились записывать мысли.",
        "cover": "https://picsum.photos/seed/103/300/400",
        "rating": 4.8,
        "content": "Первые системы письма появились в Месопотамии около 3200 г. до н.э. Затем финикийский алфавит, греческий, латиница. Сегодня мы печатаем пальцами, но суть осталась – передача информации через символы."
    },
    {
        "id": 104,
        "title": "Почему мы зеваем?",
        "author": "Михаил Орлов",
        "category": "Биология",
        "reading_time": 5,
        "description": "Загадка зевоты – от физиологии до социального поведения.",
        "cover": "https://picsum.photos/seed/104/300/400",
        "rating": 4.2,
        "content": "Зевота связана с терморегуляцией мозга, а также с эмпатией – она заразительна. Мы зеваем, когда скучаем, устаём или видим, как зевает кто-то другой. Интересно, что собаки тоже «заражаются» зевотой от хозяев."
    },
    {
        "id": 105,
        "title": "Как выбрать книгу по душе",
        "author": "Дарья Коваль",
        "category": "Литература",
        "reading_time": 5,
        "description": "Советы, как не ошибиться с выбором и найти своё чтение.",
        "cover": "https://picsum.photos/seed/105/300/400",
        "rating": 4.5,
        "content": "Обращайте внимание на отзывы, но доверяйте и интуиции. Читайте аннотации, пролистывайте первые страницы. Не бойтесь бросить скучную книгу – жизнь слишком коротка для плохой литературы."
    },
    {
        "id": 106,
        "title": "Интернет вещей: что это",
        "author": "Сергей Кузнецов",
        "category": "Технологии",
        "reading_time": 5,
        "description": "Как умные устройства меняют наш быт и промышленность.",
        "cover": "https://picsum.photos/seed/106/300/400",
        "rating": 4.4,
        "content": "Интернет вещей (IoT) – это сеть устройств, обменивающихся данными без участия человека. Умные дома, носимые гаджеты, промышленные датчики – всё это уже реальность."
    },
    {
        "id": 107,
        "title": "Самые красивые города Европы",
        "author": "Анастасия Романова",
        "category": "Путешествия",
        "reading_time": 5,
        "description": "Топ-5 городов, которые стоит увидеть своими глазами.",
        "cover": "https://picsum.photos/seed/107/300/400",
        "rating": 4.7,
        "content": "Париж, Рим, Барселона, Прага, Брюгге – каждый из этих городов уникален своей архитектурой, атмосферой и историей. Идеальные места для вдохновения."
    },
    {
        "id": 108,
        "title": "Основы здорового сна",
        "author": "Виктория Новикова",
        "category": "Здоровье",
        "reading_time": 5,
        "description": "Простые правила для крепкого и восстановительного сна.",
        "cover": "https://picsum.photos/seed/108/300/400",
        "rating": 4.9,
        "content": "Спите в тёмной и прохладной комнате, не ешьте за 2-3 часа до сна, избегайте экранов за час. Ложитесь и вставайте в одно и то же время – циркадные ритмы скажут вам спасибо."
    },
    {
        "id": 109,
        "title": "Как развить креативность",
        "author": "Павел Лебедев",
        "category": "Психология",
        "reading_time": 5,
        "description": "Упражнения и привычки для прокачки творческого мышления.",
        "cover": "https://picsum.photos/seed/109/300/400",
        "rating": 4.3,
        "content": "Читайте, путешествуйте, общайтесь с непохожими людьми, ведите дневник идей, рисуйте, даже если не умеете. Мозг любит новые впечатления – они рождают нейронные связи."
    },
    {
        "id": 110,
        "title": "Что такое эмоциональный интеллект",
        "author": "Ольга Васильева",
        "category": "Психология",
        "reading_time": 5,
        "description": "Как понимать и управлять своими эмоциями и чувствами других.",
        "cover": "https://picsum.photos/seed/110/300/400",
        "rating": 4.6,
        "content": "Эмоциональный интеллект (EQ) – способность распознавать эмоции, понимать их причины и использовать для принятия решений. Высокий EQ помогает в карьере и личной жизни."
    },

    # 10-минутные статьи (10 шт.)
    {
        "id": 111,
        "title": "Эволюция операционных систем",
        "author": "Алексей Фёдоров",
        "category": "Технологии",
        "reading_time": 10,
        "description": "От MS-DOS до Windows 11 и macOS – путь длиной в десятилетия.",
        "cover": "https://picsum.photos/seed/111/300/400",
        "rating": 4.5,
        "content": "Первые ОС были текстовыми и требовали знания команд. Затем появился графический интерфейс. Сегодня мы используем облачные и мобильные ОС, а будущее за квантовыми вычислениями."
    },
    {
        "id": 112,
        "title": "Архитектура древнего Рима",
        "author": "Мария Соколова",
        "category": "Архитектура",
        "reading_time": 10,
        "description": "Как римляне строили акведуки, амфитеатры и термы, которые стоят до сих пор.",
        "cover": "https://picsum.photos/seed/112/300/400",
        "rating": 4.8,
        "content": "Римляне изобрели бетон, арку и купол. Их инженерные решения позволили возводить гигантские сооружения. Колизей, Пантеон, акведуки – наследие, восхищающее и сегодня."
    },
    {
        "id": 113,
        "title": "Психология денег",
        "author": "Евгений Морозов",
        "category": "Финансы",
        "reading_time": 10,
        "description": "Как наши убеждения влияют на финансовое поведение и успех.",
        "cover": "https://picsum.photos/seed/113/300/400",
        "rating": 4.4,
        "content": "Люди с деньгами ведут себя иначе: они меньше рискуют, больше инвестируют в образование и здоровье. Но главное – их мышление: они видят возможности, а не препятствия."
    },
    {
        "id": 114,
        "title": "История русского балета",
        "author": "Алина Воробьёва",
        "category": "Искусство",
        "reading_time": 10,
        "description": "От императорских театров до мирового признания – путь русского балета.",
        "cover": "https://picsum.photos/seed/114/300/400",
        "rating": 4.9,
        "content": "Русский балет берёт начало в XVIII веке. Дягилевские сезоны, Павлова, Нижинский, Барышников – имена, которые навсегда вписаны в историю мирового искусства."
    },
    {
        "id": 115,
        "title": "Как работают квантовые компьютеры",
        "author": "Николай Тихонов",
        "category": "Наука",
        "reading_time": 10,
        "description": "Введение в квантовые вычисления для нефизиков.",
        "cover": "https://picsum.photos/seed/115/300/400",
        "rating": 4.6,
        "content": "Квантовые компьютеры используют кубиты, которые могут быть в суперпозиции. Это позволяет решать задачи, недоступные классическим машинам: моделирование молекул, оптимизация, криптография."
    },
    {
        "id": 116,
        "title": "Правила ухода за комнатными растениями",
        "author": "Юлия Григорьева",
        "category": "Хобби",
        "reading_time": 10,
        "description": "Секреты выращивания здоровых и красивых растений в квартире.",
        "cover": "https://picsum.photos/seed/116/300/400",
        "rating": 4.3,
        "content": "Полив, освещение, температура, удобрения – каждый фактор важен. У каждого растения свои потребности. Начните с неприхотливых: спатифиллум, сансевиерия, замиокулькас."
    },
    {
        "id": 117,
        "title": "Великие географические открытия",
        "author": "Георгий Иванов",
        "category": "История",
        "reading_time": 10,
        "description": "Колумб, Магеллан, Кук – как европейцы исследовали планету.",
        "cover": "https://picsum.photos/seed/117/300/400",
        "rating": 4.7,
        "content": "Путешествия XV–XVI веков изменили карту мира, привели к колониализму и культурному обмену. Это была эпоха смелости, жадности и удивительных открытий."
    },
    {
        "id": 118,
        "title": "Основы фотографии для начинающих",
        "author": "Дмитрий Белов",
        "category": "Фото",
        "reading_time": 10,
        "description": "Как сделать качественные снимки на телефон или камеру.",
        "cover": "https://picsum.photos/seed/118/300/400",
        "rating": 4.5,
        "content": "Правило третей, выдержка, диафрагма, ISO – базовые понятия. Свет – главный инструмент. Не бойтесь экспериментировать и снимать много."
    },
    {
        "id": 119,
        "title": "Секреты долголетия от японцев",
        "author": "Татьяна Сато",
        "category": "Здоровье",
        "reading_time": 10,
        "description": "Привычки, которые помогают жить более ста лет.",
        "cover": "https://picsum.photos/seed/119/300/400",
        "rating": 4.8,
        "content": "Окинава – один из регионов-долгожителей. Там едят рыбу, овощи, сою, пьют зелёный чай, много двигаются и сохраняют социальные связи. Важна и философия икигай – ощущение цели."
    },
    {
        "id": 120,
        "title": "Как написать захватывающий рассказ",
        "author": "Антон Чехов",
        "category": "Литература",
        "reading_time": 10,
        "description": "Советы классика и современных писателей для начинающих авторов.",
        "cover": "https://picsum.photos/seed/120/300/400",
        "rating": 4.4,
        "content": "Коротко, но ёмко. Хороший рассказ начинается с интриги, содержит динамику и неожиданную развязку. Работайте над диалогами и деталями – они создают атмосферу."
    },

    # 15-минутные статьи (10 шт.)
    {
        "id": 121,
        "title": "История Интернета: от ARPANET до 5G",
        "author": "Владимир Смирнов",
        "category": "Технологии",
        "reading_time": 15,
        "description": "Как сеть, созданная для военных, стала нашей повседневностью.",
        "cover": "https://picsum.photos/seed/121/300/400",
        "rating": 4.7,
        "content": "1969 год – первый обмен данными между узлами. Затем электронная почта, WWW, социальные сети, мобильный интернет. Сегодня 5G и IoT меняют мир. Будущее за нейросетями и квантами."
    },
    {
        "id": 122,
        "title": "Философия стоицизма в современном мире",
        "author": "Александр Марков",
        "category": "Философия",
        "reading_time": 15,
        "description": "Учения Сенеки, Эпиктета и Марка Аврелия – как они помогают сегодня.",
        "cover": "https://picsum.photos/seed/122/300/400",
        "rating": 4.9,
        "content": "Стоицизм учит различать то, что мы можем контролировать, и то, что нет. Принимать неизбежное, сохранять внутренний покой. Эти принципы актуальны в эпоху стресса и неопределённости."
    },
    {
        "id": 123,
        "title": "Как устроен человеческий глаз",
        "author": "Екатерина Зайцева",
        "category": "Биология",
        "reading_time": 15,
        "description": "От роговицы до зрительной коры – сложный путь света.",
        "cover": "https://picsum.photos/seed/123/300/400",
        "rating": 4.6,
        "content": "Глаз – оптический прибор. Свет преломляется на роговице и хрусталике, попадает на сетчатку, где палочки и колбочки преобразуют его в сигналы. Мозг достраивает картинку, и мы видим мир."
    },
    {
        "id": 124,
        "title": "Архитектура готических соборов",
        "author": "Марина Тихонова",
        "category": "Архитектура",
        "reading_time": 15,
        "description": "Стрельчатые арки, витражи, летящие контрфорсы – как это работает.",
        "cover": "https://picsum.photos/seed/124/300/400",
        "rating": 4.8,
        "content": "Готика – это не только красота, но и инженерный гений. Каркасная система позволила делать огромные окна и высокие своды. Соборы строились столетиями, в них воплощалась вера."
    },
    {
        "id": 125,
        "title": "Экономика счастья: что говорит наука",
        "author": "Наталья Громова",
        "category": "Экономика",
        "reading_time": 15,
        "description": "Связь между доходами, социальным статусом и уровнем счастья.",
        "cover": "https://picsum.photos/seed/125/300/400",
        "rating": 4.5,
        "content": "После удовлетворения базовых потребностей деньги перестают делать нас счастливее. Важны отношения, здоровье, свобода, дело по душе. Страны с высоким ВВП не всегда лидируют в рейтингах счастья."
    },
    {
        "id": 126,
        "title": "Творчество Ван Гога: символизм и страсть",
        "author": "Олег Соколов",
        "category": "Искусство",
        "reading_time": 15,
        "description": "Жизнь и картины художника, который не был понят при жизни.",
        "cover": "https://picsum.photos/seed/126/300/400",
        "rating": 4.9,
        "content": "Винсент Ван Гог создал более 2000 произведений, но продал при жизни лишь одну картину. Его яркие краски, экспрессивные мазки и эмоциональная глубина сделали его иконой постимпрессионизма."
    },
    {
        "id": 127,
        "title": "Глобальное потепление: мифы и реальность",
        "author": "Илья Воронов",
        "category": "Экология",
        "reading_time": 15,
        "description": "Что стоит за климатическими изменениями и как мы можем помочь.",
        "cover": "https://picsum.photos/seed/127/300/400",
        "rating": 4.7,
        "content": "Средняя температура Земли растёт из-за парниковых газов. Последствия: таяние ледников, экстремальная погода, подъём уровня моря. Переход на возобновляемую энергию – один из путей решения."
    },
    {
        "id": 128,
        "title": "Психология группового поведения",
        "author": "Виктор Петров",
        "category": "Психология",
        "reading_time": 15,
        "description": "Как люди ведут себя в толпе и почему стадный инстинкт силён.",
        "cover": "https://picsum.photos/seed/128/300/400",
        "rating": 4.4,
        "content": "В группах мы теряем индивидуальность, подчиняемся лидеру, эмоции усиливаются. Социальные психологи изучают, как управлять толпой и как противостоять её негативному влиянию."
    },
    {
        "id": 129,
        "title": "История шахмат: от древности до нейросетей",
        "author": "Глеб Нестеров",
        "category": "Спорт/Интеллект",
        "reading_time": 15,
        "description": "Как игра, возникшая в Индии, стала интеллектуальным спортом и ареной ИИ.",
        "cover": "https://picsum.photos/seed/129/300/400",
        "rating": 4.8,
        "content": "Шахматы появились в VI веке. Эволюционировали через арабский шатрандж до современных правил. В 1997 году Deep Blue победил Каспарова, а сегодня нейросети играют на уровне, недоступном людям."
    },
    {
        "id": 130,
        "title": "Путешествие по Транссибирской магистрали",
        "author": "Денис Кузнецов",
        "category": "Путешествия",
        "reading_time": 15,
        "description": "Поезд через всю Россию – впечатления, города, природа.",
        "cover": "https://picsum.photos/seed/130/300/400",
        "rating": 4.6,
        "content": "Транссиб – самая длинная железная дорога в мире (9288 км). Путь от Москвы до Владивостока занимает неделю. По пути – Урал, Сибирь, Байкал, дальневосточная тайга. Это путешествие навсегда запоминается."
    }
]

df = pd.DataFrame(articles_data)

# ------------------ БОКОВАЯ ПАНЕЛЬ ФИЛЬТРОВ ------------------
st.sidebar.header("🔍 Фильтры")

# Поиск по названию или автору
search_query = st.sidebar.text_input("Поиск", placeholder="Введите запрос...",key='search_filter')

# Фильтр по времени чтения (аналогично книгам)
time_options = ["Все", "5 минут", "10 минут", "15 минут"]
selected_time = st.sidebar.selectbox("Время чтения", time_options)

# Кнопка сброса
if st.sidebar.button("🔄 Сбросить фильтры"):
    st.query_params.clear()
    st.rerun()

# ------------------ ПРИМЕНЕНИЕ ФИЛЬТРОВ ------------------
filtered_df = df.copy()

if search_query:
    mask = (
        filtered_df["title"].str.contains(search_query, case=False, na=False) |
        filtered_df["author"].str.contains(search_query, case=False, na=False)
    )
    filtered_df = filtered_df[mask]

if selected_time != "Все":
    time_map = {"5 минут": 5, "10 минут": 10, "15 минут": 15}
    filtered_df = filtered_df[filtered_df["reading_time"] == time_map[selected_time]]

# ------------------ СОРТИРОВКА ------------------
sort_options = {
    "По названию (А–Я)": "title",
    "По автору (А–Я)": "author",
    "По времени чтения (сначала короткие)": "reading_time",
    "По рейтингу (убывание)": "rating"
}
sort_by = st.selectbox("Сортировать по", list(sort_options.keys()))
ascending = True if "А–Я" in sort_by or "короткие" in sort_by else False
if "убывание" in sort_by:
    ascending = False
filtered_df = filtered_df.sort_values(by=sort_options[sort_by], ascending=ascending)

# ------------------ ОТОБРАЖЕНИЕ СТАТЕЙ ------------------
st.markdown(f"**Найдено статей:** {len(filtered_df)}")

if len(filtered_df) == 0:
    st.warning("Статей по заданным критериям не найдено.")
else:
    cols_per_row = 3
    for i in range(0, len(filtered_df), cols_per_row):
        row_articles = filtered_df.iloc[i:i+cols_per_row]
        cols = st.columns(cols_per_row)
        for idx, (_, article) in enumerate(row_articles.iterrows()):
            with cols[idx]:
                st.image(article["cover"], width=150)
                st.subheader(article["title"])
                st.write(f"**Автор:** {article['author']}")
                st.write(f"**Категория:** {article['category']}")
                st.write(f"**⏱️ {article['reading_time']} мин**")  # теперь поле reading_time
                # Рейтинг
                stars = "⭐" * int(article["rating"]) + "☆" * (5 - int(article["rating"]))
                st.write(f"**Рейтинг:** {stars} ({article['rating']})")
                st.write(f"_{article['description']}_")
                if st.button(f"Читать", key=f"read_{article['id']}"):
                    st.info(f"📖 **{article['title']}**\n\n{article['content']}")
                st.markdown("---")

# ------------------ СТАТИСТИКА ------------------
with st.expander("📊 Статистика статей"):
    col1, col2, col3 = st.columns(3)
    col1.metric("Всего статей", len(df))
    col2.metric("Средний рейтинг", round(df["rating"].mean(), 2))
    col3.metric("Среднее время чтения", f"{df['reading_time'].mean():.0f} мин")

    most_common_category = df["category"].mode()[0]
    st.write(f"**Самый популярный жанр:** {most_common_category}")

    st.subheader("Распределение по времени чтения")
    time_counts = df["reading_time"].value_counts().sort_index()
    st.bar_chart(time_counts)