import streamlit as st
import requests
from auth.state import require_admin
from api.client import create_game, get_error_message
from api.client import BACKEND_URL, upload_image

# Проверка прав администратора
require_admin()

st.header("Новая запись")

with st.form("create_game_form"):
    Name = st.text_input("Название")
    Genre = st.text_input("Жанр")
    Description = st.text_area("Описание")
    Number_top = st.slider("Оценка", 0.0, 5.0, 4.5, 0.1)
    Outhour = st.text_input("Создатель")
    uploaded_file = st.file_uploader("Изображение", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        st.image(uploaded_file)

    submitted = st.form_submit_button("Создать")

if submitted:
    # Валидация входных данных
    if not Name.strip():
        st.error("Укажите название.")
        st.stop()

    # Формируем payload для создания игры (без файла)
    payload = {
        "Name": Name.strip(),
        "Genre": Genre.strip(),
        "Description": Description.strip(),
        "Number_top": Number_top,
        "Count_likes": 0.0,
        "Outhour": Outhour.strip()
    }

    if uploaded_file is not None:
        # Превращаем байты Streamlit в формат для requests
        files = {"photo": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}

        response = requests.post(f"{BACKEND_URL}/api/games/", files=files)

    # 1. Создаем запись игры в БД
    try:
        response = create_game(payload)
    except requests.RequestException:
        st.error("Не удалось выполнить запрос к backend.")
        st.stop()

    if response.status_code in (200, 201):
        created_game = response.json()
        game_id = created_game["id"]

        # 2. Если файл прикреплен, загружаем его и обновляем игру
    if uploaded_file is not None:
        try:
             # Загрузка картинки через вашу функцию
            game_data = upload_image(uploaded_file)
            photo_path = game_data.get("photo_path")

            # Обновляем путь к фото в созданной игре
            requests.patch(
                    f"{BACKEND_URL}/games/{game_id}",
                    json={"photo_path": photo_path}
                )
        except Exception as e:
            st.warning(f"Игра создана, но не удалось загрузить изображение: {e}")

        # 3. Перенаправление на страницу деталей
        st.session_state["selected_game_id"] = game_id
        st.success("Игра успешно создана!")
        st.switch_page("pages/details.py")
    else:
        st.error(get_error_message(response))