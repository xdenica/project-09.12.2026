

import streamlit as st

# Заглавие на приложението
st.title("🎮 Моята колекция от игри")

st.header("🎮 Моите любими игри")

# Масиви с информация за игрите
games = [
    "Fortnite",
    "Counter-Strike 2",
    "GTA 6",
    "World of Warcraft",
    "GTA 5"
]

genres = [
    "Екшън",
    "Стрелба",
    "Приключенска",
    "Ролева",
    "Екшън"
]

# Снимки на игрите
images = [
    "https://cdn2.unrealengine.com/fortnite-og-social-1920x1080-1920x1080-3e4c4a4b9e5e.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/730/header.jpg",
    "https://images.unsplash.com/photo-1601972599720-36938d4ecd31?w=500",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/597180/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/271590/header.jpg"
]

# Извеждане на игрите в две колони
st.header("Моите игри")

col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()

# Проверка на игра
st.header("🔎 Провери игра")

game_name = st.text_input("Въведете име на игра:")

if st.button("Провери"):
    if game_name.strip().lower() in [g.lower() for g in games]:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

# Избор на жанр
st.header("🎯 Избери любим жанр")

selected_genre = st.selectbox(
    "Изберете жанр:",
    ["Приключенска", "Спортна", "Екшън",
     "Симулация", "Стрелба", "Ролева"]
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
    st.write("Обичате интересни игри!")

# Показване на игрите от избрания жанр
st.subheader("Игри от избрания жанр")

for i in range(len(games)):
    if genres[i] == selected_genre:
        st.write(games[i])

# Брой на игрите
st.header("📊 Брой на игрите")

st.write("В колекцията има", len(games), "игри.")


