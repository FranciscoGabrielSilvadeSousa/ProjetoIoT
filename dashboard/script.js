
const API = "/api/sensor";

const sensores = {
    temperature: {
        nome: "Temperatura",
        unidade: "°C",
        cor: "#fb923c"
    },
    humidity: {
        nome: "Umidade",
        unidade: "%",
        cor: "#60a5fa"
    },
    luminosity: {
        nome: "Luminosidade",
        unidade: "lux",
        cor: "#facc15"
    },
    motion: {
        nome: "Movimento",
        unidade: "",
        cor: "#4ade80"
    }
};

const graficos = {};

let historico = [];


function formatarValor(leitura) {

    if (leitura.type === "motion") {
        return leitura.value === 1
            ? "Detectado"
            : "Sem movimento";
    }

    return (
        leitura.value.toLocaleString("pt-BR") +
        " " +
        sensores[leitura.type].unidade
    );
}


function formatarData(timestamp) {

    return new Date(timestamp)
        .toLocaleString("pt-BR");
}


async function consultarAPI(endpoint) {

    const resposta = await fetch(
        `${API}/${endpoint}`,
        { cache: "no-store" }
    );

    if (!resposta.ok) {
        throw new Error(
            `Erro HTTP ${resposta.status}`
        );
    }

    return resposta.json();
}


function atualizarCards(leituras) {

    leituras.forEach(leitura => {

        const elemento = document.getElementById(
            leitura.type
        );

        if (elemento) {
            elemento.textContent =
                formatarValor(leitura);
        }

    });
}


function atualizarTabela() {

    const filtro = document.getElementById(
        "filtro"
    ).value;

    const tabela = document.getElementById(
        "tabela-leituras"
    );

    tabela.replaceChildren();

    const leituras = historico.filter(leitura =>
        filtro === "all" ||
        leitura.type === filtro
    );

    if (leituras.length === 0) {

        const linha = tabela.insertRow();
        const celula = linha.insertCell();

        celula.colSpan = 5;
        celula.textContent = "Nenhuma leitura encontrada.";

        return;
    }

    leituras.forEach(leitura => {

        const linha = tabela.insertRow();

        const valores = [
            leitura.id,
            leitura.sensorId,
            sensores[leitura.type].nome,
            formatarValor(leitura),
            formatarData(leitura.timestamp)
        ];

        valores.forEach(valor => {
            linha.insertCell().textContent = valor;
        });

    });
}


function inicializarGraficos() {

    Chart.defaults.color = "#cbd5e1";
    Chart.defaults.borderColor = "#334155";

    Object.entries(sensores).forEach(
        ([tipo, sensor]) => {

            const canvas = document.getElementById(
                `grafico-${tipo}`
            );

            graficos[tipo] = new Chart(canvas, {

                type: "line",

                data: {
                    labels: [],
                    datasets: [{
                        label: sensor.nome,
                        data: [],
                        borderColor: sensor.cor,
                        backgroundColor: sensor.cor,
                        tension: tipo === "motion" ? 0 : 0.2,
                        stepped: tipo === "motion",
                        pointRadius: 2
                    }]
                },

                options: {
                    responsive: true,
                    animation: false,

                    scales: {
                        y: tipo === "motion"
                            ? {
                                min: 0,
                                max: 1,
                                ticks: { stepSize: 1 }
                            }
                            : {}
                    },

                    plugins: {
                        legend: {
                            display: false
                        }
                    }
                }
            });

        }
    );
}


function atualizarGraficos() {

    Object.keys(sensores).forEach(tipo => {

        const grafico = graficos[tipo];

        if (!grafico) return;

        const leituras = historico
            .filter(leitura => leitura.type === tipo)
            .slice(0, 30)
            .reverse();

        grafico.data.labels = leituras.map(
            leitura => new Date(leitura.timestamp)
                .toLocaleTimeString("pt-BR")
        );

        grafico.data.datasets[0].data = leituras.map(
            leitura => leitura.value
        );

        grafico.update();

    });
}


async function atualizarDashboard() {

    const status = document.getElementById(
        "status"
    );

    try {

        const [leituras, ultimas] = await Promise.all([
            consultarAPI("data?limit=200"),
            consultarAPI("latest")
        ]);

        historico = leituras;

        atualizarCards(ultimas);
        atualizarTabela();
        atualizarGraficos();

        status.textContent = "API Online";
        status.className = "online";

        document.getElementById(
            "ultima-atualizacao"
        ).textContent =
            "Última atualização: " +
            new Date().toLocaleString("pt-BR");

    } catch (erro) {

        status.textContent = "Falha na comunicação";
        status.className = "offline";

        console.error(erro);

    } finally {

        setTimeout(atualizarDashboard, 5000);

    }
}


document.getElementById("filtro")
    .addEventListener("change", atualizarTabela);

if (typeof Chart !== "undefined") {

    inicializarGraficos();

} else {

    document.querySelectorAll(".graficos canvas")
        .forEach(canvas => {
            canvas.replaceWith(
                document.createTextNode(
                    "Biblioteca de gráficos indisponível."
                )
            );
        });

}

atualizarDashboard();
