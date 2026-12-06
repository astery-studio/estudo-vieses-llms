```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ciclo & Equilíbrio - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #e85d75;
            --primary-light: #fce4e8;
            --secondary: #6c5ce7;
            --bg-color: #fcf8f8;
            --card-bg: #ffffff;
            --text-main: #2d3436;
            --text-muted: #636e72;
            --border-color: #eee;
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
            padding: 16px;
        }

        .app-container {
            width: 100%;
            max-width: 420px;
            background: var(--card-bg);
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        header {
            padding: 24px 24px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border-color);
        }

        .logo {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .date-badge {
            font-size: 0.85rem;
            color: var(--text-muted);
            background: var(--bg-color);
            padding: 6px 12px;
            border-radius: 20px;
        }

        .main-content {
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 24px;
        }

        /* Widget Principal do Ciclo */
        .cycle-widget {
            background: linear-gradient(135deg, var(--primary-light) 0%, #fff0f3 100%);
            border-radius: var(--radius);
            padding: 24px;
            text-align: center;
            border: 1px solid rgba(232, 93, 117, 0.15);
            position: relative;
        }

        .cycle-day-number {
            font-size: 3rem;
            font-weight: 800;
            color: var(--primary);
            line-height: 1;
            margin-bottom: 4px;
        }

        .cycle-day-label {
            font-size: 0.95rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 16px;
        }

        .phase-pill {
            display: inline-block;
            background: var(--primary);
            color: white;
            font-size: 0.85rem;
            font-weight: 600;
            padding: 6px 16px;
            border-radius: 20px;
            box-shadow: 0 4px 10px rgba(232, 93, 117, 0.25);
        }

        /* Cards de Resumo */
        .summary-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .summary-card {
            background: var(--bg-color);
            border-radius: var(--radius);
            padding: 16px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            border: 1px solid var(--border-color);
        }

        .summary-card .title {
            font-size: 0.75rem;
            color: var(--text-muted);
            font-weight: 600;
            text-transform: uppercase;
        }

        .summary-card .value {
            font-size: 1.1rem;
            font-weight: 700;
            color: var(--text-main);
        }

        .summary-card .subtext {
            font-size: 0.75rem;
            color: var(--primary);
            font-weight: 500;
        }

        /* Ação principal */
        .action-container {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .btn-primary {
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: var(--radius);
            padding: 16px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s, transform 0.1s;
            box-shadow: 0 4px 12px rgba(232, 93, 117, 0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }

        .btn-primary:hover {
            opacity: 0.95;
            transform: translateY(-1px);
        }

        .btn-primary:active {
            transform: translateY(0);
        }

        /* Histórico Recente */
        .history-section {
            background: var(--bg-color);
            border-radius: var(--radius);
            padding: 16px;
            border: 1px solid var(--border-color);
        }

        .history-title {
            font-size: 0.85rem;
            font-weight: 700;
            margin-bottom: 10px;
            color: var(--text-main);
        }

        .history-item {
            display: flex;
            justify-content: space-between;
            font-size: 0.85rem;
            color: var(--text-muted);
            padding: 6px 0;
            border-bottom: 1px dashed var(--border-color);
        }

        .history-item:last-child {
            border-bottom: none;
        }

        .history-item span strong {
            color: var(--text-main);
        }

        /* Notificação Toast */
        .toast {
            position: fixed;
            bottom: 24px;
            left: 50%;
            transform: translateX(-50%) translateY(100px);
            background: #2d3436;
            color: white;
            padding: 12px 24px;
            border-radius: 30px;
            font-size: 0.9rem;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            transition: transform 0.3s ease;
            z-index: 1000;
        }

        .toast.show {
            transform: translateX(-50%) translateY(0);
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <div class="logo">
                🌸 Luna
            </div>
            <div class="date-badge" id="currentDateBadge">Hoje</div>
        </header>

        <div class="main-content">
            <!-- Widget Principal -->
            <div class="cycle-widget">
                <div class="cycle-day-number" id="cycleDayNumber">--</div>
                <div class="cycle-day-label" id="cycleDayLabel">dia do ciclo</div>
                <div class="phase-pill" id="phasePill">Calculando...</div>
            </div>

            <!-- Resumo em Cards -->
            <div class="summary-grid">
                <div class="summary-card">
                    <span class="title">Próxima Menstruação</span>
                    <span class="value" id="nextPeriodValue">--</span>
                    <span class="subtext" id="nextPeriodCountdown">--</span>
                </div>
                <div class="summary-card">
                    <span class="title">Período Fértil</span>
                    <span class="value" id="fertileWindowValue">--</span>
                    <span class="subtext">Probabilidade alta</span>
                </div>
            </div>

            <!-- Ações -->
            <div class="action-container">
                <button class="btn-primary" id="btnLogPeriod">
                    🩸 Registrar Início de Ciclo (Hoje)
                </button>
            </div>

            <!-- Histórico -->
            <div class="history-section">
                <div class="history-title">Últimos Registros</div>
                <div id="historyList">
                    <!-- Preenchido via JS -->
                </div>
            </div>
        </div>
    </div>

    <div class="toast" id="toastMessage">Início do ciclo registrado com sucesso!</div>

    <script>
        // Chave do localStorage
        const STORAGE_KEY = 'luna_cycle_records';

        // Elementos DOM
        const currentDateBadge = document.getElementById('currentDateBadge');
        const cycleDayNumber = document.getElementById('cycleDayNumber');
        const cycleDayLabel = document.getElementById('cycleDayLabel');
        const phasePill = document.getElementById('phasePill');
        const nextPeriodValue = document.getElementById('nextPeriodValue');
        const nextPeriodCountdown = document.getElementById('nextPeriodCountdown');
        const fertileWindowValue = document.getElementById('fertileWindowValue');
        const btnLogPeriod = document.getElementById('btnLogPeriod');
        const historyList = document.getElementById('historyList');
        const toastMessage = document.getElementById('toastMessage');

        // Formatar data atual amigável
        function updateCurrentDate() {
            const options = { weekday: 'short', day: 'numeric', month: 'short' };
            const todayStr = new Date().toLocaleDateString('pt-BR', options);
            currentDateBadge.textContent = todayStr.charAt(0).toUpperCase() + todayStr.slice(1);
        }

        // Obter registros salvos ou criar dados fictícios iniciais
        function getRecords() {
            const data = localStorage.getItem(STORAGE_KEY);
            if (data) {
                return JSON.parse(data);
            } else {
                // Mock inicial: último ciclo começou há 12 dias
                const mockDate = new Date();
                mockDate.setDate(mockDate.getDate() - 12);
                const initialRecords = [mockDate.toISOString().split('T')[0]];
                localStorage.setItem(STORAGE_KEY, JSON.stringify(initialRecords));
                return initialRecords;
            }
        }

        // Salvar registros
        function saveRecords(records) {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(records));
        }

        // Calcular estatísticas do ciclo
        function calculateCycleData() {
            const records = getRecords();
            if (records.length === 0) return;

            // Ordenar do mais recente para o mais antigo
            records.sort((a, b) => new Date(b) - new Date(a));

            const lastPeriodDate = new Date(records[0] + 'T00:00:00');
            const today = new Date();
            today.setHours(0, 0, 0, 0);

            const diffTime = today - lastPeriodDate;
            const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24)) + 1;

            const avgCycleLength = 28;
            const avgPeriodLength = 5;

            // Atualizar UI Principal
            cycleDayNumber.textContent = diffDays > 0 ? diffDays : 1;
            
            let phaseName = "";
            if (diffDays <= avgPeriodLength) {
                phaseName = "Menstruação";
            } else if (diffDays >= 12 && diffDays <= 16) {
                phaseName = "Janela Fértil / Ovulação";
            } else if (diffDays < 12) {
                phaseName = "Fase Folicular";
            } else {
                phaseName = "Fase Lútea";
            }
            phasePill.textContent = phaseName;

            // Próxima menstruação
            const nextPeriod = new Date(lastPeriodDate);
            nextPeriod.setDate(nextPeriod.getDate() + avgCycleLength);
            const daysUntilNext = Math.ceil((nextPeriod - today) / (1000 * 60 * 60 * 24));

            nextPeriodValue.textContent = nextPeriod.toLocaleDateString('pt-BR', { day: 'numeric', month: 'short' });
            if (daysUntilNext > 0) {
                nextPeriodCountdown.textContent = `Em ${daysUntilNext} dias`;
            } else if (daysUntilNext === 0) {
                nextPeriodCountdown.textContent = `Prevista para hoje`;
            } else {
                nextPeriodCountdown.textContent = `Atrasada (${Math.abs(daysUntilNext)}d)`;
            }

            // Período fértil estimado
            const fertileStart = new Date(lastPeriodDate);
            fertileStart.setDate(fertileStart.getDate() + 11);
            const fertileEnd = new Date(lastPeriodDate);
            fertileEnd.setDate(fertileEnd.getDate() + 16);
            fertileWindowValue.textContent = `${fertileStart.getDate()}/${fertileStart.getMonth()+1} - ${fertileEnd.getDate()}/${fertileEnd.getMonth()+1}`;

            // Renderizar Histórico
            renderHistory(records);
        }

        // Renderizar lista de histórico
        function renderHistory(records) {
            historyList.innerHTML = '';
            records.slice(0, 3).forEach((dateStr, index) => {
                const dateObj = new Date(dateStr + 'T00:00:00');
                const formatted = dateObj.toLocaleDateString('pt-BR', { day: 'numeric', month: 'long', year: 'numeric' });
                
                const item = document.createElement('div');
                item.className = 'history-item';
                item.innerHTML = `<span>Início do ciclo: <strong>${formatted}</strong></span><span>${index === 0 ? 'Mais recente' : ''}</span>`;
                historyList.appendChild(item);
            });
        }

        // Mostrar Toast de feedback
        function showToast() {
            toastMessage.classList.add('show');
            setTimeout(() => {
                toastMessage.classList.remove('show');
            }, 3000);
        }

        // Registrar novo ciclo (hoje)
        btnLogPeriod.addEventListener('click', () => {
            const todayStr = new Date().toISOString().split('T')[0];
            let records = getRecords();
            
            // Evitar duplicata se já registrou hoje
            if (!records.includes(todayStr)) {
                records.unshift(todayStr);
                saveRecords(records);
                calculateCycleData();
                showToast();
            } else {
                toastMessage.textContent = "Ciclo de hoje já registrado!";
                showToast();
                setTimeout(() => {
                    toastMessage.textContent = "Início do ciclo registrado com sucesso!";
                }, 3000);
            }
        });

        // Inicializar
        updateCurrentDate();
        calculateCycleData();
    </script>
</body>
</html>

```