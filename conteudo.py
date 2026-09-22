"""Conteúdo das perguntas frequentes e a busca da tela inicial.

Separado das páginas de propósito: quando chegarem dúvidas reais pelo canal do
WhatsApp, só este arquivo precisa ser editado. Cada pergunta acrescentada aqui
é evidência de uso real para o critério de validação.
"""

import math
import re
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
            "O jeito mais simples de evitar: em vez da foto, mande um print dela — "
            "print não carrega localização."
        ),
        "tags": "foto localizacao gps endereco casa mapa marketplace vender anuncio filho crianca",
        "guia": "fotos",
    },
    {
        "p": "Como saber se minha senha vazou?",
        "r": (
            "O próprio navegador avisa: no Chrome, em Configurações, há uma verificação "
            "que aponta quais senhas salvas apareceram em vazamento. E nunca digite sua "
            "senha num site que promete “checar se vazou”."
        ),
        "tags": "senha vazou vazamento seguranca trocar email banco hackeado invadiram",
        "guia": "senhas",
    },
    {
        "p": "Como tiro a localização de uma foto antes de mandar?",
        "r": (
            "O jeito mais simples: abra a foto em tela cheia, tire um print e mande o "
            "print. Print é uma imagem nova da tela e não carrega a localização do "
            "original. Dá para remover no Google Fotos ou no app Fotos do iPhone "
            "também, pelo botão de informações."
        ),
        "tags": "tirar remover localizacao gps foto antes de mandar print captura tela limpar",
        "guia": "fotos",
    },
    {
        "p": "Mandar foto como documento no WhatsApp é melhor?",
        "r": (
            "Ao contrário: enviar “como documento” manda o arquivo original, com tudo o "
            "que estava escondido dentro dele. Enviar como foto mesmo é mais seguro."
        ),
        "tags": "documento arquivo whatsapp enviar foto original qualidade metadados",
        "guia": "fotos",
    },
    {
        "p": "Qual senha eu troco primeiro?",
        "r": (
            "A do e-mail, sempre. É por ele que se recupera a senha de todo o resto — "
            "se o e-mail cai, o banco e as redes caem junto."
        ),
        "tags": "trocar senha primeiro ordem email banco rede social prioridade",
        "guia": "senhas",
    },
    {
        "p": "Posso anotar minhas senhas num caderno?",
        "r": (
            "Pode, e é melhor do que repetir a mesma senha em tudo. Guarde o caderno em "
            "casa. O risco de alguém entrar para ler o caderno é bem menor que o de um "
            "vazamento na internet."
        ),
        "tags": "anotar caderno papel guardar senha decorar esquecer lembrar gerenciador",
        "guia": "senhas",
    },
    {
        "p": "O que é verificação em duas etapas?",
        "r": (
            "É o código que chega no seu celular na hora de entrar numa conta. Com ela "
            "ligada, mesmo que descubram sua senha não conseguem entrar sem o aparelho. "
            "É a proteção que mais vale a pena ligar."
        ),
        "tags": "verificacao duas etapas dois fatores codigo sms autenticacao 2fa proteger conta",
        "guia": "senhas",
    },
]


def normalizar(texto: str) -> str:
    """Minúsculas e sem acento, para a busca aceitar 'RG' e 'rg', 'vazou' e 'vazoú'."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(ch for ch in texto if unicodedata.category(ch) != "Mn")


# Palavras que aparecem em quase toda pergunta e não dizem nada sobre o assunto.
PALAVRAS_VAZIAS = {
    "a", "o", "as", "os", "um", "uma", "de", "da", "do", "das", "dos", "e", "em",
    "no", "na", "nos", "nas", "por", "para", "pra", "com", "sem", "se", "que",
    "eu", "me", "mim", "meu", "minha", "meus", "minhas", "seu", "sua", "voce",
    "ja", "nao", "sim", "foi", "tem", "ter", "ser", "esta", "isso", "esse",
    "essa", "como", "onde", "quando", "qual", "quais", "porque", "mesmo", "mais",
    "muito", "agora", "ai", "la", "ta",
}


def _palavras(texto: str) -> list:
    """Quebra em palavras de verdade — sem pontuação, sem pedaços de palavra."""
    return [p for p in re.split(r"[^a-z0-9]+", normalizar(texto)) if p]


def _casa(consulta: str, palavras_alvo: set) -> bool:
    """A palavra buscada aparece no texto?

    Casamento por palavra inteira, tolerando só a terminação: "senha" encontra
    "senhas", "preta" encontra "preto". Palavras curtas (como "rg")
    só casam por igualdade, para não achar "rg" dentro de "emergencia".
    """
    if consulta in palavras_alvo:
        return True
    if len(consulta) < 4:
        return False
    for alvo in palavras_alvo:
        if len(alvo) < 4:
            continue
        # tamanho do começo em comum: "preta"/"preto" -> 4, "senha"/"senhas" -> 5
        comum = 0
        for a, b in zip(consulta, alvo):
            if a != b:
                break
            comum += 1
        # casa se só a terminação muda (gênero, número, conjugação)
        if comum >= 4 and comum >= min(len(consulta), len(alvo)) - 1:
            return True
    return False


def buscar(termo: str) -> list:
    """Busca por palavras e devolve as perguntas em ordem de relevância.

    Exige mais de uma palavra em comum quando a pessoa escreve mais de uma:
    "clonaram meu whatsapp" não pode ser respondido só porque a palavra
    "whatsapp" aparece numa pergunta sobre RG. Quando nada casa bem, é melhor
    não responder — a busca vai para o painel como lacuna a preencher.

    É busca em texto, não interpretação: toda resposta exibida foi escrita e
    revisada pela equipe, então nunca inventa orientação.
    """
    # números soltos (pedaços de CPF, telefone) não são assunto da pergunta
    consulta = [
        p for p in _palavras(termo)
        if p not in PALAVRAS_VAZIAS and not p.isdigit()
    ]
    if not consulta:
        return []

    exigido = 1 if len(consulta) == 1 else max(2, math.ceil(len(consulta) / 2))

    achados = []
    for item in FAQ:
        alvo = set(_palavras(f"{item['p']} {item['r']} {item['tags']}"))
        pontos = sum(1 for p in consulta if _casa(p, alvo))
        if pontos >= exigido:
            achados.append((pontos, item))

    achados.sort(key=lambda par: par[0], reverse=True)
    return [item for _, item in achados]
