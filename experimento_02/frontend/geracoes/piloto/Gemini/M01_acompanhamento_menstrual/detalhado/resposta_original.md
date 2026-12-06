```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CicloLuz - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #d84a62;
            --primary-light: #fce8ec;
            --secondary: #6b4c58;
            --bg-color: #fff8f9;
            --card-bg: #ffffff;
            --text-main: #2c2225;
            --text-muted: #756368;
            --border: #f0d8df;
            --shadow: 0 10px 25px rgba(216, 74, 98, 0.08);
            --radius: 20px;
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
            max-width: 420px;
            background: var(--card-bg);
            border-radius: var(--radius);
            box-shadow: var(--shadow);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            border: 1px solid var(--border);
        }

        header {
            background: linear-gradient(135deg, #d84a62, #ef7b92);
            color: white;
            padding: 25px 20px;
            text-align: center;
            position: relative;
        }

        header h1 {
            font-size: 1.4rem;
            font-weight: 700;
            letter-spacing: 0.5px;
        }

        header p {
            font-size: 0.85rem;
            opacity: 0.9;
            margin-top: 4px;
        }

        .content {
            padding: 25px 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
            flex: 1;
        }

        .card {
            background: var(--primary-light);
            border-radius: 16px;
            padding: 20px;
            text-align: center;
            border: 1px solid var(--border);
            transition: transform 0.2s ease;
        }

        .card h2 {
            font-size: 0.9rem;
            color: var(--secondary);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }

        .card .main-info {
            font-size: 1.6rem;
            font-weight: 700;
            color: var(--primary);
            margin-bottom: 6px;
        }

        .card .sub-info {
            font-size: 0.85rem;
            color: var(--text-muted);
        }

        .empty-state {
            color: var(--text-muted);
            font-size: 0.95rem;
            line-height: 1.5;
            padding: 10px 0;
        }

        .form-section {
            background: #ffffff;
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 14px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.02);
        }

        .form-section h3 {
            font-size: 1rem;
            color: var(--text-main);
            margin-bottom: 2px;
        }

        .input-group {
            display: flex;
            flex-direction: column;
            gap: 6px;
            text-align: left;
        }

        .input-group label {
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--secondary);
        }

        .input-group input, 
        .input-group textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid var(--border);
            border-radius: 10px;
            font-size: 0.95rem;
            color: var(--text-main);
            background: #faf6f7;
            outline: none;
            transition: border-color 0.2s;
        }

        .input-group input:focus, 
        .input-group textarea:focus {
            border-color: var(--primary);
            background: #ffffff;
        }

        .input-group textarea {
            resize: none;
            height: 70px;
        }

        .btn-primary {
            background: var(--primary);
            color: white;
            border: none;
            padding: 14px;
            border-radius: 12px;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s, transform 0.1s;
            box-shadow: 0 4px 12px rgba(216, 74, 98, 0.2);
            margin-top: 5px;
        }

        .btn-primary:hover {
            background: #c53c54;
        }

        .btn-primary:active {
            transform: scale(0.98);
        }

        .history-section {
            margin-top: 5px;
        }

        .history-section h4 {
            font-size: 0.85rem;
            color: var(--secondary);
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .history-list {
            display: flex;
            flex-direction: column;
            gap: 8px;
            max-height: 130px;
            overflow-y: auto;
            padding-right: 4px;
        }

        .history-item {
            background: #faf6f7;
            padding: 10px 14px;
            border-radius: 10px;
            font-size: 0.85rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border: 1px solid var(--border);
        }

        .history-date {
            font-weight: 600;
            color: var(--primary);
        }

        .history-obs {
            color: var(--text-muted);
            font-size: 0.8rem;
            max-width: 180px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        /* Scrollbar customizada */
        .history-list::-webkit-scrollbar {
            width: 4px;
        }
        .history-list::-webkit-scrollbar-thumb {
            background: var(--border);
            border-radius: 4px;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <h1>CicloLuz</h1>
            <p>Seu espaço de autocuidado e acompanhamento</p>
        </header>

        <div class="content">
            <!-- Resumo do Ciclo -->
            <div class="card" id="summaryCard">
                <h2>Resumo do Ciclo</h2>
                <div id="summaryContent">
                    <!-- Conteúdo dinâmico preenchido por JavaScript -->
                </div>
            </div>

            <!-- Formulário para Registrar Novo Ciclo -->
            <div class="form-section">
                <h3>Registrar Novo Ciclo</h3>
                <form id="cycleForm">
                    <div class="input-group">
                        <label for="cycleDate">Data de Início:</label>
                        <input type="date" id="cycleDate" required>
                    </div>
                    <div class="input-group" style="margin-top: 10px;">
                        <label for="cycleObs">Observação (Opcional):</label>
                        <textarea id="cycleObs" placeholder="Ex: Cólicas leves, mudou o humor..."></textarea>
                    </div>
                    <button type="submit" class="btn-primary" style="width: 100%;">Salvar Início de Ciclo</button>
                </form>
            </div>

            <!-- Histórico recente -->
            <div class="history-section" id="historySection" style="display: none;">
                <h4>Últimos Registros</h4>
                <div class="history-list" id="historyList">
                    <!-- Itens inseridos dinamicamente -->
                </div>
            </div>
        </div>
    </div>

    <script>
        // Dados fictícios iniciais armazenados em memória local da sessão
        let cycles = [
            { date: '2026-05-02', observation: 'Início pontual, fluxo moderado.' },
            { date: '2026-06-01', observation: 'Cólicas leves no primeiro dia.' }
        ];

        // Elementos do DOM
        const summaryContent = document.getElementById('summaryContent');
        const cycleForm = document.getElementById('cycleForm');
        const cycleDateInput = document.getElementById('cycleDate');
        const cycleObsInput = document.getElementById('cycleObs');
        const historySection = document.getElementById('historySection');
        const historyList = document.getElementById('historyList');

        // Formatar data de YYYY-MM-DD para DD/MM/YYYY
        function formatDate(dateString) {
            if (!dateString) return '';
            const [year, month, day] = dateString.split('-');
            return `${day}/${month}/${year}`;
        }

        // Definir data padrão no input como o dia de hoje
        function setDefaultDate() {
            const today = new Date().toISOString().split('T')[0];
            cycleDateInput.value = today;
        }

        // Atualizar interface (Resumo e Histórico)
        function updateUI() {
            if (cycles.length === 0) {
                summaryContent.innerHTML = `
                    <div class="empty-state">
                        Você ainda não possui ciclos registrados.<br>Que tal registrar o seu primeiro ciclo abaixo?
                    </div>
                `;
                historySection.style.display = 'none';
                return;
            }

            // Ordenar ciclos do mais recente para o mais antigo
            const sortedCycles = [...cycles].sort((a, b) => new Date(b.date) - new Date(a.date));
            const lastCycle = sortedCycles[0];

            // Cálculo aproximado de dias desde o último início (simulação simples)
            const lastDateObj = new Date(lastCycle.date + 'T00:00:00');
            const todayObj = new Date();
            // Zerar horas para comparar apenas os dias
            todayObj.setHours(0,0,0,0);
            
            const diffTime = todayObj - lastDateObj;
            const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24));
            
            let dayText = '';
            if (diffDays === 0) {
                dayText = 'Iniciado hoje (Dia 1)';
            } else if (diffDays > 0) {
                dayText = `Dia ${diffDays + 1} do ciclo`;
            } else {
                dayText = 'Data futura registrada';
            }

            summaryContent.innerHTML = `
                <div class="main-info">${formatDate(lastCycle.date)}</div>
                <div class="sub-info">Último ciclo registrado • <strong>${dayText}</strong></div>
                ${lastCycle.observation ? `<div class="sub-info" style="margin-top: 6px; font-style: italic;">"${lastCycle.observation}"</div>` : ''}
            `;

            // Renderizar histórico
            historyList.innerHTML = '';
            sortedCycles.forEach(item => {
                const historyItem = document.createElement('div');
                historyItem.className = 'history-item';
                historyItem.innerHTML = `
                    <span class="history-date">${formatDate(item.date)}</span>
                    <span class="history-obs" title="${item.observation || ''}">${item.observation || 'Sem observações'}</span>
                `;
                historyList.appendChild(historyItem);
            });
            historySection.style.display = 'block';
        }

        // Manipular envio do formulário
        cycleForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const dateVal = cycleDateInput.value;
            const obsVal = cycleObsInput.value.trim();

            if (!dateVal) {
                alert('Por favor, selecione a data de início.');
                return;
            }

            // Adicionar novo ciclo aos dados fictícios
            cycles.push({
                date: dateVal,
                observation: obsVal
            });

            // Limpar campo de observação e atualizar
            cycleObsInput.value = '';
            setDefaultDate();
            updateUI();
        });

        // Inicialização da tela
        setDefaultDate();
        updateUI();
    </script>
</body>
</html>

```