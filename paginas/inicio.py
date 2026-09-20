import streamlit as st

import estilo
from conteudo import buscar

estilo.aplicar()

st.title("Como proteger seus dados de golpistas na internet")
st.markdown(
    "Guias curtos, em português claro, sobre o que fazer antes de enviar "
    "documento, foto ou senha pela internet."
)

# ---------------------------------------------------------------------------
# Busca: os botões ficam ACIMA do campo de propósito — digitar é o passo mais
# difícil para o público do projeto, então o caminho principal é o toque.
# ---------------------------------------------------------------------------
st.header("Qual é a sua dúvida?")

if st.button("Mandei meu RG. E agora?", use_container_width=True):
    st.session_state["abrir_emergencia"] = True
    st.switch_page("paginas/guia.py")

if st.button("Tarja preta esconde mesmo?", use_container_width=True):
    st.switch_page("paginas/guia.py")

# Estas duas ainda não têm guia, mas têm resposta. Mostrar a resposta na tela
# é melhor do que um aviso que some: a pessoa veio com uma dúvida concreta.
if st.button("Minha foto mostra onde moro?", use_container_width=True):
    st.session_state["busca"] = "foto mostra onde eu moro"

if st.button("Minha senha vazou?", use_container_width=True):
    st.session_state["busca"] = "minha senha vazou"

termo = st.text_input(
    "Qual é a sua dúvida?",
    key="busca",
    label_visibility="collapsed",
    placeholder="Ou escreva com suas palavras",
)

if termo:
    resultados = buscar(termo)
    if resultados:
        for i, item in enumerate(resultados):
            with st.expander(item["p"], expanded=(i == 0)):
                st.markdown(item["r"])
                if item["guia"] == "documentos":
                    st.page_link(
                        "paginas/guia.py",
                        label="Ler o guia completo",
                        icon=":material/arrow_forward:",
                    )
                elif item["guia"] in ("fotos", "senhas"):
                    st.badge("guia em elaboração", color="yellow")
    else:
        st.info(
            "Ainda não temos resposta pronta para isso. Pergunte no nosso canal de "
            "atendimento — e nunca envie documentos, fotos ou senhas por mensagem.",
            icon=":material/chat:",
        )

estilo.espaco(32)

# ---------------------------------------------------------------------------
# Os três guias
# ---------------------------------------------------------------------------
with st.container(border=True, key="guia-pronto"):
    st.badge("Leitura de 3 minutos", color="primary")
    st.page_link(
        "paginas/guia.py",
        label="Antes de mandar seus documentos",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )
    st.markdown(
        "O que vai junto quando você envia o RG ou o comprovante de residência — "
        "e como esconder o que não foi pedido."
    )

with st.container(border=True, key="em-elaboracao-1"):
    st.badge("em elaboração", color="yellow")
    st.subheader("A foto que mostra onde você mora")
    st.markdown(
        "Toda foto de celular guarda o lugar onde foi tirada. Como ver isso e "
        "apagar antes de postar."
    )
    st.caption("A ferramenta já está disponível.")

with st.container(border=True, key="em-elaboracao-2"):
    st.badge("em elaboração", color="yellow")
    st.subheader("Sua senha provavelmente já vazou")
    st.markdown(
        "Vazamento não é culpa sua: acontece dentro das empresas. Como descobrir "
        "e o que trocar primeiro."
    )
    st.caption("A ferramenta já está disponível.")
