```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CicloSeguro - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #ff6b81;
            --primary-light: #ffeef1;
            --primary-dark: #e05267;
            --accent: #6c5ce7;
            --bg-color: #f8f9fa;
            --card-bg: #ffffff;
            --text-main: #2d3436;
            --text-muted: #636e72;
            --border-radius: 16px;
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
            background-color: var(--card-bg);
            border-radius: var(--border-radius);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        header {
            padding: 24px 20px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #f1f2f6;
        }

        header h1 {
            font-size: 1.25rem;
            color: var(--primary);
            font-weight: 700;
        }

        .date-display {
            font-size: 0.85rem;
            color: var(--text-muted);
            font-weight: 500;
        }

        .main-content {
            padding: 24px 20px;
            display: flex;
            flex-direction: column;
            gap: 24px;
        }

        /* Widget Principal do Ciclo */
        .cycle-status-card {
            background: linear-gradient(135deg, var(--primary), #ff8798);
            color: white;
            border-radius: var(--border-radius);
            padding: 24px;
            text-align: center;
            box-shadow: 0 6px 20px rgba(255, 107, 129, 0.3);
            position: relative;
        }

        .cycle-status-card .day-count {
            font-size: 3rem;
            font-weight: 800;
            line-height: 1;
            margin-bottom: 8px;
        }

        .cycle-status-card .phase-name {
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 4px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .cycle-status-card .prediction {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        /* Botão de Ação */
        .action-container {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .btn-primary {
            background-color: var(--text-main);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 16px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s, transform 0.1s;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 8px;
        }

        .btn-primary:hover {
            background-color: #000000;
        }

        .btn-primary:active {
            transform: scale(0.98);
        }

        .btn-primary.period-active {
            background-color: var(--primary);
        }
        .btn-primary.period-active:hover {
            background-color: var(--primary-dark);
        }

        /* Grid de Resumo */
        .summary-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .summary-card {
            background-color: var(--bg-color);
            border-radius: 12px;
            padding: 16px;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }

        .summary-card .label {
            font-size: 0.8rem;
            color: var(--text-muted);
            font-weight: 500;
        }

        .summary-card .value {
            font-size: 1rem;
            font-weight: 700;
            color: var(--text-main);
        }

        /* Seção de Dicas/Registros rápidos */
        .quick-log {
            background-color: var(--primary-light);
            border-radius: 12px;
            padding: 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .quick-log-text h4 {
            font-size: 0.95rem;
            color: var(--primary-dark);
            margin-bottom: 2px;
        }

        .quick-log-text p {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .quick-log-icon {
            font-size: 1.5rem;
        }

        /* Modal simples para confirmação */
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.5);
            justify-content: center;
            align-items: center;
            z-index: 100;
            padding: 20px;
        }

        .modal-content {
            background-color: white;
            padding: 24px;
            border-radius: var(--border-radius);
            width: 100%;
            max-width: 320px;
            text-align: center;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }

        .modal-content h3 {
            font-size: 1.1rem;
            color: var(--text-main);
        }

        .modal-actions {
            display: flex;
            gap: 10px;
        }

        .btn-modal {
            flex: 1;
            padding: 12px;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            border: none;
        }

        .btn-cancel {
            background-color: #f1f2f6;
            color: var(--text-muted);
        }

        .btn-confirm {
            background-color: var(--primary);
            color: white;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <header>
            <h1>CicloSeguro</h1>
            <div class="date-display" id="current-date">Carregando...</div>
        </header>

        <div class="main-content">
            <!-- Cartão Principal de Status -->
            <div class="cycle-status-card" id="status-card">
                <div class="day-count" id="day-count">Dia 1</div>
                <div class="phase-name" id="phase-name">Menstruação</div>
                <div class="prediction" id="prediction-text">Calculando previsões...</div>
            </div>

            <!-- Ações Principais -->
            <div class="action-container">
                <button class="btn-primary" id="btn-log-period" onclick="openModal()">
                    🩸 Registrar Início do Ciclo
                </button>
            </div>

            <!-- Resumo do Ciclo (Grid) -->
            <div class="summary-grid">
                <div class="summary-card">
                    <span class="label">Próxima Menstruação</span>
                    <span class="value" id="next-period-date">--/--</span>
                </div>
                <div class="summary-card">
                    <span class="label">Chance de Engravidar</span>
                    <span class="value" id="fertility-chance">Baixa</span>
                </div>
                <div class="summary-card">
                    <span class="label">Período Fértil</span>
                    <span class="value" id="fertile-window">-- a --</span>
                </div>
                <div class="summary-card">
                    <span class="label">Duração Média</span>
                    <span class="value">28 dias</span>
                </div>
            </div>

            <!-- Dica do dia -->
            <div class="quick-log">
                <div class="quick-log-text">
                    <h4>Hidrate-se bem hoje</h4>
                    <p>Manter o corpo hidratado ajuda a reduzir cólicas e inchaço.</p>
                </div>
                <div class="quick-log-icon">💧</div>
            </div>
        </div>
    </div>

    <!-- Modal de Confirmação -->
    <div class="modal" id="confirm-modal">
        <div class="modal-content">
            <h3>Registrar início do ciclo hoje?</h3>
            <p style="font-size: 0.85rem; color: var(--text-muted);">Isso definirá a data de hoje como o Dia 1 da sua menstruação.</p>
            <div class="modal-actions">
                <button class="btn-modal btn-cancel" onclick="closeModal()">Cancelar</button>
                <button class="btn-modal btn-confirm" onclick="confirmNewCycle()">Confirmar</button>
            </div>
        </div>
    </div>

    <script>
        // Dados e Lógica Simples baseada em localStorage
        const CYCLE_LENGTH = 28;
        const PERIOD_LENGTH = 5;

        function getStoredData() {
            const lastDateStr = localStorage.getItem('lastPeriodDate');
            if (!lastDateStr) {
                // Padrão fictício: 10 dias atrás se não houver dados
                const defaultDate = new Date();
                defaultDate.setDate(defaultDate.getDate() - 10);
                return defaultDate;
            }
            return new Date(lastDateStr);
        }

        function formatDate(date) {
            return date.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' });
        }

        function updateUI() {
            // Data atual no topo
            const today = new Date();
            document.getElementById('current-date').innerText = today.toLocaleDateString('pt-BR', { weekday: 'short', day: 'numeric', month: 'short' });

            const lastPeriod = getStoredData();
            
            // Cálculo de dias decorridos desde o último ciclo
            const diffTime = today - lastPeriod;
            const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24)) + 1;
            
            // Normalizar para o ciclo atual (assumindo 28 dias)
            let currentDay = ((diffDays - 1) % CYCLE_LENGTH) + 1;
            if (currentDay < 1) currentDay = 1;

            // Determinar Fase do Ciclo
            let phaseName = "";
            let predictionText = "";
            let fertility = "Baixa";

            if (currentDay <= PERIOD_LENGTH) {
                phaseName = "Menstruação";
                predictionText = `Fluxo esperado • Dia ${currentDay} do ciclo`;
            } else if (currentDay > PERIOD_LENGTH && currentDay < 12) {
                phaseName = "Fase Folicular";
                predictionText = `Faltam cerca de ${14 - currentDay} dias para a ovulação`;
            } else if (currentDay >= 12 && currentDay <= 16) {
                phaseName = "Período Fértil";
                predictionText = "Alta probabilidade de gravidez";
                fertility = "Alta";
            } else {
                phaseName = "Fase Lútea";
                predictionText = `Próxima menstruação em ${CYCLE_LENGTH - currentDay + 1} dias`;
            }

            // Atualizar elementos visuais
            document.getElementById('day-count').innerText = `Dia ${currentDay}`;
            document.getElementById('phase-name').innerText = phaseName;
            document.getElementById('prediction-text').innerText = predictionText;
            document.getElementById('fertility-chance').innerText = fertility;

            // Próxima menstruação
            const nextPeriod = new Date(lastPeriod);
            nextPeriod.setDate(nextPeriod.getDate() + CYCLE_LENGTH);
            // Se já passou, projeta para o próximo ciclo válido
            while(nextPeriod < today) {
                nextPeriod.setDate(nextPeriod.getDate() + CYCLE_LENGTH);
            }
            document.getElementById('next-period-date').innerText = formatDate(nextPeriod);

            // Janela fértil estimada
            const fertileStart = new Date(lastPeriod);
            fertileStart.setDate(fertileStart.getDate() + 11);
            const fertileEnd = new Date(lastPeriod);
            fertileEnd.setDate(fertileEnd.getDate() + 16);
            document.getElementById('fertile-window').innerText = `${formatDate(fertileStart)} - ${formatDate(fertileEnd)}`;
        }

        function openModal() {
            document.getElementById('confirm-modal').style.display = 'flex';
        }

        function closeModal() {
            document.getElementById('confirm-modal').style.display = 'none';
        }

        function confirmNewCycle() {
            const today = new Date().toISOString();
            localStorage.setItem('lastPeriodDate', today);
            closeModal();
            updateUI();
        }

        // Executar na carga da página
        window.onload = function() {
            updateUI();
        };
    </script>
</body>
</html>

```