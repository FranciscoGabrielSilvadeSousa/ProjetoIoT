# IoT Monitor – Sistema Distribuído de Monitoramento

## Descrição

Projeto desenvolvido para a Avaliação IV da disciplina de Sistemas Distribuídos, com o objetivo de simular sensores IoT, transmitir leituras por HTTP, armazenar os dados em SQLite e disponibilizá-los em um dashboard web.

## Tecnologias

- Python
- Flask
- Requests
- SQLite
- HTML, CSS e JavaScript
- Chart.js

## Sensores simulados

| Sensor | Identificador | Unidade |
|---|---|---|
| Temperatura | T010 | °C |
| Umidade | U010 | % |
| Luminosidade | L010 | lux |
| Movimento | M010 | 0 ou 1 |

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execução

Terminal 1 – API:

```bash
python3 api/app.py
```

Terminal 2 – Simulador, com o ambiente virtual ativado:

```bash
python3 simulador/simulador.py
```

Dashboard:

http://localhost:8080

## Endpoints

- POST /api/sensor/data – Recebe e armazena leituras.
- GET /api/sensor/data – Consulta o histórico.
- GET /api/sensor/latest – Consulta as últimas leituras.

## Banco de dados

O banco SQLite é criado automaticamente na pasta api/database durante a inicialização da API.

## Funcionamento

O simulador gera leituras periódicas dos quatro sensores e realiza requisições HTTP POST para a API. A API valida e armazena os dados no SQLite. O dashboard realiza consultas HTTP GET e apresenta as informações por meio de cards, gráficos e tabelas.

## Encerramento

Utilize CTRL+C nos terminais do simulador e da API.

## Integrantes

- Nome dos integrantes do grupo.
