
import streamlit as st

# Заглавие на приложението
st.title("🎮 Моята колекция от игри")

st.header("🎮 Моите любими игри")

# Масиви с информация за игрите
games = [
    "Minecraft",
    "FIFA",
    "Minecraft Dungeons",
    "The Sims 4",
    "GTA V"
]

genres = [
    "Приключенска",
    "Спортна",
    "Екшън",
    "Симулация",
    "Екшън"
]

# Снимки на игрите
images = [
    "https://store-images.s-microsoft.com/image/apps.17382.13510798885735219.9735d495-578c-4a4c-b892-3eb3a780b3a0.d3792486-cf98-40c0-a2c1-d6443f0e2b70?q=90&w=177&h=265",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1811260/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1672970/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1222670/header.jpg",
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

# Брой на игрите
st.header("📊 Брой на игрите")

st.write("В колекцията има", len(games), "игри.")

