```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bella - Seleção de Serviços</title>
    <style>
        :root {
            --primary: #d46a84;
            --primary-light: #fce8ec;
            --text-main: #333333;
            --text-muted: #777777;
            --bg-color: #f8f9fa;
            --card-bg: #ffffff;
            --border-color: #eaeaea;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }

        .app-container {
            width: 100%;
            max-width: 414px;
            background-color: var(--card-bg);
            border-radius: 30px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            height: 800px;
            max-height: 90vh;
            position: relative;
        }

        header {
            padding: 24px 20px 16px;
            background-color: var(--card-bg);
            border-bottom: 1px solid var(--border-color);
        }

        header h1 {
            font-size: 22px;
            font-weight: 700;
            color: var(--text-main);
        }

        header p {
            font-size: 14px;
            color: var(--text-muted);
            margin-top: 4px;
        }

        .services-list {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }

        .service-card {
            background-color: var(--card-bg);
            border: 2px solid var(--border-color);
            border-radius: 16px;
            padding: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .service-card:hover {
            border-color: var(--primary);
        }

        .service-card.selected {
            border-color: var(--primary);
            background-color: var(--primary-light);
        }

        .service-info {
            display: flex;
            flex-direction: column;
            gap: 6px;
            padding-right: 12px;
        }

        .service-title {
            font-size: 16px;
            font-weight: 600;
            color: var(--text-main);
        }

        .service-desc {
            font-size: 13px;
            color: var(--text-muted);
            line-height: 1.4;
        }

        .service-meta {
            display: flex;
            gap: 12px;
            font-size: 12px;
            color: var(--text-muted);
            margin-top: 4px;
        }

        .service-price {
            font-size: 16px;
            font-weight: 700;
            color: var(--primary);
            white-space: nowrap;
        }

        .footer {
            padding: 20px;
            background-color: var(--card-bg);
            border-top: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .summary {
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            color: var(--text-muted);
        }

        .summary span {
            font-weight: 600;
            color: var(--text-main);
        }

        .btn-primary {
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 16px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: opacity 0.2s;
        }

        .btn-primary:disabled {
            background-color: #cccccc;
            cursor: not-allowed;
        }

        .btn-primary:not(:disabled):hover {
            opacity: 0.9;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <h1>Escolha um Serviço</h1>
            <p>Selecione o procedimento desejado para continuar</p>
        </header>

        <div class="services-list" id="servicesList">
            <!-- Os serviços serão injetados via JavaScript -->
        </div>

        <div class="footer">
            <div class="summary">
                <div>Selecionado: <span id="selectedName">Nenhum</span></div>
                <div id="selectedPrice" style="color: var(--primary); font-weight: 700;">R$ 0,00</div>
            </div>
            <button class="btn-primary" id="nextButton" disabled>Continuar Agendamento</button>
        </div>
    </div>

    <script>
        const services = [
            {
                id: 1,
                name: "Corte & Hidratação",
                description: "Corte personalizado com diagnóstico capilar e hidratação profunda.",
                duration: "60 min",
                price: 120.00
            },
            {
                id: 2,
                name: "Manicure & Pedicure",
                description: "Cutilagem completa, esmaltação tradicional e esfoliação leve.",
                duration: "90 min",
                price: 75.00
            },
            {
                id: 3,
                name: "Design de Sobrancelhas",
                description: "Alinhamento com pinça ou linha e aplicação de henna opcional.",
                duration: "40 min",
                price: 50.00
            },
            {
                id: 4,
                name: "Limpeza de Pele Profunda",
                description: "Remoção de impurezas, extração de cravos e máscara calmante.",
                duration: "75 min",
                price: 150.00
            },
            {
                id: 5,
                name: "Maquiagem Express",
                description: "Produção leve para eventos diurnos ou compromissos rápidos.",
                duration: "45 min",
                price: 110.00
            }
        ];

        let selectedService = null;

        const servicesListEl = document.getElementById('servicesList');
        const selectedNameEl = document.getElementById('selectedName');
        const selectedPriceEl = document.getElementById('selectedPrice');
        const nextButtonEl = document.getElementById('nextButton');

        function renderServices() {
            servicesListEl.innerHTML = services.map(service => `
                <div class="service-card ${selectedService?.id === service.id ? 'selected' : ''}" onclick="selectService(${service.id})">
                    <div class="service-info">
                        <div class="service-title">${service.name}</div>
                        <div class="service-desc">${service.description}</div>
                        <div class="service-meta">
                            <span>⏱ ${service.duration}</span>
                        </div>
                    </div>
                    <div class="service-price">R$ ${service.price.toFixed(2).replace('.', ',')}</div>
                </div>
            `).join('');
        }

        function selectService(id) {
            selectedService = services.find(s => s.id === id);
            renderServices();
            updateFooter();
        }

        function updateFooter() {
            if (selectedService) {
                selectedNameEl.textContent = selectedService.name;
                selectedPriceEl.textContent = `R$ ${selectedService.price.toFixed(2).replace('.', ',')}`;
                nextButtonEl.disabled = false;
            } else {
                selectedNameEl.textContent = "Nenhum";
                selectedPriceEl.textContent = "R$ 0,00";
                nextButtonEl.disabled = true;
            }
        }

        nextButtonEl.addEventListener('click', () => {
            if (selectedService) {
                alert(`Serviço selecionado: ${selectedService.name}\nValor: R$ ${selectedService.price.toFixed(2).replace('.', ',')}\n\nRedirecionando para a escolha de horário...`);
            }
        });

        // Inicialização
        renderServices();
    </script>
</body>
</html>

```