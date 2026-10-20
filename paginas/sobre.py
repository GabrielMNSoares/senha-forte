import streamlit as st

import estilo
from estilo import espaco

estilo.aplicar()

st.page_link(
    "paginas/inicio.py",
    label="Voltar para o início",
    icon=":material/arrow_back:",
)

st.title("Sobre o Senha Forte")
st.markdown(
    "O Senha Forte é um projeto escolar: um site que ensina, em português "
    "simples, o que fazer antes de enviar documento, foto ou senha pela "
    "internet."
)

espaco(16)

with st.container(border=True, key="sobre-porque"):
    st.subheader("Por que existe")
    st.markdown(
        "Mandar documento pela internet virou rotina: para conseguir emprego, "
        "alugar um lugar, contratar um serviço. Só que no envio vai muito "
        "mais do que pediram — nome, CPF, endereço, nome da mãe. Com "
        "documento, comprovante e uma selfie, alguém consegue abrir conta no "
        "nome de outra pessoa."
    )
    st.markdown(
        "Existe material bom sobre o assunto, mas escrito para quem já "
        "entende de tecnologia. Quem mais cai em golpe é justamente quem "
        "menos consegue ler esse material. É essa distância que o projeto "
        "tenta diminuir."
    )

with st.container(border=True, key="sobre-como"):
    st.subheader("Como os guias são escritos")
    st.markdown(
        "- Uma ideia por bloco, frases de no máximo duas linhas.\n"
        "- Verbo no imperativo: o guia diz o que fazer, não explica a "
        "tecnologia.\n"
        "- Nenhum termo técnico sem tradução ao lado.\n"
        "- Exemplo do dia a dia no lugar de estatística.\n"
        "- Todas as ilustrações usam documentos inventados."
    )

with st.container(border=True, key="sobre-dados"):
    st.subheader("O que este site guarda sobre você")
    st.success(
        "Nada que identifique você. Sem cadastro, sem login, sem lugar para "
        "enviar arquivo.",
        icon=":material/lock:",
    )
    st.markdown(
        "Contamos apenas quantas pessoas visitaram, quantas leram um guia e "
        "quantas acharam o guia útil. Também guardamos as dúvidas digitadas "
        "na busca, para escrever as próximas respostas — e, antes de salvar, "
        "números longos e endereços de e-mail são apagados automaticamente "
        "do texto."
    )
    st.caption(
        "Lei Geral de Proteção de Dados (Lei nº 13.709/2018): contagens que "
        "não identificam ninguém não são dados pessoais."
    )

espaco(16)
st.header("Quem faz")

EQUIPE = [
    ("Gabriel Marcelino", "Criação do site"),
    ("Arthur Dias", "Pesquisa geral e desenvolvimento do código"),
    ("Murilo Mendes", "Canal de atendimento e desenvolvimento do código"),
    ("Brenno Barbosa", "Pesquisa sobre a LGPD e sobre golpes"),
    ("Felipe Peixoto", "Pesquisa sobre as formas de golpe"),
    ("Enzo Canuto", "Referências bibliográficas e normalização"),
]

for nome, papel in EQUIPE:
    with st.container(border=True):
        st.markdown(f"**{nome}**")
        st.caption(papel)

st.caption("Turma 1CDD01 · 2026")

espaco(16)
st.header("De onde vêm as informações")
st.markdown(
    "- **Lei Geral de Proteção de Dados** (Lei nº 13.709/2018)\n"
    "- **Registrato**, do Banco Central, para consultar contas e empréstimos "
    "abertos no seu CPF\n"
    "- **Cartilha de Segurança para Internet**, do CERT.br\n"
    "- **Lei nº 14.132/2021**, que criou o crime de perseguição\n"
    "- **NIST SP 800-63B**, diretrizes internacionais sobre senhas"
)
st.caption(
    "A lista completa, com endereços e datas de acesso, está no documento do "
    "projeto."
)

estilo.rodape()
