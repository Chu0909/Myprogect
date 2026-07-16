import streamlit as st

# 1. База вопросов про видеоигры
QUESTIONS = [
    {
        "question": "Какая игра стала самой продаваемой в истории видеоигр (более 300 млн копий)?",
        "options": ["GTA V", "Tetris", "Minecraft", "PUBG"],
        "correct_index": 2,  # Minecraft
    },
    {
        "question": "Как зовут главного героя серии игр 'The Legend of Zelda'?",
        "options": ["Зельда", "Линк", "Марио", "Гэнон"],
        "correct_index": 1,  # Линк
    },
    {
        "question": "В каком году вышла культовая игра Half-Life 2?",
        "options": ["1998 г.", "2002 г.", "2004 г.", "2007 г."],
        "correct_index": 2,  # 2004 г.
    },
    {
        "question": "Какая игровая консоль является самой продаваемой в истории (более 155 млн штук)?",
        "options": ["PlayStation 2", "Nintendo Switch", "PlayStation 4", "Xbox 360"],
        "correct_index": 0,  # PlayStation 2
    },
    {
        "question": "Какое прозвище носит главный герой серии игр Halo?",
        "options": ["Думгай", "Мастер Чиф", "Пророк", "Шепард"],
        "correct_index": 1,  # Мастер Чиф
    }
]

# 2. Инициализация состояния сессии Streamlit
if "game_q_index" not in st.session_state:
    st.session_state.game_q_index = 0
if "game_score" not in st.session_state:
    st.session_state.game_score = 0
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "game_answered" not in st.session_state:
    st.session_state.game_answered = False


# Функция для перезапуска викторины
def restart_quiz():
    st.session_state.game_q_index = 0
    st.session_state.game_score = 0
    st.session_state.game_over = False
    st.session_state.game_answered = False


# Интерфейс
st.title("🎮 Ultimate Игровая Викторина")

# Сценарий 1: Конец викторины
if st.session_state.game_over:
    st.success("🎉 Вы прошли викторину!")
    total_q = len(QUESTIONS)
    score = st.session_state.game_score

    st.metric(label="Правильных ответов", value=f"{score} из {total_q}")

    # Присваиваем ранг геймера в зависимости от очков
    if score == total_q:
        st.balloons()
        st.subheader("🏆 Ранг: Киберкотлета (Легенда гейминга)")
        st.write("Вы знаете об играх абсолютно всё! Valve должна выпустить Half-Life 3 лично для вас.")
    elif score >= 3:
        st.subheader("🥈 Ранг: Уверенный Скилловик")
        st.write("Отличный результат! Вы явно провели немало отличных вечеров с геймпадом или клавиатурой.")
    else:
        st.subheader("🥉 Ранг: Казуал")
        st.write("Похоже, вы играете только по выходным. Самое время запустить что-нибудь из классики!")

    if st.button("Пройти заново", type="primary", use_container_width=True):
        restart_quiz()
        st.rerun()

# Сценарий 2: Викторина в процессе
else:
    current_idx = st.session_state.game_q_index
    q_data = QUESTIONS[current_idx]

    # Прогресс-бар
    st.write(f"**Вопрос {current_idx + 1} из {len(QUESTIONS)}**")
    st.progress((current_idx) / len(QUESTIONS))

    # Контейнер для вопроса
    with st.container(border=True):
        st.subheader(q_data["question"])

        # Радио-кнопки выбора ответа
        selected_option = st.radio(
            "Выберите ваш вариант:",
            options=q_data["options"],
            key=f"game_q_{current_idx}",
            disabled=st.session_state.game_answered
        )

    # Кнопки действий
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Проверить ответ", type="primary", disabled=st.session_state.game_answered,
                     use_container_width=True):
            st.session_state.game_answered = True
            correct_answer = q_data["options"][q_data["correct_index"]]

            if selected_option == correct_answer:
                st.session_state.game_score += 1
                st.toast("В точку!", icon="🎯")
            else:
                st.toast("Мимо!", icon="💥")
            st.rerun()

    # Отображение результатов проверки
    if st.session_state.game_answered:
        correct_answer = q_data["options"][q_data["correct_index"]]
        if selected_option == correct_answer:
            st.success(f"Правильно! Это **{correct_answer}**.")
        else:
            st.error(f"Неверно. Вы выбрали '{selected_option}'. Правильный ответ: **{correct_answer}**.")

        with col2:
            is_last = (current_idx == len(QUESTIONS) - 1)
            next_label = "Посмотреть ранг 📊" if is_last else "Следующий вопрос ➡️"

            if st.button(next_label, use_container_width=True):
                if not is_last:
                    st.session_state.game_q_index += 1
                    st.session_state.game_answered = False
                else:
                    st.session_state.game_over = True
                st.rerun()
