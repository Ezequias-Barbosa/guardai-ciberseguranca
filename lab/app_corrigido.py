"""Laboratório GuardAI — login CORRIGIDO com consulta parametrizada.

Os placeholders (?) fazem o banco tratar nome/senha como dados, nunca como
comando. É a mesma correção que o GuardAI deve recomendar na análise.
"""
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
con.execute("INSERT INTO usuarios VALUES ('aluno_lab', 'senha-ficticia-123')")


def login(nome: str, senha: str) -> bool:
    consulta = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    return con.execute(consulta, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    print("Login correto fictício:", login("aluno_lab", "senha-ficticia-123"))
    print("Senha errada:", login("aluno_lab", "errada"))
    print("Tentativa de injeção (laboratório):", login("aluno_lab' --", "qualquer"))
