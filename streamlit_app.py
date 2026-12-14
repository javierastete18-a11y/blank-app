import streamlit as st
from gtts import gTTS
from io import BytesIO

# Configuración
st.set_page_config(
    page_title="Completa tu frase",
    page_icon="🗣️",
    layout="centered"
)

st.title("🗣️ Completa la frase")
st.write("Observa la imagen, completa la frase y escucha cómo se pronuncia.")

# Cargar imagen
imagen = st.file_uploader(
    "Selecciona una imagen",
    type=["png", "jpg", "jpeg"]
)

if imagen:
    st.image(imagen, caption="Observa la imagen", use_container_width=True)
else:
    st.info("Sube una imagen para comenzar.")

st.divider()

# Cuadro de texto
st.subheader("✏️ Escribe o completa la frase")

frase = st.text_area(
    "Tu frase:",
    placeholder="Escribe aquí la frase que deseas completar...",
    height=120
)

# Generar voz
if st.button("🔊 Escuchar frase", use_container_width=True):

    if frase.strip():

        try:
            # Convertir texto a voz en español
            voz = gTTS(
                text=frase,
                lang="es",
                slow=False
            )

            # Guardar audio en memoria
            audio = BytesIO()
            voz.write_to_fp(audio)
            audio.seek(0)

            st.success("¡Tu audio está listo!")

            # Reproducir audio
            st.audio(
                audio,
                format="audio/mp3",
                autoplay=True
            )

        except Exception as e:
            st.error(f"Error al generar la voz: {e}")

    else:
        st.warning("Primero escribe una frase.")

st.caption("Aplicación educativa de lectura y expresión oral.")
