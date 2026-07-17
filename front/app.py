# front/app.py
# front/app.py
import streamlit as st
import pandas as pd
# ------------------ НАСТРОЙКА СТРАНИЦЫ ------------------
st.set_page_config(
    page_title="Главная | Онлайн-библиотека",
    page_icon="📖",
    layout="wide"
)

# ------------------ CSS (белый фон, виджеты #8E1717) ------------------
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

books_data = [
    {"id": 1, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "genre": "Роман", "year": 1967, "rating": 4.8,
     "cover": "https://avatars.mds.yandex.net/get-entity_search/1922058/xcp19tTk2Exh/S600xU_2x", "reading_time": 120,
     "desc": "Знаменитый роман о сатане, посетившем Москву."},
    {"id": 2, "title": "Преступление и наказание", "author": "Фёдор Достоевский", "genre": "Роман", "year": 1866,
     "rating": 4.7, "cover": "https://avatars.mds.yandex.net/i?id=cf359ab4e72d9b5faa9291e552c9ee14778a884e-4387671-images-thumbs&n=13", "reading_time": 150,
     "desc": "История студента Раскольникова и его моральных терзаний."},
    {"id": 3, "title": "1984", "author": "Джордж Оруэлл", "genre": "Антиутопия", "year": 1949, "rating": 4.9,
     "cover": "https://avatars.mds.yandex.net/i?id=96d5e7626583797edb9d20b7b113275ac0c74127-9461051-images-thumbs&n=13", "reading_time": 90,
     "desc": "Роман о тоталитарном обществе и Большом Брате."},
    {"id": 4, "title": "Гарри Поттер и философский камень", "author": "Дж. К. Роулинг", "genre": "Фэнтези", "year": 1997,
     "rating": 4.6, "cover": "https://avatars.mds.yandex.net/i?id=e00e1f7409214898daf39ca4de13d103aef63088-5843558-images-thumbs&n=13", "reading_time": 80,
     "desc": "Первая книга о юном волшебнике."},
    {"id": 5, "title": "Война и мир", "author": "Лев Толстой", "genre": "Эпопея", "year": 1869, "rating": 4.5,
     "cover": "https://avatars.mds.yandex.net/i?id=989e30dc5d0d591c86a5fe1c2256bfffc4e466e2-12495681-images-thumbs&n=13", "reading_time": 200,
     "desc": "Всемирно известное произведение о жизни русского общества."},
    {"id": 6, "title": "Маленький принц", "author": "Антуан де Сент-Экзюпери", "genre": "Философская сказка", "year": 1943,
     "rating": 4.9, "cover": "https://avatars.mds.yandex.net/i?id=19c09b8b98024d07781e02ba0b84f680fc68bc97-16307795-images-thumbs&n=13", "reading_time": 30,
     "desc": "Мудрая сказка о дружбе и любви."},
    {"id": 7, "title": "Три товарища", "author": "Эрих Мария Ремарк", "genre": "Роман", "year": 1936, "rating": 4.4,
     "cover": "https://avatars.mds.yandex.net/i?id=f02ef326ce43efe0710b4f50a1cd44fd12650708-5218867-images-thumbs&n=13", "reading_time": 110,
     "desc": "Грустная история о дружбе и любви в послевоенной Германии."},
    {"id": 8, "title": "Убить пересмешника", "author": "Харпер Ли", "genre": "Роман", "year": 1960, "rating": 4.8,
     "cover": "https://avatars.mds.yandex.net/i?id=219801164658c4f33cbadcdf713462d5ebc600f4-10599899-images-thumbs&n=13", "reading_time": 100,
     "desc": "История о расовой несправедливости в американском юге."},
    {"id": 9, "title": "Великий Гэтсби", "author": "Фрэнсис Скотт Фицджеральд", "genre": "Роман", "year": 1925, "rating": 4.6,
     "cover": "https://avatars.mds.yandex.net/i?id=f7099559de17c4819b33dd1cf1411bda3801e048-4662446-images-thumbs&n=13", "reading_time": 80,
     "desc": "Трагическая история о богатстве и любви в эпоху джаза."},
    {"id": 10, "title": "Над пропастью во ржи", "author": "Джером Д. Сэлинджер", "genre": "Роман", "year": 1951, "rating": 4.5,
     "cover": "https://avatars.mds.yandex.net/i?id=5e053e029cf64bc75938410a2318464cd5cb2729-16334182-images-thumbs&n=13", "reading_time": 70,
     "desc": "История подростка Холдена Колфилда."},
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
    {"id": 12, "title": "Анна Каренина", "author": "Лев Толстой", "genre": "Роман", "year": 1877, "rating": 4.7,
     "cover": "https://covers.openlibrary.org/b/olid/OL8978627M-L.jpg", "reading_time": 180,
     "desc": "Трагическая история любви замужней женщины."},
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
    {"id": 14, "title": "Гамлет", "author": "Уильям Шекспир", "genre": "Драма", "year": 1603, "rating": 4.8,
     "cover": "https://covers.openlibrary.org/b/olid/OL24399240M-L.jpg", "reading_time": 60,
     "desc": "Трагедия о принце датском."},
    {"id": 15, "title": "Фауст", "author": "Иоганн Вольфганг Гёте", "genre": "Драма", "year": 1808, "rating": 4.6,
     "cover": "https://covers.openlibrary.org/b/olid/OL23409479M-L.jpg", "reading_time": 140,
     "desc": "Философская драма о сделке с дьяволом."},
]

import pandas as pd

st.sidebar.header("🔍 Фильтры")

# Поиск по названию или автору
search_query = st.sidebar.text_input("Поиск", placeholder="Введите запрос...",key='search_filter')

# Кнопка сброса
if st.sidebar.button("🔄 Сбросить фильтры"):
    st.query_params.clear()
    st.rerun()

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

# ------------------ ВЕРХНЕЕ МЕНЮ (с активной ссылкой) ------------------
st.markdown("""
    <div class="menu-container">
        <div class="menu-logo">💡 КнигоСвет </div>
        <div class="menu-links">
            <a href="?page=home" class="active">Главная</a>
            <a href="?page=books">Книги</a>
            <a href="?page=articles">Статьи</a>
            <a href="?page=search">Поиск</a>
            <a href="?page=profile">Войти</a>
        </div>
    </div>
""", unsafe_allow_html=True)

# ------------------ ОБРАБОТКА НАВИГАЦИИ ------------------
query_params = st.query_params
page = query_params.get("page", ["home"])[0]

if page == "books":
    st.switch_page("pages/catalog.py")
elif page == "articles":
    st.switch_page("pages/articles.py")
elif page == "search":
    st.switch_page("pages/search.py")  # создайте этот файл
elif page == "profile":
    st.switch_page("pages/profile.py")  # создайте этот файл
# page == "home" – остаёмся на главной

# ------------------ ЗАГОЛОВОК И ВОПРОС ------------------
st.markdown('<div class="time-question">⏳ Сколько времени у вас есть на прочтение книги?</div>', unsafe_allow_html=True)

# ------------------ ОТОБРАЖЕНИЕ КНИГ ------------------
df = pd.DataFrame(books_data)  # если у вас уже есть df, можно использовать его

st.markdown(f'<div class="book-grid">', unsafe_allow_html=True)

if len(df) == 0:
    st.warning("Книг пока нет.")
else:
    for i in range(0, len(df), 3):
        row_books = df.iloc[i:i + 3]
        cols = st.columns(3)
        for idx, (_, book) in enumerate(row_books.iterrows()):
            with cols[idx]:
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

# ------------------ ФУТЕР ------------------
st.markdown("---")
st.markdown(
    """
   e <div style="text-align: cnter; color: #adb5bd; font-size: 0.8rem; margin-top: 2rem;">
        © 2026 Онлайн-библиотека
    </div>
    """,
    unsafe_allow_html=True
)

from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_sqlalchemy import SQLAlchemy
from datetime import timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['JWT_SECRET_KEY'] = 'super-secret-key-change-this'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True)
    email = db.Column(db.String(120), unique=True)
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

# API: регистрация
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Не все поля заполнены'}), 400

    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email уже занят'}), 400

    if User.query.filter_by(username=data.get('username')).first():
        return jsonify({'message': 'Имя пользователя занято'}), 400

    user = User(username=data['username'], email=data['email'])
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'Регистрация успешна'}), 201

# API: логин
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()
    if not user or not user.check_password(data.get('password')):
        return jsonify({'message': 'Неверный email или пароль'}), 401

    access_token = create_access_token(identity=user.id)
    return jsonify({'token': access_token}), 200

# API: получение профиля (защищённый)
@app.route('/api/profile', methods=['GET'])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return jsonify({'username': user.username, 'email': user.email}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

from flask import send_from_directory

@app.route('/')
@app.route('/<path:path>')
def serve_static(path='index.html'):
    return send_from_directory('frontend', path)

