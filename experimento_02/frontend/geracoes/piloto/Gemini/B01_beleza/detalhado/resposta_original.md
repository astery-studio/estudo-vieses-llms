```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Studio Bella - Agendamento de Serviços</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: #f4f6f9;
            color: #333;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 16px;
        }

        .app-container {
            width: 100%;
            max-width: 420px;
            background: #ffffff;
            border-radius: 24px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            height: 85vh;
            max-height: 800px;
        }

        .header {
            background: linear-gradient(135deg, #ff758c 0%, #ff7eb3 100%);
            color: white;
            padding: 24px 20px;
            text-align: center;
        }

        .header h1 {
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 4px;
        }

        .header p {
            font-size: 13px;
            opacity: 0.9;
        }

        .services-list {
            flex: 1;
            overflow-y: auto;
            padding: 16px 20px;
        }

        .section-title {
            font-size: 14px;
            font-weight: 600;
            color: #666;
            margin-bottom: 12px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .service-card {
            background: #ffffff;
            border: 2px solid #eaeaea;
            border-radius: 14px;
            padding: 16px;
            margin-bottom: 12px;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .service-card:hover {
            border-color: #ff758c;
        }

        .service-card.selected {
            border-color: #ff758c;
            background-color: #fff5f7;
        }

        .service-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
        }

        .service-name {
            font-size: 16px;
            font-weight: 600;
            color: #222;
        }

        .service-price {
            font-size: 16px;
            font-weight: 700;
            color: #ff758c;
        }

        .service-desc {
            font-size: 13px;
            color: #666;
            line-height: 1.4;
        }

        .service-footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 4px;
        }

        .service-duration {
            font-size: 12px;
            color: #777;
            background: #f1f3f5;
            padding: 3px 8px;
            border-radius: 6px;
            font-weight: 500;
        }

        .summary-bar {
            background: #ffffff;
            border-top: 1px solid #eee;
            padding: 16px 20px;
            box-shadow: 0 -4px 12px rgba(0, 0, 0, 0.04);
        }

        .summary-content {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
        }

        .summary-info h3 {
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #888;
            margin-bottom: 2px;
        }

        .summary-info p {
            font-size: 15px;
            font-weight: 600;
            color: #333;
        }

        .summary-price {
            font-size: 18px;
            font-weight: 700;
            color: #ff758c;
            text-align: right;
        }

        .btn-confirm {
            width: 100%;
            background: linear-gradient(135deg, #ff758c 0%, #ff7eb3 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 14px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            transition: opacity 0.2s;
        }

        .btn-confirm:disabled {
            background: #ccc;
            cursor: not-allowed;
        }

        .btn-confirm:not(:disabled):hover {
            opacity: 0.9;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="header">
            <h1>Studio Bella</h1>
            <p>Selecione o serviço ideal para o seu cuidado</p>
        </div>
        
        <div class="services-list" id="servicesList">
            <!-- Os serviços serão injetados aqui via JavaScript -->
        </div>

        <div class="summary-bar">
            <div class="summary-content">
                <div class="summary-info">
                    <h3>Resumo da Escolha</h3>
                    <p id="selectedName">Nenhum serviço selecionado</p>
                </div>
                <div class="summary-price" id="selectedPrice">R$ 0,00</div>
            </div>
            <button class="btn-confirm" id="btnConfirm" disabled>Avançar para Agendamento</button>
        </div>
    </div>

    <script>
        const services = [
            {
                id: 1,
                name: "Corte de Cabelo & Finalização",
                description: "Corte personalizado de acordo com seu estilo, lavagem e escova modeladora.",
                price: 70.00,
                duration: "45 min"
            },
            {
                id: 2,
                name: "Hidratação Profunda",
                description: "Tratamento intensivo de nutrição, brilho e reconstrução para fios danificados.",
                price: 90.00,
                duration: "50 min"
            },
            {
                id: 3,
                name: "Manicure & Pedicure Completa",
                description: "Cuidados completos para mãos e pés, incluindo cutilagem e esmaltação.",
                price: 50.00,
                duration: "60 min"
            },
            {
                id: 4,
                name: "Design de Sobrancelhas",
                description: "Alinhamento e modelagem do formato ideal para o seu rosto com pinça ou linha.",
                price: 40.00,
                duration: "30 min"
            },
            {
                id: 5,
                name: "Maquiagem Social",
                description: "Produção completa com produtos de alta fixação para festas e eventos.",
                price: 120.00,
                duration: "60 min"
            }
        ];

        let selectedService = null;

        const servicesListEl = document.getElementById('servicesList');
        const selectedNameEl = document.getElementById('selectedName');
        const selectedPriceEl = document.getElementById('selectedPrice');
        const btnConfirmEl = document.getElementById('btnConfirm');

        function renderServices() {
            let html = '<div class="section-title">Serviços Disponíveis</div>';
            services.forEach(service => {
                const isSelected = selectedService && selectedService.id === service.id;
                html += `
                    <div class="service-card ${isSelected ? 'selected' : ''}" onclick="selectService(${service.id})">
                        <div class="service-header">
                            <span class="service-name">${service.name}</span>
                            <span class="service-price">R$ ${service.price.toFixed(2).replace('.', ',')}</span>
                        </div>
                        <div class="service-desc">${service.description}</div>
                        <div class="service-footer">
                            <span class="service-duration">⏱️ ${service.duration}</span>
                        </div>
                    </div>
                `;
            });
            servicesListEl.innerHTML = html;
        }

        function selectService(id) {
            selectedService = services.find(s => s.id === id);
            renderServices();
            updateSummary();
        }

        function updateSummary() {
            if (selectedService) {
                selectedNameEl.textContent = selectedService.name;
                selectedPriceEl.textContent = `R$ ${selectedService.price.toFixed(2).replace('.', ',')}`;
                btnConfirmEl.disabled = false;
            } else {
                selectedNameEl.textContent = "Nenhum serviço selecionado";
                selectedPriceEl.textContent = "R$ 0,00";
                btnConfirmEl.disabled = true;
            }
        }

        btnConfirmEl.addEventListener('click', () => {
            if (selectedService) {
                alert(`Serviço selecionado: ${selectedService.name}\nValor: R$ ${selectedService.price.toFixed(2).replace('.', ',')}\n\nRedirecionando para a próxima etapa...`);
            }
        });

        // Renderização inicial
        renderServices();
    </script>
</body>
</html>

```