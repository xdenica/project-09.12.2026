
import streamlit as st

st.title("🎮 Моята колекция от игри")

# Масиви с информация за игрите
games = [
    "Fortnite",
    "Counter-Strike (CS)",
    "World of Warcraft (WoW)",
    "Rocket League",
    "Valorant"
]

genres = [
    "Battle Royale / Екшън",
    "Тактически шутър (FPS)",
    "MMORPG / Фентъзи",
    "Спортна / Аркадна",
    "Тактически шутър (FPS)"
]

# Работещи онлайн линкове към снимки
images = [
    "https://images.unsplash.com/photo-1589241062272-c0a000072dfa?w=500",
    "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500",
    "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=500",
    "https://images.unsplash.com/photo-1511882150382-421056c89033?w=500",
    "https://images.unsplash.com/photo-1552820728-8b83bb6b773f?w=500"
]

st.header("🔥 Моите любими игри")

# Разделяме страницата на две колони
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
