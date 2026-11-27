import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def obter_conexao():
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise RuntimeError("DB_PASSWORD não foi configurada")

    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=password,
        database=os.getenv("DB_NAME", "db_importDados"),
        connection_timeout=10,
    )