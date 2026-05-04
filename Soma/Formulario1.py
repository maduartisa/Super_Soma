
import streamlit as st

st.set_page_config(
    page_title="Super Soma",
    page_icon="➕",
    layout="centered"
)

st.title("➕ Super Soma")
st.subheader("Calculadora simples em Streamlit")
st.divider()

with st.form("form_soma"):
    col1, col2 = st.columns(2)

    with col1:
        numero1 = st.number_input("Primeiro número", value=0.0)

    with col2:
        numero2 = st.number_input("Segundo número", value=0.0)

    botao = st.form_submit_button("Somar")

if botao:
    resultado = numero1 + numero2
    st.success(f"✅ Resultado da soma: {resultado:.2f}")
