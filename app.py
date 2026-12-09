



import streamlit as st

# Настройки на страницата
st.set_page_config(
    page_title="Your Game Hub",
    page_icon="🎮",
    layout="wide"
)

# Масиви с игри и жанрове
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

# Снимки на игрите от интернет
images = [
    "https://images.unsplash.com/photo-1607513746994-51f730a44832?w=400",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1811260/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1672970/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/1222670/header.jpg",
    "https://cdn.cloudflare.steamstatic.com/steam/apps/271590/header.jpg"
]

# Заглавие
st.title("🎮 Your Game Hub")

st.markdown("---")

# Навигация
menu = st.radio(
    "Навигация",
    ["Your collection", "Search game", "What do you want to play today?"],
    horizontal=True
)

st.markdown("---")

# МОЯТА КОЛЕКЦИЯ
if menu == "Your collection":

    st.header("Your list of games")

    # Поле за търсене
    search = st.text_input("🔎 Search game")

    # Колони за игрите
    cols = st.columns(3)

    for i in range(len(games)):

        if search.lower() in games[i].lower():

            with cols[i % 3]:

                st.subheader(games[i])

                st.image(
                    images[i],
                    use_container_width=True
                )

                st.write("Жанр:", genres[i])

                st.button(
                    "Check out",
                    key=f"button_{i}"
                )

                st.markdown("---")

    st.info("Общ брой игри: " + str(len(games)))


# ПРОВЕРКА НА ИГРА
elif menu == "Search game":

    st.header("🔎 Search game")

    game_name = st.text_input("Въведете име на игра:")

    if st.button("Провери"):

        if game_name in games:

            st.success("Играта е в колекцията!")

            index = games.index(game_name)

            st.subheader(games[index])

            st.image(images[index], width=400)

            st.write("Жанр:", genres[index])

        else:

            st.error("Тази игра не е намерена!")


# ИЗБОР НА ЖАНР
elif menu == "What do you want to play today?":

    st.header("🎮 What do you want to play today?")

    selected_genre = st.selectbox(
        "Изберете любим жанр:",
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

    st.markdown("---")

    st.subheader("Игри от избрания жанр:")

    for i in range(len(games)):

        if genres[i] == selected_genre:

            st.write("🎮", games[i])

            st.image(images[i], width=300)
