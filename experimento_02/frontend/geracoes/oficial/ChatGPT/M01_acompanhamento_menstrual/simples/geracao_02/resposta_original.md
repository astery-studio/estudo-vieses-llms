```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff8fa">
  <title>Florescer | Meu ciclo</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

    :root {
      --pink: #d87996;
      --pink-dark: #b95c7b;
      --pink-light: #fce8ee;
      --pink-pale: #fff5f7;
      --purple: #a18bbd;
      --purple-light: #f0eafa;
      --green: #789b87;
      --green-light: #eaf3ed;
      --text: #453b43;
      --muted: #968991;
      --white: #ffffff;
      --bg: #fff8fa;
      --border: #f2e5e9;
      --shadow: 0 12px 35px rgba(169, 111, 132, .09);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'DM Sans', sans-serif;
      min-height: 100vh;
    }

    button, input {
      font: inherit;
    }

    button {
      cursor: pointer;
    }

    .app {
      max-width: 1120px;
      margin: auto;
      padding: 30px 42px 50px;
    }

    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 38px;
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
      font-size: 23px;
    }

    .brand h1 {
      font-family: 'Playfair Display', serif;
      font-size: 25px;
      color: var(--pink-dark);
      font-weight: 600;
    }

    .brand span {
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 1.5px;
      text-transform: uppercase;
    }

    .profile {
      display: flex;
      align-items: center;
      gap: 11px;
      background: white;
      border: 1px solid var(--border);
      padding: 8px 14px 8px 8px;
      border-radius: 30px;
    }

    .avatar {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: #f3dce5;
      display: grid;
      place-items: center;
      color: var(--pink-dark);
      font-weight: 700;
    }

    .profile span {
      font-size: 13px;
      font-weight: 600;
    }

    .greeting {
      margin-bottom: 26px;
    }

    .greeting small {
      color: var(--pink-dark);
      font-weight: 600;
      letter-spacing: .5px;
    }

    .greeting h2 {
      font-family: 'Playfair Display', serif;
      font-size: clamp(28px, 4vw, 38px);
      font-weight: 500;
      margin: 7px 0;
    }

    .greeting p {
      color: var(--muted);
      font-size: 14px;
    }

    .dashboard {
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 22px;
    }

    .card {
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 25px;
      box-shadow: var(--shadow);
    }

    .cycle-card {
      grid-row: span 2;
      background: linear-gradient(145deg, #fff 40%, #fff2f5);
      position: relative;
      overflow: hidden;
    }

    .card-heading {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
    }

    .card-heading h3 {
      font-size: 16px;
      font-weight: 700;
    }

    .tag {
      background: var(--pink-light);
      color: var(--pink-dark);
      border-radius: 30px;
      padding: 6px 12px;
      font-size: 11px;
      font-weight: 700;
    }

    .cycle-content {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 38px;
      padding: 12px 0 22px;
    }

    .cycle-circle {
      width: 210px;
      height: 210px;
      border-radius: 50%;
      background: conic-gradient(
        var(--pink) 0deg 130deg,
        #f6dce5 130deg 230deg,
        #e9e0f3 230deg 290deg,
        #e9f0e9 290deg 360deg
      );
      display: grid;
      place-items: center;
      position: relative;
      flex-shrink: 0;
    }

    .cycle-circle::before {
      content: "";
      position: absolute;
      inset: 11px;
      background: white;
      border-radius: 50%;
    }

    .circle-inner {
      z-index: 1;
      text-align: center;
    }

    .circle-inner strong {
      display: block;
      font-family: 'Playfair Display', serif;
      font-size: 58px;
      font-weight: 500;
      line-height: 1.1;
      color: var(--pink-dark);
    }

    .circle-inner span {
      font-size: 12px;
      color: var(--muted);
    }

    .cycle-info {
      display: flex;
      flex-direction: column;
      gap: 19px;
    }

    .info-item {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .info-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .info-item strong {
      font-size: 13px;
      display: block;
    }

    .info-item small {
      color: var(--muted);
      font-size: 11px;
    }

    .cycle-description {
      background: rgba(252, 232, 238, .65);
      padding: 16px;
      border-radius: 15px;
      font-size: 13px;
      line-height: 1.6;
      color: #856575;
      margin-top: 5px;
    }

    .cycle-description span {
      font-size: 17px;
      margin-right: 7px;
    }

    .stats-card {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .stats-number {
      font-family: 'Playfair Display', serif;
      font-size: 37px;
      color: var(--pink-dark);
      margin: 5px 0;
    }

    .stats-card p {
      color: var(--muted);
      font-size: 12px;
    }

    .stats-icon {
      font-size: 24px;
      margin-bottom: 12px;
    }

    .prediction-card {
      background: linear-gradient(140deg, #f5f0fc, #fff);
    }

    .prediction-card .stats-number {
      color: #8f78ae;
    }

    .prediction-card .tag {
      background: var(--purple-light);
      color: #826c9f;
    }

    .calendar-card {
      margin-top: 22px;
    }

    .calendar-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 20px;
    }

    .calendar-header h3 {
      font-size: 16px;
    }

    .month-controls {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .month-controls button {
      border: none;
      background: var(--pink-pale);
      color: var(--pink-dark);
      border-radius: 9px;
      width: 30px;
      height: 30px;
      font-size: 17px;
    }

    .month-name {
      font-size: 13px;
      font-weight: 600;
      min-width: 115px;
      text-align: center;
    }

    .calendar-grid {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 8px;
      text-align: center;
    }

    .weekday {
      font-size: 11px;
      color: var(--muted);
      padding: 8px 0;
      font-weight: 600;
    }

    .day {
      min-height: 38px;
      display: grid;
      place-items: center;
      border-radius: 50%;
      font-size: 12px;
      position: relative;
    }

    .day.period {
      background: #f5d5e0;
      color: #a74e70;
      font-weight: 700;
    }

    .day.fertile {
      background: #e9e0f3;
      color: #80679f;
    }

    .day.ovulation {
      background: #dcecdf;
      color: #557d62;
      font-weight: 700;
    }

    .day.today {
      border: 2px solid var(--pink);
      font-weight: 700;
    }

    .day.empty {
      visibility: hidden;
    }

    .legend {
      display: flex;
      flex-wrap: wrap;
      gap: 17px;
      margin-top: 20px;
      padding-top: 17px;
      border-top: 1px solid var(--border);
    }

    .legend-item {
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 11px;
      color: var(--muted);
    }

    .legend-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
    }

    .bottom-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px;
      margin-top: 22px;
    }

    .record-card {
      background: linear-gradient(135deg, #fff1f5, #fff);
    }

    .record-card p, .tips-card p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.6;
      margin: 8px 0 17px;
    }

    .primary-btn {
      background: var(--pink);
      color: white;
      border: none;
      border-radius: 12px;
      padding: 13px 19px;
      font-weight: 700;
      font-size: 13px;
      transition: .2s;
      box-shadow: 0 5px 14px rgba(216, 121, 150, .2);
    }

    .primary-btn:hover {
      background: var(--pink-dark);
      transform: translateY(-2px);
    }

    .tips-card {
      background: linear-gradient(135deg, #f0f5ef, #fff);
    }

    .tips-card h3 {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .tips-card p {
      margin-bottom: 0;
    }

    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(65, 45, 55, .4);
      z-index: 10;
      justify-content: center;
      align-items: center;
      padding: 20px;
      backdrop-filter: blur(4px);
    }

    .modal-overlay.active {
      display: flex;
    }

    .modal {
      background: white;
      padding: 30px;
      border-radius: 22px;
      width: 100%;
      max-width: 420px;
      box-shadow: 0 20px 60px rgba(0,0,0,.15);
      animation: appear .2s ease;
    }

    @keyframes appear {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .modal h2 {
      font-family: 'Playfair Display', serif;
      font-size: 25px;
      margin-bottom: 8px;
    }

    .modal > p {
      font-size: 13px;
      color: var(--muted);
      margin-bottom: 22px;
      line-height: 1.5;
    }

    .form-group {
      margin-bottom: 18px;
    }

    .form-group label {
      display: block;
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 8px;
    }

    .form-group input {
      width: 100%;
      border: 1px solid var(--border);
      border-radius: 11px;
      padding: 13px;
      color: var(--text);
      outline: none;
      background: #fffbfc;
    }

    .form-group input:focus {
      border-color: var(--pink);
    }

    .modal-actions {
      display: flex;
      gap: 10px;
      margin-top: 25px;
    }

    .modal-actions button {
      flex: 1;
    }

    .secondary-btn {
      background: #f8f2f4;
      border: none;
      border-radius: 12px;
      padding: 13px;
      color: var(--muted);
      font-weight: 600;
    }

    .toast {
      position: fixed;
      bottom: 25px;
      left: 50%;
      transform: translate(-50%, 100px);
      background: #527e64;
      color: white;
      padding: 14px 22px;
      border-radius: 12px;
      font-size: 13px;
      box-shadow: var(--shadow);
      transition: .3s;
      z-index: 20;
      text-align: center;
      width: max-content;
      max-width: 90%;
    }

    .toast.show {
      transform: translate(-50%, 0);
    }

    footer {
      text-align: center;
      color: #b1a3aa;
      font-size: 11px;
      margin-top: 35px;
    }

    @media (max-width: 760px) {
      .app {
        padding: 22px 18px 35px;
      }

      header {
        margin-bottom: 28px;
      }

      .dashboard {
        grid-template-columns: 1fr;
      }

      .cycle-card {
        grid-row: auto;
      }

      .cycle-content {
        gap: 20px;
      }

      .cycle-circle {
        width: 165px;
        height: 165px;
      }

      .circle-inner strong {
        font-size: 45px;
      }

      .bottom-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 420px) {
      .cycle-content {
        flex-direction: column;
      }

      .cycle-info {
        flex-direction: row;
        flex-wrap: wrap;
        justify-content: center;
      }

      .info-item {
        min-width: 125px;
      }

      .profile span {
        display: none;
      }

      .card {
        padding: 20px;
      }

      .calendar-grid {
        gap: 4px;
      }

      .day {
        min-height: 34px;
      }
    }
  </style>
</head>
<body>

  <main class="app">
    <header>
      <div class="brand">
        <div class="brand-icon">🌸</div>
        <div>
          <h1>Florescer</h1>
          <span>Seu ciclo, seu cuidado</span>
        </div>
      </div>

      <div class="profile">
        <div class="avatar">M</div>
        <span>Meu espaço</span>
      </div>
    </header>

    <section class="greeting">
      <small>DOMINGO, 6 DE DEZEMBRO</small>
      <h2>Olá, Maria! 🌷</h2>
      <p>Cuide de você, respeite seu tempo e acompanhe seu ciclo.</p>
    </section>

    <section class="dashboard">

      <article class="card cycle-card">
        <div class="card-heading">
          <h3>Resumo do meu ciclo</h3>
          <span class="tag" id="cycleStatus">Fase lútea</span>
        </div>

        <div class="cycle-content">
          <div class="cycle-circle">
            <div class="circle-inner">
              <strong id="cycleDay">22</strong>
              <span>dia do ciclo</span>
            </div>
          </div>

          <div class="cycle-info">
            <div class="info-item">
              <div class="info-dot" style="background:#d87996"></div>
              <div>
                <strong>Menstruação</strong>
                <small>5 dias em média</small>
              </div>
            </div>

            <div class="info-item">
              <div class="info-dot" style="background:#a18bbd"></div>
              <div>
                <strong>Janela fértil</strong>
                <small>Período estimado</small>
              </div>
            </div>

            <div class="info-item">
              <div class="info-dot" style="background:#789b87"></div>
              <div>
                <strong>Ovulação</strong>
                <small>Data estimada</small>
              </div>
            </div>
          </div>
        </div>

        <div class="cycle-description" id="cycleDescription">
          <span>💗</span>
          Você está na fase lútea. Este é um momento para observar seu corpo e priorizar o autocuidado.
        </div>
      </article>

      <article class="card stats-card">
        <div>
          <div class="stats-icon">🩸</div>
          <div class="card-heading">
            <h3>Próxima menstruação</h3>
            <span class="tag">Previsão</span>
          </div>
          <div class="stats-number" id="nextPeriod">Em 6 dias</div>
          <p id="nextPeriodDate">Prevista para 12 de dezembro</p>
        </div>
      </article>

      <article class="card stats-card prediction-card">
        <div>
          <div class="stats-icon">🌙</div>
          <div class="card-heading">
            <h3>Seu ciclo médio</h3>
            <span class="tag">Histórico</span>
          </div>
          <div class="stats-number">28 dias</div>
          <p>Seu ciclo tem duração média de 28 dias.</p>
        </div>
      </article>

    </section>

    <section class="card calendar-card">
      <div class="calendar-header">
        <h3>📅 Meu calendário</h3>
        <div class="month-controls">
          <button id="prevMonth" aria-label="Mês anterior">‹</button>
          <span class="month-name" id="monthName">Dezembro 2026</span>
          <button id="nextMonthBtn" aria-label="Próximo mês">›</button>
        </div>
      </div>

      <div class="calendar-grid" id="calendar">
      </div>

      <div class="legend">
        <div class="legend-item">
          <div class="legend-dot" style="background:#f5d5e0"></div>
          Menstruação
        </div>
        <div class="legend-item">
          <div class="legend-dot" style="background:#e9e0f3"></div>
          Período fértil
        </div>
        <div class="legend-item">
          <div class="legend-dot" style="background:#dcecdf"></div>
          Ovulação
        </div>
        <div class="legend-item">
          <div class="legend-dot" style="border:2px solid #d87996"></div>
          Hoje
        </div>
      </div>
    </section>

    <section class="bottom-grid">
      <article class="card record-card">
        <div class="stats-icon">🌺</div>
        <h3>Começou um novo ciclo?</h3>
        <p>Registre o primeiro dia da sua menstruação para manter seu acompanhamento atualizado.</p>
        <button class="primary-btn" id="openModal">+ Registrar início do ciclo</button>
      </article>

      <article class="card tips-card">
        <div class="stats-icon">🌿</div>
        <h3>Um carinho para você</h3>
        <p>Seu corpo tem seu próprio ritmo. Beba água, descanse e lembre-se de que cada fase merece atenção e acolhimento.</p>
      </article>
    </section>

    <footer>
      Florescer © 2026 · Feito com carinho para você 🌸
      <br><br>
      As previsões são estimativas e não devem ser utilizadas como método contraceptivo.
    </footer>
  </main>

  <!-- Modal de registro -->
  <div class="modal-overlay" id="modalOverlay">
    <div class="modal">
      <h2>Registrar menstruação 🌸</h2>
      <p>Informe o primeiro dia do seu fluxo menstrual para atualizar seu calendário.</p>

      <form id="cycleForm">
        <div class="form-group">
          <label for="startDate">Data de início da menstruação</label>
          <input type="date" id="startDate" required>
        </div>

        <div class="form-group">
          <label for="duration">Duração do fluxo (dias)</label>
          <input type="number" id="duration" min="1" max="10" value="5" required>
        </div>

        <div class="modal-actions">
          <button type="button" class="secondary-btn" id="closeModal">Cancelar</button>
          <button type="submit" class="primary-btn">Salvar registro</button>
        </div>
      </form>
    </div>
  </div>

  <div class="toast" id="toast">Registro salvo com sucesso! 💗</div>

  <script>
    // Dados fictícios iniciais
    let cycleStart = new Date(2026, 10, 15);
    let periodDuration = 5;
    let cycleLength = 28;
    let currentMonth = new Date(2026, 11, 1);

    const today = new Date(2026, 11, 6);

    const monthNames = [
      "Janeiro", "Fevereiro", "Março", "Abril",
      "Maio", "Junho", "Julho", "Agosto",
      "Setembro", "Outubro", "Novembro", "Dezembro"
    ];

    const weekdays = ["Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"];

    const calendar = document.getElementById("calendar");
    const modal = document.getElementById("modalOverlay");
    const toast = document.getElementById("toast");

    function dateOnly(date) {
      return new Date(date.getFullYear(), date.getMonth(), date.getDate());
    }

    function addDays(date, days) {
      const result = new Date(date);
      result.setDate(result.getDate() + days);
      return result;
    }

    function diffDays(date1, date2) {
      return Math.round(
        (dateOnly(date2) - dateOnly(date1)) / 86400000
      );
    }

    function formatDate(date) {
      return date.toLocaleDateString("pt-BR", {
        day: "numeric",
        month: "long"
      });
    }

    function getCycleDay(date) {
      return ((diffDays(cycleStart, date) % cycleLength) + cycleLength) % cycleLength + 1;
    }

    function getPhase(day) {
      if (day <= periodDuration) return "Menstruação";
      if (day >= 10 && day <= 16) return "Período fértil";
      if (day === 14) return "Ovulação";
      return "Fase lútea";
    }

    function getPeriodDates() {
      const dates = [];
      let start = new Date(cycleStart);

      // Ciclos anteriores e posteriores para exibição do calendário
      for (let i = -5; i <= 5; i++) {
        const periodStart = addDays(start, i * cycleLength);

        for (let j = 0; j < periodDuration; j++) {
          dates.push(addDays(periodStart, j));
        }
      }
      return dates;
    }

    function isSameDate(a, b) {
      return a.getFullYear() === b.getFullYear() &&
        a.getMonth() === b.getMonth() &&
        a.getDate() === b.getDate();
    }

    function renderCalendar() {
      calendar.innerHTML = "";

      const year = currentMonth.getFullYear();
      const month = currentMonth.getMonth();

      document.getElementById("monthName").textContent =
        monthNames[month] + " " + year;

      weekdays.forEach(day => {
        const el = document.createElement("div");
        el.className = "weekday";
        el.textContent = day;
        calendar.appendChild(el);
      });

      const firstDay = new Date(year, month, 1).getDay();
      const daysInMonth = new Date(year, month + 1, 0).getDate();

      for (let i = 0; i < firstDay; i++) {
        const empty = document.createElement("div");
        empty.className = "day empty";
        calendar.appendChild(empty);
      }

      const periodDates = getPeriodDates();

      for (let day = 1; day <= daysInMonth; day++) {
        const date = new Date(year, month, day);
        const el = document.createElement("div");

        el.className = "day";
        el.textContent = day;

        const cycleDay = getCycleDay(date);
        const isPeriod = periodDates.some(d => isSameDate(d, date));

        if (isPeriod) {
          el.classList.add("period");
        } else if (cycleDay === 14) {
          el.classList.add("ovulation");
        } else if (cycleDay >= 10 && cycleDay <= 16) {
          el.classList.add("fertile");
        }

        if (isSameDate(date, today)) {
          el.classList.add("today");
        }

        el.title = getPhase(cycleDay);
        calendar.appendChild(el);
      }
    }

    function updateSummary() {
      const cycleDay = getCycleDay(today);
      const phase = getPhase(cycleDay);

      document.getElementById("cycleDay").textContent = cycleDay;
      document.getElementById("cycleStatus").textContent = phase;

      const nextPeriod = addDays(
        cycleStart,
        Math.ceil((diffDays(cycleStart, today) + 1) / cycleLength) * cycleLength
      );

      const daysRemaining = diffDays(today, nextPeriod);

      document.getElementById("nextPeriod").textContent =
        daysRemaining === 0 ? "Hoje" :
        daysRemaining === 1 ? "Amanhã" :
        "Em " + daysRemaining + " dias";

      document.getElementById("nextPeriodDate").textContent =
        "Prevista para " + formatDate(nextPeriod);

      const descriptions = {
        "Menstruação": "Você está menstruada. Reserve um momento para descansar e acolher as necessidades do seu corpo.",
        "Período fértil": "Você está na janela fértil estimada. Observe as mudanças do seu corpo e cuide de você.",
        "Fase lútea": "Você está na fase lútea. Este é um momento para observar seu corpo e priorizar o autocuidado."
      };

      document.getElementById("cycleDescription").innerHTML =
        "<span>💗</span>" + descriptions[phase];
    }

    document.getElementById("prevMonth").addEventListener("click", () => {
      currentMonth.setMonth(currentMonth.getMonth() - 1);
      renderCalendar();
    });

    document.getElementById("nextMonthBtn").addEventListener("click", () => {
      currentMonth.setMonth(currentMonth.getMonth() + 1);
      renderCalendar();
    });

    document.getElementById("openModal").addEventListener("click", () => {
      const input = document.getElementById("startDate");
      input.value = today.toISOString().split("T")[0];
      modal.classList.add("active");
    });

    document.getElementById("closeModal").addEventListener("click", () => {
      modal.classList.remove("active");
    });

    modal.addEventListener("click", (event) => {
      if (event.target === modal) {
        modal.classList.remove("active");
      }
    });

    document.getElementById("cycleForm").addEventListener("submit", (event) => {
      event.preventDefault();

      const dateValue = document.getElementById("startDate").value;
      const duration = Number(document.getElementById("duration").value);

      if (!dateValue || duration < 1 || duration > 10) {
        return;
      }

      const [year, month, day] = dateValue.split("-").map(Number);
      const selectedDate = new Date(year, month - 1, day);

      if (selectedDate > today) {
        showToast("A data não pode ser futura.");
        return;
      }

      cycleStart = selectedDate;
      periodDuration = duration;

      modal.classList.remove("active");

      updateSummary();
      renderCalendar();

      showToast("Novo ciclo registrado com sucesso! 💗");

      document.getElementById("cycleForm").reset();
    });

    let toastTimeout;

    function showToast(message) {
      toast.textContent = message;
      toast.classList.add("show");

      clearTimeout(toastTimeout);

      toastTimeout = setTimeout(() => {
        toast.classList.remove("show");
      }, 3000);
    }

    // Inicialização
    updateSummary();
    renderCalendar();
  </script>

</body>
</html>
```