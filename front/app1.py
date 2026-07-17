import streamlit as st
import pandas as pd
import random

# ------------------ НАСТРОЙКА СТРАНИЦЫ ------------------
st.set_page_config(
    page_title="Главная | Онлайн-библиотека",
    page_icon="📖",
    layout="wide"
)

# ------------------ КАСТОМНЫЙ CSS ДЛЯ ДИЗАЙНА (как на макете) ------------------
st.markdown("""
    <style>
        /* Общий фон */
        .main {
            background: #8E1717;
        }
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
            color: #2c3e50;
        }
        .menu-links {
            display: flex;
            gap: 2rem;
            font-size: 1.1rem;
            font-weight: 500;
        }
        .menu-links a {
            text-decoration: none;
            color: #495057;
            transition: 0.2s;
        }
        .menu-links a:hover {
            color: #0984e3;
        }
        .menu-links .active {
            color: #0984e3;
            border-bottom: 2px solid #0984e3;
        }
        /* Поиск */
        .search-container {
            display: flex;
            justify-content: center;
            margin: 1.5rem 0;
        }
        .search-box {
            width: 60%;
            padding: 0.8rem 1.5rem;
            border-radius: 50px;
            border: 1px solid #ced4da;
            font-size: 1.1rem;
            outline: none;
            transition: 0.2s;
        }
        .search-box:focus {
            border-color: #0984e3;
            box-shadow: 0 0 0 3px rgba(9, 132, 227, 0.25);
        }
        /* Время чтения */
        .time-question {
            text-align: center;
            font-size: 1.3rem;
            font-weight: 500;
            margin: 1rem 0 0.5rem 0;
            color: #2c3e50;
        }
        .time-options {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 2rem;
        }
        .time-options button {
            padding: 0.4rem 1.2rem;
            border-radius: 50px;
            border: 1px solid #ced4da;
            background: white;
            font-size: 0.95rem;
            cursor: pointer;
            transition: 0.2s;
        }
        .time-options button:hover,
        .time-options button.active {
            background: #0984e3;
            color: white;
            border-color: #0984e3;
        }
        /* Карточки книг (сетка) */
        .book-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 2rem;
            padding: 0 1rem;
            margin-top: 1rem;
        }
        .book-card {
            background: white;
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
            color: #2c3e50;
            margin-bottom: 0.2rem;
        }
        .book-author {
            font-size: 0.95rem;
            color: #6c757d;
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
            color: #f39c12;
        }
        .book-desc {
            font-size: 0.9rem;
            color: #495057;
            margin: 0.5rem 0;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            height: 2.8rem;
        }
        .book-read-btn {
            background: #0984e3;
            color: white !important;
            border: none;
            border-radius: 30px;
            padding: 0.4rem 1.2rem;
            font-weight: 500;
            width: 100%;
            transition: 0.2s;
            margin-top: 0.5rem;
        }
        .book-read-btn:hover {
            background: #0770c4;
        }
        /* Адаптив */
        @media (max-width: 768px) {
            .book-grid {
                grid-template-columns: 1fr;
            }
            .search-box {
                width: 90%;
            }
            .menu-container {
                flex-direction: column;
                gap: 0.5rem;
            }
        }
    </style>
""", unsafe_allow_html=True)

# ------------------ ДАННЫЕ КНИГ (30 штук с временем чтения) ------------------
# Добавляем поле reading_time (в минутах) для каждой книги
books_data = [
    {"id": 1, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "genre": "Роман", "year": 1967, "rating": 4.8,
     "cover": "https://picsum.photos/seed/1/300/400", "reading_time": 120,
     "desc": "Знаменитый роман о сатане, посетившем Москву."},
    {"id": 2, "title": "Преступление и наказание", "author": "Фёдор Достоевский", "genre": "Роман", "year": 1866,
     "rating": 4.7, "cover": "https://picsum.photos/seed/2/300/400", "reading_time": 150,
     "desc": "История студента Раскольникова и его моральных терзаний."},
    {"id": 3, "title": "1984", "author": "Джордж Оруэлл", "genre": "Антиутопия", "year": 1949, "rating": 4.9,
     "cover": "https://picsum.photos/seed/3/300/400", "reading_time": 90,
     "desc": "Роман о тоталитарном обществе и Большом Брате."},
    {"id": 4, "title": "Гарри Поттер и философский камень", "author": "Дж. К. Роулинг", "genre": "Фэнтези", "year": 1997,
     "rating": 4.6, "cover": "https://picsum.photos/seed/4/300/400", "reading_time": 80,
     "desc": "Первая книга о юном волшебнике."},
    {"id": 5, "title": "Война и мир", "author": "Лев Толстой", "genre": "Эпопея", "year": 1869, "rating": 4.5,
     "cover": "https://picsum.photos/seed/5/300/400", "reading_time": 200,
     "desc": "Всемирно известное произведение о жизни русского общества."},
    {"id": 6, "title": "Маленький принц", "author": "Антуан де Сент-Экзюпери", "genre": "Философская сказка", "year": 1943,
     "rating": 4.9, "cover": "https://picsum.photos/seed/6/300/400", "reading_time": 30,
     "desc": "Мудрая сказка о дружбе и любви."},
    {"id": 7, "title": "Три товарища", "author": "Эрих Мария Ремарк", "genre": "Роман", "year": 1936, "rating": 4.4,
     "cover": "https://picsum.photos/seed/7/300/400", "reading_time": 110,
     "desc": "Грустная история о дружбе и любви в послевоенной Германии."},
    {"id": 8, "title": "Убить пересмешника", "author": "Харпер Ли", "genre": "Роман", "year": 1960, "rating": 4.8,
     "cover": "https://picsum.photos/seed/8/300/400", "reading_time": 100,
     "desc": "История о расовой несправедливости в американском юге."},
    {"id": 9, "title": "Великий Гэтсби", "author": "Фрэнсис Скотт Фицджеральд", "genre": "Роман", "year": 1925, "rating": 4.6,
     "cover": "https://picsum.photos/seed/9/300/400", "reading_time": 80,
     "desc": "Трагическая история о богатстве и любви в эпоху джаза."},
    {"id": 10, "title": "Над пропастью во ржи", "author": "Джером Д. Сэлинджер", "genre": "Роман", "year": 1951, "rating": 4.5,
     "cover": "https://picsum.photos/seed/10/300/400", "reading_time": 70,
     "desc": "История подростка Холдена Колфилда."},
    {"id": 11, "title": "Гордость и предубеждение", "author": "Джейн Остин", "genre": "Роман", "year": 1813, "rating": 4.7,
     "cover": "https://picsum.photos/seed/11/300/400", "reading_time": 95,
     "desc": "Классический роман о любви и социальных условностях."},
    {"id": 12, "title": "Анна Каренина", "author": "Лев Толстой", "genre": "Роман", "year": 1877, "rating": 4.7,
     "cover": "https://picsum.photos/seed/12/300/400", "reading_time": 180,
     "desc": "Трагическая история любви замужней женщины."},
    {"id": 13, "title": "Дон Кихот", "author": "Мигель де Сервантес", "genre": "Роман", "year": 1605, "rating": 4.4,
     "cover": "https://picsum.photos/seed/13/300/400", "reading_time": 160,
     "desc": "Сатирический роман о рыцаре печального образа."},
    {"id": 14, "title": "Гамлет", "author": "Уильям Шекспир", "genre": "Драма", "year": 1603, "rating": 4.8,
     "cover": "https://picsum.photos/seed/14/300/400", "reading_time": 60,
     "desc": "Трагедия о принце датском."},
    {"id": 15, "title": "Фауст", "author": "Иоганн Вольфганг Гёте", "genre": "Драма", "year": 1808, "rating": 4.6,
     "cover": "https://picsum.photos/seed/15/300/400", "reading_time": 140,
     "desc": "Философская драма о сделке с дьяволом."},
    {"id": 16, "title": "Моби Дик", "author": "Герман Мелвилл", "genre": "Приключения", "year": 1851, "rating": 4.5,
     "cover": "https://picsum.photos/seed/16/300/400", "reading_time": 170,
     "desc": "Охота на белого кита."},
    {"id": 17, "title": "Портрет Дориана Грея", "author": "Оскар Уайльд", "genre": "Роман", "year": 1890, "rating": 4.6,
     "cover": "https://picsum.photos/seed/17/300/400", "reading_time": 85,
     "desc": "История о человеке, сохранившем молодость ценой души."},
    {"id": 18, "title": "Божественная комедия", "author": "Данте Алигьери", "genre": "Поэма", "year": 1321, "rating": 4.7,
     "cover": "https://picsum.photos/seed/18/300/400", "reading_time": 130,
     "desc": "Путешествие по Аду, Чистилищу и Раю."},
    {"id": 19, "title": "Сто лет одиночества", "author": "Габриэль Гарсиа Маркес", "genre": "Магический реализм", "year": 1967,
     "rating": 4.9, "cover": "https://picsum.photos/seed/19/300/400", "reading_time": 125,
     "desc": "Сага о семье Буэндиа."},
    {"id": 20, "title": "Идиот", "author": "Фёдор Достоевский", "genre": "Роман", "year": 1869, "rating": 4.6,
     "cover": "https://picsum.photos/seed/20/300/400", "reading_time": 145,
     "desc": "История князя Мышкина."},
    {"id": 21, "title": "Алхимик", "author": "Пауло Коэльо", "genre": "Притча", "year": 1988, "rating": 4.4,
     "cover": "https://picsum.photos/seed/21/300/400", "reading_time": 60,
     "desc": "Путь пастуха к своей мечте."},
    {"id": 22, "title": "Коллекционер", "author": "Джон Фаулз", "genre": "Триллер", "year": 1963, "rating": 4.3,
     "cover": "https://picsum.photos/seed/22/300/400", "reading_time": 105,
     "desc": "Психологический роман о коллекционере бабочек."},
    {"id": 23, "title": "Дом, в котором...", "author": "Мариам Петросян", "genre": "Мистика", "year": 2009, "rating": 4.8,
     "cover": "https://picsum.photos/seed/23/300/400", "reading_time": 180,
     "desc": "История обитателей интерната для детей-инвалидов."},
    {"id": 24, "title": "Вино из одуванчиков", "author": "Рэй Брэдбери", "genre": "Фантастика", "year": 1957, "rating": 4.7,
     "cover": "https://picsum.photos/seed/24/300/400", "reading_time": 75,
     "desc": "Автобиографический роман о детстве."},
    {"id": 25, "title": "451° по Фаренгейту", "author": "Рэй Брэдбери", "genre": "Антиутопия", "year": 1953, "rating": 4.7,
     "cover": "https://picsum.photos/seed/25/300/400", "reading_time": 85,
     "desc": "Мир, где книги запрещены и сжигаются."},
    {"id": 26, "title": "О дивный новый мир", "author": "Олдос Хаксли", "genre": "Антиутопия", "year": 1932, "rating": 4.6,
     "cover": "https://picsum.photos/seed/26/300/400", "reading_time": 95,
     "desc": "Будущее, построенное на генной инженерии."},
    {"id": 27, "title": "Дневник Анны Франк", "author": "Анна Франк", "genre": "Документальная проза", "year": 1947,
     "rating": 4.9, "cover": "https://picsum.photos/seed/27/300/400", "reading_time": 55,
     "desc": "Дневник еврейской девочки, прятавшейся от нацистов."},
    {"id": 28, "title": "Мартин Иден", "author": "Джек Лондон", "genre": "Роман", "year": 1909, "rating": 4.5,
     "cover": "https://picsum.photos/seed/28/300/400", "reading_time": 135,
     "desc": "История писателя, поднявшегося из низов."},
    {"id": 29, "title": "Игра престолов", "author": "Джордж Р. Р. Мартин", "genre": "Фэнтези", "year": 1996, "rating": 4.8,
     "cover": "https://picsum.photos/seed/29/300/400", "reading_time": 220,
     "desc": "Первая книга цикла «Песнь льда и огня»."},
    {"id": 30, "title": "Шантарам", "author": "Грегори Дэвид Робертс", "genre": "Приключения", "year": 2003, "rating": 4.7,
     "cover": "https://picsum.photos/seed/30/300/400", "reading_time": 160,
     "desc": "Эпическое путешествие по Индии."},
    {
        "id": 31,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "genre": "Роман",
        "year": 1967,
        "description": "Знаменитый роман о сатане, посетившем Москву 1930-х годов.",
        "cover": "https://picsum.photos/seed/1/300/400",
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
        "cover": "https://picsum.photos/seed/2/300/400",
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
        "cover": "https://picsum.photos/seed/3/300/400",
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
        "cover": "https://picsum.photos/seed/4/300/400",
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
        "cover": "https://picsum.photos/seed/5/300/400",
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
        "cover": "https://picsum.photos/seed/6/300/400",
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
        "cover": "https://picsum.photos/seed/7/300/400",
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
        "cover": "https://picsum.photos/seed/8/300/400",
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
        "cover": "https://picsum.photos/seed/9/300/400",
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
        "cover": "https://picsum.photos/seed/10/300/400",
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
        "cover": "https://picsum.photos/seed/11/300/400",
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
        "cover": "https://picsum.photos/seed/12/300/400",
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
        "cover": "https://picsum.photos/seed/13/300/400",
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
        "cover": "https://picsum.photos/seed/14/300/400",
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
        "cover": "https://picsum.photos/seed/15/300/400",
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
        "cover": "https://picsum.photos/seed/16/300/400",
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
        "cover": "https://picsum.photos/seed/17/300/400",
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
        "cover": "https://picsum.photos/seed/18/300/400",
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
        "cover": "https://picsum.photos/seed/19/300/400",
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
        "cover": "https://picsum.photos/seed/20/300/400",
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
        "cover": "https://picsum.photos/seed/21/300/400",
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
        "cover": "https://picsum.photos/seed/22/300/400",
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
        "cover": "https://picsum.photos/seed/23/300/400",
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
        "cover": "https://picsum.photos/seed/24/300/400",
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
        "cover": "https://picsum.photos/seed/25/300/400",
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
        "cover": "https://picsum.photos/seed/26/300/400",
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
        "cover": "https://picsum.photos/seed/27/300/400",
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
        "cover": "https://picsum.photos/seed/28/300/400",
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
        "cover": "https://picsum.photos/seed/29/300/400",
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
        "cover": "https://picsum.photos/seed/30/300/400",
        "rating": 4.7,
        "reading_time": 160,
        "desc": "Эпическое путешествие по Индии."
    }
]

df = pd.DataFrame(books_data)

# ------------------ ВЕРХНЕЕ МЕНЮ (Книги | Статьи | Войти) ------------------
st.markdown("""
    <div class="menu-container">
        <div class="menu-logo">📖 Библиотека Книг</div>   
    </div>
""", unsafe_allow_html=True)

# Чтобы ссылки работали, используем кнопки-заглушки (они будут переключать страницы через switch_page)
# Но в HTML ссылки не могут вызвать switch_page. Поэтому добавим кнопки поверх.
# Сделаем через st.columns с кнопками, но они будут под меню. Лучше использовать st.button внутри колонок.
# Однако макет требует ссылки. Я сделаю так: создам три колонки с кнопками, стилизованными под ссылки.
# Или просто используем st.button в ряд.

col1, col2, col3, col4 = st.columns([1, 1, 1, 6])
with col1:
    if st.button("📚 Книги", key="nav_books", use_container_width=True):
        st.switch_page("pages/catalog.py")
with col2:
    if st.button("📝 Статьи", key="nav_articles", use_container_width=True):
        st.switch_page("pages/articles.py")  # заглушка
with col3:
    if st.button("👤 Войти", key="nav_profile", use_container_width=True):
        st.switch_page("pages/profile.py")   # заглушка
# Вместо col4 можно оставить пустым или добавить что-то ещё

# Можно было бы сделать более красивое меню, но пока так.

# ------------------ ПОИСК ------------------
st.markdown('<div class="search-container">', unsafe_allow_html=True)
search_query = st.text_input("", placeholder="🔍 Поиск книг, авторов...", label_visibility="collapsed",key='search_book')
st.markdown('</div>', unsafe_allow_html=True)

# ------------------ ВРЕМЯ ЧТЕНИЯ (вопрос и кнопки) ------------------
st.markdown('<div class="time-question">⏳ Сколько времени у вас есть на прочтение книги?</div>', unsafe_allow_html=True)

time_options = ["Любое", "До 30 мин", "30–60 мин", "1–2 часа", "Больше 2 часов"]
selected_time = st.radio(
    "",
    options=time_options,
    index=0,
    horizontal=True,
    label_visibility="collapsed"
)

# Преобразуем выбор в диапазон минут
time_map = {
    "Любое": (0, 9999),
    "До 30 мин": (0, 30),
    "30–60 мин": (30, 60),
    "1–2 часа": (60, 120),
    "Больше 2 часов": (120, 9999)
}
min_time, max_time = time_map[selected_time]

# ------------------ ФИЛЬТРАЦИЯ КНИГ ------------------
filtered_df = df.copy()

# Фильтр по поиску
if search_query:
    mask = (
        filtered_df["title"].str.contains(search_query, case=False, na=False) |
        filtered_df["author"].str.contains(search_query, case=False, na=False)
    )
    filtered_df = filtered_df[mask]

# Фильтр по времени чтения
filtered_df = filtered_df[
    (filtered_df["reading_time"] >= min_time) & (filtered_df["reading_time"] <= max_time)
]

# ------------------ ОТОБРАЖЕНИЕ КНИГ В СЕТКЕ (3 колонки) ------------------
st.markdown(f'<div class="book-grid">', unsafe_allow_html=True)

# Покажем все отфильтрованные книги (или ограничим 9 для примера)
display_df = filtered_df.head(9)  # покажем не более 9, как на макете

if len(display_df) == 0:
    st.warning("Книг по вашему запросу не найдено.")
else:
    # Создаём строки по 3 книги
    for i in range(0, len(display_df), 3):
        row_books = display_df.iloc[i:i+3]
        cols = st.columns(3)
        for idx, (_, book) in enumerate(row_books.iterrows()):
            with cols[idx]:
                # Карточка книги (используем HTML для красоты)
                # Формируем звёзды
                full_stars = int(book["rating"])
                empty_stars = 5 - full_stars
                stars = "⭐" * full_stars + "☆" * empty_stars
                st.markdown(f"""
                    <div class="book-card">
                        <img class="book-cover" src="{book['cover']}" alt="{book['title']}">
                        <div class="book-title">{book['title']}</div>
                        <div class="book-author">{book['author']}</div>
                        <div class="book-rating">
                            <span>{book['rating']}</span> {stars}
                        </div>
                        <div class="book-desc">{book['desc']}</div>
                        <button class="book-read-btn" onclick="alert('Чтение книги «{book['title']}» в разработке')">Читать</button>
                    </div>
                """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Кнопка "Показать все" (переход в каталог)
if len(filtered_df) > 9:
    if st.button("Показать все книги →", use_container_width=True):
        st.switch_page("pages/catalog.py")

# ------------------ ФУТЕР ------------------
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #adb5bd; font-size: 0.8rem; margin-top: 2rem;">
        © 2026 Онлайн-библиотека
    </div>
    """,
    unsafe_allow_html=True
)

pages = {
    "Каталог": [
        st.Page(
            "pages/catalog.py",
            title="Каталог",
            icon=":material/store:",
            url_path="catalog",
            default=True,
        ),
    ],
    "Пользователь": [
        st.Page(
            "pages/profile.py",
            title="Профиль",
            icon=":material/person:",
            url_path="profile",
        ),
    ],
    "Авторизация": [
        st.Page(
            "front/pages/login.py",
            title="Вход",
            icon=":material/login:",
            url_path="login",
        ),
        st.Page(
            "front/pages/registration.py",
            title="Регистрация",
            icon=":material/person_add:",
            url_path="registration",
        ),

    ],
}

navbar = st.navigation(pages)
navbar.run()



