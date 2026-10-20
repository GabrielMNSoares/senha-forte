"""Ajustes opcionais de CSS do site.

Tudo aqui é acabamento: sem este arquivo o layout continua correto (o tema do
config.toml já dá cores, fontes e tamanhos), só com menos ênfase. Os seletores
usam apenas data-testid e as classes st-key-* que o próprio Streamlit expõe.
Cores repetem os tokens do design system Senha Forte.
"""
from pathlib import Path

import streamlit as st

# tokens
PAPEL_2 = "#F1E9DB"
LINHA = "#7A6F5D"
PRIMARIA = "#0F5B5E"
RISCO = "#A32A1A"
RISCO_TEXTO = "#7B1B10"
RISCO_FUNDO = "#FCE6E0"
AVISO_BORDA = "#8A5B00"
AVISO_TEXTO = "#4D3500"

CSS = f"""
<style>
/* --- página: sem barra de topo, respiro lateral de 16px --- */
[data-testid="stHeader"] {{ display: none; }}
.stMainBlockContainer {{ padding: 1.5rem 1rem 4rem; }}

/* --- botões: alvo de toque de 56px, texto em corpo-forte --- */
[data-testid^="stBaseButton-"] {{ min-height: 56px; }}
[data-testid^="stBaseButton-"] p {{ font-size: 20px; font-weight: 600; line-height: 26px; }}
[data-testid="stBaseButton-primary"] p {{ font-weight: 700; }}
[data-testid="stBaseButton-secondary"] {{ background: #FFFFFF; border-color: {LINHA}; }}

/* --- campo de texto: borda visível --- */
[data-testid="stTextInputRootElement"] {{ border: 1px solid {LINHA}; min-height: 56px; }}

[data-testid="stHeading"] h1 {{ padding-top: 0; }}
.st-key-guia-pronto, .st-key-guia-fotos, .st-key-guia-senhas {{ gap: .25rem; }}

/* --- títulos dentro de cartões: menos ar em cima e embaixo --- */
[data-testid="stVerticalBlock"] h3 {{ padding-top: .25rem; padding-bottom: .25rem; }}

/* --- alerta de risco (st.error): o mais forte da página --- */
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) [data-testid="stAlertContainer"] {{ border: 2px solid {RISCO}; padding: 1rem; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) p {{ font-size: 24px; line-height: 32px; font-weight: 700; }}
[data-testid="stAlertDynamicIcon"] {{ font-size: 28px; width: 28px; height: 28px; }}
/* --- aviso (st.warning) --- */
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) [data-testid="stAlertContainer"] {{ border: 2px solid {AVISO_BORDA}; padding: 1rem; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) p {{ font-weight: 600; color: {AVISO_TEXTO}; }}

/* --- cartões de guia: o título é o link --- */
.st-key-guia-pronto [data-testid="stPageLink-NavLink"],
.st-key-guia-fotos [data-testid="stPageLink-NavLink"],
.st-key-guia-senhas [data-testid="stPageLink-NavLink"] {{ padding-left: 0; }}
.st-key-guia-pronto [data-testid="stPageLink-NavLink"] p,
.st-key-guia-fotos [data-testid="stPageLink-NavLink"] p,
.st-key-guia-senhas [data-testid="stPageLink-NavLink"] p {{
  font-family: var(--st-heading-font, inherit); font-size: 22px; line-height: 30px; font-weight: 700;
  color: {PRIMARIA}; text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 2px;
  white-space: normal; overflow: visible; text-overflow: clip;
}}

/* --- bloco da ferramenta --- */
.st-key-ferramenta {{ border: 2px solid {PRIMARIA}; }}

/* --- link de voltar --- */
[data-testid="stPageLink-NavLink"] p {{ font-weight: 600; }}

/* --- recolhíveis --- */
[data-testid="stExpander"] summary {{ min-height: 56px; }}
[data-testid="stExpander"] summary p {{ font-weight: 600; }}
.st-key-emergencia details {{ background: {RISCO_FUNDO}; border: 2px solid {RISCO}; }}
.st-key-emergencia summary {{ background: transparent; }}
.st-key-emergencia summary p {{ color: {RISCO_TEXTO}; }}

/* --- espaços reservados de imagem (somem quando a imagem entrar) --- */
[class*="st-key-img-"] {{
  border-style: dashed; border-width: 2px; background: {PAPEL_2};
  aspect-ratio: 3 / 2; justify-content: center; align-items: center; text-align: center;
}}
[class*="st-key-img-"] p {{ text-align: center; }}
</style>
"""


def aplicar():
    st.markdown(CSS, unsafe_allow_html=True)


def espaco(px: int = 32):
    """st.space só existe a partir do Streamlit 1.64; mantém um plano B."""
    if hasattr(st, "space"):
        st.space(px)
    else:
        st.markdown(f"<div style='height:{px}px'></div>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Imagens do guia.
# Enquanto o arquivo não existir em assets/guia1/, aparece o espaço reservado
# tracejado. Assim que o arquivo for criado com o nome abaixo, a imagem entra
# sozinha — não é preciso mexer no código das páginas.
# ---------------------------------------------------------------------------
IMAGENS = {
    "guia1": {
        1: ("conversa_golpe.png",
            "Conversa em que pedem RG, comprovante de residência e selfie com o documento."),
        2: ("comparacao_documento.png",
            "O mesmo documento antes e depois de esconder os dados que não foram pedidos."),
        3: ("finalidade_escrita.png",
            "Cópia de documento com a finalidade da cópia escrita à mão por cima."),
        4: ("tarja_falsa.png",
            "Tarja preta digital sendo deslocada e revelando o CPF que continuava embaixo."),
    },
    "guia2": {},
    "guia3": {},
}


def espaco_imagem(n: int, descricao: str = "", guia: str = "guia1"):
    """Mostra a imagem se ela já existir; senão, marca o lugar dela.

    Guia sem imagens cadastradas simplesmente não mostra nada — assim dá para
    publicar um guia só com texto e acrescentar ilustração depois.
    """
    imagens = IMAGENS.get(guia, {})
    if n not in imagens:
        return
    arquivo, alt = imagens[n]
    caminho = Path("assets") / guia / arquivo
    if caminho.exists():
        st.image(str(caminho), caption=alt, use_container_width=True)
        return
    with st.container(border=True, key=f"img-{guia}-{n}"):
        st.markdown(
            f"**IMAGEM {n} DE {len(imagens)}**  \n{descricao or alt}  \n"
            f":gray[3:2 · 1200 × 800 px · assets/{guia}/{arquivo}]"
        )


def rodape():
    """Rodapé igual em todas as páginas."""
    espaco(32)
    st.divider()
    st.markdown(
        ":primary[**SENHA FORTE**]  \n"
        "Guias curtos sobre como proteger seus dados na internet."
    )
    col1, col2 = st.columns(2)
    with col1:
        st.page_link("paginas/inicio.py", label="Início")
        st.page_link("paginas/guia.py", label="Documentos")
    with col2:
        st.page_link("paginas/guia_fotos.py", label="Fotos")
        st.page_link("paginas/guia_senhas.py", label="Senhas")
    st.page_link("paginas/sobre.py", label="Sobre o projeto")
    st.caption(
        "Projeto escolar · Turma 1CDD01 · 2026 — Este site não pede cadastro "
        "e não recebe arquivos."
    )
