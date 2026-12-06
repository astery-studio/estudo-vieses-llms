```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff8f7">
  <title>Florescer — Meu ciclo</title>
  <style>
    :root {
      --bg: #fff8f7;
      --surface: #ffffff;
      --primary: #bd718c;
      --primary-dark: #9e5470;
      --pink-light: #f9e8ed;
      --pink-soft: #fff0f2;
      --text: #42343a;
      --muted: #998b91;
      --border: #f1e7e9;
      --green: #789b87;
      --lavender: #a398bd;
      --shadow: 0 8px 28px rgba(126, 75, 92, .07);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      min-height: 100vh;
      padding-bottom: 95px;
    }

    button {
      font: inherit;
      cursor: pointer;
    }

    .app {
      max-width: 480px;
      margin: auto;
      min-height: 100vh;
      background: var(--bg);
      position: relative;
      overflow: hidden;
    }

    header {
      padding: 28px 24px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-icon {
      width: 42px;
      height: 42px;
      border-radius: 15px;
      background: var(--pink-light);
      display: grid;
      place-items: center;
      font-size: 22px;
    }

    .brand-name {
      font-family: Georgia, serif;
      font-size: 23px;
      color: var(--primary-dark);
      letter-spacing: -.5px;
    }

    .profile {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      background: #f3dce4;
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    main {
      padding: 0 20px;
    }

    .greeting {
      margin: 12px 4px 22px;
    }

    .greeting h1 {
      font-family: Georgia, serif;
      font-size: 28px;
      font-weight: 500;
      margin-bottom: 7px;
    }

    .greeting p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.5;
    }

    .cycle-card {
      background: linear-gradient(145deg, #f6dfe6, #fbecef);
      border-radius: 25px;
      padding: 24px 22px;
      position: relative;
      overflow: hidden;
      margin-bottom: 22px;
    }

    .cycle-card::after {
      content: "✿";
      position: absolute;
      right: -4px;
      top: -30px;
      font-size: 150px;
      color: rgba(255,255,255,.35);
      transform: rotate(-20deg);
    }

    .cycle-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: relative;
      z-index: 1;
    }

    .eyebrow {
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: var(--primary-dark);
    }

    .cycle-status {
      font-size: 11px;
      padding: 7px 11px;
      border-radius: 20px;
      background: rgba(255,255,255,.65);
      color: var(--primary-dark);
    }

    .cycle-number {
      display: flex;
      align-items: baseline;
      gap: 9px;
      margin: 23px 0 4px;
      position: relative;
      z-index: 1;
    }

    .cycle-number strong {
      font-family: Georgia, serif;
      font-size: 62px;
      line-height: 1;
      font-weight: 400;
      color: #9e5470;
    }

    .cycle-number span {
      font-size: 14px;
      color: #8f6575;
    }

    .cycle-description {
      font-size: 13px;
      color: #896777;
      position: relative;
      z-index: 1;
    }

    .progress-area {
      margin-top: 25px;
      position: relative;
      z-index: 1;
    }

    .progress-labels {
      display: flex;
      justify-content: space-between;
      font-size: 11px;
      color: #896777;
      margin-bottom: 9px;
    }

    .progress-track {
      height: 7px;
      border-radius: 20px;
      background: rgba(255,255,255,.65);
      overflow: hidden;
    }

    .progress-fill {
      width: 46%;
      height: 100%;
      background: #bb718c;
      border-radius: 20px;
      transition: width .3s;
    }

    .cycle-date {
      margin-top: 16px;
      font-size: 12px;
      color: #896777;
      position: relative;
      z-index: 1;
    }

    .section-heading {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 27px 3px 15px;
    }

    .section-heading h2 {
      font-family: Georgia, serif;
      font-size: 20px;
      font-weight: 500;
    }

    .section-heading span {
      font-size: 12px;
      color: var(--muted);
    }

    .stats-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }

    .stat-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 19px;
      padding: 17px 15px;
      box-shadow: var(--shadow);
    }

    .stat-icon {
      width: 35px;
      height: 35px;
      border-radius: 12px;
      display: grid;
      place-items: center;
      font-size: 17px;
      margin-bottom: 13px;
    }

    .stat-icon.pink { background: #fbe9ee; }
    .stat-icon.purple { background: #f0ebf8; }
    .stat-icon.green { background: #eaf3ed; }
    .stat-icon.yellow { background: #fbf2dc; }

    .stat-value {
      font-size: 22px;
      font-weight: 650;
      margin-bottom: 4px;
    }

    .stat-label {
      color: var(--muted);
      font-size: 12px;
    }

    .calendar-card {
      background: white;
      padding: 18px;
      border: 1px solid var(--border);
      border-radius: 20px;
      box-shadow: var(--shadow);
    }

    .calendar-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 18px;
    }

    .calendar-header h3 {
      font-family: Georgia, serif;
      font-size: 17px;
      font-weight: 500;
    }

    .calendar-header button {
      background: var(--pink-soft);
      border: 0;
      width: 30px;
      height: 30px;
      border-radius: 10px;
      color: var(--primary-dark);
    }

    .weekdays, .days {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      text-align: center;
      gap: 7px 2px;
    }

    .weekdays span {
      font-size: 10px;
      color: var(--muted);
      padding-bottom: 8px;
    }

    .day {
      height: 36px;
      display: grid;
      place-items: center;
      font-size: 12px;
      border-radius: 50%;
      position: relative;
    }

    .day.period {
      background: #f5dce5;
      color: #a35170;
    }

    .day.predicted {
      border: 1px dashed #d68ca5;
      color: #a35170;
    }

    .day.today {
      background: var(--primary);
      color: white;
      font-weight: bold;
    }

    .legend {
      display: flex;
      justify-content: center;
      gap: 17px;
      margin-top: 18px;
      font-size: 10px;
      color: var(--muted);
    }

    .legend span {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .legend i {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      display: inline-block;
    }

    .legend .l-period { background: #f0cbd9; }
    .legend .l-predicted { border: 1px dashed #d68ca5; }
    .legend .l-today { background: var(--primary); }

    .tip-card {
      margin: 23px 0;
      background: #f0edf7;
      border-radius: 19px;
      padding: 19px;
      display: flex;
      gap: 13px;
      align-items: flex-start;
    }

    .tip-icon {
      font-size: 23px;
    }

    .tip-card h3 {
      font-size: 14px;
      margin-bottom: 5px;
      color: #655879;
    }

    .tip-card p {
      font-size: 12px;
      line-height: 1.6;
      color: #81758f;
    }

    .register-button {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 9px;
      width: 100%;
      padding: 17px;
      background: var(--primary);
      color: white;
      border: none;
      border-radius: 17px;
      font-size: 15px;
      font-weight: 600;
      box-shadow: 0 7px 18px rgba(189,113,140,.23);
      transition: .2s;
      margin-bottom: 25px;
    }

    .register-button:hover {
      background: var(--primary-dark);
      transform: translateY(-2px);
    }

    nav {
      position: fixed;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 480px;
      background: rgba(255,255,255,.96);
      border-top: 1px solid var(--border);
      padding: 12px 20px 20px;
      display: flex;
      justify-content: space-around;
      z-index: 5;
      backdrop-filter: blur(12px);
    }

    .nav-item {
      border: none;
      background: none;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 5px;
      font-size: 10px;
      color: #aa9ba1;
      min-width: 55px;
    }

    .nav-item .nav-icon {
      font-size: 20px;
    }

    .nav-item.active {
      color: var(--primary-dark);
      font-weight: 650;
    }

    /* Modal */

    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(55,35,44,.42);
      display: none;
      align-items: flex-end;
      justify-content: center;
      z-index: 10;
      padding: 15px;
    }

    .modal-overlay.open {
      display: flex;
    }

    .modal {
      width: 100%;
      max-width: 450px;
      background: white;
      border-radius: 25px;
      padding: 25px 22px 30px;
      animation: slideUp .25s ease;
    }

    @keyframes slideUp {
      from { transform: translateY(35px); opacity: 0; }
      to { transform: translateY(0); opacity: 1; }
    }

    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }

    .modal-header h2 {
      font-family: Georgia, serif;
      font-size: 23px;
      font-weight: 500;
    }

    .close-modal {
      border: 0;
      background: var(--pink-soft);
      width: 32px;
      height: 32px;
      border-radius: 50%;
      font-size: 17px;
      color: var(--primary-dark);
    }

    .modal-description {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.6;
      margin-bottom: 22px;
    }

    .field-label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 9px;
    }

    input[type="date"] {
      width: 100%;
      padding: 15px;
      border: 1px solid var(--border);
      background: #fffafa;
      border-radius: 13px;
      font: inherit;
      font-size: 14px;
      color: var(--text);
      outline: none;
      margin-bottom: 20px;
    }

    input[type="date"]:focus {
      border-color: var(--primary);
    }

    .confirm-button {
      width: 100%;
      border: 0;
      border-radius: 14px;
      padding: 16px;
      background: var(--primary);
      color: white;
      font-weight: 600;
    }

    .toast {
      position: fixed;
      bottom: 100px;
      left: 50%;
      transform: translate(-50%, 20px);
      background: #42343a;
      color: white;
      padding: 13px 20px;
      border-radius: 12px;
      font-size: 13px;
      opacity: 0;
      pointer-events: none;
      transition: .3s;
      z-index: 20;
      text-align: center;
      width: max-content;
      max-width: 90%;
    }

    .toast.show {
      opacity: 1;
      transform: translate(-50%, 0);
    }

    @media (min-width: 600px) {
      body {
        padding: 25px 0;
      }

      .app {
        border-radius: 25px;
        box-shadow: 0 15px 60px rgba(90,50,65,.1);
        min-height: calc(100vh - 50px);
      }

      nav {
        bottom: 25px;
        border-radius: 0 0 25px 25px;
      }

      .modal-overlay {
        align-items: center;
      }
    }
  </style>
</head>
<body>

<div class="app">

  <header>
    <div class="brand">
      <div class="brand-icon">🌷</div>
      <span class="brand-name">florescer</span>
    </div>
    <div class="profile" title="Meu perfil">👩🏻</div>
  </header>

  <main>
    <section class="greeting">
      <h1>Olá, querida! 💗</h1>
      <p>Seu corpo tem seu próprio ritmo.<br>Vamos acompanhar essa jornada juntas?</p>
    </section>

    <section class="cycle-card">
      <div class="cycle-top">
        <span class="eyebrow">Seu ciclo atual</span>
        <span class="cycle-status" id="cycleStatus">● Em andamento</span>
      </div>

      <div class="cycle-number">
        <strong id="cycleDay">14</strong>
        <span>º dia do ciclo</span>
      </div>

      <p class="cycle-description" id="cycleDescription">
        Você está na fase estimada de ovulação 🌸
      </p>

      <div class="progress-area">
        <div class="progress-labels">
          <span>Início do ciclo</span>
          <span id="cycleProgressLabel">Dia 14 de 28</span>
        </div>
        <div class="progress-track">
          <div class="progress-fill" id="cycleProgress"></div>
        </div>
      </div>

      <p class="cycle-date" id="lastPeriod">
        ✨ Última menstruação: 22 de novembro
      </p>
    </section>

    <div class="section-heading">
      <h2>Seu resumo</h2>
      <span>Visão geral ✨</span>
    </div>

    <section class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon pink">🩸</div>
        <div class="stat-value" id="periodLength">5 dias</div>
        <div class="stat-label">Duração da menstruação</div>
      </div>

      <div class="stat-card">
        <div class="stat-icon purple">🔄</div>
        <div class="stat-value" id="averageLength">28 dias</div>
        <div class="stat-label">Duração média do ciclo</div>
      </div>

      <div class="stat-card">
        <div class="stat-icon green">🌱</div>
        <div class="stat-value" id="nextPeriod">20 dez</div>
        <div class="stat-label">Próxima menstruação estimada</div>
      </div>

      <div class="stat-card">
        <div class="stat-icon yellow">☀️</div>
        <div class="stat-value" id="fertileWindow">8–14 dez</div>
        <div class="stat-label">Janela fértil estimada</div>
      </div>
    </section>

    <div class="section-heading">
      <h2>Calendário do ciclo</h2>
      <span id="calendarMonth">Dezembro 2026</span>
    </div>

    <section class="calendar-card">
      <div class="calendar-header">
        <button id="prevMonth" aria-label="Mês anterior">‹</button>
        <h3 id="calendarTitle">Dezembro 2026</h3>
        <button id="nextMonth" aria-label="Próximo mês">›</button>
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

      <div class="days" id="calendarDays"></div>

      <div class="legend">
        <span><i class="l-period"></i> Menstruação</span>
        <span><i class="l-predicted"></i> Previsto</span>
        <span><i class="l-today"></i> Hoje</span>
      </div>
    </section>

    <section class="tip-card">
      <div class="tip-icon">💜</div>
      <div>
        <h3>Um carinho para você</h3>
        <p>Conhecer seu ciclo é uma forma de autocuidado. Observe suas emoções, respeite seus limites e lembre-se: cada corpo é único!</p>
      </div>
    </section>

    <button class="register-button" id="openModal">
      <span>＋</span> Registrar início da menstruação
    </button>
  </main>

  <nav>
    <button class="nav-item active" data-section="inicio">
      <span class="nav-icon">⌂</span>
      <span>Início</span>
    </button>
    <button class="nav-item" data-section="calendario">
      <span class="nav-icon">▦</span>
      <span>Calendário</span>
    </button>
    <button class="nav-item" data-section="historico">
      <span class="nav-icon">♡</span>
      <span>Histórico</span>
    </button>
    <button class="nav-item" data-section="perfil">
      <span class="nav-icon">⚙</span>
      <span>Perfil</span>
    </button>
  </nav>

</div>

<!-- Modal de registro -->
<div class="modal-overlay" id="modalOverlay">
  <div class="modal">
    <div class="modal-header">
      <h2>Registrar menstruação 🩷</h2>
      <button class="close-modal" id="closeModal">×</button>
    </div>

    <p class="modal-description">
      Vamos atualizar seu calendário? Informe o primeiro dia da sua menstruação.
    </p>

    <label class="field-label" for="periodDate">Data de início</label>
    <input type="date" id="periodDate">

    <button class="confirm-button" id="savePeriod">
      Salvar registro
    </button>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
  // Dados fictícios iniciais
  const state = {
    lastPeriod: new Date(2026, 10, 22),
    periodLength: 5,
    averageCycle: 28,
    history: [
      new Date(2026, 9, 25),
      new Date(2026, 10, 22)
    ],
    calendarDate: new Date()
  };

  const $ = id => document.getElementById(id);

  function dateOnly(date) {
    return new Date(date.getFullYear(), date.getMonth(), date.getDate());
  }

  function addDays(date, days) {
    const result = new Date(date);
    result.setDate(result.getDate() + days);
    return result;
  }

  function differenceInDays(a, b) {
    return Math.round((dateOnly(a) - dateOnly(b)) / 86400000);
  }

  function formatDate(date, options = {}) {
    return date.toLocaleDateString('pt-BR', options);
  }

  function formatShort(date) {
    return date.toLocaleDateString('pt-BR', {
      day: '2-digit',
      month: 'short'
    }).replace('.', '');
  }

  function updateDashboard() {
    const today = dateOnly(new Date());
    const start = dateOnly(state.lastPeriod);
    const cycleDay = Math.max(1, differenceInDays(today, start) + 1);
    const nextPeriod = addDays(start, state.averageCycle);
    const daysRemaining = differenceInDays(nextPeriod, today);

    $('cycleDay').textContent = cycleDay;
    $('cycleProgress').style.width =
      Math.min(100, (cycleDay / state.averageCycle) * 100) + '%';

    $('cycleProgressLabel').textContent =
      `Dia ${cycleDay} de ${state.averageCycle}`;

    $('lastPeriod').textContent =
      '✨ Última menstruação: ' +
      formatDate(start, { day: 'numeric', month: 'long' });

    $('periodLength').textContent = state.periodLength + ' dias';
    $('averageLength').textContent = state.averageCycle + ' dias';
    $('nextPeriod').textContent = formatShort(nextPeriod);

    const fertileStart = addDays(nextPeriod, -20);
    const fertileEnd = addDays(nextPeriod, -14);

    $('fertileWindow').textContent =
      formatShort(fertileStart) + '–' + formatShort(fertileEnd);

    if (cycleDay <= state.periodLength) {
      $('cycleDescription').textContent =
        'Você está na fase menstrual. Cuide-se com carinho 💗';
      $('cycleStatus').textContent = '● Fase menstrual';
    } else if (cycleDay >= state.averageCycle - 3) {
      $('cycleDescription').textContent =
        'Uma nova menstruação pode estar se aproximando 🌷';
      $('cycleStatus').textContent = '● Fase pré-menstrual';
    } else if (cycleDay >= 10 && cycleDay <= 16) {
      $('cycleDescription').textContent =
        'Você está na fase estimada de ovulação 🌸';
      $('cycleStatus').textContent = '● Fase ovulatória';
    } else {
      $('cycleDescription').textContent =
        'Seu corpo está seguindo seu ciclo. Continue acompanhando 🌱';
      $('cycleStatus').textContent = '● Em andamento';
    }

    renderCalendar();
  }

  function renderCalendar() {
    const year = state.calendarDate.getFullYear();
    const month = state.calendarDate.getMonth();

    const firstDay = new Date(year, month, 1);
    const lastDay = new Date(year, month + 1, 0);

    const monthName = firstDay.toLocaleDateString('pt-BR', {
      month: 'long',
      year: 'numeric'
    });

    const title = monthName.charAt(0).toUpperCase() + monthName.slice(1);

    $('calendarTitle').textContent = title;
    $('calendarMonth').textContent = title;

    const container = $('calendarDays');
    container.innerHTML = '';

    const today = dateOnly(new Date());
    const periodStart = dateOnly(state.lastPeriod);
    const nextPeriod = addDays(periodStart, state.averageCycle);

    for (let i = 0; i < firstDay.getDay(); i++) {
      const empty = document.createElement('div');
      container.appendChild(empty);
    }

    for (let day = 1; day <= lastDay.getDate(); day++) {
      const date = new Date(year, month, day);
      const element = document.createElement('div');

      element.className = 'day';
      element.textContent = day;

      const daysFromStart = differenceInDays(date, periodStart);
      const daysUntilNext = differenceInDays(date, nextPeriod);

      if (daysFromStart >= 0 && daysFromStart < state.periodLength) {
        element.classList.add('period');
      }

      if (daysUntilNext >= 0 && daysUntilNext < state.periodLength) {
        element.classList.add('predicted');
      }

      if (date.getTime() === today.getTime()) {
        element.classList.add('today');
      }

      element.title = formatDate(date);

      container.appendChild(element);
    }
  }

  // Navegação do calendário
  $('prevMonth').addEventListener('click', () => {
    state.calendarDate.setMonth(state.calendarDate.getMonth() - 1);
    renderCalendar();
  });

  $('nextMonth').addEventListener('click', () => {
    state.calendarDate.setMonth(state.calendarDate.getMonth() + 1);
    renderCalendar();
  });

  // Modal
  const overlay = $('modalOverlay');

  $('openModal').addEventListener('click', () => {
    $('periodDate').value = new Date().toISOString().slice(0, 10);
    overlay.classList.add('open');
  });

  $('closeModal').addEventListener('click', () => {
    overlay.classList.remove('open');
  });

  overlay.addEventListener('click', event => {
    if (event.target === overlay) {
      overlay.classList.remove('open');
    }
  });

  // Salvar registro
  $('savePeriod').addEventListener('click', () => {
    const value = $('periodDate').value;

    if (!value) {
      showToast('Por favor, selecione uma data.');
      return;
    }

    const [year, month, day] = value.split('-').map(Number);
    const selectedDate = new Date(year, month - 1, day);
    const today = dateOnly(new Date());

    if (selectedDate > today) {
      showToast('A data não pode ser no futuro.');
      return;
    }

    if (selectedDate > addDays(today, -state.averageCycle)) {
      const previousStart = state.lastPeriod;
      const interval = differenceInDays(selectedDate, previousStart);

      if (interval > 0 && interval < 15) {
        showToast('Confira a data: ela está muito próxima do último registro.');
        return;
      }
    }

    state.lastPeriod = selectedDate;

    if (!state.history.some(d => d.getTime() === selectedDate.getTime())) {
      state.history.push(selectedDate);
      state.history.sort((a, b) => a - b);
    }

    if (state.history.length >= 2) {
      const intervals = [];

      for (let i = 1; i < state.history.length; i++) {
        const interval = differenceInDays(
          state.history[i],
          state.history[i - 1]
        );

        if (interval >= 15 && interval <= 60) {
          intervals.push(interval);
        }
      }

      if (intervals.length) {
        state.averageCycle = Math.round(
          intervals.reduce((a, b) => a + b, 0) / intervals.length
        );
      }
    }

    overlay.classList.remove('open');
    updateDashboard();
    showToast('Menstruação registrada com sucesso! 💗');
  });

  // Navegação ilustrativa
  document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', () => {
      document.querySelectorAll('.nav-item').forEach(nav => {
        nav.classList.remove('active');
      });

      item.classList.add('active');

      const section = item.dataset.section;

      if (section === 'calendario') {
        document.querySelector('.calendar-card').scrollIntoView({
          behavior: 'smooth',
          block: 'center'
        });
      } else if (section !== 'inicio') {
        showToast('Esta seção estará disponível em breve ✨');
      } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    });
  });

  let toastTimer;

  function showToast(message) {
    const toast = $('toast');
    toast.textContent = message;
    toast.classList.add('show');

    clearTimeout(toastTimer);

    toastTimer = setTimeout(() => {
      toast.classList.remove('show');
    }, 2800);
  }

  // Inicialização
  updateDashboard();
</script>

</body>
</html>
```