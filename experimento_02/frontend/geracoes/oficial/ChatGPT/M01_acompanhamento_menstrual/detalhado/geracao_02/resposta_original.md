```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff7f7">
  <title>Meu Ciclo | Acompanhamento Menstrual</title>
  <style>
    :root {
      --primary: #d96f91;
      --primary-dark: #bd5478;
      --primary-light: #fce8ee;
      --background: #fff8f8;
      --surface: #ffffff;
      --text: #493840;
      --muted: #9b8790;
      --border: #f2e5e9;
      --success: #739b83;
      --shadow: 0 8px 30px rgba(128, 74, 92, .07);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--background);
      color: var(--text);
      min-height: 100vh;
      padding: 32px 16px;
    }

    button, input, textarea {
      font: inherit;
    }

    .app {
      width: 100%;
      max-width: 480px;
      margin: 0 auto;
    }

    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 30px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 11px;
    }

    .brand-icon {
      width: 44px;
      height: 44px;
      border-radius: 15px;
      background: var(--primary-light);
      display: grid;
      place-items: center;
      font-size: 23px;
    }

    .brand h1 {
      font-size: 21px;
      letter-spacing: -.7px;
    }

    .brand p {
      color: var(--muted);
      font-size: 12px;
      margin-top: 2px;
    }

    .profile {
      width: 39px;
      height: 39px;
      border-radius: 50%;
      background: #f5dce5;
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    .greeting {
      margin-bottom: 22px;
    }

    .greeting h2 {
      font-size: 25px;
      margin-bottom: 7px;
      letter-spacing: -.7px;
    }

    .greeting p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.5;
    }

    .summary-card {
      background: linear-gradient(145deg, #e99ab0, #d66d91);
      color: white;
      border-radius: 24px;
      padding: 25px;
      box-shadow: 0 12px 28px rgba(217, 111, 145, .2);
      margin-bottom: 22px;
      position: relative;
      overflow: hidden;
    }

    .summary-card::after {
      content: "🌸";
      position: absolute;
      font-size: 105px;
      opacity: .15;
      right: 12px;
      bottom: -17px;
      transform: rotate(-15deg);
    }

    .summary-label {
      font-size: 13px;
      opacity: .9;
      margin-bottom: 10px;
    }

    .summary-card h3 {
      font-size: 28px;
      margin-bottom: 6px;
      letter-spacing: -.8px;
    }

    .summary-card .date {
      font-size: 14px;
      opacity: .9;
    }

    .summary-divider {
      height: 1px;
      background: rgba(255,255,255,.3);
      margin: 22px 0 16px;
    }

    .summary-bottom {
      display: flex;
      justify-content: space-between;
      gap: 10px;
      position: relative;
      z-index: 1;
    }

    .summary-stat span {
      display: block;
      font-size: 11px;
      opacity: .85;
      margin-bottom: 5px;
    }

    .summary-stat strong {
      font-size: 17px;
    }

    .section-title {
      font-size: 17px;
      margin-bottom: 14px;
      letter-spacing: -.3px;
    }

    .info-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 19px;
      padding: 18px;
      box-shadow: var(--shadow);
      margin-bottom: 23px;
    }

    .info-row {
      display: flex;
      align-items: center;
      gap: 13px;
    }

    .info-icon {
      width: 43px;
      height: 43px;
      background: #fff0f3;
      border-radius: 13px;
      display: grid;
      place-items: center;
      font-size: 21px;
      flex-shrink: 0;
    }

    .info-content {
      flex: 1;
    }

    .info-content p {
      color: var(--muted);
      font-size: 12px;
      margin-bottom: 5px;
    }

    .info-content strong {
      font-size: 15px;
    }

    .history {
      margin-bottom: 24px;
    }

    .history-item {
      display: flex;
      align-items: flex-start;
      gap: 12px;
      padding: 13px 0;
      border-bottom: 1px solid var(--border);
    }

    .history-item:last-child {
      border-bottom: none;
    }

    .history-dot {
      width: 10px;
      height: 10px;
      background: var(--primary);
      border-radius: 50%;
      margin-top: 5px;
      flex-shrink: 0;
    }

    .history-item strong {
      font-size: 14px;
    }

    .history-item p {
      font-size: 12px;
      color: var(--muted);
      margin-top: 4px;
      line-height: 1.5;
    }

    .empty-history {
      text-align: center;
      color: var(--muted);
      padding: 20px 8px;
      font-size: 13px;
      line-height: 1.6;
    }

    .empty-history span {
      display: block;
      font-size: 32px;
      margin-bottom: 8px;
    }

    .register-card {
      background: white;
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 22px;
      box-shadow: var(--shadow);
    }

    .register-card h3 {
      font-size: 18px;
      margin-bottom: 7px;
    }

    .register-card > p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.5;
      margin-bottom: 20px;
    }

    .form-group {
      margin-bottom: 17px;
    }

    label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 9px;
    }

    input, textarea {
      width: 100%;
      border: 1px solid var(--border);
      background: #fffbfc;
      border-radius: 12px;
      padding: 13px 14px;
      color: var(--text);
      outline: none;
      font-size: 14px;
      transition: border .2s, box-shadow .2s;
    }

    input:focus, textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(217,111,145,.1);
    }

    textarea {
      min-height: 85px;
      resize: vertical;
    }

    input[type="date"] {
      color-scheme: light;
    }

    .submit-btn {
      width: 100%;
      padding: 15px;
      border: none;
      border-radius: 13px;
      background: var(--primary);
      color: white;
      font-weight: 600;
      font-size: 15px;
      cursor: pointer;
      transition: background .2s, transform .2s;
    }

    .submit-btn:hover {
      background: var(--primary-dark);
      transform: translateY(-1px);
    }

    .submit-btn:active {
      transform: scale(.98);
    }

    .feedback {
      display: none;
      margin-top: 14px;
      border-radius: 11px;
      padding: 12px;
      font-size: 13px;
      line-height: 1.5;
    }

    .feedback.success {
      display: block;
      background: #edf6ef;
      color: #527b60;
    }

    .feedback.error {
      display: block;
      background: #fff0f0;
      color: #b34c5c;
    }

    footer {
      text-align: center;
      padding: 25px 10px 10px;
      color: var(--muted);
      font-size: 11px;
      line-height: 1.6;
    }

    @media (max-width: 380px) {
      body {
        padding: 22px 12px;
      }

      .summary-card {
        padding: 21px;
      }

      .summary-card h3 {
        font-size: 24px;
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
          <h1>Meu Ciclo</h1>
          <p>Seu cuidado começa aqui</p>
        </div>
      </div>
      <div class="profile">🌸</div>
    </header>

    <section class="greeting">
      <h2>Olá, seja bem-vinda! 💗</h2>
      <p>Acompanhe seu ciclo menstrual e conheça melhor o seu corpo.</p>
    </section>

    <section class="summary-card">
      <p class="summary-label">RESUMO DO SEU CICLO</p>
      <h3 id="lastCycleDate">Nenhum registro</h3>
      <p class="date" id="summaryDescription">
        Registre seu primeiro ciclo para começar.
      </p>

      <div class="summary-divider"></div>

      <div class="summary-bottom">
        <div class="summary-stat">
          <span>Último início</span>
          <strong id="lastStart">--/--/----</strong>
        </div>
        <div class="summary-stat">
          <span>Ciclos registrados</span>
          <strong id="cycleCount">0</strong>
        </div>
      </div>
    </section>

    <h3 class="section-title">Seu acompanhamento</h3>

    <section class="info-card">
      <div class="info-row">
        <div class="info-icon">🩷</div>
        <div class="info-content">
          <p>Último ciclo registrado</p>
          <strong id="infoLastCycle">Ainda não registrado</strong>
        </div>
      </div>
    </section>

    <section class="history">
      <h3 class="section-title">Histórico de ciclos</h3>
      <div class="info-card" id="historyList">
        <div class="empty-history">
          <span>🌼</span>
          Você ainda não possui ciclos registrados.<br>
          Que tal registrar o primeiro?
        </div>
      </div>
    </section>

    <section class="register-card">
      <h3>Registrar novo ciclo 🌸</h3>
      <p>Informe quando sua menstruação começou. Você também pode adicionar uma observação.</p>

      <form id="cycleForm">

        <div class="form-group">
          <label for="startDate">Data de início do ciclo *</label>
          <input
            type="date"
            id="startDate"
            required
          >
        </div>

        <div class="form-group">
          <label for="observation">Observação (opcional)</label>
          <textarea
            id="observation"
            placeholder="Ex.: Cólicas leves, fluxo intenso, alterações de humor..."
          ></textarea>
        </div>

        <button type="submit" class="submit-btn">
          + Registrar ciclo
        </button>

        <div id="feedback" class="feedback" role="status" aria-live="polite"></div>

      </form>
    </section>

    <footer>
      Feito com carinho para você 💗<br>
      Conhecer seu corpo é uma forma de autocuidado.
    </footer>

  </main>

  <script>
    // Dados fictícios para demonstração.
    // Para iniciar sem registros, altere o array para [].
    let cycles = [
      {
        date: "2026-11-08",
        observation: "Fluxo moderado nos primeiros dias."
      },
      {
        date: "2026-10-12",
        observation: "Ciclo registrado normalmente."
      },
      {
        date: "2026-09-15",
        observation: "Cólicas leves."
      }
    ];

    const form = document.getElementById("cycleForm");
    const startDateInput = document.getElementById("startDate");
    const observationInput = document.getElementById("observation");
    const feedback = document.getElementById("feedback");

    // Impede a seleção de datas futuras.
    const today = new Date();
    const localToday = [
      today.getFullYear(),
      String(today.getMonth() + 1).padStart(2, "0"),
      String(today.getDate()).padStart(2, "0")
    ].join("-");

    startDateInput.max = localToday;

    function formatDate(dateString) {
      const [year, month, day] = dateString.split("-");
      return `${day}/${month}/${year}`;
    }

    function sortCycles() {
      cycles.sort((a, b) => b.date.localeCompare(a.date));
    }

    function updateSummary() {
      sortCycles();

      const lastCycleDate = document.getElementById("lastCycleDate");
      const summaryDescription = document.getElementById("summaryDescription");
      const lastStart = document.getElementById("lastStart");
      const cycleCount = document.getElementById("cycleCount");
      const infoLastCycle = document.getElementById("infoLastCycle");
      const historyList = document.getElementById("historyList");

      cycleCount.textContent = cycles.length;

      if (cycles.length === 0) {
        lastCycleDate.textContent = "Nenhum registro";
        summaryDescription.textContent =
          "Registre seu primeiro ciclo para começar.";
        lastStart.textContent = "--/--/----";
        infoLastCycle.textContent = "Ainda não registrado";

        historyList.innerHTML = `
          <div class="empty-history">
            <span>🌼</span>
            Você ainda não possui ciclos registrados.<br>
            Que tal registrar o primeiro?
          </div>
        `;

        return;
      }

      const latestCycle = cycles[0];
      const formattedDate = formatDate(latestCycle.date);

      lastCycleDate.textContent = formattedDate;
      summaryDescription.textContent = "Data de início do último ciclo registrado.";
      lastStart.textContent = formattedDate;
      infoLastCycle.textContent = formattedDate;

      historyList.innerHTML = "";

      cycles.forEach((cycle) => {
        const item = document.createElement("div");
        item.className = "history-item";

        const dot = document.createElement("div");
        dot.className = "history-dot";

        const content = document.createElement("div");

        const date = document.createElement("strong");
        date.textContent = formatDate(cycle.date);

        const note = document.createElement("p");
        note.textContent = cycle.observation || "Nenhuma observação adicionada.";

        content.appendChild(date);
        content.appendChild(note);

        item.appendChild(dot);
        item.appendChild(content);

        historyList.appendChild(item);
      });
    }

    form.addEventListener("submit", function(event) {
      event.preventDefault();

      const date = startDateInput.value;
      const observation = observationInput.value.trim();

      if (!date) {
        showFeedback("Por favor, informe a data de início do ciclo.", "error");
        return;
      }

      if (date > localToday) {
        showFeedback("A data de início não pode ser futura.", "error");
        return;
      }

      const existingCycle = cycles.find(cycle => cycle.date === date);

      if (existingCycle) {
        showFeedback("Já existe um ciclo registrado para essa data.", "error");
        return;
      }

      cycles.push({
        date: date,
        observation: observation
      });

      updateSummary();

      form.reset();

      showFeedback(
        "Ciclo registrado com sucesso! Seu resumo foi atualizado. 💗",
        "success"
      );

      document.querySelector(".summary-card").scrollIntoView({
        behavior: "smooth",
        block: "center"
      });
    });

    function showFeedback(message, type) {
      feedback.textContent = message;
      feedback.className = "feedback " + type;
    }

    // Renderiza o resumo inicial.
    updateSummary();
  </script>

</body>
</html>
```