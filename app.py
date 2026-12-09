

import streamlit as st
import os

games = ["Minecraft", "FIFA", "Minecraft Dungeons",
         "The Sims 4", "GTA V"]

genres = ["Приключенска", "Спортна", "Екшън",
          "Симулация", "Екшън"]

# Снимки на игрите
images = [
    "images/minecraft.jpg",
    "images/fifa.jpg",
    "images/minecraft_dungeons.jpg",
    "images/sims4.jpg",
    "images/gta5.jpg"
]

st.set_page_config(page_title="Моята колекция от игри",
                   layout="wide")

st.title("Моята колекция от игри")

st.header("Моите игри")

# Показване на игрите със снимки
cols = st.columns(3)

for i in range(len(games)):
    with cols[i % 3]:
        st.subheader(games[i])

        if os.path.exists(images[i]):
            st.image(images[i], width=200)
        else:
            st.warning("Добавете снимка на играта.")

        st.write("Жанр:", genres[i])

        st.divider()

# Проверка на игра
st.header("Провери игра")

game_name = st.text_input("Въведете име на игра:")

if st.button("Провери"):
    if game_name in games:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

# Избор на жанр
st.header("Избери любим жанр")

selected_genre = st.selectbox(
    "Изберете жанр:",
    ["Приключенска", "Спортна", "Екшън", "Симулация"]
)

if selected_genre == "Приключенска":
    st.write("Обичате приключения!")
elif selected_genre == "Спортна":
    st.write("Обичате спортни игри!")
elif selected_genre == "Екшън":
    st.write("Обичате динамични игри!")
elif selected_genre == "Симулация":
    st.write("Обичате игри, в които създавате свой свят!")
else:
    st.write("Няма избран жанр.")

# Брой игри
st.header("Общ брой игри")
st.write("В колекцията има", len(games), "игри.")
