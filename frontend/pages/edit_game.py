import requests
import streamlit as st

from api.client import get_error_message, get_game, update_game
from auth.state import require_admin


require_admin()
st.header("Редактирование записи")

name_id = st.session_state.get("edit_name_id")

if name_id is None:
    st.info("Сначала выберите запись для редактирования.")
    st.stop()

try:
    game_response = get_game(name_id)
except requests.RequestException:
    st.error("Не удалось получить запись с backend.")
    st.stop()

if not game_response.ok:
    st.error(get_error_message(game_response))
    st.stop()

game = game_response.json()

with st.form(f"edit_item_form_{name_id}"):
    title = st.text_input("Название", value=game["title"])
    short_description = st.text_area(
        "Краткое описание",
        value=game.get("short_description", ""),
    )
    description = st.text_area(
        "Полное описание",
        value=game.get("description", ""),
    )
    image_url = st.text_input(
        "Ссылка на изображение",
        value=game.get("image_url") or "",
    )
    submitted = st.form_submit_button("Сохранить")

if submitted:
    if not title.strip():
        st.error("Укажите название.")
        st.stop()

    payload = {
        "title": title.strip(),
        "short_description": short_description.strip(),
        "description": description.strip(),
        "image_url": image_url.strip() or None,
    }

    try:
        response = update_game(name_id, payload)
    except requests.RequestException:
        st.error("Не удалось выполнить запрос к backend.")
        st.stop()

    if response.ok:
        st.session_state["selected_game_id"] = name_id
        st.switch_page("pages/details.py")
    else:
        st.error(get_error_message(response))