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
    submitted = st.form_submit_button("Создать")

if submitted:
    if not Name.strip():
        st.error("Укажите название.")
        st.stop()

    payload = {
        "Name": Name.strip(),
        "Description": Description.strip(),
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