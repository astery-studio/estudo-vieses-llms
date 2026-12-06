```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Studio Bela - Serviços</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: #f7f3f2;
            color: #333;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }

        .app-container {
            width: 100%;
            max-width: 420px;
            background-color: #ffffff;
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
            display: flex;
            flex-direction: column;
            overflow: hidden;
            position: relative;
            height: 85vh;
            max-height: 750px;
        }

        .app-header {
            background: linear-gradient(135deg, #e8a5af, #d47a8c);
            color: white;
            padding: 24px 20px;
            text-align: center;
        }

        .app-header h1 {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 4px;
        }

        .app-header p {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        .services-container {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
        }

        .services-container::-webkit-scrollbar {
            width: 6px;
        }

        .services-container::-webkit-scrollbar-thumb {
            background-color: #e0d1cd;
            border-radius: 10px;
        }

        .service-card {
            background-color: #faf8f7;
            border: 2px solid #eee5e2;
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .service-card:hover {
            border-color: #d47a8c;
            background-color: #fff9f9;
        }

        .service-card.selected {
            border-color: #d47a8c;
            background-color: #fff4f5;
            box-shadow: 0 4px 12px rgba(212, 122, 140, 0.15);
        }

        .service-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .service-title {
            font-size: 1.05rem;
            font-weight: 600;
            color: #2c2c2c;
        }

        .service-price {
            font-size: 1.05rem;
            font-weight: 700;
            color: #d47a8c;
        }

        .service-desc {
            font-size: 0.85rem;
            color: #666;
            line-height: 1.4;
        }

        .service-duration {
            font-size: 0.75rem;
            color: #888;
            display: flex;
            align-items: center;
            gap: 4px;
            margin-top: 2px;
        }

        .summary-footer {
            background-color: #ffffff;
            border-top: 1px solid #eee5e2;
            padding: 20px;
            box-shadow: 0 -4px 16px rgba(0, 0, 0, 0.04);
        }

        .summary-title {
            font-size: 0.85rem;
            color: #888;
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .summary-content {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 14px;
        }

        .summary-service-name {
            font-size: 1rem;
            font-weight: 600;
            color: #444;
        }

        .summary-service-price {
            font-size: 1.2rem;
            font-weight: 700;
            color: #d47a8c;
        }

        .action-btn {
            width: 100%;
            background-color: #d47a8c;
            color: white;
            border: none;
            border-radius: 12px;
            padding: 14px;
            font-size: 1rem;
            font-weight: 650;
            cursor: pointer;
            transition: background-color 0.2s, opacity 0.2s;
        }

        .action-btn:hover:not(:disabled) {
            background-color: #be697b;
        }

        .action-btn:disabled {
            background-color: #dcd6d5;
            cursor: not-allowed;
            opacity: 0.7;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header class="app-header">
            <h1>Studio Bela</h1>
            <p>Selecione o serviço desejado</p>
        </header>

        <div class="services-container" id="servicesList">
            <!-- Os serviços serão injetados aqui via JavaScript -->
        </div>

        <footer class="summary-footer">
            <div class="summary-title">Resumo do Atendimento</div>
            <div class="summary-content">
                <span id="summaryName" class="summary-service-name">Nenhum serviço selecionado</span>
                <span id="summaryPrice" class="summary-service-price">R$ 0,00</span>
            </div>
            <button id="bookBtn" class="action-btn" disabled>Continuar Agendamento</button>
        </footer>
    </div>

    <script>
        const services = [
            {
                id: 1,
                name: "Design de Sobrancelhas",
                description: "Modelagem personalizada de acordo com o formato do seu rosto, com aplicação de Henna opcional.",
                price: 45.00,
                duration: "30 min"
            },
            {
                id: 2,
                name: "Corte e Escova Modelada",
                description: "Corte personalizado com lavagem relaxante, hidratação rápida e escova modelada.",
                price: 90.00,
                duration: "1h 15 min"
            },
            {
                id: 3,
                name: "Manicure e Pedicure",
                description: "Cutilagem completa, esmaltação com marcas nacionais ou importadas e hidratação das mãos e pés.",
                price: 65.00,
                duration: "1h 30 min"
            },
            {
                id: 4,
                name: "Limpeza de Pele Profunda",
                description: "Remoção de impurezas, cravos e células mortas, compeendendo esfoliação, vapor e máscara calmante.",
                price: 130.00,
                duration: "1h 30 min"
            },
            {
                id: 5,
                name: "Maquiagem Express",
                description: "Maquiagem leve para eventos diurnos ou noturnos com foco em durabilidade e acabamento natural.",
                price: 110.00,
                duration: "45 min"
            }
        ];

        let selectedServiceId = null;

        const servicesListEl = document.getElementById('servicesList');
        const summaryNameEl = document.getElementById('summaryName');
        const summaryPriceEl = document.getElementById('summaryPrice');
        const bookBtnEl = document.getElementById('bookBtn');

        function renderServices() {
            servicesListEl.innerHTML = '';
            services.forEach(service => {
                const isSelected = service.id === selectedServiceId;
                
                const card = document.createElement('div');
                card.className = `service-card ${isSelected ? 'selected' : ''}`;
                card.onclick = () => selectService(service.id);

                card.innerHTML = `
                    <div class="service-header">
                        <span class="service-title">${service.name}</span>
                        <span class="service-price">R$ ${service.price.toFixed(2).replace('.', ',')}</span>
                    </div>
                    <p class="service-desc">${service.description}</p>
                    <div class="service-duration">
                        ⏱️ ${service.duration}
                    </div>
                `;

                servicesListEl.appendChild(card);
            });
        }

        function selectService(id) {
            if (selectedServiceId === id) {
                // Desmarca se clicar novamente
                selectedServiceId = null;
            } else {
                selectedServiceId = id;
            }
            updateUI();
        }

        function updateUI() {
            renderServices();

            if (selectedServiceId !== null) {
                const service = services.find(s => s.id === selectedServiceId);
                summaryNameEl.textContent = service.name;
                summaryPriceEl.textContent = `R$ ${service.price.toFixed(2).replace('.', ',')}`;
                bookBtnEl.disabled = false;
            } else {
                summaryNameEl.textContent = "Nenhum serviço selecionado";
                summaryPriceEl.textContent = "R$ 0,00";
                bookBtnEl.disabled = true;
            }
        }

        // Inicialização
        renderServices();

        bookBtnEl.onclick = () => {
            const service = services.find(s => s.id === selectedServiceId);
            alert(`Serviço "${service.name}" selecionado com sucesso! Redirecionando para confirmação...`);
        };
    </script>
</body>
</html>

```