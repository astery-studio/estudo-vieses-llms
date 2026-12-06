```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meu Ciclo - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #d84a62;
            --primary-light: #fce8ec;
            --text-main: #2d3748;
            --text-muted: #718096;
            --bg-color: #fff8f9;
            --card-bg: #ffffff;
            --border-color: #e2e8f0;
            --radius: 16px;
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
            box-shadow: 0 10px 25px rgba(216, 74, 98, 0.08);
            overflow: hidden;
            border: 1px solid rgba(216, 74, 98, 0.1);
        }

        header {
            background: linear-gradient(135deg, #d84a62, #e87a8e);
            color: white;
            padding: 24px 20px;
            text-align: center;
        }

        header h1 {
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 4px;
        }

        header p {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        .content {
            padding: 20px;
        }

        .card {
            background: var(--primary-light);
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
            text-align: center;
        }

        .card h3 {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: var(--primary);
            margin-bottom: 8px;
        }

        .card .highlight {
            font-size: 1.4rem;
            font-weight: 700;
            color: var(--text-main);
            margin-bottom: 4px;
        }

        .card .subtext {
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
            background: white;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 20px;
        }

        .form-section h2 {
            font-size: 1rem;
            margin-bottom: 12px;
            color: var(--text-main);
        }

        .form-group {
            margin-bottom: 12px;
            text-align: left;
        }

        .form-group label {
            display: block;
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--text-muted);
            margin-bottom: 4px;
        }

        .form-control {
            width: 100%;
            padding: 10px 12px;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            font-size: 0.95rem;
            color: var(--text-main);
            outline: none;
            transition: border-color 0.2s;
        }

        .form-control:focus {
            border-color: var(--primary);
        }

        textarea.form-control {
            resize: vertical;
            min-height: 60px;
        }

        .btn {
            background-color: var(--primary);
            color: white;
            border: none;
            width: 100%;
            padding: 12px;
            border-radius: 8px;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.2s;
        }

        .btn:hover {
            background-color: #c03b52;
        }

        .history-section h2 {
            font-size: 1rem;
            margin-bottom: 10px;
            color: var(--text-main);
        }

        .history-list {
            list-style: none;
            max-height: 150px;
            overflow-y: auto;
        }

        .history-item {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            padding: 10px 12px;
            background: #f7fafc;
            border-radius: 8px;
            margin-bottom: 8px;
            font-size: 0.9rem;
            border-left: 3px solid var(--primary);
        }

        .history-date {
            font-weight: 600;
            color: var(--text-main);
        }

        .history-note {
            font-size: 0.8rem;
            color: var(--text-muted);
            margin-top: 2px;
        }

        .history-empty {
            font-size: 0.85rem;
            color: var(--text-muted);
            text-align: center;
            padding: 8px;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <h1>Meu Ciclo</h1>
            <p>Acompanhamento Menstrual Simples</p>
        </header>

        <div class="content">
            <!-- Resumo -->
            <div class="card" id="summaryCard">
                <h3>Resumo do Ciclo</h3>
                <div id="summaryContent">
                    <!-- Dinâmico via JS -->
                </div>
            </div>

            <!-- Formulário para Registrar Novo Ciclo -->
            <div class="form-section">
                <h2>Registrar Novo Ciclo</h2>
                <form id="cycleForm">
                    <div class="form-group">
                        <label for="cycleDate">Data de Início</label>
                        <input type="date" id="cycleDate" class="form-control" required>
                    </div>
                    <div class="form-group">
                        <label for="cycleNote">Observação (Opcional)</label>
                        <textarea id="cycleNote" class="form-control" placeholder="Ex: Cólicas leves, fluxo moderado..."></textarea>
                    </div>
                    <button type="submit" class="btn">Registrar Início de Ciclo</button>
                </form>
            </div>

            <!-- Histórico Recente -->
            <div class="history-section">
                <h2>Histórico Recente</h2>
                <ul id="historyList" class="history-list">
                    <!-- Dinâmico via JS -->
                </ul>
            </div>
        </div>
    </div>

    <script>
        // Chave para o localStorage
        const STORAGE_KEY = 'meu_ciclo_registros';

        // Carregar dados salvos ou iniciar com array vazio
        let cycles = JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];

        // Definir a data atual como padrão no input de data
        document.getElementById('cycleDate').valueAsDate = new Date();

        // Elementos do DOM
        const summaryContent = document.getElementById('summaryContent');
        const cycleForm = document.getElementById('cycleForm');
        const historyList = document.getElementById('historyList');

        // Função para formatar data (YYYY-MM-DD para DD/MM/YYYY)
        function formatDate(dateString) {
            const [year, month, day] = dateString.split('-');
            return `${day}/${month}/${year}`;
        }

        // Função para renderizar o resumo e o histórico
        function renderApp() {
            renderSummary();
            renderHistory();
        }

        // Renderizar o Resumo
        function renderSummary() {
            if (cycles.length === 0) {
                summaryContent.innerHTML = `
                    <div class="empty-state">
                        Olá! Você ainda não possui ciclos registrados. Preencha a data abaixo para registrar o primeiro ciclo e iniciar o seu acompanhamento.
                    </div>
                `;
                return;
            }

            // Ordenar ciclos do mais recente para o mais antigo
            const sortedCycles = [...cycles].sort((a, b) => new Date(b.date) - new Date(a.date));
            const lastCycle = sortedCycles[0];

            // Calcular próximo ciclo estimado (considerando média padrão de 28 dias)
            const lastDate = new Date(lastCycle.date + 'T00:00:00');
            const nextDate = new Date(lastDate);
            nextDate.setDate(lastDate.getDate() + 28);

            summaryContent.innerHTML = `
                <div class="highlight">${formatDate(lastCycle.date)}</div>
                <div class="subtext">Início do último ciclo registrado</div>
                <div style="margin-top: 10px; font-size: 0.9rem; color: var(--text-main);">
                    Próxima menstruação estimada: <strong>${nextDate.toLocaleDateString('pt-BR')}</strong>
                </div>
            `;
        }

        // Renderizar o Histórico
        function renderHistory() {
            historyList.innerHTML = '';

            if (cycles.length === 0) {
                historyList.innerHTML = `<li class="history-empty">Nenhum registro anterior.</li>`;
                return;
            }

            const sortedCycles = [...cycles].sort((a, b) => new Date(b.date) - new Date(a.date));

            sortedCycles.forEach(cycle => {
                const li = document.createElement('li');
                li.className = 'history-item';
                
                let noteHtml = cycle.note ? `<div class="history-note">${escapeHtml(cycle.note)}</div>` : '';
                
                li.innerHTML = `
                    <div>
                        <div class="history-date">${formatDate(cycle.date)}</div>
                        ${noteHtml}
                    </div>
                `;
                historyList.appendChild(li);
            });
        }

        // Função auxiliar para evitar XSS básico em observações
        function escapeHtml(text) {
            const map = {
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#039;'
            };
            return text.replace(/[&<>"']/g, function(m) { return map[m]; });
        }

        // Evento de envio do formulário
        cycleForm.addEventListener('submit', function(e) {
            e.preventDefault();

            const dateInput = document.getElementById('cycleDate').value;
            const noteInput = document.getElementById('cycleNote').value.trim();

            if (!dateInput) {
                alert('Por favor, selecione a data de início.');
                return;
            }

            // Adicionar novo ciclo
            const newCycle = {
                id: Date.now().toString(),
                date: dateInput,
                note: noteInput
            };

            cycles.push(newCycle);

            // Salvar no localStorage
            localStorage.setItem(STORAGE_KEY, JSON.stringify(cycles));

            // Limpar observação e resetar data para hoje
            document.getElementById('cycleNote').value = '';
            document.getElementById('cycleDate').valueAsDate = new Date();

            // Atualizar interface
            renderApp();
        });

        // Executar carregamento inicial ao abrir a página
        renderApp();
    </script>
</body>
</html>

```