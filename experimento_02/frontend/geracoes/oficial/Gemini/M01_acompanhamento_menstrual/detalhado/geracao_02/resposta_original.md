```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CicloClaro - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #e11d48;
            --primary-light: #fff1f2;
            --primary-hover: #be123c;
            --text-main: #1f2937;
            --text-muted: #6b7280;
            --bg-color: #fdf2f8;
            --card-bg: #ffffff;
            --border-color: #f3e8ff;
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
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .app-container {
            width: 100%;
            max-width: 480px;
            background: var(--card-bg);
            border-radius: var(--radius);
            box-shadow: 0 10px 25px rgba(225, 29, 72, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        header {
            background: linear-gradient(135deg, #e11d48, #f43f5e);
            color: white;
            padding: 24px;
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

        main {
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 24px;
        }

        .card {
            background: var(--primary-light);
            border: 1px solid #fecdd3;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }

        .card h2 {
            font-size: 1.1rem;
            color: var(--primary);
            margin-bottom: 8px;
        }

        .card-value {
            font-size: 1.8rem;
            font-weight: bold;
            color: var(--text-main);
            margin-bottom: 8px;
        }

        .card-desc {
            font-size: 0.85rem;
            color: var(--text-muted);
        }

        .empty-state {
            text-align: center;
            padding: 20px 10px;
        }

        .empty-state p {
            color: var(--text-muted);
            font-size: 0.95rem;
            line-height: 1.5;
            margin-bottom: 16px;
        }

        .form-section {
            background: #fafafa;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 20px;
        }

        .form-section h3 {
            font-size: 1rem;
            margin-bottom: 16px;
            color: var(--text-main);
        }

        .form-group {
            margin-bottom: 16px;
            text-align: left;
        }

        .form-group label {
            display: block;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 6px;
            color: var(--text-main);
        }

        .form-group input,
        .form-group textarea {
            width: 100%;
            padding: 10px 12px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 0.95rem;
            outline: none;
            transition: border-color 0.2s;
        }

        .form-group input:focus,
        .form-group textarea:focus {
            border-color: var(--primary);
        }

        .form-group textarea {
            resize: vertical;
            height: 80px;
        }

        button.btn-primary {
            width: 100%;
            background: var(--primary);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }

        button.btn-primary:hover {
            background: var(--primary-hover);
        }

        .history-section {
            text-align: left;
        }

        .history-section h3 {
            font-size: 1rem;
            margin-bottom: 12px;
            color: var(--text-main);
        }

        .history-list {
            list-style: none;
            max-height: 150px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .history-item {
            background: #f9fafb;
            padding: 10px 12px;
            border-radius: 8px;
            border: 1px solid #e5e7eb;
            font-size: 0.85rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .history-item .date {
            font-weight: 600;
            color: var(--primary);
        }

        .history-item .note {
            color: var(--text-muted);
            font-style: italic;
            max-width: 180px;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        footer {
            text-align: center;
            padding: 12px;
            font-size: 0.75rem;
            color: var(--text-muted);
            border-top: 1px solid #f3f4f6;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <h1>CicloClaro</h1>
            <p>Seu acompanhamento menstrual simplificado</p>
        </header>

        <main>
            <!-- Resumo do Ciclo -->
            <section id="summary-section">
                <!-- Conteúdo injetado via JavaScript -->
            </section>

            <!-- Formulário para Registrar Novo Ciclo -->
            <section class="form-section">
                <h3 id="form-title">Registrar Novo Ciclo</h3>
                <form id="cycle-form">
                    <div class="form-group">
                        <label for="start-date">Data de Início da Menstruação:</label>
                        <input type="date" id="start-date" required>
                    </div>
                    <div class="form-group">
                        <label for="observation">Observação (opcional):</label>
                        <textarea id="observation" placeholder="Ex: Cólicas fortes, fluxo intenso..."></textarea>
                    </div>
                    <button type="submit" class="btn-primary">Salvar Ciclo</button>
                </form>
            </section>

            <!-- Histórico Recente -->
            <section class="history-section" id="history-container" style="display: none;">
                <h3>Histórico Recente</h3>
                <ul class="history-list" id="history-list">
                    <!-- Itens inseridos via JavaScript -->
                </ul>
            </section>
        </main>

        <footer>
            &copy; 2026 CicloClaro. Dados salvos localmente no navegador.
        </footer>
    </div>

    <script>
        // Chave para o localStorage
        const STORAGE_KEY = 'cicloclaro_dados_ciclos';

        // Carrega os ciclos salvos ou retorna um array vazio
        function getCycles() {
            const data = localStorage.getItem(STORAGE_KEY);
            return data ? JSON.parse(data) : [];
        }

        // Salva os ciclos no localStorage
        function saveCycles(cycles) {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(cycles));
        }

        // Formata data de YYYY-MM-DD para DD/MM/YYYY
        function formatDate(dateString) {
            if (!dateString) return '';
            const [year, month, day] = dateString.split('-');
            return `${day}/${month}/${year}`;
        }

        // Calcula a diferença em dias entre duas datas
        function diffDays(date1, date2) {
            const d1 = new Date(date1);
            const d2 = new Date(date2);
            const diffTime = d2 - d1;
            return Math.floor(diffTime / (1000 * 60 * 60 * 24));
        }

        // Atualiza a interface (Resumo e Histórico)
        function updateUI() {
            const cycles = getCycles();
            const summarySection = document.getElementById('summary-section');
            const historyContainer = document.getElementById('history-container');
            const historyList = document.getElementById('history-list');

            // Ordena os ciclos do mais recente para o mais antigo
            cycles.sort((a, b) => new Date(b.date) - new Date(a.date));

            if (cycles.length === 0) {
                // Estado sem registros
                summarySection.innerHTML = `
                    <div class="card empty-state">
                        <h2>Bem-vinda!</h2>
                        <p>Você ainda não registrou nenhum ciclo. Comece agora para acompanhar suas previsões e manter seu histórico em dia!</p>
                    </div>
                `;
                historyContainer.style.display = 'none';
            } else {
                // Com registros
                const lastCycle = cycles[0];
                const today = new Date().toISOString().split('T')[0];
                const daysElapsed = diffDays(lastCycle.date, today);
                
                // Estimativa simples de ciclo de 28 dias
                const nextPeriodDate = new Date(lastCycle.date);
                nextPeriodDate.setDate(nextPeriodDate.getDate() + 28);
                const formattedNextPeriod = nextPeriodDate.toLocaleDateString('pt-BR');

                let statusText = '';
                if (daysElapsed < 0) {
                    statusText = 'Data futura selecionada';
                } else if (daysElapsed === 0) {
                    statusText = 'Dia 1 do ciclo (Início hoje)';
                } else {
                    statusText = `Dia ${daysElapsed + 1} do ciclo`;
                }

                summarySection.innerHTML = `
                    <div class="card">
                        <h2>Resumo do Ciclo Atual</h2>
                        <div class="card-value">${statusText}</div>
                        <div class="card-desc">
                            Último ciclo iniciado em: <strong>${formatDate(lastCycle.date)}</strong><br>
                            Previsão para o próximo ciclo: <strong>${formattedNextPeriod}</strong>
                        </div>
                    </div>
                `;

                // Renderiza histórico
                historyList.innerHTML = '';
                cycles.forEach(cycle => {
                    const li = document.createElement('li');
                    li.className = 'history-item';
                    li.innerHTML = `
                        <span class="date">${formatDate(cycle.date)}</span>
                        <span class="note">${cycle.note ? cycle.note : 'Sem observações'}</span>
                    `;
                    historyList.appendChild(li);
                });

                historyContainer.style.display = 'block';
            }
        }

        // Evento de envio do formulário
        document.getElementById('cycle-form').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const dateInput = document.getElementById('start-date').value;
            const noteInput = document.getElementById('observation').value.trim();

            if (!dateInput) return;

            const cycles = getCycles();
            
            // Adiciona novo ciclo
            cycles.push({
                id: Date.now().toString(),
                date: dateInput,
                note: noteInput
            });

            saveCycles(cycles);
            updateUI();

            // Limpa o formulário e define a data padrão para hoje
            this.reset();
            setDefaultDate();
        });

        // Define a data de hoje como padrão no input de data
        function setDefaultDate() {
            const today = new Date().toISOString().split('T')[0];
            document.getElementById('start-date').value = today;
        }

        // Inicialização
        setDefaultDate();
        updateUI();
    </script>
</body>
</html>

```