"""Contadores de uso do site.

O que é guardado: contagens de eventos (visita, busca, guia aberto, voto) e o
texto das buscas, já limpo de identificadores. O que NÃO é guardado: nenhum
dado que identifique a pessoa — sem IP, sem cadastro, sem cookie de
identificação, sem número de sessão persistente.

O banco é um arquivo SQLite local (dados/metricas.db), fora do controle de
versão. Nada sai da máquina onde o site roda.
"""

import re
import sqlite3
from datetime import datetime
from pathlib import Path

import streamlit as st

BANCO = Path("dados/metricas.db")

# --------------------------------------------------------------------------
# Limpeza do texto antes de gravar.
# A pessoa digita livremente e pode colar um CPF ou um e-mail sem pensar.
# Guardar isso num site que ensina privacidade seria contraditório.
# --------------------------------------------------------------------------
_EMAIL = re.compile(r"\S+@\S+\.\S+")
_DIGITOS = re.compile(r"\d[\d.\-/ ]{5,}\d")  # CPF, telefone, cartão, conta


def limpar(texto: str, limite: int = 80) -> str:
    texto = _EMAIL.sub("[email]", texto or "")
    texto = _DIGITOS.sub("[numeros]", texto)
    texto = " ".join(texto.split())
    return texto[:limite]


# --------------------------------------------------------------------------
# Banco
# --------------------------------------------------------------------------
def _conectar() -> sqlite3.Connection:
    BANCO.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(BANCO, timeout=5)
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS eventos (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            momento TEXT NOT NULL,
            nome    TEXT NOT NULL,
            detalhe TEXT,
            origem  TEXT
        )
        """
    )
    return con


def registrar_evento(nome: str, detalhe: str | None = None) -> None:
    """Grava um evento. Nunca interrompe a página se o banco falhar."""
    try:
        with _conectar() as con:
            con.execute(
                "INSERT INTO eventos (momento, nome, detalhe, origem) VALUES (?,?,?,?)",
                (
                    datetime.now().isoformat(timespec="seconds"),
                    nome,
                    limpar(detalhe) if detalhe else None,
                    st.session_state.get("origem"),
                ),
            )
    except Exception:
        pass


def registrar_visita() -> None:
    """Conta uma visita por sessão e guarda de onde a pessoa veio.

    A origem vem do endereço (?origem=wpp1, por exemplo). Ela identifica o
    canal que trouxe a pessoa, nunca a pessoa.
    """
    if st.session_state.get("_visita_contada"):
        return
    st.session_state["_visita_contada"] = True
    try:
        origem = st.query_params.get("origem")
    except Exception:
        origem = None
    if origem:
        st.session_state["origem"] = limpar(str(origem), 20)
    registrar_evento("visita")


# --------------------------------------------------------------------------
# Leitura, para o painel
# --------------------------------------------------------------------------
def contar(nome: str) -> int:
    try:
        with _conectar() as con:
            (n,) = con.execute(
                "SELECT COUNT(*) FROM eventos WHERE nome = ?", (nome,)
            ).fetchone()
            return n
    except Exception:
        return 0


def contagem_por_nome() -> list[tuple[str, int]]:
    try:
        with _conectar() as con:
            return con.execute(
                "SELECT nome, COUNT(*) FROM eventos GROUP BY nome ORDER BY 2 DESC"
            ).fetchall()
    except Exception:
        return []


def detalhes(nome: str, limite: int = 30) -> list[tuple[str, int]]:
    """Os detalhes mais frequentes de um evento (ex.: termos buscados)."""
    try:
        with _conectar() as con:
            return con.execute(
                """
                SELECT detalhe, COUNT(*) FROM eventos
                WHERE nome = ? AND detalhe IS NOT NULL AND detalhe <> ''
                GROUP BY detalhe ORDER BY 2 DESC LIMIT ?
                """,
                (nome, limite),
            ).fetchall()
    except Exception:
        return []


def por_dia() -> list[tuple[str, int]]:
    try:
        with _conectar() as con:
            return con.execute(
                """
                SELECT substr(momento, 1, 10) AS dia, COUNT(*) FROM eventos
                WHERE nome = 'visita' GROUP BY dia ORDER BY dia
                """
            ).fetchall()
    except Exception:
        return []


def por_origem() -> list[tuple[str, int]]:
    try:
        with _conectar() as con:
            return con.execute(
                """
                SELECT COALESCE(origem, 'direto'), COUNT(*) FROM eventos
                WHERE nome = 'visita' GROUP BY 1 ORDER BY 2 DESC
                """
            ).fetchall()
    except Exception:
        return []
