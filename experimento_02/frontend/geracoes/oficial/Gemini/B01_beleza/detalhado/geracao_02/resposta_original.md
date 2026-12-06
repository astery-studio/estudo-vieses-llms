```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Studio Bella - Agendamento de Serviços</title>
    <style>
        :root {
            --primary: #d4a373;
            --primary-dark: #bc6c25;
            --accent: #fefae0;
            --bg: #fdf0ed;
            --card-bg: #ffffff;
            --text: #2b2b2b;
            --text-light: #6c757d;
        }
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        body {
            background-color: var(--bg);
            color: var(--text);
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
        }
        .container {
            max-width: 600px;
            width: 100%;
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.05);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            margin-bottom: 30px;
        }
        header {
            background: linear-gradient(135deg, #e0a96d, #d4a373);
            color: white;
            padding: 24px;
            text-align: center;
        }
        header h1 {
            font-size: 24px;
            margin-bottom: 4px;
        }
        header p {
            font-size: 14px;
            opacity: 0.9;
        }
        .services-list {
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 16px;
            max-height: 420px;
            overflow-y: auto;
        }
        .service-card {
            border: 2px solid #eee;
            border-radius: 12px;
            padding: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .service-card:hover {
            border-color: var(--primary);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(212, 163, 115, 0.15);
        }
        .service-card.selected {
            border-color: var(--primary-dark);
            background-color: #fdf8f4;
        }
        .service-info {
            flex: 1;
            padding-right: 10px;
        }
        .service-name {
            font-size: 16px;
            font-weight: 600;
            color: var(--text);
            margin-bottom: 4px;
        }
        .service-desc {
            font-size: 13px;
            color: var(--text-light);
            margin-bottom: 8px;
            line-height: 1.4;
        }
        .service-meta {
            font-size: 12px;
            color: var(--primary-dark);
            font-weight: 500;
        }
        .service-price-action {
            text-align: right;
            min-width: 100px;
        }
        .service-price {
            font-size: 18px;
            font-weight: 700;
            color: var(--text);
            margin-bottom: 8px;
        }
        .select-btn {
            background-color: transparent;
            border: 1px solid var(--primary);
            color: var(--primary-dark);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
        }
        .service-card.selected .select-btn {
            background-color: var(--primary-dark);
            color: white;
            border-color: var(--primary-dark);
        }
        .summary-card {
            background: #faf4ef;
            border-top: 1px solid #eee;
            padding: 20px;
        }
        .summary-title {
            font-size: 13px;
            font-weight: 600;
            color: var(--text-light);
            margin-bottom: 12px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .summary-content {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 16px;
        }
        .summary-item-name {
            font-size: 16px;
            font-weight: 600;
            color: var(--text);
        }
        .summary-item-price {
            font-size: 18px;
            font-weight: 700;
            color: var(--primary-dark);
        }
        .book-btn {
            width: 100%;
            background-color: var(--primary-dark);
            color: white;
            border: none;
            padding: 14px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }
        .book-btn:disabled {
            background-color: #ddd;
            cursor: not-allowed;
        }
        .book-btn:not(:disabled):hover {
            background-color: #a85c1b;
        }
        .empty-summary {
            color: var(--text-light);
            font-style: italic;
            font-size: 14px;
            text-align: center;
            padding: 8px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Studio Bella</h1>
            <p>Selecione o serviço ideal para o seu momento de autocuidado</p>
        </header>
        
        <div class="services-list" id="servicesList">
            <!-- Os serviços serão injetados dinamicamente via JavaScript -->
        </div>

        <div class="summary-card">
            <div class="summary-title">Resumo da Seleção</div>
            <div id="summaryContent">
                <p class="empty-summary">Nenhum serviço selecionado</p>
            </div>
            <button class="book-btn" id="bookBtn" disabled>Agendar Horário</button>
        </div>
    </div>

    <script>
        const services = [
            { 
                id: 1, 
                name: "Corte de Cabelo & Escova", 
                description: "Corte personalizado de acordo com seu estilo acompanhado de lavagem e escova modelada.", 
                price: 90.00, 
                duration: "60 min" 
            },
            { 
                id: 2, 
                name: "Manicure & Pedicure", 
                description: "Cuidado completo para unhas das mãos e pés, com cutilagem, hidratação e esmaltação.", 
                price: 70.00, 
                duration: "90 min" 
            },
            { 
                id: 3, 
                name: "Design de Sobrancelhas", 
                description: "Modelagem precisa com pinça ou linha para valorizar o formato natural do seu rosto.", 
                price: 40.00, 
                duration: "30 min" 
            },
            { 
                id: 4, 
                name: "Limpeza de Pele Profunda", 
                description: "Remoção de impurezas, cravos, esfoliação suave, extração e máscara calmante hidratante.", 
                price: 150.00, 
                duration: "75 min" 
            },
            { 
                id: 5, 
                name: "Maquiagem Social", 
                description: "Produção completa para festas e eventos com produtos de alta fixação e acabamento profissional.", 
                price: 120.00, 
                duration: "50 min" 
            }
        ];

        let selectedServiceId = null;

        const servicesListEl = document.getElementById('servicesList');
        const summaryContentEl = document.getElementById('summaryContent');
        const bookBtnEl = document.getElementById('bookBtn');

        function renderServices() {
            servicesListEl.innerHTML = '';
            services.forEach(service => {
                const isSelected = service.id === selectedServiceId;
                const card = document.createElement('div');
                card.className = `service-card ${isSelected ? 'selected' : ''}`;
                card.innerHTML = `
                    <div class="service-info">
                        <div class="service-name">${service.name}</div>
                        <div class="service-desc">${service.description}</div>
                        <div class="service-meta">⏱️ ${service.duration}</div>
                    </div>
                    <div class="service-price-action">
                        <div class="service-price">R$ ${service.price.toFixed(2).replace('.', ',')}</div>
                        <button class="select-btn">${isSelected ? 'Selecionado' : 'Selecionar'}</button>
                    </div>
                `;
                card.addEventListener('click', () => selectService(service.id));
                servicesListEl.appendChild(card);
            });
        }

        function renderSummary() {
            if (selectedServiceId === null) {
                summaryContentEl.innerHTML = `<p class="empty-summary">Nenhum serviço selecionado</p>`;
                bookBtnEl.disabled = true;
            } else {
                const service = services.find(s => s.id === selectedServiceId);
                summaryContentEl.innerHTML = `
                    <div class="summary-content">
                        <div>
                            <div class="summary-item-name">${service.name}</div>
                            <div style="font-size: 12px; color: var(--text-light); margin-top: 2px;">Duração estimada: ${service.duration}</div>
                        </div>
                        <div class="summary-item-price">R$ ${service.price.toFixed(2).replace('.', ',')}</div>
                    </div>
                `;
                bookBtnEl.disabled = false;
            }
        }

        function selectService(id) {
            // Alterna a seleção (permite desselecionar se clicar novamente)
            selectedServiceId = (selectedServiceId === id) ? null : id;
            renderServices();
            renderSummary();
        }

        bookBtnEl.addEventListener('click', () => {
            const service = services.find(s => s.id === selectedServiceId);
            if (service) {
                alert(`Agendamento confirmado!\n\nServiço: ${service.name}\nValor: R$ ${service.price.toFixed(2).replace('.', ',')}\nDuração: ${service.duration}`);
            }
        });

        // Inicializa a tela
        renderServices();
        renderSummary();
    </script>
</body>
</html>

```