"""Laboratório local de SQL Injection com SQLite em memória.

O exemplo vulnerável existe apenas para demonstrar, com dados fictícios,
por que consultas devem separar código SQL de dados do usuário.
"""

from __future__ import annotations

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, perfil TEXT)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (nome, perfil) VALUES (?, ?)",
        [
            ("ana", "usuario"),
            ("bruno", "usuario"),
            ("admin_lab", "administrador"),
        ],
    )
    conexao.commit()
    return conexao


def buscar_vulneravel(conexao: sqlite3.Connection, nome: str) -> list[tuple[int, str, str]]:
    """Consulta intencionalmente vulnerável, somente para o laboratório."""
    consulta = f"SELECT id, nome, perfil FROM usuarios WHERE nome = '{nome}'"
    return conexao.execute(consulta).fetchall()


def buscar_seguro(conexao: sqlite3.Connection, nome: str) -> list[tuple[int, str, str]]:
    """Consulta parametrizada: o valor é tratado como dado, não como SQL."""
    consulta = "SELECT id, nome, perfil FROM usuarios WHERE nome = ?"
    return conexao.execute(consulta, (nome,)).fetchall()


def main() -> None:
    conexao = criar_banco()
    entrada = "' OR '1'='1"

    print("Laboratório local com dados fictícios")
    print(f"Entrada de teste: {entrada}")
    print(f"Consulta vulnerável retornou: {len(buscar_vulneravel(conexao, entrada))} registro(s)")
    print(f"Consulta parametrizada retornou: {len(buscar_seguro(conexao, entrada))} registro(s)")
    print(f"Busca legítima parametrizada retornou: {len(buscar_seguro(conexao, 'ana'))} registro(s)")


if __name__ == "__main__":
    main()
