import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()

    query = f"SELECT * FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)

    resultado = cursor.fetchone()
    conn.close()
    return resultado