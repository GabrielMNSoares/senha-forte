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
if not st.session_state.get("_visto_guia2"):
    st.session_state["_visto_guia2"] = True
    metricas.registrar_evento("guia_aberto", "fotos")

st.page_link(
    "paginas/inicio.py",
    label="Voltar para o início",
    icon=":material/arrow_back:",
)

# =============================== 1. RISCO ==================================
st.badge("Leitura de 3 minutos", color="primary")
st.title("A foto sabe onde você estava.")
st.markdown(
    "Quase toda foto tirada pelo celular guarda, escondida dentro do arquivo, "
    "a localização exata e a hora em que foi feita. Isso não aparece quando "
    "você olha a imagem."
)

st.error(
    "### Quem recebe a foto pode abrir o arquivo e ver no mapa o endereço "
    "onde ela foi tirada.",
    icon=":material/warning:",
)
espaco_imagem(1, guia="guia2")

# ============================ 2. O QUE FAZER ===============================
espaco(32)
st.header("Faça sempre estas três coisas")

PASSOS = [
    (
        "Desligue a localização da câmera",
        "É o único jeito que resolve de uma vez, para todas as próximas fotos. "
        "No Android, abra a Câmera, entre nas configurações dela e desligue "
        "“marcar local” ou “localização”. No iPhone, vá em Ajustes, Privacidade, "
        "Serviços de Localização, Câmera, e escolha “nunca”.",
    ),
    (
        "Para anúncio de venda, mande um print da foto",
        "Abra a foto na tela cheia, tire uma captura de tela e envie a captura. "
        "Print é uma foto nova da tela: não carrega a localização do original. "
        "É o truque mais simples e funciona em qualquer celular.",
    ),
    (
        "Olhe o fundo antes de postar",
        "Número da casa, nome da rua, fachada do vizinho, uniforme de escola, "
        "placa do carro. A localização escondida é um problema; o que aparece "
        "na imagem é outro, e esse qualquer um vê.",
    ),
]

for n, (titulo, texto) in enumerate(PASSOS, start=1):
    with st.container(border=True):
        st.subheader(f":primary[{n}.] {titulo}")
        st.markdown(texto)

espaco_imagem(2, guia="guia2")

st.warning(
    "Mandar a foto “como documento” ou “como arquivo” no WhatsApp preserva "
    "tudo o que estava escondido nela. Envie como foto mesmo.",
    icon=":material/warning:",
)

# ====================== 3. COMO FAZER SOZINHO ==============================
espaco(32)
with st.container(border=True, key="ferramenta"):
    st.header("Como ver e apagar sem programa nenhum")

    st.subheader("No Android")
    st.markdown(
        "Abra a foto no Google Fotos, deslize para cima ou toque no “i” de "
        "informações. Se houver um mapa ali, a foto tem localização — e a "
        "própria tela tem a opção de remover."
    )

    st.subheader("No iPhone")
    st.markdown(
        "Abra a foto em Fotos e toque no “i”. Se aparecer um mapa, toque em "
        "“Ajustar” e depois em “Nenhum local”."
    )

    st.subheader("Se não achar nada disso")
    st.markdown(
        "Tire um print da foto e envie o print. Resolve sem precisar procurar "
        "menu nenhum."
    )

    st.success(
        "Regra para lembrar: **print não carrega localização.** Na dúvida, "
        "mande o print.",
        icon=":material/lightbulb:",
    )

# =========================== 4. APROFUNDAMENTO =============================
espaco(32)
st.header("Quer entender melhor?")

abrir = st.session_state.pop("abrir_emergencia_fotos", False)

with st.expander(
    "Já postei fotos assim. O que faço agora?",
    icon=":material/add_circle:",
    expanded=abrir,
    key="emergencia",
):
    st.markdown(
        "Apagar a publicação ajuda, mas não desfaz o que já foi baixado ou "
        "printado por outra pessoa. Vale fazer assim:"
    )
    st.markdown(
        "1. Apague as publicações antigas que mostram a frente de casa, a rua "
        "ou a rotina (mesmo horário, mesmo lugar, todo dia).\n"
        "2. Desligue a localização da câmera agora, para as próximas.\n"
        "3. Em anúncio de venda, combine a entrega em local público, nunca em "
        "casa.\n"
        "4. Se alguém já usou isso para te assustar ou te seguir, registre "
        "boletim de ocorrência — perseguição é crime previsto no artigo 147-A "
        "do Código Penal."
    )

with st.expander("O que exatamente fica guardado na foto"):
    st.markdown(
        "Junto da imagem, o celular grava uma ficha técnica: data e hora, "
        "modelo do aparelho e, quando a localização está ligada, as "
        "coordenadas do lugar. São números que qualquer pessoa cola num site "
        "de mapa e chega ao ponto exato."
    )
    st.markdown(
        "Isso existe por um motivo útil — é assim que o celular organiza suas "
        "fotos por lugar. O problema é que o dado viaja junto quando você "
        "envia o arquivo original."
    )

with st.expander("Onde isso costuma dar problema"):
    st.markdown(
        "- **Anúncio de venda**: a foto do móvel tirada na sala entrega o "
        "endereço de quem está vendendo.\n"
        "- **Foto de criança**: uniforme, portão e localização juntos dizem "
        "onde ela estuda e onde mora.\n"
        "- **Comprovante de residência em foto**: vai o endereço escrito e a "
        "localização de onde a foto foi feita.\n"
        "- **Grupos grandes**: basta uma pessoa repassar o arquivo original."
    )

# ============================== 5. FEEDBACK ================================
espaco(32)
st.markdown("**Esta página te ajudou?**")
col_sim, col_nao, _ = st.columns([1, 1, 3])
with col_sim:
    if st.button("👍 Sim", use_container_width=True):
        metricas.registrar_evento("voto_util", "fotos")
        st.session_state["guia2_fb"] = "sim"
with col_nao:
    if st.button("👎 Não", use_container_width=True):
        metricas.registrar_evento("voto_nao_util", "fotos")
        st.session_state["guia2_fb"] = "nao"

if st.session_state.get("guia2_fb") == "sim":
    st.caption("Obrigado! Isso ajuda a melhorar o material.")
elif st.session_state.get("guia2_fb") == "nao":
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
        "paginas/guia_senhas.py",
        label="Sua senha provavelmente já vazou",
        icon=":material/arrow_forward:",
        icon_position="right",
        use_container_width=True,
    )

estilo.rodape()
