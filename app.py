import sqlite3

def conectar():
    conexao = sqlite3.connect("usuarios.db")
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            senha TEXT NOT NULL
        )
    """)
    conexao.execute("""
        INSERT OR IGNORE INTO usuarios (id, usuario, senha)
        VALUES (1, 'admin', 'senha123')
    """)
    conexao.commit()
    return conexao

def login(usuario, senha):
    conexao = conectar()

    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = conexao.execute(consulta, (usuario, senha)).fetchone()
    conexao.close()

    return resultado is not None

if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos.")
