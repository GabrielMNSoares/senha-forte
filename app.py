import streamlit as st

st.set_page_config(
    page_title="Como proteger seus dados de golpistas na internet",
    layout="centered",
    initial_sidebar_state="collapsed",
)

inicio = st.Page("paginas/inicio.py", title="Início", default=True)
guia = st.Page(
    "paginas/guia.py",
    title="Antes de mandar seus documentos",
    url_path="documentos",
)
guia_fotos = st.Page(
    "paginas/guia_fotos.py",
    title="A foto sabe onde você estava",
    url_path="fotos",
)
guia_senhas = st.Page(
    "paginas/guia_senhas.py",
    title="Sua senha provavelmente já vazou",
    url_path="senhas",
)

painel = st.Page("paginas/painel.py", title="Painel de uso", url_path="painel")

st.navigation(
    [inicio, guia, guia_fotos, guia_senhas, painel], position="hidden"
).run()
