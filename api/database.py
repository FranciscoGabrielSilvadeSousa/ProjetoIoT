
import sqlite3

from pathlib import Path
from contextlib import closing

DB_PATH = (
    Path(__file__).resolve().parent
    / "database"
    / "sensores.db"
)


def conectar():

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row

    return conexao


def inicializar_banco():

    with closing(conectar()) as conexao:

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS leituras (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sensorId TEXT NOT NULL,
                type TEXT NOT NULL,
                value REAL NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)

        conexao.commit()


def inserir_leitura(dados):

    with closing(conectar()) as conexao:

        cursor = conexao.execute("""
            INSERT INTO leituras
            (sensorId, type, value, timestamp)
            VALUES (?, ?, ?, ?)
        """, (
            dados["sensorId"],
            dados["type"],
            dados["value"],
            dados["timestamp"]
        ))

        conexao.commit()

        return cursor.lastrowid


def consultar_leituras(limite=100):

    with closing(conectar()) as conexao:

        registros = conexao.execute("""
            SELECT *
            FROM leituras
            ORDER BY id DESC
            LIMIT ?
        """, (limite,)).fetchall()

        return [dict(registro) for registro in registros]


def consultar_ultimas():

    with closing(conectar()) as conexao:

        registros = conexao.execute("""
            SELECT *
            FROM leituras
            WHERE id IN (
                SELECT MAX(id)
                FROM leituras
                GROUP BY sensorId
            )
            ORDER BY sensorId
        """).fetchall()

        return [dict(registro) for registro in registros]
