from gtts 
Gtts import streamlit as st
st.title('AmistadVirtual')
st.image('file_000000009af4820ebe281d331ff53eda.webp')
prompt= st.chat_input()
if prompt:
  st.write('Hola Como Estas')
