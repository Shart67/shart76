import streamlit as st

st.set_page_config(page_title="Мій Супер-Додаток", layout="wide")

st.title("Ласкаво просимо до мого додатку!")

tab1, tab2, tab3 = st.tabs(["Про мене", "Мій Інструмент", "Мої улюблені ігри"])

with tab1:
    st.header("Знайомство з автором")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.image("https://commons.wikimedia.org/wiki/File:Benjamin_Netanyahu,_February_2023.jpg?uselang=ru", width=200)

    with col2:
        st.subheader("Привіт, я майбутній Python Developer!")
        st.write("Я навчаюся в Малій Комп'ютерній Академії IT STEP. Створюю круті веб-додатки та вивчаю штучний інтелект.")

        with st.container():
            st.info("Контакти для зв'язку:")
            st.markdown("- GitHub: [Мій Профіль](https://github.com)")
            st.markdown("- Email: student@itstep.org")

with tab2:
    st.header("Корисний інструмент: Конвертер температури")
    st.write("Цей інструмент допоможе швидко перевести градуси Цельсія у Фаренгейти.")

    c1, c2 = st.columns(2)

    with c1:
        celsius = st.number_input("Введіть температуру в °C:", value=20.0)

    with c2:
        fahrenheit = (celsius * 9/5) + 32
        st.metric(label="Температура у Фаренгейтах (°F)", value=f"{fahrenheit:.1f} °F")

with tab3:
    st.header("Мої улюблені ігри")
    st.write("Ось декілька ігор, у які мені подобається грати:")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Metro Exodus")
        st.markdown("[Перейти до гри](https://store.steampowered.com/app/412020/Metro_Exodus/)")

        st.subheader("Hearts of Iron IV")
        st.markdown("[Перейти до гри](https://store.steampowered.com/app/394360/Hearts_of_Iron_IV/)")

    with col2:
        st.subheader("Clone Drone in the Danger Zone")
        st.markdown("[Перейти до гри](https://store.steampowered.com/app/597170/Clone_Drone_in_the_Danger_Zone/)")

        st.subheader("Roblox — Вкради яйце")
        st.markdown("[Знайти гру в Roblox](https://www.roblox.com/discover/?Keyword=Steal%20an%20Egg)")
