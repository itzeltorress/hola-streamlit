import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hola mundo de Itzel", page_icon="👋")
st.title("Hola mundo de Itzel")

# 1. Saludo
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("2. Gráfica de barras")
n = st.slider("Elige un número", min_value=1, max_value=10, value=5)
datos = pd.DataFrame(
    {"valor": [n * i for i in range(1, 6)]},
    index=["A", "B", "C", "D", "E"],
)
st.bar_chart(datos)

# 3. Mapa de Stanley Park, Vancouver
st.header("3. Mapa")
lugar = pd.DataFrame({"lat": [49.3043], "lon": [-123.1443]})
st.map(lugar, zoom=12)
st.caption("Stanley Park, Vancouver")

# 4. Globos
st.header("4. Globos")
if st.button("¡Lanzar globos!"):
    st.balloons()
