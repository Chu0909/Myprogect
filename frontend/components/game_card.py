import requests
import streamlit as st


# ИСПРАВЛЕННЫЙ БЛОК ИМПОРТА:
from api.client import (
    add_favourite,
    remove_favourite,
    delete_game,
    get_error_message,
)
# Добавлен импорт BACKEND_URL для правильного отображения картинок
from api.client import BACKEND_URL
from auth.state import is_admin, is_authenticated


def render_favourite_button(games: dict, key_prefix: str) -> None:
    if not is_authenticated():
        st.caption("Войдите, чтобы добавить запись в избранное.")
        return

    game_id = games["id"]
    is_favourite = games.get("is_favorite", False)
    button_text = "Убрать из избранного" if is_favourite else "В избранное"

    if st.button(button_text, key=f"{key_prefix}_favorite_{game_id}"):
        try:
            if is_favourite:
                response = remove_favourite(game_id)
            else:
                user_id = st.session_state["profile"]["id"]
                response = add_favourite(game_id, user_id)
        except requests.RequestException:
            st.error("Не удалось выполнить запрос к backend.")
            return

        if response.ok:
            st.rerun()
        else:
            st.error(get_error_message(response))


def render_admin_actions(game_id: int, key_prefix: str) -> None:
    if not is_admin():
        return

    edit_column, delete_column = st.columns(2)

    if edit_column.button(
            "Редактировать",
            key=f"{key_prefix}_edit_{game_id}",
    ):
        st.session_state["edit_game_id"] = game_id
        st.switch_page("pages/edit_game.py")

    if delete_column.button(
            "Удалить",
            key=f"{key_prefix}_delete_{game_id}",
            type="primary",
    ):
        try:
            response = delete_game(game_id)
        except requests.RequestException:
            st.error("Не удалось выполнить запрос к backend.")
            return

        if response.ok:
            st.success("Запись удалена.")
            st.switch_page("pages/catalog.py")
        else:
            st.error(get_error_message(response))

def render_game_card(game: dict) -> None:
    game_id = game.get("id")

    with st.container(border=True):
        # 1. Проверяем все возможные ключи для фото
        photo_path = game.get("photo_path")

        if photo_path:
            # 2. Формируем правильный полный URL
            if photo_path.startswith(("http://", "https://")):
                full_image_url = photo_path
            else:
                base_url = BACKEND_URL.rstrip("/")
                clean_path = photo_path.lstrip("/")
                full_image_url = f"{base_url}/{clean_path}"

            st.image(full_image_url, use_container_width=True)
        else:
            st.info("Изображение не добавлено")

        # ИСПРАВЛЕНО: Эти элементы вынесены из блока else,
        # чтобы они отображались ВСЕГДА (и с картинкой, и без)
        st.subheader(game.get("Name", "Без названия"))
        st.write(game.get("short_description", ""))

        render_favourite_button(game, key_prefix="card")

        # ИСПРАВЛЕНО: Кнопка «Подробнее» и админ-действия
        # перенесены внутрь контейнера border=True для красоты
        if st.button("Подробнее", key=f"card_details_{game_id}", use_container_width=True):
            st.session_state["selected_game_id"] = game_id
            st.switch_page("pages/details.py")

        render_admin_actions(game_id, key_prefix="card")

