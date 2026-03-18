import streamlit as st
from PIL import Image

st.title("La app de SofiBeta")
st.header("Esta es mi app")
st.write("yay")
image = Image.open('lugia.jpg')
st.image(image, caption = "Lugia es el mejor pokemon")


texto = st.text_input('Escribe el nombre de tu  favorito', 'Mi pokemon fav')
st.write('El pokemon favorito del usuario es', texto)

st.subheader("Probemos con 2 columnas")

col1, col2 = st.columns(2)

with col1:
  st.subheader("¿Cuánto sabes sobre los pokemones?")
  st.write("Los pokemones son criaturas fascinantes")
  resp = st.checkbox('De acuerdo')
  if resp:
    st.write('Correcto!')

with col2:
  st.subheader("Sobre preferencia")
  modo = st.radio("¿Cuál es la mejor forma de atrapar un pokemon?",("Dandole dulces", "Pokebola", "dandole amor"))

  if modo == "Pokebola":
        st.write("Atraparlo con una pokebola")

  elif modo == "Dulces":
        st.write("Darle dulces")

  elif modo == "dandole amor":
        st.write("Dandole amor")


st.subheader("¿Presiona si te gusta pokemon?")
if st.button('Selecciona el botón'):
    st.write('Que bueno que te guste pokemon')
else:
    st.write('No has presionado aún')

st.subheader("Elige tu pokemon inicial")
in_mod = st.selectbox(
    "Selecciona el color de tu conejo",
    ("Bulbasaur", "Charmander", "Squirtle"),
)
if in_mod == "Bulbasaur":
    set_mod = "Tu pokemon es tipo planta"
elif in_mod == "Charmander":
    set_mod = "Tu pokemon es tipo fuego"
elif in_mod == "Squirtle":
    set_mod = "Tu pokemon es tipo agua"
st.write("Tipo:" , set_mod)


