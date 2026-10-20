import streamlit as st

import estilo
import metricas
from conteudo import buscar

estilo.aplicar()

st.markdown(
    """
    <div style="text-align:center; margin-bottom:8px">
      <p style="color:#0F5B5E; font-weight:700; letter-spacing:3px; margin:0 0 4px 0">PROJETO</p>
      <h1 style="color:#0F5B5E; font-size:clamp(2.4rem, 11vw, 3.4rem); line-height:1.1; margin:0; padding:0">Senha Forte</h1>
      <h3 style="margin:12px 0 0 0; padding:0">Como proteger seus dados de golpistas na internet</h3>
      <p style="margin:12px 0 0 0">Guias curtos, em português claro, sobre o que fazer antes de enviar documento, foto ou senha pela internet.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Busca: os botões ficam ACIMA do campo de propósito — digitar é o passo mais
# difícil para o público do projeto, então o caminho principal é o toque.
# ---------------------------------------------------------------------------
st.header("Qual é a sua dúvida?")

if st.button("Mandei meu RG. E agora?", use_container_width=True):
    metricas.registrar_evento("atalho", "mandei meu rg")
    st.session_state["abrir_emergencia"] = True
    st.switch_page("paginas/guia.py")

if st.button("Tarja preta esconde mesmo?", use_container_width=True):
    metricas.registrar_evento("atalho", "tarja preta")
    st.switch_page("paginas/guia.py")

# Estas duas ainda não têm guia, mas têm resposta. Mostrar a resposta na tela
# é melhor do que um aviso que some: a pessoa veio com uma dúvida concreta.
if st.button("Minha foto mostra onde moro?", use_container_width=True):
    st.session_state["busca"] = "foto localizacao endereco"

if st.button("Minha senha vazou?", use_container_width=True):
    st.session_state["busca"] = "senha vazou"

termo = st.text_input(
    "Qual é a sua dúvida?",
    key="busca",
    label_visibility="collapsed",
    placeholder="Ou escreva com suas palavras",
)

if termo:
    resultados = buscar(termo)
    # registra uma vez por termo, não a cada tecla digitada
    if st.session_state.get("_ultimo_termo") != termo:
        st.session_state["_ultimo_termo"] = termo
        metricas.registrar_evento(
            "busca" if resultados else "busca_sem_resposta", termo
        )
    if resultados:
        for i, item in enumerate(resultados):
            with st.expander(item["p"], expanded=(i == 0)):
                st.markdown(item["r"])
                destino = {
                    "documentos": "paginas/guia.py",
                    "fotos": "paginas/guia_fotos.py",
                    "senhas": "paginas/guia_senhas.py",
                }.get(item["guia"])
                if destino:
                    st.page_link(
                        destino,
                        label="Ler o guia completo",
                        icon=":material/arrow_forward:",
                    )
    else:
        st.info(
            "Ainda não temos resposta pronta para isso. Anotamos a dúvida — sem nenhum dado seu — "
            "para escrever as próximas respostas. E nunca envie documentos, fotos ou senhas por mensagem.",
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

with st.container(border=True, key="guia-fotos"):
    st.badge("Leitura de 3 minutos", color="primary")
    st.page_link(
        "paginas/guia_fotos.py",
        label="A foto sabe onde você estava",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )
    st.markdown(
        "Toda foto de celular guarda o lugar onde foi tirada. Como ver isso e "
        "apagar antes de postar."
    )

with st.container(border=True, key="guia-senhas"):
    st.badge("Leitura de 3 minutos", color="primary")
    st.page_link(
        "paginas/guia_senhas.py",
        label="Sua senha provavelmente já vazou",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )
    st.markdown(
        "Vazamento não é culpa sua: acontece dentro das empresas. Como "
        "descobrir e o que trocar primeiro."
    )

estilo.rodape()
