"""Laboratório GuardAI — login VULNERÁVEL a SQL Injection (só dados fictícios).

Uso educacional, banco em memória, nenhum dado real.
Demonstra por que concatenar entrada do usuário numa consulta SQL é perigoso.
"""
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
con.execute("INSERT INTO usuarios VALUES ('aluno_lab', 'senha-ficticia-123')")


def login(nome: str, senha: str) -> bool:
    # ERRADO de propósito: a entrada vira parte do comando SQL.
    consulta = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return con.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    print("Login correto fictício:", login("aluno_lab", "senha-ficticia-123"))
    print("Senha errada:", login("aluno_lab", "errada"))
    # Entrada maliciosa clássica de laboratório: fecha a aspa e comenta o resto.
    print("Tentativa de injeção (laboratório):", login("aluno_lab' --", "qualquer"))
