# front/pages/catalog.py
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
    page_title="Каталог книг",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Каталог книг")
st.markdown("Добро пожаловать в нашу онлайн-библиотеку! Выберите книгу для чтения.")

books_data = [
    {
        "id": 1,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "genre": "Роман",
        "year": 1967,
        "rating": 4.8,
        "cover": "https://covers.openlibrary.org/b/olid/OL809098M-L.jpg",
        "reading_time": 120,
        "desc": "Знаменитый роман о сатане, посетившем Москву."
    },
    {
        "id": 2,
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "genre": "Роман",
        "year": 1866,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL37044740M-L.jpg",
        "reading_time": 150,
        "desc": "История студента Раскольникова и его моральных терзаний."
    },
    {
        "id": 3,
        "title": "1984",
        "author": "Джордж Оруэлл",
        "genre": "Антиутопия",
        "year": 1949,
        "rating": 4.9,
        "cover": "https://covers.openlibrary.org/b/olid/OL39803336M-L.jpg",
        "reading_time": 90,
        "desc": "Роман о тоталитарном обществе и Большом Брате."
    },
    {
        "id": 4,
        "title": "Гарри Поттер и философский камень",
        "author": "Дж. К. Роулинг",
        "genre": "Фэнтези",
        "year": 1997,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL32050734M-L.jpg",
        "reading_time": 80,
        "desc": "Первая книга о юном волшебнике."
    },
    {
        "id": 5,
        "title": "Война и мир",
        "author": "Лев Толстой",
        "genre": "Эпопея",
        "year": 1869,
        "rating": 4.5,
        "cover": "https://covers.openlibrary.org/b/olid/OL23213727M-L.jpg",
        "reading_time": 200,
        "desc": "Всемирно известное произведение о жизни русского общества."
    },
    {
        "id": 6,
        "title": "Маленький принц",
        "author": "Антуан де Сент-Экзюпери",
        "genre": "Философская сказка",
        "year": 1943,
        "rating": 4.9,
        "cover": "https://covers.openlibrary.org/b/olid/OL6462595M-L.jpg",
        "reading_time": 30,
        "desc": "Мудрая сказка о дружбе и любви."
    },
    {
        "id": 7,
        "title": "Три товарища",
        "author": "Эрих Мария Ремарк",
        "genre": "Роман",
        "year": 1936,
        "rating": 4.4,
        "cover": "https://covers.openlibrary.org/b/olid/OL6350807M-L.jpg",
        "reading_time": 110,
        "desc": "Грустная история о дружбе и любви в послевоенной Германии."
    },
    {
        "id": 8,
        "title": "Убить пересмешника",
        "author": "Харпер Ли",
        "genre": "Роман",
        "year": 1960,
        "rating": 4.8,
        "cover": "https://covers.openlibrary.org/b/olid/OL37027463M-L.jpg",
        "reading_time": 100,
        "desc": "История о расовой несправедливости в американском юге."
    },
    {
        "id": 9,
        "title": "Великий Гэтсби",
        "author": "Фрэнсис Скотт Фицджеральд",
        "genre": "Роман",
        "year": 1925,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL26491065M-L.jpg",
        "reading_time": 80,
        "desc": "Трагическая история о богатстве и любви в эпоху джаза."
    },
    {
        "id": 10,
        "title": "Над пропастью во ржи",
        "author": "Джером Д. Сэлинджер",
        "genre": "Роман",
        "year": 1951,
        "rating": 4.5,
        "cover": "https://covers.openlibrary.org/b/olid/OL24933967M-L.jpg",
        "reading_time": 70,
        "desc": "История подростка Холдена Колфилда."
    },
    {
        "id": 11,
        "title": "Гордость и предубеждение",
        "author": "Джейн Остин",
        "genre": "Роман",
        "year": 1813,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL57631501M-L.jpg",
        "reading_time": 95,
        "desc": "Классический роман о любви и социальных условностях."
    },
    {
        "id": 12,
        "title": "Анна Каренина",
        "author": "Лев Толстой",
        "genre": "Роман",
        "year": 1877,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL8978627M-L.jpg",
        "reading_time": 180,
        "desc": "Трагическая история любви замужней женщины."
    },
    {
        "id": 13,
        "title": "Дон Кихот",
        "author": "Мигель де Сервантес",
        "genre": "Роман",
        "year": 1605,
        "rating": 4.4,
        "cover": "https://covers.openlibrary.org/b/olid/OL58790139M-L.jpg",
        "reading_time": 160,
        "desc": "Сатирический роман о рыцаре печального образа."
    },
    {
        "id": 14,
        "title": "Гамлет",
        "author": "Уильям Шекспир",
        "genre": "Драма",
        "year": 1603,
        "rating": 4.8,
        "cover": "https://covers.openlibrary.org/b/olid/OL24399240M-L.jpg",
        "reading_time": 60,
        "desc": "Трагедия о принце датском."
    },
    {
        "id": 15,
        "title": "Фауст",
        "author": "Иоганн Вольфганг Гёте",
        "genre": "Драма",
        "year": 1808,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL23409479M-L.jpg",
        "reading_time": 140,
        "desc": "Философская драма о сделке с дьяволом."
    },
    {
        "id": 16,
        "title": "Моби Дик",
        "author": "Герман Мелвилл",
        "genre": "Приключения",
        "year": 1851,
        "rating": 4.5,
        "cover": "https://covers.openlibrary.org/b/olid/OL347357M-L.jpg",
        "reading_time": 170,
        "desc": "Охота на белого кита."
    },
    {
        "id": 17,
        "title": "Портрет Дориана Грея",
        "author": "Оскар Уайльд",
        "genre": "Роман",
        "year": 1890,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL14034381M-L.jpg",
        "reading_time": 85,
        "desc": "История о человеке, сохранившем молодость ценой души."
    },
    {
        "id": 18,
        "title": "Божественная комедия",
        "author": "Данте Алигьери",
        "genre": "Поэма",
        "year": 1321,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL13520194M-L.jpg",
        "reading_time": 130,
        "desc": "Путешествие по Аду, Чистилищу и Раю."
    },
    {
        "id": 19,
        "title": "Сто лет одиночества",
        "author": "Габриэль Гарсиа Маркес",
        "genre": "Магический реализм",
        "year": 1967,
        "rating": 4.9,
        "cover": "https://covers.openlibrary.org/b/olid/OL26683853M-L.jpg",
        "reading_time": 125,
        "desc": "Сага о семье Буэндиа."
    },
    {
        "id": 20,
        "title": "Идиот",
        "author": "Фёдор Достоевский",
        "genre": "Роман",
        "year": 1869,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL6974856M-L.jpg",
        "reading_time": 145,
        "desc": "История князя Мышкина."
    },
    {
        "id": 21,
        "title": "Алхимик",
        "author": "Пауло Коэльо",
        "genre": "Притча",
        "year": 1988,
        "rating": 4.4,
        "cover": "https://covers.openlibrary.org/b/olid/OL1745833M-L.jpg",
        "reading_time": 60,
        "desc": "Путь пастуха к своей мечте."
    },
    {
        "id": 22,
        "title": "Коллекционер",
        "author": "Джон Фаулз",
        "genre": "Триллер",
        "year": 1963,
        "rating": 4.3,
        "cover": "https://covers.openlibrary.org/b/olid/OL51001064M-L.jpg",
        "reading_time": 105,
        "desc": "Психологический роман о коллекционере бабочек."
    },
    {
        "id": 23,
        "title": "Дом, в котором...",
        "author": "Мариам Петросян",
        "genre": "Мистика",
        "year": 2009,
        "rating": 4.8,
        "cover": "https://covers.openlibrary.org/b/olid/OL27022756M-L.jpg",
        "reading_time": 180,
        "desc": "История обитателей интерната для детей-инвалидов."
    },
    {
        "id": 24,
        "title": "Вино из одуванчиков",
        "author": "Рэй Брэдбери",
        "genre": "Фантастика",
        "year": 1957,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL9493901M-L.jpg",
        "reading_time": 75,
        "desc": "Автобиографический роман о детстве."
    },
    {
        "id": 25,
        "title": "451° по Фаренгейту",
        "author": "Рэй Брэдбери",
        "genre": "Антиутопия",
        "year": 1953,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL6137190M-L.jpg",
        "reading_time": 85,
        "desc": "Мир, где книги запрещены и сжигаются."
    },
    {
        "id": 26,
        "title": "О дивный новый мир",
        "author": "Олдос Хаксли",
        "genre": "Антиутопия",
        "year": 1932,
        "rating": 4.6,
        "cover": "https://covers.openlibrary.org/b/olid/OL24366087M-L.jpg",
        "reading_time": 95,
        "desc": "Будущее, построенное на генной инженерии."
    },
    {
        "id": 27,
        "title": "Дневник Анны Франк",
        "author": "Анна Франк",
        "genre": "Документальная проза",
        "year": 1947,
        "rating": 4.9,
        "cover": "https://covers.openlibrary.org/b/olid/OL23244126M-L.jpg",
        "reading_time": 55,
        "desc": "Дневник еврейской девочки, прятавшейся от нацистов."
    },
    {
        "id": 28,
        "title": "Мартин Иден",
        "author": "Джек Лондон",
        "genre": "Роман",
        "year": 1909,
        "rating": 4.5,
        "cover": "https://covers.openlibrary.org/b/olid/OL7349860M-L.jpg",
        "reading_time": 135,
        "desc": "История писателя, поднявшегося из низов."
    },
    {
        "id": 29,
        "title": "Игра престолов",
        "author": "Джордж Р. Р. Мартин",
        "genre": "Фэнтези",
        "year": 1996,
        "rating": 4.8,
        "cover": "https://covers.openlibrary.org/b/olid/OL27912404M-L.jpg",
        "reading_time": 220,
        "desc": "Первая книга цикла «Песнь льда и огня»."
    },
    {
        "id": 30,
        "title": "Шантарам",
        "author": "Грегори Дэвид Робертс",
        "genre": "Приключения",
        "year": 2003,
        "rating": 4.7,
        "cover": "https://covers.openlibrary.org/b/olid/OL10686997M-L.jpg",
        "reading_time": 160,
        "desc": "Эпическое путешествие по Индии."
    },
    {
        "id": 31,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "genre": "Роман",
        "year": 1967,
        "description": "Знаменитый роман о сатане, посетившем Москву 1930-х годов.",
        "cover": "https://covers.openlibrary.org/b/olid/OL809098M-L.jpg",
        "rating": 4.8,
        "reading_time": 120,
        "desc": "Знаменитый роман о сатане, посетившем Москву 1930-х годов."
    },
    {
        "id": 32,
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "genre": "Роман",
        "year": 1866,
        "description": "История студента Раскольникова и его моральных терзаний.",
        "cover": "https://covers.openlibrary.org/b/olid/OL37044740M-L.jpg",
        "rating": 4.7,
        "reading_time": 150,
        "desc": "История студента Раскольникова и его моральных терзаний."
    },
    {
        "id": 33,
        "title": "1984",
        "author": "Джордж Оруэлл",
        "genre": "Антиутопия",
        "year": 1949,
        "description": "Роман о тоталитарном обществе и Большом Брате.",
        "cover": "https://covers.openlibrary.org/b/olid/OL39803336M-L.jpg",
        "rating": 4.9,
        "reading_time": 90,
        "desc": "Роман о тоталитарном обществе и Большом Брате."
    },
    {
        "id": 34,
        "title": "Гарри Поттер и философский камень",
        "author": "Дж. К. Роулинг",
        "genre": "Фэнтези",
        "year": 1997,
        "description": "Первая книга о юном волшебнике.",
        "cover": "https://covers.openlibrary.org/b/olid/OL32050734M-L.jpg",
        "rating": 4.6,
        "reading_time": 80,
        "desc": "Первая книга о юном волшебнике."
    },
    {
        "id": 35,
        "title": "Война и мир",
        "author": "Лев Толстой",
        "genre": "Эпопея",
        "year": 1869,
        "description": "Всемирно известное произведение о жизни русского общества в эпоху Наполеоновских войн.",
        "cover": "https://covers.openlibrary.org/b/olid/OL23213727M-L.jpg",
        "rating": 4.5,
        "reading_time": 200,
        "desc": "Всемирно известное произведение о жизни русского общества."
    },
    {
        "id": 36,
        "title": "Маленький принц",
        "author": "Антуан де Сент-Экзюпери",
        "genre": "Философская сказка",
        "year": 1943,
        "description": "Мудрая сказка о дружбе и любви.",
        "cover": "https://covers.openlibrary.org/b/olid/OL6462595M-L.jpg",
        "rating": 4.9,
        "reading_time": 30,
        "desc": "Мудрая сказка о дружбе и любви."
    },
    {
        "id": 37,
        "title": "Три товарища",
        "author": "Эрих Мария Ремарк",
        "genre": "Роман",
        "year": 1936,
        "description": "Грустная история о дружбе и любви в послевоенной Германии.",
        "cover": "https://covers.openlibrary.org/b/olid/OL6350807M-L.jpg",
        "rating": 4.4,
        "reading_time": 110,
        "desc": "Грустная история о дружбе и любви в послевоенной Германии."
    },
    {
        "id": 38,
        "title": "Убить пересмешника",
        "author": "Харпер Ли",
        "genre": "Роман",
        "year": 1960,
        "description": "История о расовой несправедливости в американском юге.",
        "cover": "https://covers.openlibrary.org/b/olid/OL37027463M-L.jpg",
        "rating": 4.8,
        "reading_time": 100,
        "desc": "История о расовой несправедливости в американском юге."
    },
    {
        "id": 39,
        "title": "Великий Гэтсби",
        "author": "Фрэнсис Скотт Фицджеральд",
        "genre": "Роман",
        "year": 1925,
        "description": "Трагическая история о богатстве и любви в эпоху джаза.",
        "cover": "https://covers.openlibrary.org/b/olid/OL26491065M-L.jpg",
        "rating": 4.6,
        "reading_time": 80,
        "desc": "Трагическая история о богатстве и любви в эпоху джаза."
    },
    {
        "id": 40,
        "title": "Над пропастью во ржи",
        "author": "Джером Д. Сэлинджер",
        "genre": "Роман",
        "year": 1951,
        "description": "История подростка Холдена Колфилда.",
        "cover": "https://covers.openlibrary.org/b/olid/OL24933967M-L.jpg",
        "rating": 4.5,
        "reading_time": 70,
        "desc": "История подростка Холдена Колфилда."
    },
    {
        "id": 41,
        "title": "Гордость и предубеждение",
        "author": "Джейн Остин",
        "genre": "Роман",
        "year": 1813,
        "description": "Классический роман о любви и социальных условностях.",
        "cover": "https://covers.openlibrary.org/b/olid/OL57631501M-L.jpg",
        "rating": 4.7,
        "reading_time": 95,
        "desc": "Классический роман о любви и социальных условностях."
    },
    {
        "id": 42,
        "title": "Анна Каренина",
        "author": "Лев Толстой",
        "genre": "Роман",
        "year": 1877,
        "description": "Трагическая история любви замужней женщины.",
        "cover": "https://covers.openlibrary.org/b/olid/OL8978627M-L.jpg",
        "rating": 4.7,
        "reading_time": 180,
        "desc": "Трагическая история любви замужней женщины."
    },
    {
        "id": 43,
        "title": "Дон Кихот",
        "author": "Мигель де Сервантес",
        "genre": "Роман",
        "year": 1605,
        "description": "Сатирический роман о рыцаре печального образа.",
        "cover": "https://covers.openlibrary.org/b/olid/OL58790139M-L.jpg",
        "rating": 4.4,
        "reading_time": 160,
        "desc": "Сатирический роман о рыцаре печального образа."
    },
    {
        "id": 44,
        "title": "Гамлет",
        "author": "Уильям Шекспир",
        "genre": "Драма",
        "year": 1603,
        "description": "Трагедия о принце датском.",
        "cover": "https://covers.openlibrary.org/b/olid/OL24399240M-L.jpg",
        "rating": 4.8,
        "reading_time": 60,
        "desc": "Трагедия о принце датском."
    },
    {
        "id": 45,
        "title": "Фауст",
        "author": "Иоганн Вольфганг Гёте",
        "genre": "Драма",
        "year": 1808,
        "description": "Философская драма о сделке с дьяволом.",
        "cover": "https://covers.openlibrary.org/b/olid/OL23409479M-L.jpg",
        "rating": 4.6,
        "reading_time": 140,
        "desc": "Философская драма о сделке с дьяволом."
    },
    {
        "id": 46,
        "title": "Моби Дик",
        "author": "Герман Мелвилл",
        "genre": "Приключения",
        "year": 1851,
        "description": "Охота на белого кита.",
        "cover": "https://covers.openlibrary.org/b/olid/OL347357M-L.jpg",
        "rating": 4.5,
        "reading_time": 170,
        "desc": "Охота на белого кита."
    },
    {
        "id": 47,
        "title": "Портрет Дориана Грея",
        "author": "Оскар Уайльд",
        "genre": "Роман",
        "year": 1890,
        "description": "История о человеке, сохранившем молодость ценой души.",
        "cover": "https://covers.openlibrary.org/b/olid/OL14034381M-L.jpg",
        "rating": 4.6,
        "reading_time": 85,
        "desc": "История о человеке, сохранившем молодость ценой души."
    },
    {
        "id": 48,
        "title": "Божественная комедия",
        "author": "Данте Алигьери",
        "genre": "Поэма",
        "year": 1321,
        "description": "Путешествие по Аду, Чистилищу и Раю.",
        "cover": "https://covers.openlibrary.org/b/olid/OL13520194M-L.jpg",
        "rating": 4.7,
        "reading_time": 130,
        "desc": "Путешествие по Аду, Чистилищу и Раю."
    },
    {
        "id": 49,
        "title": "Сто лет одиночества",
        "author": "Габриэль Гарсиа Маркес",
        "genre": "Магический реализм",
        "year": 1967,
        "description": "Сага о семье Буэндиа.",
        "cover": "https://covers.openlibrary.org/b/olid/OL26683853M-L.jpg",
        "rating": 4.9,
        "reading_time": 125,
        "desc": "Сага о семье Буэндиа."
    },
    {
        "id": 50,
        "title": "Идиот",
        "author": "Фёдор Достоевский",
        "genre": "Роман",
        "year": 1869,
        "description": "История князя Мышкина.",
        "cover": "https://covers.openlibrary.org/b/olid/OL6974856M-L.jpg",
        "rating": 4.6,
        "reading_time": 145,
        "desc": "История князя Мышкина."
    },
    {
        "id": 51,
        "title": "Алхимик",
        "author": "Пауло Коэльо",
        "genre": "Притча",
        "year": 1988,
        "description": "Путь пастуха к своей мечте.",
        "cover": "https://covers.openlibrary.org/b/olid/OL1745833M-L.jpg",
        "rating": 4.4,
        "reading_time": 60,
        "desc": "Путь пастуха к своей мечте."
    },
    {
        "id": 52,
        "title": "Коллекционер",
        "author": "Джон Фаулз",
        "genre": "Триллер",
        "year": 1963,
        "description": "Психологический роман о коллекционере бабочек.",
        "cover": "https://covers.openlibrary.org/b/olid/OL51001064M-L.jpg",
        "rating": 4.3,
        "reading_time": 105,
        "desc": "Психологический роман о коллекционере бабочек."
    },
    {
        "id": 53,
        "title": "Дом, в котором...",
        "author": "Мариам Петросян",
        "genre": "Мистика",
        "year": 2009,
        "description": "История обитателей интерната для детей-инвалидов.",
        "cover": "https://covers.openlibrary.org/b/olid/OL27022756M-L.jpg",
        "rating": 4.8,
        "reading_time": 180,
        "desc": "История обитателей интерната для детей-инвалидов."
    },
    {
        "id": 54,
        "title": "Вино из одуванчиков",
        "author": "Рэй Брэдбери",
        "genre": "Фантастика",
        "year": 1957,
        "description": "Автобиографический роман о детстве.",
        "cover": "https://covers.openlibrary.org/b/olid/OL9493901M-L.jpg",
        "rating": 4.7,
        "reading_time": 75,
        "desc": "Автобиографический роман о детстве."
    },
    {
        "id": 55,
        "title": "451° по Фаренгейту",
        "author": "Рэй Брэдбери",
        "genre": "Антиутопия",
        "year": 1953,
        "description": "Мир, где книги запрещены и сжигаются.",
        "cover": "https://covers.openlibrary.org/b/olid/OL6137190M-L.jpg",
        "rating": 4.7,
        "reading_time": 85,
        "desc": "Мир, где книги запрещены и сжигаются."
    },
    {
        "id": 56,
        "title": "О дивный новый мир",
        "author": "Олдос Хаксли",
        "genre": "Антиутопия",
        "year": 1932,
        "description": "Будущее, построенное на генной инженерии и консьюмеризме.",
        "cover": "https://covers.openlibrary.org/b/olid/OL24366087M-L.jpg",
        "rating": 4.6,
        "reading_time": 95,
        "desc": "Будущее, построенное на генной инженерии и консьюмеризме."
    },
    {
        "id": 57,
        "title": "Дневник Анны Франк",
        "author": "Анна Франк",
        "genre": "Документальная проза",
        "year": 1947,
        "description": "Дневник еврейской девочки, прятавшейся от нацистов.",
        "cover": "https://covers.openlibrary.org/b/olid/OL23244126M-L.jpg",
        "rating": 4.9,
        "reading_time": 55,
        "desc": "Дневник еврейской девочки, прятавшейся от нацистов."
    },
    {
        "id": 58,
        "title": "Мартин Иден",
        "author": "Джек Лондон",
        "genre": "Роман",
        "year": 1909,
        "description": "История писателя, поднявшегося из низов.",
        "cover": "https://covers.openlibrary.org/b/olid/OL7349860M-L.jpg",
        "rating": 4.5,
        "reading_time": 135,
        "desc": "История писателя, поднявшегося из низов."
    },
    {
        "id": 59,
        "title": "Игра престолов",
        "author": "Джордж Р. Р. Мартин",
        "genre": "Фэнтези",
        "year": 1996,
        "description": "Первая книга цикла «Песнь льда и огня».",
        "cover": "https://covers.openlibrary.org/b/olid/OL27912404M-L.jpg",
        "rating": 4.8,
        "reading_time": 220,
        "desc": "Первая книга цикла «Песнь льда и огня»."
    },
    {
        "id": 60,
        "title": "Шантарам",
        "author": "Грегори Дэвид Робертс",
        "genre": "Приключения",
        "year": 2003,
        "description": "Эпическое путешествие по Индии.",
        "cover": "https://covers.openlibrary.org/b/olid/OL10686997M-L.jpg",
        "rating": 4.7,
        "reading_time": 160,
        "desc": "Эпическое путешествие по Индии."
    }
]


df = pd.DataFrame(books_data)

filtered_df = df.copy()



# ------------------ ОТОБРАЖЕНИЕ РЕЗУЛЬТАТОВ ------------------
st.markdown(f"**Найдено книг:** {len(filtered_df)}")

if len(filtered_df) == 0:
    st.warning("Книг по заданным критериям не найдено.")
else:
    cols_per_row = 3
    for i in range(0, len(filtered_df), cols_per_row):
        row_books = filtered_df.iloc[i:i+cols_per_row]
        cols = st.columns(cols_per_row)
        for idx, (_, book) in enumerate(row_books.iterrows()):
            with cols[idx]:
                # Обложка с уникальным изображением
                st.image(book["cover"], width=150)
                st.subheader(book["title"])
                st.write(f"**Автор:** {book['author']}")
                st.write(f"**Год:** {book['year']}  •  **Жанр:** {book['genre']}")
                # Рейтинг звёздами
                full_stars = int(book["rating"])
                empty_stars = 5 - full_stars
                stars = "⭐" * full_stars + "☆" * empty_stars
                st.write(f"**Рейтинг:** {stars} ({book['rating']})")
                # Кнопка "Читать"
                if st.button(f"Читать", key=f"read_{book['id']}"):
                    st.info(f"Открытие книги «{book['title']}» (ID {book['id']}) — функция в разработке")
                st.markdown("---")

# ------------------ СТАТИСТИКА ------------------
with st.expander("📊 Статистика каталога"):
    col1, col2 = st.columns(2)
    col1.metric("Всего книг", len(df))
    col2.metric("Средний рейтинг", round(df["rating"].mean(), 2))

    most_common_genre = df["genre"].mode()[0]
    st.write(f"**Самый популярный жанр:** {most_common_genre}")

    st.subheader("Распределение книг по годам издания")
    year_counts = df["year"].value_counts().sort_index()
    st.bar_chart(year_counts)