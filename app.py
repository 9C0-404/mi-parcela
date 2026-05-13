import streamlit as st

st.set_page_config(
    page_title="Mi Parcela",
    page_icon="🌱",
    layout="wide"
)

def main():
    st.sidebar.title("🌱 Mi Parcela")
    st.sidebar.markdown("Tu asistente de campo ecuatoguineano")

    pagina = st.sidebar.radio(
        "¿Qué quieres hacer?",
        ["Inicio", "Diagnosticar planta", "Mapa de plagas", "Predecir cosecha"]
    )

    if pagina == "Inicio":
        inicio()
    elif pagina == "Diagnosticar planta":
        diagnostico()
    elif pagina == "Mapa de plagas":
        mapa()
    elif pagina == "Predecir cosecha":
        prediccion()

def inicio():
    st.title("🌾 Bienvenido a Mi Parcela")
    st.markdown("""
    **Mi Parcela** es un asistente sencillo para cuidar tus cultivos:
    - 🩺 **Diagnostica** plagas con una simple foto o usando tu voz.
    - 🗺️ **Consulta** el mapa de plagas activas en Guinea Ecuatorial.
    - 📊 **Predice** el rendimiento de tu cosecha con datos básicos.
    """)
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Cocoa_farm_in_Equatorial_Guinea.jpg/800px-Cocoa_farm_in_Equatorial_Guinea.jpg",
             caption="Cultivo de cacao en Guinea Ecuatorial", use_column_width=True)

def diagnostico():
    st.title("📸 Diagnosticar planta")
    st.write("Aquí podrás subir una foto o hablar para que Mi Parcela identifique la plaga o enfermedad.")

def mapa():
    st.title("🗺️ Mapa de plagas")
    st.write("Mapa interactivo con puntos de calor de plagas reportadas en el país.")

def prediccion():
    st.title("📊 Predecir cosecha")
    st.write("Introduce unos pocos datos y Mi Parcela estimará tu producción.")

if __name__ == "__main__":
    main()