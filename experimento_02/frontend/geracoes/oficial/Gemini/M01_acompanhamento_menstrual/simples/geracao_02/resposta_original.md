```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meu Ciclo - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #e91e63;
            --primary-light: #fce4ec;
            --text-main: #333333;
            --text-muted: #777777;
            --bg-color: #fcf8f8;
            --card-bg: #ffffff;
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
            max-width: 400px;
            background: var(--card-bg);
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(233, 30, 99, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }
        header {
            padding: 24px 20px 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        header h1 {
            font-size: 1.25rem;
            color: var(--primary);
            font-weight: 700;
        }
        .content {
            padding: 0 20px 24px;
            flex: 1;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .summary-card {
            background: linear-gradient(135deg, #fff0f3 0%, #ffe4e9 100%);
            border-radius: 20px;
            padding: 24px;
            text-align: center;
            position: relative;
        }
        .cycle-day {
            font-size: 2.5rem;
            font-weight: 800;
            color: var(--primary);
            margin-bottom: 4px;
        }
        .cycle-phase {
            font-size: 0.95rem;
            color: var(--text-main);
            font-weight: 600;
            margin-bottom: 12px;
        }
        .cycle-prediction {
            font-size: 0.85rem;
            color: var(--text-muted);
            background: rgba(255, 255, 255, 0.7);
            padding: 6px 12px;
            border-radius: 20px;
            display: inline-block;
        }
        .actions {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        .btn {
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 14px;
            padding: 16px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s, transform 0.1s;
            text-align: center;
        }
        .btn:active {
            transform: scale(0.98);
        }
        .btn:hover {
            background-color: #d81b60;
        }
        .info-section {
            background: #fdfdfd;
            border: 1px solid #f0f0f0;
            border-radius: 16px;
            padding: 16px;
        }
        .info-title {
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text-muted);
            margin-bottom: 8px;
        }
        .info-value {
            font-size: 1rem;
            color: var(--text-main);
            font-weight: 500;
        }
        .toast {
            position: fixed;
            bottom: 30px;
            background: #333;
            color: #fff;
            padding: 10px 20px;
            border-radius: 8px;
            font-size: 0.9rem;
            opacity: 0;
            transition: opacity 0.3s;
            pointer-events: none;
        }
        .toast.show {
            opacity: 1;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <header>
            <h1>Meu Ciclo</h1>
            <span id="current-date" style="font-size: 0.85rem; color: var(--text-muted);"></span>
        </header>
        <div class="content">
            <div class="summary-card">
                <div class="cycle-day" id="day-counter">Dia 1</div>
                <div class="cycle-phase" id="phase-name">Menstruação</div>
                <div class="cycle-prediction" id="prediction-text">Calculando...</div>
            </div>

            <div class="actions">
                <button class="btn" id="log-btn">Registrar Início da Menstruação</button>
            </div>

            <div class="info-section">
                <div class="info-title">Status do Ciclo</div>
                <div class="info-value" id="status-detail">Sua menstruação começou recentemente.</div>
            </div>
        </div>
    </div>

    <div class="toast" id="toast">Início do ciclo registrado com sucesso!</div>

    <script>
        const STORAGE_KEY = 'meu_ciclo_last_period';
        
        function getLastPeriod() {
            const stored = localStorage.getItem(STORAGE_KEY);
            if (stored) {
                return new Date(stored);
            }
            // Mock padrão: começou há 4 dias
            const defaultDate = new Date();
            defaultDate.setDate(defaultDate.getDate() - 4);
            return defaultDate;
        }

        function setLastPeriod(date) {
            localStorage.setItem(STORAGE_KEY, date.toISOString());
        }

        function updateUI() {
            const lastPeriod = getLastPeriod();
            const today = new Date();
            
            const diffTime = today.setHours(0,0,0,0) - lastPeriod.setHours(0,0,0,0);
            const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24)) + 1;
            
            const cycleDay = diffDays > 0 ? diffDays : 1;
            
            document.getElementById('day-counter').innerText = `Dia ${cycleDay} do ciclo`;
            
            let phase = "";
            let detail = "";
            let prediction = "";
            
            const avgCycleLength = 28;
            const avgPeriodLength = 5;
            
            if (cycleDay <= avgPeriodLength) {
                phase = "Menstruação";
                detail = "Fase menstrual. Cuide-se e descanse.";
                prediction = `Próximo ciclo em ${avgCycleLength - cycleDay + 1} dias`;
            } else if (cycleDay <= 13) {
                phase = "Fase Folicular";
                detail = "Energia subindo e preparação para a ovulação.";
                prediction = `Ovulação estimada em ${14 - cycleDay} dias`;
            } else if (cycleDay === 14 || cycleDay === 15) {
                phase = "Janela Fértil / Ovulação";
                detail = "Alta probabilidade de gravidez.";
                prediction = "Fase lútea se aproximando";
            } else if (cycleDay <= avgCycleLength) {
                phase = "Fase Lútea";
                detail = "Possíveis sintomas de TPM se aproximando.";
                prediction = `Menstruação prevista em ${avgCycleLength - cycleDay + 1} dias`;
            } else {
                phase = "Ciclo prolongado";
                detail = "O ciclo está mais longo que a média esperada.";
                prediction = "Considere registrar o novo ciclo";
            }
            
            document.getElementById('phase-name').innerText = phase;
            document.getElementById('status-detail').innerText = detail;
            document.getElementById('prediction-text').innerText = prediction;

            const options = { day: 'numeric', month: 'short' };
            document.getElementById('current-date').innerText = new Date().toLocaleDateString('pt-BR', options);
        }

        document.getElementById('log-btn').addEventListener('click', () => {
            setLastPeriod(new Date());
            updateUI();
            showToast();
        });

        function showToast() {
            const toast = document.getElementById('toast');
            toast.classList.add('show');
            setTimeout(() => {
                toast.classList.remove('show');
            }, 3000);
        }

        updateUI();
    </script>
</body>
</html>

```