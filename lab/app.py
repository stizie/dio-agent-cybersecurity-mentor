import hashlib
import hmac
import os
import sqlite3

ITERACOES_PBKDF2 = 600_000
TAMANHO_SALT = 16
TAMANHO_HASH = 32


def hash_senha(senha, salt=None):
    """Gera o hash PBKDF2-HMAC-SHA256 de uma senha (usar no cadastro/migração)."""
    if salt is None:
        salt = os.urandom(TAMANHO_SALT)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2, dklen=TAMANHO_HASH
    )
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${salt.hex()}${digest.hex()}"


def verificar_senha(senha, armazenada):
    """Compara a senha em texto claro com o hash salvo, em tempo constante."""
    try:
        algoritmo, iteracoes, salt_hex, digest_hex = armazenada.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(digest_hex)
        calculado = hashlib.pbkdf2_hmac(
            "sha256", senha.encode("utf-8"), salt, int(iteracoes), dklen=len(esperado)
        )
        return hmac.compare_digest(calculado, esperado)
    except (ValueError, AttributeError, TypeError):
        return False


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        # Parâmetros bindados: a entrada do usuário nunca vira parte do SQL.
        cursor.execute("SELECT password FROM usuarios WHERE username = ?", (usuario,))
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."