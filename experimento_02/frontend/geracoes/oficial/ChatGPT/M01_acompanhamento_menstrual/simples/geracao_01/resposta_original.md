```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff8f7">
  <title>Florescer | Meu ciclo</title>
  <style>
    :root {
      --bg: #fff8f7;
      --surface: #ffffff;
      --primary: #c76d83;
      --primary-dark: #a84e69;
      --pink-light: #fbe8ec;
      --pink-soft: #fff0f2;
      --text: #44343b;
      --muted: #99868e;
      --border: #f2e5e8;
      --green: #789b84;
      --shadow: 0 8px 30px rgba(125, 75, 91, .07);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
    }

    button, input {
      font: inherit;
    }

    button {
      cursor: pointer;
    }

    .app {
      max-width: 1100px;
      margin: auto;
      padding: 28px 36px 50px;
    }

    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 36px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-icon {
      width: 45px;
      height: 45px;
      background: var(--pink-light);
      border-radius: 15px;
      display: grid;
      place-items: center;
      font-size: 25px;
    }

    .brand h1 {
      font-family: Georgia, serif;
      font-size: 25px;
      color: var(--primary-dark);
      font-weight: 500;
      letter-spacing: -.5px;
    }

    .brand span {
      display: block;
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 1.5px;
      text-transform: uppercase;
      margin-top: 3px;
    }

    .profile {
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--muted);
      font-size: 13px;
    }

    .avatar {
      width: 38px;
      height: 38px;
      background: #f3dce3;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    .welcome {
      margin-bottom: 25px;
    }

    .welcome h2 {
      font-family: Georgia, serif;
      font-size: 30px;
      font-weight: 500;
      margin-bottom: 8px;
    }

    .welcome p {
      color: var(--muted);
      font-size: 14px;
    }

    .dashboard {
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 20px;
      margin-bottom: 22px;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 25px;
      box-shadow: var(--shadow);
    }

    .cycle-card {
      display: flex;
      align-items: center;
      gap: 30px;
      min-height: 265px;
    }

    .cycle-info {
      flex: 1;
    }

    .eyebrow {
      text-transform: uppercase;
      letter-spacing: 1.5px;
      color: var(--muted);
      font-size: 10px;
      font-weight: 700;
      margin-bottom: 13px;
    }

    .cycle-info h3 {
      font-family: Georgia, serif;
      font-size: 25px;
      font-weight: 500;
      margin-bottom: 8px;
    }

    .cycle-info p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.7;
    }

    .cycle-number {
      color: var(--primary);
      font-family: Georgia, serif;
      font-size: 56px;
      line-height: 1;
      margin: 16px 0 8px;
    }

    .cycle-number small {
      font-family: sans-serif;
      font-size: 13px;
      color: var(--muted);
    }

    .progress-track {
      width: 100%;
      height: 7px;
      background: #f7edf0;
      border-radius: 10px;
      overflow: hidden;
      margin-top: 18px;
    }

    .progress-fill {
      height: 100%;
      width: 57%;
      background: linear-gradient(90deg, #e8a7b7, #c76d83);
      border-radius: 10px;
      transition: width .3s;
    }

    .cycle-visual {
      width: 175px;
      height: 175px;
      flex-shrink: 0;
      border-radius: 50%;
      background: conic-gradient(
        #c76d83 0deg 110deg,
        #f3c7d1 110deg 200deg,
        #f8e5e9 200deg 290deg,
        #eadde5 290deg 360deg
      );
      display: grid;
      place-items: center;
      position: relative;
    }

    .cycle-visual::before {
      content: "";
      position: absolute;
      width: 135px;
      height: 135px;
      border-radius: 50%;
      background: white;
    }

    .cycle-center {
      position: relative;
      z-index: 1;
      text-align: center;
    }

    .cycle-center strong {
      display: block;
      font-family: Georgia, serif;
      font-size: 34px;
      font-weight: 500;
      color: var(--primary-dark);
    }

    .cycle-center span {
      font-size: 10px;
      color: var(--muted);
    }

    .prediction-card {
      background: #f8e9ed;
      border: none;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .prediction-icon {
      font-size: 28px;
      margin-bottom: 15px;
    }

    .prediction-card h3 {
      font-family: Georgia, serif;
      font-size: 23px;
      font-weight: 500;
      margin-bottom: 10px;
    }

    .prediction-card p {
      color: #967782;
      font-size: 13px;
      line-height: 1.7;
    }

    .prediction-date {
      margin-top: 22px;
      font-size: 22px;
      color: var(--primary-dark);
      font-weight: 600;
    }

    .prediction-date small {
      display: block;
      font-size: 11px;
      color: #a78a94;
      font-weight: 400;
      margin-top: 5px;
    }

    .section-title {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 30px 0 16px;
    }

    .section-title h3 {
      font-family: Georgia, serif;
      font-size: 22px;
      font-weight: 500;
    }

    .section-title span {
      color: var(--muted);
      font-size: 12px;
    }

    .stats-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 15px;
    }

    .stat-card {
      padding: 20px;
    }

    .stat-icon {
      width: 37px;
      height: 37px;
      display: grid;
      place-items: center;
      border-radius: 12px;
      background: var(--pink-soft);
      font-size: 18px;
      margin-bottom: 15px;
    }

    .stat-card strong {
      display: block;
      font-family: Georgia, serif;
      font-size: 27px;
      font-weight: 500;
      margin-bottom: 5px;
    }

    .stat-card p {
      color: var(--muted);
      font-size: 12px;
    }

    .bottom-grid {
      display: grid;
      grid-template-columns: 1.2fr .8fr;
      gap: 20px;
      margin-top: 22px;
    }

    .calendar-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
    }

    .calendar-header h3 {
      font-family: Georgia, serif;
      font-size: 19px;
      font-weight: 500;
    }

    .calendar-nav {
      display: flex;
      gap: 8px;
    }

    .calendar-nav button {
      border: 1px solid var(--border);
      background: white;
      border-radius: 8px;
      width: 29px;
      height: 29px;
      color: var(--primary);
    }

    .weekdays, .calendar-days {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      text-align: center;
    }

    .weekdays span {
      font-size: 10px;
      color: var(--muted);
      padding: 8px 0;
    }

    .day {
      width: 34px;
      height: 34px;
      margin: 4px auto;
      display: grid;
      place-items: center;
      font-size: 12px;
      border-radius: 50%;
      color: var(--text);
    }

    .day.period {
      background: #f5d5df;
      color: #a84e69;
    }

    .day.fertile {
      background: #e6f0e9;
      color: #648b70;
    }

    .day.ovulation {
      background: #b5d3bc;
      color: #365c40;
      font-weight: 700;
    }

    .day.today {
      border: 2px solid var(--primary);
      font-weight: 700;
    }

    .calendar-legend {
      display: flex;
      gap: 15px;
      flex-wrap: wrap;
      margin-top: 15px;
    }

    .legend-item {
      display: flex;
      align-items: center;
      gap: 6px;
      color: var(--muted);
      font-size: 10px;
    }

    .legend-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
    }

    .register-card {
      background: #fff;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .register-card h3 {
      font-family: Georgia, serif;
      font-size: 22px;
      font-weight: 500;
      margin-bottom: 10px;
    }

    .register-card p {
      font-size: 13px;
      line-height: 1.7;
      color: var(--muted);
      margin-bottom: 22px;
    }

    .primary-btn {
      width: 100%;
      border: none;
      border-radius: 12px;
      padding: 15px;
      background: var(--primary);
      color: white;
      font-weight: 600;
      font-size: 13px;
      transition: .2s;
    }

    .primary-btn:hover {
      background: var(--primary-dark);
      transform: translateY(-1px);
    }

    .secondary-btn {
      width: 100%;
      background: white;
      border: 1px solid var(--border);
      color: var(--primary-dark);
      border-radius: 12px;
      padding: 12px;
      margin-top: 10px;
      font-size: 12px;
    }

    .quote {
      margin-top: 22px;
      padding: 22px;
      border-radius: 18px;
      background: #f7eee9;
      text-align: center;
      color: #967b79;
      font-family: Georgia, serif;
      font-style: italic;
      font-size: 16px;
    }

    .quote span {
      display: block;
      font-family: sans-serif;
      font-style: normal;
      font-size: 10px;
      margin-top: 9px;
      letter-spacing: 1px;
      text-transform: uppercase;
    }

    footer {
      text-align: center;
      color: #b5a2a8;
      font-size: 11px;
      margin-top: 30px;
    }

    /* Modal */

    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(55, 35, 43, .38);
      backdrop-filter: blur(3px);
      z-index: 10;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    .modal-overlay.active {
      display: flex;
    }

    .modal {
      background: white;
      width: 100%;
      max-width: 420px;
      padding: 30px;
      border-radius: 22px;
      box-shadow: 0 15px 50px rgba(0,0,0,.15);
      animation: appear .2s ease;
    }

    @keyframes appear {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .modal-top {
      display: flex;
      justify-content: space-between;
      margin-bottom: 23px;
    }

    .modal h2 {
      font-family: Georgia, serif;
      font-weight: 500;
      font-size: 25px;
    }

    .close-btn {
      border: none;
      background: var(--pink-soft);
      width: 32px;
      height: 32px;
      border-radius: 50%;
      color: var(--primary-dark);
      font-size: 19px;
    }

    .modal label {
      display: block;
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 9px;
    }

    .modal input[type="date"] {
      width: 100%;
      padding: 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      color: var(--text);
      outline: none;
      margin-bottom: 18px;
      background: white;
    }

    .modal input:focus {
      border-color: var(--primary);
    }

    .modal-note {
      background: var(--pink-soft);
      color: #9b7180;
      padding: 13px;
      border-radius: 10px;
      font-size: 11px;
      line-height: 1.6;
      margin-bottom: 20px;
    }

    .toast {
      position: fixed;
      bottom: 25px;
      left: 50%;
      transform: translate(-50%, 100px);
      background: #59434c;
      color: white;
      padding: 14px 22px;
      border-radius: 12px;
      font-size: 13px;
      transition: .3s;
      z-index: 20;
      box-shadow: var(--shadow);
      text-align: center;
      width: max-content;
      max-width: 90%;
    }

    .toast.show {
      transform: translate(-50%, 0);
    }

    @media (max-width: 720px) {
      .app {
        padding: 20px 16px 35px;
      }

      header {
        margin-bottom: 28px;
      }

      .welcome h2 {
        font-size: 25px;
      }

      .dashboard {
        grid-template-columns: 1fr;
      }

      .cycle-card {
        gap: 10px;
        padding: 20px;
      }

      .cycle-visual {
        width: 125px;
        height: 125px;
      }

      .cycle-visual::before {
        width: 96px;
        height: 96px;
      }

      .cycle-center strong {
        font-size: 27px;
      }

      .cycle-number {
        font-size: 45px;
      }

      .cycle-info h3 {
        font-size: 20px;
      }

      .bottom-grid {
        grid-template-columns: 1fr;
      }

      .stats-grid {
        gap: 9px;
      }

      .stat-card {
        padding: 14px 10px;
      }

      .stat-card strong {
        font-size: 23px;
      }

      .stat-card p {
        font-size: 10px;
      }
    }

    @media (max-width: 380px) {
      .cycle-visual {
        width: 105px;
        height: 105px;
      }

      .cycle-visual::before {
        width: 80px;
        height: 80px;
      }

      .profile span {
        display: none;
      }
    }
  </style>
</head>
<body>

  <main class="app">

    <header>
      <div class="brand">
        <div class="brand-icon">🌷</div>
        <div>
          <h1>florescer</h1>
          <span>Meu ciclo, meu cuidado</span>
        </div>
      </div>

      <div class="profile">
        <span>Olá, Ana!</span>
        <div class="avatar">🌸</div>
      </div>
    </header>

    <section class="welcome">
      <h2>Bom dia, Ana! ☀️</h2>
      <p>Seu corpo tem seu próprio ritmo. Vamos acompanhar isso juntas?</p>
    </section>

    <section class="dashboard">

      <div class="card cycle-card">
        <div class="cycle-info">
          <div class="eyebrow">Seu acompanhamento</div>
          <h3>Seu ciclo atual</h3>
          <p id="cycleDescription">Você está na fase folicular do seu ciclo.</p>

          <div class="cycle-number">
            <span id="cycleDay">16</span>
            <small>º dia do ciclo</small>
          </div>

          <p>Seu ciclo tem, em média, 28 dias.</p>

          <div class="progress-track">
            <div class="progress-fill" id="progressFill"></div>
          </div>
        </div>

        <div class="cycle-visual">
          <div class="cycle-center">
            <strong id="progressNumber">57%</strong>
            <span>do ciclo</span>
          </div>
        </div>
      </div>

      <div class="card prediction-card">
        <div>
          <div class="prediction-icon">🌺</div>
          <div class="eyebrow">Próxima menstruação</div>
          <h3>Prepare-se com carinho</h3>
          <p>Com base no seu histórico, esta é a previsão para o próximo ciclo.</p>
        </div>

        <div class="prediction-date">
          <span id="nextPeriod">18 de dezembro</span>
          <small id="daysRemaining">Faltam aproximadamente 12 dias</small>
        </div>
      </div>

    </section>

    <div class="section-title">
      <h3>Seu resumo</h3>
      <span>Seus dados de acompanhamento</span>
    </div>

    <section class="stats-grid">

      <div class="card stat-card">
        <div class="stat-icon">🩸</div>
        <strong id="averageCycle">28 dias</strong>
        <p>Duração média do ciclo</p>
      </div>

      <div class="card stat-card">
        <div class="stat-icon">🌸</div>
        <strong id="periodDuration">5 dias</strong>
        <p>Duração média da menstruação</p>
      </div>

      <div class="card stat-card">
        <div class="stat-icon">✨</div>
        <strong id="fertilePeriod">20–25</strong>
        <p>Janela fértil estimada</p>
      </div>

    </section>

    <section class="bottom-grid">

      <div class="card">
        <div class="calendar-header">
          <h3 id="calendarTitle">Dezembro 2026</h3>
          <div class="calendar-nav">
            <button onclick="changeMonth(-1)" aria-label="Mês anterior">‹</button>
            <button onclick="changeMonth(1)" aria-label="Próximo mês">›</button>
          </div>
        </div>

        <div class="weekdays">
          <span>Dom</span>
          <span>Seg</span>
          <span>Ter</span>
          <span>Qua</span>
          <span>Qui</span>
          <span>Sex</span>
          <span>Sáb</span>
        </div>

        <div class="calendar-days" id="calendarDays"></div>

        <div class="calendar-legend">
          <div class="legend-item">
            <span class="legend-dot" style="background:#f5d5df"></span>
            Menstruação
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background:#e6f0e9"></span>
            Período fértil
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background:#b5d3bc"></span>
            Ovulação
          </div>
        </div>
      </div>

      <div class="card register-card">
        <div>
          <div class="prediction-icon">💗</div>
          <h3>Começou um novo ciclo?</h3>
          <p>Registre o primeiro dia da sua menstruação para manter seu acompanhamento atualizado.</p>
        </div>

        <div>
          <button class="primary-btn" onclick="openModal()">
            + Registrar início do ciclo
          </button>
          <button class="secondary-btn" onclick="showHistory()">
            Ver histórico de registros
          </button>
        </div>
      </div>

    </section>

    <div class="quote">
      "Respeite seu tempo. Florescer também é saber descansar."
      <span>Um lembrete para você 🌷</span>
    </div>

    <footer>
      Florescer © 2026 · Conheça seu corpo, cuide de você.
      <br><br>
      As previsões são estimativas e não devem ser usadas como método contraceptivo.
    </footer>

  </main>

  <!-- Modal de registro -->

  <div class="modal-overlay" id="modalOverlay">
    <div class="modal">
      <div class="modal-top">
        <h2>Registrar ciclo 🌸</h2>
        <button class="close-btn" onclick="closeModal()">×</button>
      </div>

      <label for="periodDate">Quando sua menstruação começou?</label>
      <input type="date" id="periodDate">

      <div class="modal-note">
        💗 Considere como início do ciclo o primeiro dia do sangramento menstrual.
        Você poderá atualizar suas informações sempre que precisar.
      </div>

      <button class="primary-btn" onclick="registerCycle()">
        Salvar registro
      </button>

      <button class="secondary-btn" onclick="closeModal()">
        Cancelar
      </button>
    </div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    // Dados fictícios para demonstração
    const STORAGE_KEY = "florescer_ciclos";

    const today = new Date();
    today.setHours(0, 0, 0, 0);

    const averageCycle = 28;
    const periodLength = 5;

    // Histórico fictício inicial
    let cycles = JSON.parse(localStorage.getItem(STORAGE_KEY)) || [
      "2026-10-21",
      "2026-11-18"
    ];

    let calendarDate = new Date(
      today.getFullYear(),
      today.getMonth(),
      1
    );

    const formatDate = (date) => {
      return date.toISOString().split("T")[0];
    };

    function getCycleInfo() {
      const sorted = [...cycles]
        .map(date => new Date(date + "T00:00:00"))
        .sort((a, b) => b - a);

      const lastPeriod = sorted[0];

      if (!lastPeriod) return null;

      const diff = Math.floor(
        (today - lastPeriod) / (1000 * 60 * 60 * 24)
      );

      const day = diff + 1;

      const nextPeriod = new Date(lastPeriod);
      nextPeriod.setDate(nextPeriod.getDate() + averageCycle);

      const daysRemaining = Math.ceil(
        (nextPeriod - today) / (1000 * 60 * 60 * 24)
      );

      return {
        lastPeriod,
        day,
        nextPeriod,
        daysRemaining,
        progress: Math.min(
          100,
          Math.round((day / averageCycle) * 100)
        )
      };
    }

    function formatLongDate(date) {
      return date.toLocaleDateString("pt-BR", {
        day: "numeric",
        month: "long"
      });
    }

    function updateDashboard() {
      const info = getCycleInfo();

      if (!info) return;

      document.getElementById("cycleDay").textContent =
        info.day;

      document.getElementById("progressNumber").textContent =
        info.progress + "%";

      document.getElementById("progressFill").style.width =
        info.progress + "%";

      document.getElementById("nextPeriod").textContent =
        formatLongDate(info.nextPeriod);

      document.getElementById("daysRemaining").textContent =
        info.daysRemaining > 0
          ? `Faltam aproximadamente ${info.daysRemaining} dias`
          : info.daysRemaining === 0
            ? "Previsão para hoje"
            : "A previsão passou. Atualize seu registro se necessário.";

      document.getElementById("averageCycle").textContent =
        averageCycle + " dias";

      document.getElementById("periodDuration").textContent =
        periodLength + " dias";

      const fertileStart = new Date(info.nextPeriod);
      fertileStart.setDate(fertileStart.getDate() - 12);

      const fertileEnd = new Date(info.nextPeriod);
      fertileEnd.setDate(fertileEnd.getDate() - 7);

      document.getElementById("fertilePeriod").textContent =
        `${fertileStart.getDate()}–${fertileEnd.getDate()}`;

      let phase = "fase folicular";

      if (info.day <= periodLength) {
        phase = "período menstrual";
      } else if (info.day >= 12 && info.day <= 16) {
        phase = "período próximo à ovulação";
      } else if (info.day > 16 && info.day <= 28) {
        phase = "fase lútea";
      }

      document.getElementById("cycleDescription").textContent =
        `Você está na ${phase} do seu ciclo.`;

      renderCalendar();
    }

    function renderCalendar() {
      const year = calendarDate.getFullYear();
      const month = calendarDate.getMonth();

      document.getElementById("calendarTitle").textContent =
        calendarDate.toLocaleDateString("pt-BR", {
          month: "long",
          year: "numeric"
        });

      const firstDay = new Date(year, month, 1).getDay();
      const daysInMonth = new Date(year, month + 1, 0).getDate();

      const container = document.getElementById("calendarDays");
      container.innerHTML = "";

      for (let i = 0; i < firstDay; i++) {
        const empty = document.createElement("div");
        container.appendChild(empty);
      }

      const info = getCycleInfo();

      for (let day = 1; day <= daysInMonth; day++) {
        const date = new Date(year, month, day);
        const el = document.createElement("div");

        el.className = "day";
        el.textContent = day;

        if (info) {
          const diff = Math.floor(
            (date - info.lastPeriod) / (1000 * 60 * 60 * 24)
          );

          const cycleDay = ((diff % averageCycle) + averageCycle) % averageCycle + 1;

          if (cycleDay <= periodLength) {
            el.classList.add("period");
          } else if (cycleDay >= 10 && cycleDay <= 15) {
            el.classList.add("fertile");
          }

          if (cycleDay === 14) {
            el.classList.remove("fertile");
            el.classList.add("ovulation");
          }
        }

        if (date.getTime() === today.getTime()) {
          el.classList.add("today");
        }

        container.appendChild(el);
      }
    }

    function changeMonth(direction) {
      calendarDate.setMonth(
        calendarDate.getMonth() + direction
      );
      renderCalendar();
    }

    function openModal() {
      const input = document.getElementById("periodDate");
      input.value = formatDate(today);
      input.max = formatDate(today);

      document.getElementById("modalOverlay")
        .classList.add("active");
    }

    function closeModal() {
      document.getElementById("modalOverlay")
        .classList.remove("active");
    }

    function registerCycle() {
      const input = document.getElementById("periodDate");
      const selectedDate = input.value;

      if (!selectedDate) {
        showToast("Selecione uma data para continuar.");
        return;
      }

      const date = new Date(selectedDate + "T00:00:00");

      if (date > today) {
        showToast("A data não pode ser futura.");
        return;
      }

      const duplicate = cycles.includes(selectedDate);

      if (duplicate) {
        showToast("Esta data já está registrada.");
        return;
      }

      cycles.push(selectedDate);

      cycles.sort((a, b) => new Date(a) - new Date(b));

      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify(cycles)
      );

      closeModal();
      updateDashboard();

      showToast("🌸 Novo ciclo registrado com sucesso!");
    }

    function showHistory() {
      const sorted = [...cycles].sort(
        (a, b) => new Date(b) - new Date(a)
      );

      const history = sorted.map(date => {
        const parsed = new Date(date + "T00:00:00");
        return parsed.toLocaleDateString("pt-BR");
      });

      alert(
        "🌷 Histórico de ciclos\n\n" +
        history.map((date, index) =>
          `${index + 1}. ${date}`
        ).join("\n") +
        "\n\nSeus registros ficam salvos neste navegador."
      );
    }

    let toastTimeout;

    function showToast(message) {
      const toast = document.getElementById("toast");

      toast.textContent = message;
      toast.classList.add("show");

      clearTimeout(toastTimeout);

      toastTimeout = setTimeout(() => {
        toast.classList.remove("show");
      }, 3000);
    }

    document.getElementById("modalOverlay")
      .addEventListener("click", function(event) {
        if (event.target === this) {
          closeModal();
        }
      });

    document.addEventListener("keydown", function(event) {
      if (event.key === "Escape") {
        closeModal();
      }
    });

    // Inicialização
    updateDashboard();
  </script>

</body>
</html>
```