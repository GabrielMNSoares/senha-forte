"""Conteúdo das perguntas frequentes e a busca da tela inicial.

Separado das páginas de propósito: quando chegarem dúvidas reais pelo canal do
WhatsApp, só este arquivo precisa ser editado. Cada pergunta acrescentada aqui
é evidência de uso real para o critério de validação.
"""

import unicodedata

# p     — a pergunta como a pessoa faria
# r     — a resposta curta, que já resolve sem precisar abrir o guia
# tags  — palavras que a pessoa pode digitar (sem acento, minúsculas)
# guia  — "documentos" leva ao guia pronto; "fotos"/"senhas" avisam elaboração
FAQ = [
    {
        "p": "Mandei meu RG pelo WhatsApp. E agora?",
        "r": (
            "Consulte o Registrato, do Banco Central: ele mostra contas e empréstimos "
            "abertos no seu CPF, inclusive os que você não reconhece. Se aparecer algo "
            "que não é seu, registre boletim de ocorrência e conteste no banco, "
            "guardando o número do protocolo."
        ),
        "tags": "rg documento whatsapp mandei enviei ja foi vazou golpe conta emprestimo nome sujo",
        "guia": "documentos",
    },
    {
        "p": "Passar preto por cima no Word ou no PDF esconde o CPF?",
        "r": (
            "Depende. Em documento de texto (Word, PDF, Google Docs), não: a tarja é um "
            "objeto por cima e o texto continua embaixo, dá para arrastar ou copiar. Em "
            "uma foto ou imagem, sim: se você pinta por cima e salva como JPG ou PNG, o "
            "dado some, porque imagem não guarda texto por baixo."
        ),
        "tags": "tarja preto paint word esconder cpf riscar apagar pintar retangulo censurar",
        "guia": "documentos",
    },
    {
        "p": "A empresa pediu o documento inteiro. Posso mandar só uma parte?",
        "r": (
            "Pode, e deve. Pergunte para que serve: muita empresa pede tudo por costume, "
            "não por necessidade. Se pediram comprovar o endereço, o valor da sua conta e "
            "o seu CPF não precisam ir junto."
        ),
        "tags": "empresa pediu documento inteiro parte esconder tarjar loja imobiliaria rh emprego",
        "guia": "documentos",
    },
    {
        "p": "Como sei se um pedido de documento é golpe?",
        "r": (
            "Desconfie de empréstimo fácil, emprego sem entrevista e aluguel sem "
            "burocracia. Empresa de verdade tem site, e-mail ou loja física. Número que "
            "só existe no anúncio é o principal sinal. E pressa é a ferramenta de "
            "trabalho do golpista."
        ),
        "tags": "golpe fraude falso emprestimo emprego aluguel desconfiar sinal numero desconhecido",
        "guia": "documentos",
    },
    {
        "p": "Por que pedem selfie segurando o documento?",
        "r": (
            "Porque com RG, CPF e uma selfie é possível abrir conta em banco digital no "
            "nome de outra pessoa. Nunca mande esse tipo de foto para quem você não "
            "conhece pessoalmente."
        ),
        "tags": "selfie foto segurando documento banco digital abrir conta identidade",
        "guia": "documentos",
    },
    {
        "p": "Como escrever no documento para que ele serve?",
        "r": (
            "Antes de enviar, escreva por cima da cópia: “para cadastro na loja X, em "
            "10/03/2026”. Assim a cópia não serve para mais nada além daquilo. É a única "
            "proteção que continua valendo depois do envio."
        ),
        "tags": "carimbo escrever finalidade copia autenticar proteger depois enviado marca dagua",
        "guia": "documentos",
    },
    {
        "p": "Este site guarda alguma coisa minha?",
        "r": (
            "Não. Aqui você só lê. Não pedimos cadastro, não pedimos login e não existe "
            "lugar para enviar documento, foto ou senha — nem para nós."
        ),
        "tags": "guarda salva armazena arquivo privacidade seguranca cadastro login conta enviar",
        "guia": None,
    },
    {
        "p": "Preciso instalar alguma coisa? É pago?",
        "r": (
            "Não precisa instalar nada e é de graça. É um site com guias: você lê e "
            "aplica no seu próprio celular ou computador."
        ),
        "tags": "instalar baixar app aplicativo pago gratis preco celular computador",
        "guia": None,
    },
    {
        "p": "Minha foto mostra onde eu moro?",
        "r": (
            "Pode mostrar. Fotos tiradas pelo celular costumam guardar, escondido no "
            "arquivo, o lugar exato onde foram feitas. Quem recebe consegue ver no mapa. "
            "O guia completo sobre isso está sendo escrito. Enquanto isso, vale a regra "
            "simples: não poste foto tirada dentro de casa em anúncio de venda."
        ),
        "tags": "foto localizacao gps endereco casa mapa marketplace vender anuncio filho crianca",
        "guia": "fotos",
    },
    {
        "p": "Como saber se minha senha vazou?",
        "r": (
            "O guia completo sobre isso está sendo escrito. Enquanto isso, valem duas "
            "regras: a senha do e-mail tem que ser diferente de todas as outras, porque "
            "é por ele que se recupera o resto; e senha repetida em vários sites "
            "transforma um vazamento em vários."
        ),
        "tags": "senha vazou vazamento seguranca trocar email banco hackeado invadiram",
        "guia": "senhas",
    },
]


def normalizar(texto: str) -> str:
    """Minúsculas e sem acento, para a busca aceitar 'RG' e 'rg', 'vazou' e 'vazoú'."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(ch for ch in texto if unicodedata.category(ch) != "Mn")


def buscar(termo: str) -> list:
    """Busca por palavras soltas. Ordena por quantidade de palavras encontradas.

    É busca em texto, não interpretação: toda resposta exibida foi escrita e
    revisada pela equipe, então nunca inventa orientação sobre um assunto em
    que errar tem consequência.
    """
    palavras = [p for p in normalizar(termo).split() if len(p) > 2]
    if not palavras:
        return []

    achados = []
    for item in FAQ:
        alvo = normalizar(f"{item['p']} {item['r']} {item['tags']}")
        pontos = sum(1 for p in palavras if p in alvo)
        if pontos:
            achados.append((pontos, item))

    achados.sort(key=lambda par: par[0], reverse=True)
    return [item for _, item in achados]
