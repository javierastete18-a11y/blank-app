import streamlit as st
from gtts import gTTS
st.title('AmistadVirtual')
st.image('file_000000009af4820ebe281d331ff53eda.webp')
prompt= st.chat_input()
if prompt:
  tts=gtts (text='Hola Como Estas',lang='es')
