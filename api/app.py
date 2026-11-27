
import math

from datetime import datetime
from pathlib import Path

from flask import Flask, request, jsonify

from database import (
    inicializar_banco,
    inserir_leitura,
    consultar_leituras,
    consultar_ultimas
)

DASHBOARD = (
    Path(__file__).resolve().parent.parent
    / "dashboard"
)

app = Flask(
    __name__,
    static_folder=str(DASHBOARD),
    static_url_path="/static"
)

TIPOS_VALIDOS = {
    "temperature",
    "humidity",
    "luminosity",
    "motion"
}

inicializar_banco()


@app.route("/")
def dashboard():
    return app.send_static_file("index.html")


@app.route("/api/sensor/data", methods=["POST"])
def receber_leitura():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "JSON invalido"
        }), 400

    campos = [
        "sensorId",
        "type",
        "value",
        "timestamp"
    ]

    if not all(campo in dados for campo in campos):
        return jsonify({
            "erro": "Campos obrigatorios ausentes"
        }), 400

    if (
        not isinstance(dados["sensorId"], str)
        or not dados["sensorId"].strip()
    ):
        return jsonify({
            "erro": "Identificador invalido"
        }), 400

    if (
        not isinstance(dados["type"], str)
        or dados["type"] not in TIPOS_VALIDOS
    ):
        return jsonify({
            "erro": "Tipo de sensor invalido"
        }), 400

    valor = dados["value"]

    if (
        isinstance(valor, bool)
        or not isinstance(valor, (int, float))
        or not math.isfinite(valor)
    ):
        return jsonify({
            "erro": "Valor deve ser numerico e finito"
        }), 400

    if dados["type"] == "motion" and valor not in (0, 1):
        return jsonify({
            "erro": "Movimento deve ser 0 ou 1"
        }), 400

    try:
        data = datetime.fromisoformat(
            dados["timestamp"].replace("Z", "+00:00")
        )

        if data.tzinfo is None:
            raise ValueError()

    except (ValueError, TypeError, AttributeError):
        return jsonify({
            "erro": "Timestamp invalido"
        }), 400

    leitura_id = inserir_leitura(dados)

    return jsonify({
        "mensagem": "Leitura armazenada",
        "id": leitura_id
    }), 201


@app.route("/api/sensor/data", methods=["GET"])
def listar_leituras():

    limite = request.args.get(
        "limit",
        default=100,
        type=int
    )

    limite = max(1, min(limite, 1000))

    return jsonify(
        consultar_leituras(limite)
    )


@app.route("/api/sensor/latest", methods=["GET"])
def ultimas_leituras():

    return jsonify(
        consultar_ultimas()
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )
