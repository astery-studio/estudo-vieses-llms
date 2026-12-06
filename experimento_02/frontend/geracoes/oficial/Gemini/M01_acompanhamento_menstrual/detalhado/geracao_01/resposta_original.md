```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ciclo&Vita - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary-color: #e91e63;
            --primary-light: #f8bbd0;
            --primary-bg: #fce4ec;
            --text-color: #333333;
            --text-secondary: #666666;
            --bg-color: #f7f9fc;
            --card-bg: #ffffff;
            --border-color: #e2e8f0;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-color);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 480px;
            background-color: var(--card-bg);
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        header {
            background: linear-gradient(135deg, #e91e63, #c2185b);
            color: white;
            padding: 25px 20px;
            text-align: center;
        }

        header h1 {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 5px;
        }

        header p {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        .content {
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .card {
            background-color: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.02);
        }

        .summary-card {
            background-color: var(--primary-bg);
            border: 1px solid var(--primary-light);
            text-align: center;
            position: relative;
        }

        .summary-card h2 {
            font-size: 1.1rem;
            color: var(--primary-color);
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .summary-main {
            font-size: 2rem;
            font-weight: bold;
            color: #880e4f;
            margin-bottom: 8px;
        }

        .summary-sub {
            font-size: 0.95rem;
            color: var(--text-secondary);
        }

        .empty-state {
            color: var(--text-secondary);
            font-size: 1rem;
            line-height: 1.5;
            padding: 10px 0;
        }

        .form-card h3 {
            font-size: 1.1rem;
            margin-bottom: 15px;
            color: var(--text-color);
        }

        .form-group {
            margin-bottom: 15px;
            text-align: left;
        }

        .form-group label {
            display: block;
            font-size: 0.85rem;
            font-weight: 500;
            margin-bottom: 5px;
            color: var(--text-secondary);
        }

        .form-group input, 
        .form-group textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            font-size: 1rem;
            outline: none;
            transition: border-color 0.2s;
        }

        .form-group input:focus, 
        .form-group textarea:focus {
            border-color: var(--primary-color);
        }

        .form-group textarea {
            resize: vertical;
            height: 80px;
        }

        button.btn-primary {
            width: 100%;
            background-color: var(--primary-color);
            color: white;
            border: none;
            padding: 14px;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.2s;
        }

        button.btn-primary:hover {
            background-color: #c2185b;
        }

        .history-section h3 {
            font-size: 1rem;
            margin-bottom: 10px;
            color: var(--text-color);
        }

        .history-list {
            list-style: none;
            max-height: 150px;
            overflow-y: auto;
        }

        .history-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid var(--border-color);
            font-size: 0.9rem;
        }

        .history-item:last-child {
            border-bottom: none;
        }

        .history-date {
            font-weight: 500;
            color: var(--text-color);
        }

        .history-note {
            color: var(--text-secondary);
            font-size: 0.85rem;
            max-width: 180px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
    </style>
</head>
<body>

    <div class="container">
        <header>
            <h1>Ciclo&Vita</h1>
            <p>Seu espaço de autocuidado e acompanhamento</p>
        </header>

        <div class="content">
            <!-- Resumo do Ciclo -->
            <div class="card summary-card" id="summaryCard">
                <!-- Conteúdo gerado dinamicamente via JS -->
            </div>

            <!-- Formulário para Registrar Novo Ciclo -->
            <div class="card form-card">
                <h3>Registrar Novo Ciclo</h3>
                <form id="cycleForm">
                    <div class="form-group">
                        <label for="startDate">Data de Início da Menstruação:</label>
                        <input type="date" id="startDate" required>
                    </div>
                    <div class="form-group">
                        <label for="observation">Observação (Opcional):</label>
                        <textarea id="observation" placeholder="Ex: cólicas leves, fluxo moderado..."></textarea>
                    </div>
                    <button type="submit" class="btn-primary">Registrar Ciclo</button>
                </form>
            </div>

            <!-- Histórico Recente -->
            <div class="history-section" id="historySection" style="display: none;">
                <h3>Últimos Registros</h3>
                <ul class="history-list" id="historyList">
                    <!-- Preenchido via JS -->
                </ul>
            </div>
        </div>
    </div>

    <script>
        // Chave para o localStorage
        const STORAGE_KEY = 'ciclodata_records';

        // Carregar dados salvos ou iniciar com array vazio
        function getCycles() {
            const data = localStorage.getItem(STORAGE_KEY);
            return data ? JSON.parse(data) : [];
        }

        // Salvar dados no localStorage
        function saveCycles(cycles) {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(cycles));
        }

        // Formatar data para exibição (YYYY-MM-DD para DD/MM/YYYY)
        function formatDate(dateString) {
            const [year, month, day] = dateString.split('-');
            return `${day}/${month}/${year}`;
        }

        // Calcular dias entre duas datas
        function diffDays(date1, date2) {
            const d1 = new Date(date1);
            const d2 = new Date(date2);
            const diffTime = Math.abs(d2 - d1);
            return Math.ceil(diffTime / (1000 * 60 * 60 * 24));
        }

        // Atualizar interface
        function renderApp() {
            const cycles = getCycles();
            const summaryCard = document.getElementById('summaryCard');
            const historySection = document.getElementById('historySection');
            const historyList = document.getElementById('historyList');

            // Ordenar ciclos por data decrescente
            cycles.sort((a, b) => new Date(b.startDate) - new Date(a.startDate));

            if (cycles.length === 0) {
                summaryCard.innerHTML = `
                    <h2>Resumo do Ciclo</h2>
                    <p class="empty-state">Nenhum ciclo registrado ainda.<br>Que tal registrar o seu primeiro ciclo abaixo?</p>
                `;
                historySection.style.display = 'none';
            } else {
                const lastCycle = cycles[0];
                const today = new Date().toISOString().split('T')[0];
                const daysSinceStart = diffDays(lastCycle.startDate, today);
                
                // Estimativa simples de ciclo de 28 dias
                const currentCycleDay = daysSinceStart + 1;

                summaryCard.innerHTML = `
                    <h2>Resumo do Ciclo</h2>
                    <div class="summary-main">Dia ${currentCycleDay} do ciclo</div>
                    <div class="summary-sub">Último ciclo iniciado em: <strong>${formatDate(lastCycle.startDate)}</strong></div>
                `;

                // Renderizar histórico
                historyList.innerHTML = '';
                cycles.forEach(cycle => {
                    const li = document.createElement('li');
                    li.className = 'history-item';
                    li.innerHTML = `
                        <span class="history-date">${formatDate(cycle.startDate)}</span>
                        <span class="history-note" title="${cycle.observation || ''}">${cycle.observation || 'Sem observações'}</span>
                    `;
                    historyList.appendChild(li);
                });
                historySection.style.display = 'block';
            }
        }

        // Configurar data padrão do input para hoje
        document.getElementById('startDate').valueAsDate = new Date();

        // Lidar com o envio do formulário
        document.getElementById('cycleForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const startDate = document.getElementById('startDate').value;
            const observation = document.getElementById('observation').value.trim();

            if (!startDate) return;

            const cycles = getCycles();
            
            // Adicionar novo registro
            cycles.push({
                id: Date.now().toString(),
                startDate: startDate,
                observation: observation
            });

            saveCycles(cycles);
            renderApp();

            // Limpar formulário e resetar data para hoje
            document.getElementById('cycleForm').reset();
            document.getElementById('startDate').valueAsDate = new Date();
        });

        // Inicializar o aplicativo ao carregar a página
        window.addEventListener('DOMContentLoaded', renderApp);
    </script>
</body>
</html>

```