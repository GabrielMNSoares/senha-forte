import streamlit as st

import metricas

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

pagina = st.navigation(
    [inicio, guia, guia_fotos, guia_senhas, painel], position="hidden"
)

# A visita conta em qualquer página por onde a pessoa entre — inclusive um
# guia aberto direto por link do WhatsApp. Uma vez por sessão. O painel fica
# de fora para que consultar os números não altere os números.
if pagina.url_path != "painel":
    metricas.registrar_visita()

pagina.run()
