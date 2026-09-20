import streamlit as st

import estilo
from estilo import espaco, espaco_imagem

estilo.aplicar()

LINK_DOCUMENTOS = "#documentos"  # trocar pela âncora/URL real do módulo

st.page_link(
    "paginas/inicio.py",
    label="Voltar para o início",
    icon=":material/arrow_back:",
)

# =============================== 1. RISCO ==================================
st.badge("Leitura de 3 minutos", color="primary")
st.title("Você manda o documento. Vai tudo junto.")
st.markdown(
    "Nome completo, CPF, RG, endereço, nome da sua mãe e, às vezes, quanto "
    "você ganha. Quem pediu quase sempre precisava só de uma parte."
)

st.error(
    "### Com RG, comprovante de residência e uma selfie, é possível abrir "
    "conta em banco digital no seu nome.",
    icon=":material/warning:",
)
espaco_imagem(1)

# ============================ 2. O QUE FAZER ===============================
espaco(32)
st.header("Faça sempre estas três coisas")

PASSOS = [
    (
        "Pergunte para que serve",
        "“Você precisa do documento inteiro ou só do número do CPF?” Muita "
        "empresa pede tudo por costume, não por necessidade.",
    ),
    (
        "Esconda o que não foi pedido",
        "Se pediram só o comprovante de endereço, o valor da sua conta e o seu "
        "CPF não precisam ir junto.",
    ),
    (
        "Escreva na cópia para que ela serve",
        "“Cópia para cadastro na loja X, em 10/03/2026.” Assim ela não serve "
        "para mais nada além daquilo — e essa é a única proteção que continua "
        "valendo depois do envio.",
    ),
]

for n, (titulo, texto) in enumerate(PASSOS, start=1):
    with st.container(border=True):
        st.subheader(f":primary[{n}.] {titulo}")
        st.markdown(texto)

espaco_imagem(2)
espaco_imagem(3)

st.warning(
    "Não use o retângulo preto do Paint ou do Word — o texto continua embaixo "
    "e qualquer pessoa consegue arrastar a tarja ou copiar o que está lá.",
    icon=":material/warning:",
)
espaco_imagem(4)

# ============================= 3. FERRAMENTA ===============================
espaco(32)
with st.container(border=True, key="ferramenta"):
    st.header("Esconder de verdade, em 4 passos")
    st.markdown(
        "1. Abra o módulo **Documentos**\n"
        "2. Selecione o arquivo PDF\n"
        "3. Confira o que foi encontrado\n"
        "4. Baixe o arquivo limpo e envie esse, não o original"
    )
    st.success(
        "O arquivo é tratado no seu próprio aparelho. Nada fica guardado, não "
        "precisa criar conta e é de graça.",
        icon=":material/lock:",
    )
    espaco_imagem(5)
    espaco_imagem(6)
    st.link_button(
        "Esconder dados do meu documento",
        LINK_DOCUMENTOS,
        type="primary",
        use_container_width=True,
    )

# =========================== 4. APROFUNDAMENTO =============================
espaco(32)
st.header("Quer entender melhor?")

# O de emergência vem primeiro e já abre quando a pessoa chega pelo botão
# "Mandei meu RG. E agora?" da tela inicial.
abrir = st.session_state.pop("abrir_emergencia", False)

with st.expander(
    "Já mandei meu documento. O que faço agora?",
    icon=":material/add_circle:",
    expanded=abrir,
    key="emergencia",
):
    st.markdown("Não adianta se culpar. Adianta agir rápido:")
    st.markdown(
        "1. Consulte o **Registrato**, do Banco Central. Ele mostra todas as "
        "contas e empréstimos abertos no seu CPF, inclusive os que você não "
        "reconhece.\n"
        "2. Se aparecer algo que não é seu, registre **boletim de ocorrência**.\n"
        "3. Conteste com o banco ou a loja que concedeu o crédito e guarde o "
        "número do protocolo.\n"
        "4. Troque as senhas do e-mail e do banco, começando pelo e-mail."
    )

with st.expander("Como o golpe funciona, passo a passo"):
    st.markdown(
        "1. Alguém anuncia empréstimo fácil, vaga de emprego ou aluguel sem "
        "burocracia.\n"
        "2. Pede o RG, o comprovante de residência e uma selfie segurando o "
        "documento.\n"
        "3. Com esses três itens é possível abrir conta em banco digital no "
        "seu nome.\n"
        "4. A dívida aparece semanas depois."
    )
    st.markdown(
        "Você não fica sabendo na hora. Por isso o cuidado precisa vir antes "
        "do envio, não depois."
    )

with st.expander("Como saber se o pedido é golpe"):
    st.markdown(
        "- Empresa de verdade tem site, e-mail ou loja física.\n"
        "- Número que só existe no anúncio é o principal sinal.\n"
        "- Pressa é a ferramenta de trabalho do golpista: “só hoje”, “última "
        "vaga”, “o sistema vai fechar”.\n"
        "- Nunca mande selfie segurando o documento para quem você não conhece "
        "pessoalmente."
    )

with st.expander("Como é a ferramenta por dentro"):
    st.markdown(
        "Ela procura os números no texto do PDF e remove esse texto do "
        "arquivo — não é uma tarja por cima. Depois relê o arquivo gerado para "
        "mostrar que o dado não está mais lá."
    )

# ============================== 5. FEEDBACK ================================
# Um clique, sem formulário. Ligar em registrar_evento() quando o metricas.py
# existir — é o que alimenta o critério de validação.
espaco(32)
st.markdown("**Esta página te ajudou?**")
col_sim, col_nao, _ = st.columns([1, 1, 3])
with col_sim:
    if st.button("👍 Sim", use_container_width=True):
        # registrar_evento("guia1_util")
        st.session_state["guia1_fb"] = "sim"
with col_nao:
    if st.button("👎 Não", use_container_width=True):
        # registrar_evento("guia1_nao_util")
        st.session_state["guia1_fb"] = "nao"

if st.session_state.get("guia1_fb") == "sim":
    st.caption("Obrigado! Isso ajuda a melhorar o material.")
elif st.session_state.get("guia1_fb") == "nao":
    st.caption("Obrigado pelo retorno — vamos reescrever os trechos confusos.")
