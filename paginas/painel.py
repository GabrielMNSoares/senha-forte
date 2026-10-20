"""Painel interno de uso.

Não aparece em nenhum menu do site: chega-se por /painel. Serve para o grupo
acompanhar os números e para levar evidência de uso ao relatório.
"""

import streamlit as st

import estilo
import metricas

estilo.aplicar()

st.page_link("paginas/inicio.py", label="Voltar para o site", icon=":material/arrow_back:")

st.title("Painel de uso")
st.caption(
    "Contagens de uso do site. Nenhum dado que identifique pessoas é guardado: "
    "sem cadastro, sem IP, sem cookie de identificação."
)

visitas = metricas.contar("visita")
buscas = metricas.contar("busca") + metricas.contar("busca_sem_resposta")
guias = metricas.contar("guia_aberto")
leram = metricas.contar("leu_guia")
util = metricas.contar("voto_util")
nao_util = metricas.contar("voto_nao_util")

# ---------------------------------------------------------------- funil ---
st.header("O funil")

col1, col2, col3 = st.columns(3)
col1.metric("Visitas", visitas)
col2.metric("Buscas feitas", buscas)
col3.metric("Leram um guia", leram)

if visitas:
    taxa = round(100 * leram / visitas)
    st.markdown(
        f"**{taxa}%** das visitas leram pelo menos um guia. "
        "É a medida mais direta de que o site cumpre o que promete."
    )
    if leram:
        st.caption(
            f"Foram {guias} aberturas de guia no total — em média "
            f"{guias / leram:.1f} guia(s) por visita que leu algum."
        )
else:
    st.info("Ainda não há visitas registradas. Use o site e volte aqui.")

# ------------------------------------------------------------- feedback ---
st.header("O material ajudou?")

total_votos = util + nao_util
if total_votos:
    col1, col2, col3 = st.columns(3)
    col1.metric("👍 Ajudou", util)
    col2.metric("👎 Não ajudou", nao_util)
    col3.metric("Aprovação", f"{round(100 * util / total_votos)}%")
    st.caption(f"{total_votos} voto(s). Poucos votos não sustentam conclusão.")
else:
    st.caption("Nenhum voto ainda.")

# ---------------------------------------------------------------- guias ---
st.header("Qual guia é mais procurado")
linhas = metricas.detalhes("guia_aberto")
if linhas:
    st.table({"guia": [n for n, _ in linhas], "aberturas": [q for _, q in linhas]})
else:
    st.caption("Nenhum guia aberto ainda.")

# --------------------------------------------------------------- buscas ---
st.header("O que as pessoas procuram")
st.caption(
    "Os termos são gravados sem identificadores: sequências longas de números "
    "e endereços de e-mail são substituídos antes de salvar."
)

achou = metricas.detalhes("busca")
nao_achou = metricas.detalhes("busca_sem_resposta")

if achou:
    st.subheader("Buscas que encontraram resposta")
    st.table({"termo": [t for t, _ in achou], "vezes": [q for _, q in achou]})

if nao_achou:
    st.subheader("Buscas sem resposta")
    st.markdown(
        "Estas são as mais valiosas: cada uma é uma pergunta real que o site "
        "ainda não responde. Acrescente ao FAQ em `conteudo.py`."
    )
    st.table({"termo": [t for t, _ in nao_achou], "vezes": [q for _, q in nao_achou]})

if not achou and not nao_achou:
    st.caption("Nenhuma busca registrada ainda.")

# -------------------------------------------------------------- atalhos ---
st.header("Botões de dúvida comum")
linhas = metricas.detalhes("atalho")
if linhas:
    st.table({"botão": [n for n, _ in linhas], "toques": [q for _, q in linhas]})
else:
    st.caption("Nenhum toque ainda.")

# --------------------------------------------------------------- origem ---
st.header("De onde as pessoas vieram")
linhas = metricas.por_origem()
if linhas:
    st.table({"origem": [o for o, _ in linhas], "visitas": [q for _, q in linhas]})
    st.caption(
        "A origem vem do endereço (?origem=wpp1, por exemplo) e identifica o "
        "canal, nunca a pessoa."
    )

# ----------------------------------------------------------- por período ---
dias = metricas.por_dia()
if len(dias) > 1:
    st.header("Visitas por dia")
    st.line_chart({"visitas": [q for _, q in dias]}, x_label="dia", y_label="visitas")

# ------------------------------------------------------------------ tudo ---
with st.expander("Todos os eventos registrados"):
    linhas = metricas.contagem_por_nome()
    if linhas:
        st.table({"evento": [n for n, _ in linhas], "total": [q for _, q in linhas]})
    else:
        st.caption("Nada registrado ainda.")

estilo.rodape()
