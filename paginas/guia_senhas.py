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
if not st.session_state.get("_visto_guia3"):
    st.session_state["_visto_guia3"] = True
    metricas.registrar_evento("guia_aberto", "senhas")

st.page_link(
    "paginas/inicio.py",
    label="Voltar para o início",
    icon=":material/arrow_back:",
)

# =============================== 1. RISCO ==================================
st.badge("Leitura de 3 minutos", color="primary")
st.title("Sua senha provavelmente já vazou. E não foi culpa sua.")
st.markdown(
    "Vazamento não acontece porque a pessoa foi descuidada: acontece dentro "
    "das empresas, das lojas, dos aplicativos. Você descobre depois, quando "
    "descobre."
)

st.error(
    "### Se você usa a mesma senha em vários lugares, um único vazamento "
    "abre todos eles de uma vez.",
    icon=":material/warning:",
)
espaco_imagem(1, guia="guia3")

# ============================ 2. O QUE FAZER ===============================
espaco(32)
st.header("Faça sempre estas três coisas")

PASSOS = [
    (
        "Comece pelo e-mail",
        "O e-mail é a chave de tudo: é por ele que se recupera a senha do "
        "banco, da rede social, de qualquer conta. Se ele cair, o resto cai "
        "junto. A senha do e-mail tem que ser diferente de todas as outras.",
    ),
    (
        "Não repita a mesma senha",
        "Principalmente entre e-mail, banco e redes sociais. Não precisa ser "
        "tudo diferente de uma vez: comece separando essas três.",
    ),
    (
        "Ligue a verificação em duas etapas",
        "É aquele código que chega por mensagem ou aplicativo na hora de "
        "entrar. Com ela ligada, mesmo que a senha vaze, não conseguem entrar "
        "sem o seu celular. É a proteção que mais vale a pena de todas.",
    ),
]

for n, (titulo, texto) in enumerate(PASSOS, start=1):
    with st.container(border=True):
        st.subheader(f":primary[{n}.] {titulo}")
        st.markdown(texto)

espaco_imagem(2, guia="guia3")

st.warning(
    "Não use na senha o que está no seu documento: data de nascimento, nome "
    "de filho, placa do carro, time. É a primeira coisa que tentam.",
    icon=":material/warning:",
)

# ====================== 3. COMO FAZER SOZINHO ==============================
espaco(32)
with st.container(border=True, key="ferramenta"):
    st.header("Como criar uma senha boa sem decorar código")

    st.subheader("Use uma frase, não uma palavra")
    st.markdown(
        "Junte quatro palavras que não têm nada a ver umas com as outras: "
        "*cadeira melancia trovão sapato*. É fácil de lembrar e demora muito "
        "mais para ser descoberta do que “Jo@o2015”."
    )

    st.subheader("Tamanho vale mais que símbolo")
    st.markdown(
        "Uma senha longa e simples é mais segura que uma curta cheia de "
        "arroba e exclamação. Troque complicação por comprimento."
    )

    st.subheader("Pode anotar — mas no papel")
    st.markdown(
        "Anotar as senhas num caderno guardado em casa é melhor do que repetir "
        "a mesma em tudo. O risco de alguém entrar na sua casa para ler o "
        "caderno é muito menor que o de um vazamento na internet."
    )

    st.success(
        "Regra para lembrar: **senha longa, diferente no e-mail, e duas "
        "etapas ligadas.** O resto é detalhe.",
        icon=":material/lightbulb:",
    )

# =========================== 4. APROFUNDAMENTO =============================
espaco(32)
st.header("Quer entender melhor?")

abrir = st.session_state.pop("abrir_emergencia_senhas", False)

with st.expander(
    "Acho que minha senha vazou. O que faço agora?",
    icon=":material/add_circle:",
    expanded=abrir,
    key="emergencia",
):
    st.markdown("Na ordem, porque a ordem importa:")
    st.markdown(
        "1. **Troque a senha do e-mail primeiro.** Enquanto ele estiver "
        "acessível a outra pessoa, trocar as outras não adianta: ela recupera "
        "de volta.\n"
        "2. **Ligue a verificação em duas etapas** no e-mail e no banco.\n"
        "3. **Veja os aparelhos conectados.** Nas configurações do e-mail e "
        "das redes há uma lista de onde a conta está aberta; desconecte o que "
        "você não reconhece.\n"
        "4. **Troque nos lugares onde você repetiu a senha**, começando pelos "
        "que têm dinheiro ou documento guardado."
    )

with st.expander("Como saber se já aconteceu comigo"):
    st.markdown(
        "O próprio navegador avisa. No Chrome, em Configurações, existe uma "
        "verificação de senhas que aponta quais das senhas salvas apareceram "
        "em vazamento. No celular, Android e iPhone têm aviso parecido nas "
        "configurações de senhas."
    )
    st.markdown(
        "Existe também o site *Have I Been Pwned*, que checa se um e-mail "
        "apareceu em vazamentos conhecidos. Ele é em inglês e pede só o "
        "e-mail — nunca digite sua senha em site que pede senha para "
        "“verificar se vazou”."
    )

with st.expander("Por que trocar de senha todo mês não ajuda"):
    st.markdown(
        "Quando obrigam a trocar toda hora, as pessoas fazem a mesma senha "
        "com um número no fim: *casa1*, *casa2*, *casa3*. Fica pior, não "
        "melhor."
    )
    st.markdown(
        "O que funciona é senha longa, diferente nos lugares importantes, e "
        "trocada quando há motivo — um vazamento, um aparelho perdido, uma "
        "desconfiança."
    )

# ============================== 5. FEEDBACK ================================
espaco(32)
st.markdown("**Esta página te ajudou?**")
col_sim, col_nao, _ = st.columns([1, 1, 3])
with col_sim:
    if st.button("👍 Sim", use_container_width=True):
        metricas.registrar_evento("voto_util", "senhas")
        st.session_state["guia3_fb"] = "sim"
with col_nao:
    if st.button("👎 Não", use_container_width=True):
        metricas.registrar_evento("voto_nao_util", "senhas")
        st.session_state["guia3_fb"] = "nao"

if st.session_state.get("guia3_fb") == "sim":
    st.caption("Obrigado! Isso ajuda a melhorar o material.")
elif st.session_state.get("guia3_fb") == "nao":
    st.caption("Obrigado pelo retorno — vamos reescrever os trechos confusos.")


# leia-tambem
espaco(32)
st.header("Leia também")
with st.container(border=True):
    st.page_link(
        "paginas/guia.py",
        label="Antes de mandar seus documentos",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )
with st.container(border=True):
    st.page_link(
        "paginas/guia_fotos.py",
        label="A foto sabe onde você estava",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )

estilo.rodape()
