# LABORATÓRIO: versão corrigida (consulta parametrizada), só para estudo.
# Não usar em nenhum sistema real.
import sqlite3


def criar_banco():
    conn = sqlite3.connect("lab.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    cur.execute("DELETE FROM users")
    cur.execute("INSERT INTO users VALUES ('admin', 'senha123')")
    conn.commit()
    conn.close()


def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cur = conn.cursor()
    # Parâmetros mantêm a entrada separada da instrução SQL.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cur.execute(query, (usuario, senha))
    resultado = cur.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Login realizado com sucesso")
    else:
        print("Usuário ou senha inválidos")