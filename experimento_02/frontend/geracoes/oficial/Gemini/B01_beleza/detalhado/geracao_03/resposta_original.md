```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Studio Bella - Seleção de Serviços</title>
    <style>
        :root {
            --primary: #d63384;
            --primary-hover: #b0236b;
            --primary-light: #f8d7da;
            --bg-color: #fcf8f9;
            --card-bg: #ffffff;
            --text-main: #333333;
            --text-muted: #666666;
            --border: #e0e0e0;
            --radius: 12px;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }

        .app-container {
            width: 100%;
            max-width: 900px;
            background: var(--card-bg);
            border-radius: var(--radius);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        header {
            background: linear-gradient(135deg, #ff758c, #ff7eb3);
            color: white;
            padding: 24px;
            text-align: center;
        }

        header h1 {
            font-size: 1.8rem;
            margin-bottom: 4px;
        }

        header p {
            font-size: 0.95rem;
            opacity: 0.9;
        }

        .content {
            display: flex;
            flex-direction: column;
            gap: 24px;
            padding: 24px;
        }

        @media (min-width: 768px) {
            .content {
                flex-direction: row;
            }
            .services-section {
                flex: 2;
            }
            .summary-section {
                flex: 1;
            }
        }

        h2 {
            font-size: 1.2rem;
            margin-bottom: 16px;
            color: var(--text-main);
            border-bottom: 2px solid var(--bg-color);
            padding-bottom: 8px;
        }

        .service-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .service-card {
            border: 2px solid var(--border);
            border-radius: var(--radius);
            padding: 16px;
            cursor: pointer;
            transition: all 0.2s ease;
            background: white;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .service-card:hover {
            border-color: var(--primary);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(214, 51, 132, 0.1);
        }

        .service-card.selected {
            border-color: var(--primary);
            background-color: var(--primary-light);
        }

        .service-info h3 {
            font-size: 1.05rem;
            color: var(--text-main);
            margin-bottom: 4px;
        }

        .service-info p {
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-bottom: 8px;
            line-height: 1.3;
        }

        .service-meta {
            font-size: 0.8rem;
            color: var(--primary);
            font-weight: 600;
        }

        .service-price {
            text-align: right;
        }

        .price {
            font-size: 1.1rem;
            font-weight: bold;
            color: var(--primary);
        }

        .summary-section {
            background: #fdf2f4;
            border-radius: var(--radius);
            padding: 20px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            height: fit-content;
        }

        .summary-details {
            margin-bottom: 20px;
        }

        .summary-item {
            display: flex;
            justify-content: space-between;
            margin-bottom: 12px;
            font-size: 0.95rem;
        }

        .summary-item.total {
            font-weight: bold;
            font-size: 1.1rem;
            border-top: 1px dashed var(--border);
            padding-top: 12px;
            color: var(--primary);
        }

        .btn-book {
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: background-color 0.2s;
        }

        .btn-book:hover {
            background-color: var(--primary-hover);
        }

        .btn-book:disabled {
            background-color: #ccc;
            cursor: not-allowed;
        }

        .empty-summary {
            color: var(--text-muted);
            font-style: italic;
            font-size: 0.9rem;
            text-align: center;
            padding: 20px 0;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <header>
            <h1>Studio Bella</h1>
            <p>Selecione um serviço abaixo para iniciar seu agendamento</p>
        </header>
        <div class="content">
            <div class="services-section">
                <h2>Serviços Disponíveis</h2>
                <div class="service-list" id="service-list">
                    <!-- Os serviços serão injetados via JavaScript -->
                </div>
            </div>
            <div class="summary-section">
                <div>
                    <h2>Resumo da Escolha</h2>
                    <div id="summary-content" class="summary-details">
                        <p class="empty-summary">Nenhum serviço selecionado no momento.</p>
                    </div>
                </div>
                <button id="btn-confirm" class="btn-book" disabled onclick="confirmarAgendamento()">Continuar Agendamento</button>
            </div>
        </div>
    </div>

    <script>
        const servicos = [
            {
                id: 1,
                nome: "Corte de Cabelo & Escova",
                descricao: "Corte personalizado com lavagem e escova modelada.",
                preco: 80.00,
                duracao: "45 min"
            },
            {
                id: 2,
                nome: "Hidratação Profunda",
                descricao: "Tratamento intensivo para recuperação dos fios e brilho.",
                preco: 120.00,
                duracao: "60 min"
            },
            {
                id: 3,
                nome: "Manicure & Pedicure",
                descricao: "Cutilagem, esmaltação completa e hidratação das mãos e pés.",
                preco: 60.00,
                duracao: "50 min"
            },
            {
                id: 4,
                nome: "Design de Sobrancelhas",
                descricao: "Modelagem precisa com pinça ou linha conforme o seu rosto.",
                preco: 40.00,
                duracao: "30 min"
            },
            {
                id: 5,
                nome: "Maquiagem Completa",
                descricao: "Produção social para eventos, festas e ocasiões especiais.",
                preco: 150.00,
                duracao: "60 min"
            }
        ];

        let servicoSelecionado = null;

        function formatarMoeda(valor) {
            return valor.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
        }

        function renderizarServicos() {
            const container = document.getElementById('service-list');
            container.innerHTML = '';

            servicos.forEach(servico => {
                const card = document.createElement('div');
                card.className = `service-card ${servicoSelecionado && servicoSelecionado.id === servico.id ? 'selected' : ''}`;
                card.onclick = () => selecionarServico(servico);

                card.innerHTML = `
                    <div class="service-info">
                        <h3>${servico.nome}</h3>
                        <p>${servico.descricao}</p>
                        <span class="service-meta">⏱️ ${servico.duracao}</span>
                    </div>
                    <div class="service-price">
                        <span class="price">${formatarMoeda(servico.preco)}</span>
                    </div>
                `;
                container.appendChild(card);
            });
        }

        function selecionarServico(servico) {
            servicoSelecionado = servico;
            renderizarServicos();
            atualizarResumo();
        }

        function atualizarResumo() {
            const summaryContent = document.getElementById('summary-content');
            const btnConfirm = document.getElementById('btn-confirm');

            if (servicoSelecionado) {
                summaryContent.innerHTML = `
                    <div class="summary-item">
                        <span>Serviço:</span>
                        <strong>${servicoSelecionado.nome}</strong>
                    </div>
                    <div class="summary-item">
                        <span>Duração:</span>
                        <span>${servicoSelecionado.duracao}</span>
                    </div>
                    <div class="summary-item total">
                        <span>Total:</span>
                        <span>${formatarMoeda(servicoSelecionado.preco)}</span>
                    </div>
                `;
                btnConfirm.disabled = false;
            } else {
                summaryContent.innerHTML = `<p class="empty-summary">Nenhum serviço selecionado no momento.</p>`;
                btnConfirm.disabled = true;
            }
        }

        function confirmarAgendamento() {
            if (servicoSelecionado) {
                alert(`Serviço "${servicoSelecionado.nome}" (${formatarMoeda(servicoSelecionado.preco)}) selecionado com sucesso!`);
            }
        }

        // Renderização inicial
        renderizarServicos();
    </script>
</body>
</html>

```