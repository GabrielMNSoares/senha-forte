import streamlit as st

import estilo
import metricas
from estilo import espaco, espaco_imagem

estilo.aplicar()

# "guia_aberto" conta cada guia; "leu_guia" conta a sessão uma vez só,
# para a taxa do funil nunca passar de 100%.
if not st.session_state.get("_leu_algum_guia"):
    st.session_state["_leu_algum_guia"] = True
    metricas.registrar_evento("leu_guia")
if not st.session_state.get("_visto_guia1"):
    st.session_state["_visto_guia1"] = True
    metricas.registrar_evento("guia_aberto", "documentos")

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
    "Em Word, PDF ou Google Docs, o retângulo preto não apaga nada — ele fica "
    "por cima e o texto continua embaixo, dá para arrastar ou copiar.",
    icon=":material/warning:",
)
espaco_imagem(4)

# ====================== 3. COMO FAZER SOZINHO ==============================
espaco(32)
with st.container(border=True, key="ferramenta"):
    st.header("Como esconder sem programa nenhum")

    st.subheader("O jeito mais seguro: cubra antes de fotografar")
    st.markdown(
        "Ponha um pedaço de papel sobre o que não foi pedido e só então tire a "
        "foto. O dado nunca chega a existir no arquivo — não tem como alguém "
        "recuperar depois."
    )

    st.subheader("Se a foto já existe: pinte e salve como foto")
    st.markdown(
        "Abra no editor de fotos do próprio celular, use a caneta ou o borrão "
        "sobre os números e salve como uma **nova** imagem. Em foto isso "
        "funciona: a imagem não guarda texto por baixo. Depois envie a nova, "
        "nunca a original."
    )

    st.subheader("Se é um PDF: transforme em imagem")
    st.markdown(
        "Tarja feita dentro do PDF ou do Word continua por cima do texto. Se "
        "precisa esconder algo num documento desses, imprima, cubra no papel e "
        "fotografe de novo — vira imagem, e a imagem não carrega o texto."
    )

    st.success(
        "Regra para lembrar: o que foi coberto **antes** da foto está seguro. "
        "O que foi coberto **depois**, dentro de um documento de texto, não.",
        icon=":material/lightbulb:",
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

# ============================== 5. FEEDBACK ================================
# Um clique, sem formulário. Ligar em registrar_evento() quando o metricas.py
# existir — é o que alimenta o critério de validação.
espaco(32)
st.markdown("**Esta página te ajudou?**")
col_sim, col_nao, _ = st.columns([1, 1, 3])
with col_sim:
    if st.button("👍 Sim", use_container_width=True):
        metricas.registrar_evento("voto_util", "documentos")
        st.session_state["guia1_fb"] = "sim"
with col_nao:
    if st.button("👎 Não", use_container_width=True):
        metricas.registrar_evento("voto_nao_util", "documentos")
        st.session_state["guia1_fb"] = "nao"

if st.session_state.get("guia1_fb") == "sim":
    st.caption("Obrigado! Isso ajuda a melhorar o material.")
elif st.session_state.get("guia1_fb") == "nao":
    st.caption("Obrigado pelo retorno — vamos reescrever os trechos confusos.")


# leia-tambem
espaco(32)
st.header("Leia também")
with st.container(border=True):
    st.page_link(
        "paginas/guia_fotos.py",
        label="A foto sabe onde você estava",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )
with st.container(border=True):
    st.page_link(
        "paginas/guia_senhas.py",
        label="Sua senha provavelmente já vazou",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )

estilo.rodape()
