import streamlit as st

import metricas

st.set_page_config(
    page_title="Senha Forte",
    layout="centered",
    initial_sidebar_state="collapsed",
)

inicio = st.Page("paginas/inicio.py", title="Senha Forte", default=True)
guia = st.Page(
    "paginas/guia.py",
    title="Antes de mandar seus documentos · Senha Forte",
    url_path="documentos",
)
guia_fotos = st.Page(
    "paginas/guia_fotos.py",
    title="A foto sabe onde você estava · Senha Forte",
    url_path="fotos",
)
guia_senhas = st.Page(
    "paginas/guia_senhas.py",
    title="Sua senha provavelmente já vazou · Senha Forte",
    url_path="senhas",
)

sobre = st.Page("paginas/sobre.py", title="Sobre o Senha Forte", url_path="sobre")

painel = st.Page("paginas/painel.py", title="Painel de uso", url_path="painel")

pagina = st.navigation(
    [inicio, guia, guia_fotos, guia_senhas, sobre, painel], position="hidden"
)

# A visita conta em qualquer página por onde a pessoa entre — inclusive um
# guia aberto direto por link do WhatsApp. Uma vez por sessão. O painel fica
# de fora para que consultar os números não altere os números.
if pagina.url_path != "painel":
    metricas.registrar_visita()

pagina.run()
