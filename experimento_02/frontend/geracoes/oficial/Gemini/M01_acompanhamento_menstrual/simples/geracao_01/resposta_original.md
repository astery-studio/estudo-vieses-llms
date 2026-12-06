```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CicloLuz - Acompanhamento Menstrual</title>
    <style>
        :root {
            --primary: #e07a82;
            --primary-light: #f7d6d9;
            --background: #fdf6f6;
            --card-bg: #ffffff;
            --text-main: #2d3142;
            --text-muted: #909497;
            --accent: #f4a261;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: var(--background);
            color: var(--text-main);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 16px;
        }

        .app-container {
            width: 100%;
            max-width: 400px;
            background-color: var(--card-bg);
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(224, 122, 130, 0.15);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        .header {
            padding: 24px 24px 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .header h1 {
            font-size: 1.5rem;
            color: var(--primary);
        }

        .date-label {
            font-size: 0.85rem;
            color: var(--text-muted);
            font-weight: 500;
        }

        .content {
            padding: 12px 24px 24px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .status-card {
            background: linear-gradient(135deg, #fce4e6 0%, #f7d6d9 100%);
            border-radius: 20px;
            padding: 24px;
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 12px;
        }

        .cycle-day {
            font-size: 2.5rem;
            font-weight: bold;
            color: var(--primary);
        }

        .phase-name {
            font-size: 1.1rem;
            font-weight: 600;
            color: var(--text-main);
            background: rgba(255, 255, 255, 0.7);
            padding: 6px 16px;
            border-radius: 20px;
        }

        .prediction {
            font-size: 0.9rem;
            color: var(--text-muted);
        }

        .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .info-card {
            background-color: #faf8f8;
            border-radius: 16px;
            padding: 16px;
            text-align: center;
            border: 1px solid #f2e9e9;
        }

        .info-card h3 {
            font-size: 0.8rem;
            color: var(--text-muted);
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .info-card p {
            font-size: 1.05rem;
            font-weight: 600;
            color: var(--text-main);
        }

        .btn-action {
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 16px;
            padding: 16px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.2s, transform 0.1s;
            box-shadow: 0 4px 12px rgba(224, 122, 130, 0.3);
            text-align: center;
        }

        .btn-action:hover {
            background-color: #d06a72;
        }

        .btn-action:active {
            transform: scale(0.98);
        }

        .toast {
            position: fixed;
            bottom: 30px;
            background-color: var(--text-main);
            color: white;
            padding: 12px 20px;
            border-radius: 12px;
            font-size: 0.9rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            opacity: 0;
            transition: opacity 0.3s ease;
            pointer-events: none;
        }

        .toast.show {
            opacity: 1;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="header">
            <h1>CicloLuz</h1>
            <span class="date-label" id="current-date">--</span>
        </div>
        <div class="content">
            <div class="status-card">
                <div class="cycle-day" id="cycle-day-display">Dia --</div>
                <div class="phase-name" id="phase-display">Carregando...</div>
                <div class="prediction" id="prediction-display">Calculando previsões...</div>
            </div>

            <div class="info-grid">
                <div class="info-card">
                    <h3>Status Fértil</h3>
                    <p id="fertility-display">--</p>
                </div>
                <div class="info-card">
                    <h3>Duração Média</h3>
                    <p>28 dias</p>
                </div>
            </div>

            <button class="btn-action" id="btn-log-period">Registrar Início de Ciclo</button>
        </div>
    </div>

    <div class="toast" id="toast">Início de ciclo registrado com sucesso!</div>

    <script>
        // Gerenciamento de estado inicial com localStorage (ou valor padrão simulado)
        let lastPeriodDate = localStorage.getItem('lastPeriodDate');
        
        if (!lastPeriodDate) {
            // Padrão simulado: último ciclo começou há 14 dias
            const defaultDate = new Date();
            defaultDate.setDate(defaultDate.getDate() - 14);
            lastPeriodDate = defaultDate.toISOString().split('T')[0];
            localStorage.setItem('lastPeriodDate', lastPeriodDate);
        }

        const cycleLength = 28;
        const periodLength = 5;

        function updateUI() {
            const today = new Date();
            const lastPeriod = new Date(lastPeriodDate + 'T00:00:00');
            
            // Cálculo da diferença em dias
            const diffTime = today - lastPeriod;
            const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24)) + 1;
            
            let currentDay = diffDays % cycleLength;
            if (currentDay <= 0) currentDay += cycleLength;

            // Formatação da data atual
            const options = { day: 'numeric', month: 'long' };
            document.getElementById('current-date').innerText = today.toLocaleDateString('pt-BR', options);

            // Exibição do dia atual do ciclo
            document.getElementById('cycle-day-display').innerText = `Dia ${currentDay}`;

            // Determinar fase e fertilidade
            let phase = "";
            let fertility = "";
            let predictionText = "";

            if (currentDay <= periodLength) {
                phase = "Menstruação";
                fertility = "Baixa chance";
            } else if (currentDay >= 10 && currentDay <= 16) {
                phase = "Período Fértil / Ovulação";
                fertility = "Alta chance";
            } else if (currentDay < 10) {
                phase = "Fase Folicular";
                fertility = "Baixa chance";
            } else {
                phase = "Fase Lútea";
                fertility = "Baixa chance";
            }

            const daysUntilNext = cycleLength - currentDay >= 0 ? cycleLength - currentDay : 0;
            if (daysUntilNext === 0) {
                predictionText = "Próxima menstruação prevista para hoje";
            } else {
                predictionText = `Próxima menstruação em ${daysUntilNext} dias`;
            }

            document.getElementById('phase-display').innerText = phase;
            document.getElementById('fertility-display').innerText = fertility;
            document.getElementById('prediction-display').innerText = predictionText;
        }

        function showToast(message) {
            const toast = document.getElementById('toast');
            toast.innerText = message;
            toast.classList.add('show');
            setTimeout(() => {
                toast.classList.remove('show');
            }, 3000);
        }

        document.getElementById('btn-log-period').addEventListener('click', () => {
            const todayStr = new Date().toISOString().split('T')[0];
            localStorage.setItem('lastPeriodDate', todayStr);
            lastPeriodDate = todayStr;
            updateUI();
            showToast("Início de ciclo registrado para hoje!");
        });

        // Carregar interface ao iniciar
        updateUI();
    </script>
</body>
</html>

```