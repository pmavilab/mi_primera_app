import streamlit as st

st.title("Mi primera aplicación 🎉")
st.write("¡Hola! Esta es mi primera app con Python.")

# Un pequeño interactivo
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.write(f"¡Mucho gusto, **{nombre}**!")
