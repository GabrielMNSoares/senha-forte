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
.st-key-guia-pronto, .st-key-em-elaboracao-1, .st-key-em-elaboracao-2 {{ gap: .25rem; }}

/* --- títulos dentro de cartões: menos ar em cima e embaixo --- */
[data-testid="stVerticalBlock"] h3 {{ padding-top: .25rem; padding-bottom: .25rem; }}

/* --- alerta de risco (st.error): o mais forte da página --- */
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) [data-testid="stAlertContainer"] {{ border: 2px solid {RISCO}; padding: 1rem; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) p {{ font-size: 24px; line-height: 32px; font-weight: 700; }}
[data-testid="stAlertDynamicIcon"] {{ font-size: 28px; width: 28px; height: 28px; }}
/* --- aviso (st.warning) --- */
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) [data-testid="stAlertContainer"] {{ border: 2px solid {AVISO_BORDA}; padding: 1rem; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) p {{ font-weight: 600; color: {AVISO_TEXTO}; }}

/* --- cartão de guia pronto: o título é o link --- */
.st-key-guia-pronto [data-testid="stPageLink-NavLink"] {{ padding-left: 0; }}
.st-key-guia-pronto [data-testid="stPageLink-NavLink"] p {{
  font-family: var(--st-heading-font, inherit); font-size: 22px; line-height: 30px; font-weight: 700;
  color: {PRIMARIA}; text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 2px;
  white-space: normal; overflow: visible; text-overflow: clip;
}}

/* --- cartões em elaboração: borda tracejada, roadmap declarado --- */
.st-key-em-elaboracao-1, .st-key-em-elaboracao-2 {{ border-style: dashed; border-width: 2px; border-color: {AVISO_BORDA}; }}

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
PASTA_IMAGENS = Path("assets/guia1")

IMAGENS = {
    1: ("conversa_golpe.png",
        "Conversa em que pedem RG, comprovante de residência e selfie com o documento."),
    2: ("comparacao_documento.png",
        "O mesmo documento antes e depois de esconder os dados que não foram pedidos."),
    3: ("finalidade_escrita.png",
        "Cópia de documento com a finalidade escrita por cima: para cadastro na loja, com a data."),
    4: ("tarja_falsa.png",
        "Retângulo preto do Word sendo arrastado e revelando o CPF que continuava embaixo."),
    5: ("tela_upload.png",
        "Tela da ferramenta onde se escolhe o arquivo PDF."),
    6: ("tela_resultado.png",
        "Tela com a lista do que foi encontrado e o botão para baixar o arquivo limpo."),
}


def espaco_imagem(n: int, descricao: str = ""):
    """Mostra a imagem se ela já existir; senão, marca o lugar dela."""
    arquivo, alt = IMAGENS[n]
    caminho = PASTA_IMAGENS / arquivo
    if caminho.exists():
        st.image(str(caminho), caption=alt, use_container_width=True)
        return
    with st.container(border=True, key=f"img-{n}"):
        st.markdown(
            f"**IMAGEM {n} DE 6**  \n{descricao or alt}  \n"
            f":gray[3:2 · 1200 × 800 px · assets/guia1/{arquivo}]"
        )
