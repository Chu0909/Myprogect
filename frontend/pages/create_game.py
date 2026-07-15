import requests
import streamlit as st

from api.client import create_game, get_error_message
from auth.state import require_admin


require_admin()
st.header("Новая запись")

with st.form("create_game_form"):
    Name = st.text_input("Название")
    Genre = st.text_input("Жанр")
    Description = st.text_area("Описание")
    Number_top = st.slider("Оценка", 0.0, 5.0, 4.5, 0.1)
    Count_likes: float = 0
    Outhour = st.text_input("Создатель")

    submitted = st.form_submit_button("Создать")

if submitted:
    if not Name.strip():
        st.error("Укажите название.")
        st.stop()

    payload = {
        "Name": Name.strip(),
        "Genre": Genre.strip(),
        "Description": Description.strip(),
        "Number_top": Number_top,
        "Count_likes": Count_likes,
        "Outhour": Outhour.strip(),

    }

    try:
        response = create_game(payload)
    except requests.RequestException:
        st.error("Не удалось выполнить запрос к backend.")
        st.stop()

    if response.status_code in (200, 201):
        created_game = response.json()
        st.session_state["selected_game_id"] = created_game["id"]
        st.switch_page("pages/details.py")
    else:
        st.error(get_error_message(response))