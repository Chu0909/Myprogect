import streamlit as st
from auth.state import is_admin

# 1. СТРОГО ПЕРВЫЙ ВЫЗОВ: Настройка конфигурации страницы
st.set_page_config(
    page_title="Каталог",
    page_icon="📚",
    layout="wide",
)

# 2. Эффекты и анимации можно вызывать только ПОСЛЕ set_page_config
st.balloons()

# 3. Определение структуры страниц
pages = {
    "Каталог": [
        st.Page(
            "pages/catalog.py",
            title="Каталог",
            icon=":material/store:",
            url_path="Каталог",
            default=True,
        ),
        st.Page(
            "pages/details.py",
            title="Подробнее",
            icon=":material/article:",
            url_path="Детали",
        ),
    ],

    "Пользователь": [
        st.Page(
            "pages/favourite.py",  # Проверьте, верна ли папка frontend/
            title="Избранное",
            icon=":material/favorite:",       # ИСПРАВЛЕНО: favorite вместо favourites
            url_path="Избранное",
        ),
        st.Page(
            "pages/profile.py",
            title="Профиль",
            icon=":material/person:",
            url_path="Профиль",
        ),
    ],
    "Авторизация": [
        st.Page(
            "pages/login.py",
            title="Вход",
            icon=":material/login:",
            url_path="Логин",
        ),
        st.Page(
            "pages/registration.py",
            title="Регистрация",
            icon=":material/person_add:",
            url_path="Регистрация",
        ),
    ],


    "Квиз": [
        st.Page(
        "pages/quiz.py",
            title="Квиз",
            icon=":material/sports_esports:",
            url_path="quiz",
        ),
    ],
}

# 4. Динамическое добавление админ-панели
if is_admin():
    pages["Администратор"] = [
        st.Page(
            "pages/create_game.py",
            title="Создать запись",
            icon=":material/add:",
            url_path="Добавить_Игру",        # Рекомендуется избегать пробелов в url_path
        ),
        st.Page(
            "pages/edit_game.py",
            title="Редактировать запись",
            icon=":material/edit:",
            url_path="Редактировать",
        ),
    ]

pg = st.navigation(pages)
pg.run()
