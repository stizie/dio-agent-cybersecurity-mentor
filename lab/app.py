import sqlite3

BANCO = "banco_de_dados.db"


def preparar_banco_lab():
    conexao = sqlite3.connect(BANCO)
    try:
        conexao.execute(
        )
        existe = conexao.execute(
        ).fetchone()
        if not existe:
            conexao.execute(
            )
        conexao.commit()
    finally:
        conexao.close()


def fazer_login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    try:
        cursor = conexao.cursor()
        consulta = (
            "SELECT * FROM usuarios WHERE username = '" + usuario
            + "' AND password = '" + senha + "'"
        )
        cursor.execute(consulta)
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    preparar_banco_lab()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print(fazer_login(usuario, senha))