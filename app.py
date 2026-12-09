import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hola mundo de Itzel", page_icon="👋")
st.title("Hola mundo de Itzel")

# 1. Saludo
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Gráfica de barras por día de la semana, cada barra de un color
st.header("2. Gráfica de barras")
n = st.slider("Elige un número", min_value=1, max_value=10, value=5)
datos = pd.DataFrame(
    {
        "día": ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
        "valor": [n * i for i in [3, 5, 2, 6, 4, 7, 1]],
        "color": ["#E63946", "#F4A261", "#E9C46A", "#2A9D8F", "#457B9D", "#6A4C93", "#FF6FB5"],
    }
)
st.bar_chart(datos, x="día", y="valor", color="color", sort=False)

# 3. Mapa de Stanley Park, Vancouver
st.header("3. Mapa")
lugar = pd.DataFrame({"lat": [49.3043], "lon": [-123.1443]})
st.map(lugar, zoom=12, color="#6A4C93", size=300)
st.caption("Stanley Park, Vancouver")

# 4. Globos
st.header("4. Globos")
if st.button("¡Lanzar globos!"):
    st.balloons()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
datos_curiosos = [
    "Chichén Itzá, la antigua ciudad maya de Yucatán, fue elegida en 2007 "
    "como una de las Nuevas Siete Maravillas del Mundo.",
    "Bajo el norte de Yucatán está enterrado el cráter de Chicxulub, que dejó "
    "el asteroide que hace unos 66 millones de años contribuyó a la extinción "
    "de los dinosaurios.",
    "Yucatán casi no tiene ríos en la superficie: el agua corre bajo tierra y "
    "aflora en miles de cenotes, pozos naturales que los mayas consideraban sagrados.",
]
for dato in datos_curiosos:
    st.markdown(f"- {dato}")
