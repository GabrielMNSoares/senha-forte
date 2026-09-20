import streamlit as st

st.set_page_config(
    page_title="Como proteger seus dados de golpistas na internet",
    layout="centered",
    initial_sidebar_state="collapsed",
)

inicio = st.Page("paginas/inicio.py", title="Início", default=True)
guia = st.Page("paginas/guia.py", title="Antes de mandar seus documentos", url_path="guia")

st.navigation([inicio, guia], position="hidden").run()
