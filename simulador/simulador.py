
import random
import time
import requests

from datetime import datetime, timezone

API_URL = "http://localhost:8080/api/sensor/data"
INTERVALO = 5


def gerar_leituras():

    sensores = [
        {
            "sensorId": "T010",
            "type": "temperature",
            "value": round(random.uniform(15, 35), 2)
        },
        {
            "sensorId": "U010",
            "type": "humidity",
            "value": round(random.uniform(30, 90), 2)
        },
        {
            "sensorId": "L010",
            "type": "luminosity",
            "value": random.randint(0, 1000)
        },
        {
            "sensorId": "M010",
            "type": "motion",
            "value": random.randint(0, 1)
        }
    ]

    for sensor in sensores:
        sensor["timestamp"] = (
            datetime.now(timezone.utc)
            .isoformat(timespec="seconds")
            .replace("+00:00", "Z")
        )

    return sensores


def enviar_leitura(leitura):

    try:
        resposta = requests.post(
            API_URL,
            json=leitura,
            timeout=5
        )

        resposta.raise_for_status()

        print(
            f"[OK] {leitura['sensorId']} | "
            f"{leitura['type']} | "
            f"Valor: {leitura['value']} | "
            f"HTTP {resposta.status_code}"
        )

    except requests.exceptions.RequestException as erro:
        print(
            f"[ERRO] Falha no envio de "
            f"{leitura['sensorId']}: {erro}"
        )


def executar_simulador():

    print("Simulador IoT iniciado.")
    print("Pressione CTRL+C para encerrar.")

    try:
        while True:

            leituras = gerar_leituras()

            for leitura in leituras:
                enviar_leitura(leitura)

            time.sleep(INTERVALO)

    except KeyboardInterrupt:
        print("\nSimulador encerrado.")


if __name__ == "__main__":
    executar_simulador()
