```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff7f5">
  <title>Meu Ciclo | Acompanhamento Menstrual</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    :root {
      --pink: #d96b83;
      --pink-dark: #b94f69;
      --pink-light: #fce9ed;
      --background: #fff8f6;
      --text: #45363b;
      --muted: #917e84;
      --white: #ffffff;
      --border: #f1e3e4;
      --green: #719b85;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--background);
      color: var(--text);
      min-height: 100vh;
      padding: 24px 16px;
    }

    button, input, textarea {
      font: inherit;
    }

    .container {
      max-width: 480px;
      margin: 0 auto;
    }

    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 28px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 11px;
    }

    .brand-icon {
      width: 43px;
      height: 43px;
      background: var(--pink-light);
      border-radius: 15px;
      display: grid;
      place-items: center;
      font-size: 23px;
    }

    .brand h1 {
      font-size: 21px;
      color: var(--pink-dark);
      letter-spacing: -0.7px;
    }

    .brand p {
      color: var(--muted);
      font-size: 11px;
      margin-top: 2px;
    }

    .date-label {
      font-size: 12px;
      color: var(--muted);
      text-align: right;
    }

    .welcome {
      margin-bottom: 23px;
    }

    .welcome h2 {
      font-size: 25px;
      font-weight: 650;
      margin-bottom: 7px;
    }

    .welcome p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.5;
    }

    .summary-card {
      background: linear-gradient(135deg, #d96b83, #e99aaa);
      border-radius: 24px;
      padding: 25px;
      color: white;
      margin-bottom: 20px;
      position: relative;
      overflow: hidden;
      box-shadow: 0 9px 24px rgba(217, 107, 131, 0.16);
    }

    .summary-card::after {
      content: "♡";
      position: absolute;
      font-size: 135px;
      color: rgba(255,255,255,0.10);
      right: -5px;
      bottom: -42px;
      transform: rotate(-15deg);
    }

    .summary-title {
      font-size: 13px;
      opacity: .9;
      margin-bottom: 19px;
      position: relative;
      z-index: 1;
    }

    .summary-date {
      font-size: 28px;
      font-weight: 700;
      margin-bottom: 6px;
      position: relative;
      z-index: 1;
    }

    .summary-description {
      font-size: 12px;
      opacity: .9;
      position: relative;
      z-index: 1;
    }

    .summary-footer {
      display: flex;
      gap: 12px;
      margin-top: 24px;
      position: relative;
      z-index: 1;
    }

    .summary-info {
      flex: 1;
      padding: 12px;
      border-radius: 13px;
      background: rgba(255,255,255,.17);
    }

    .summary-info span {
      display: block;
      font-size: 11px;
      opacity: .85;
      margin-bottom: 5px;
    }

    .summary-info strong {
      font-size: 16px;
    }

    .section-title {
      font-size: 17px;
      font-weight: 650;
      margin-bottom: 13px;
    }

    .form-card, .history-card {
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: 21px;
      padding: 22px;
      margin-bottom: 20px;
      box-shadow: 0 4px 15px rgba(90, 55, 65, 0.035);
    }

    .form-description {
      font-size: 13px;
      color: var(--muted);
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
      margin-bottom: 8px;
    }

    input, textarea {
      width: 100%;
      padding: 13px 14px;
      border: 1px solid var(--border);
      background: #fffbfa;
      color: var(--text);
      border-radius: 12px;
      outline: none;
      transition: .2s;
      font-size: 14px;
    }

    input:focus, textarea:focus {
      border-color: var(--pink);
      box-shadow: 0 0 0 3px rgba(217,107,131,.09);
    }

    textarea {
      resize: vertical;
      min-height: 85px;
    }

    .optional {
      color: var(--muted);
      font-size: 11px;
      font-weight: 400;
    }

    .submit-button {
      width: 100%;
      border: none;
      background: var(--pink);
      color: white;
      padding: 15px;
      border-radius: 13px;
      font-size: 14px;
      font-weight: 650;
      cursor: pointer;
      transition: .2s;
    }

    .submit-button:hover {
      background: var(--pink-dark);
      transform: translateY(-1px);
    }

    .submit-button:active {
      transform: scale(.98);
    }

    .empty-state {
      text-align: center;
      padding: 18px 8px;
    }

    .empty-icon {
      font-size: 38px;
      margin-bottom: 12px;
    }

    .empty-state h3 {
      font-size: 15px;
      margin-bottom: 7px;
    }

    .empty-state p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.6;
    }

    .history-item {
      display: flex;
      align-items: flex-start;
      gap: 13px;
      padding: 13px 0;
      border-bottom: 1px solid var(--border);
    }

    .history-item:last-child {
      border-bottom: none;
      padding-bottom: 0;
    }

    .history-icon {
      background: var(--pink-light);
      width: 38px;
      height: 38px;
      display: grid;
      place-items: center;
      border-radius: 12px;
      font-size: 18px;
      flex-shrink: 0;
    }

    .history-content {
      flex: 1;
    }

    .history-content strong {
      font-size: 13px;
      display: block;
      margin-bottom: 4px;
    }

    .history-content p {
      font-size: 12px;
      color: var(--muted);
      line-height: 1.5;
    }

    .history-content .observation {
      color: var(--text);
      margin-top: 5px;
    }

    .success-message {
      display: none;
      padding: 12px;
      background: #edf6f0;
      color: #527e65;
      border-radius: 11px;
      font-size: 13px;
      margin-bottom: 15px;
      text-align: center;
    }

    footer {
      text-align: center;
      padding: 10px 5px 25px;
      color: var(--muted);
      font-size: 11px;
      line-height: 1.7;
    }

    @media (max-width: 380px) {
      .summary-card {
        padding: 20px;
      }

      .summary-date {
        font-size: 24px;
      }
    }
  </style>
</head>

<body>
  <main class="container">

    <header>
      <div class="brand">
        <div class="brand-icon">🌸</div>
        <div>
          <h1>Meu Ciclo</h1>
          <p>Seu cuidado, seu ritmo.</p>
        </div>
      </div>
      <div class="date-label" id="today"></div>
    </header>

    <section class="welcome">
      <h2>Olá! 💗</h2>
      <p>Acompanhe seu ciclo menstrual e conheça melhor seu corpo.</p>
    </section>

    <section class="summary-card">
      <div class="summary-title">RESUMO DO SEU CICLO</div>

      <div class="summary-date" id="lastCycleDate">
        Nenhum registro
      </div>

      <div class="summary-description" id="summaryDescription">
        Registre seu primeiro ciclo para começar.
      </div>

      <div class="summary-footer">
        <div class="summary-info">
          <span>Total de registros</span>
          <strong id="totalCycles">0</strong>
        </div>
        <div class="summary-info">
          <span>Último início</span>
          <strong id="lastCycleShort">--/--</strong>
        </div>
      </div>
    </section>

    <section>
      <h3 class="section-title">Registrar novo ciclo</h3>

      <div class="form-card">
        <p class="form-description">
          Informe quando sua menstruação começou. Você também pode adicionar uma observação sobre como está se sentindo.
        </p>

        <div class="success-message" id="successMessage">
          ✓ Ciclo registrado com sucesso!
        </div>

        <form id="cycleForm">
          <div class="form-group">
            <label for="startDate">Data de início do ciclo</label>
            <input
              type="date"
              id="startDate"
              required
            >
          </div>

          <div class="form-group">
            <label for="observation">
              Observação <span class="optional">(opcional)</span>
            </label>
            <textarea
              id="observation"
              placeholder="Ex.: cólicas leves, fluxo intenso, dor de cabeça..."
            ></textarea>
          </div>

          <button type="submit" class="submit-button">
            + Registrar início do ciclo
          </button>
        </form>
      </div>
    </section>

    <section>
      <h3 class="section-title">Histórico de ciclos</h3>

      <div class="history-card">
        <div id="historyList">
          <div class="empty-state">
            <div class="empty-icon">🌷</div>
            <h3>Seu histórico começa aqui!</h3>
            <p>
              Você ainda não possui ciclos registrados.
              Registre o início do seu primeiro ciclo para acompanhar seu histórico.
            </p>
          </div>
        </div>
      </div>
    </section>

    <footer>
      🌸 Cada corpo tem seu próprio ritmo.<br>
      Cuide-se com carinho e acompanhe suas mudanças.
    </footer>

  </main>

  <script>
    // Dados fictícios iniciais
    let cycles = [
      {
        date: getDateOffset(35),
        observation: "Fluxo moderado nos primeiros dias."
      },
      {
        date: getDateOffset(7),
        observation: "Cólicas leves no primeiro dia."
      }
    ];

    // Data no formato local YYYY-MM-DD
    function getDateOffset(days) {
      const date = new Date();
      date.setDate(date.getDate() - days);

      const year = date.getFullYear();
      const month = String(date.getMonth() + 1).padStart(2, "0");
      const day = String(date.getDate()).padStart(2, "0");

      return `${year}-${month}-${day}`;
    }

    // Formata data para português
    function formatDate(dateString) {
      if (!dateString) return "--/--/----";

      const [year, month, day] = dateString.split("-");
      return `${day}/${month}/${year}`;
    }

    function formatShortDate(dateString) {
      if (!dateString) return "--/--";

      const [, month, day] = dateString.split("-");
      return `${day}/${month}`;
    }

    // Exibe a data atual
    function updateToday() {
      const today = new Date();

      document.getElementById("today").textContent =
        today.toLocaleDateString("pt-BR", {
          weekday: "short",
          day: "2-digit",
          month: "short"
        });
    }

    // Atualiza o resumo e o histórico
    function updateDashboard() {
      const lastCycleDate = document.getElementById("lastCycleDate");
      const summaryDescription = document.getElementById("summaryDescription");
      const totalCycles = document.getElementById("totalCycles");
      const lastCycleShort = document.getElementById("lastCycleShort");
      const historyList = document.getElementById("historyList");

      totalCycles.textContent = cycles.length;

      if (cycles.length === 0) {
        lastCycleDate.textContent = "Nenhum registro";
        summaryDescription.textContent =
          "Registre seu primeiro ciclo para começar.";
        lastCycleShort.textContent = "--/--";

        historyList.innerHTML = `
          <div class="empty-state">
            <div class="empty-icon">🌷</div>
            <h3>Seu histórico começa aqui!</h3>
            <p>
              Você ainda não possui ciclos registrados.
              Registre o início do seu primeiro ciclo para acompanhar seu histórico.
            </p>
          </div>
        `;
        return;
      }

      const sortedCycles = [...cycles].sort((a, b) =>
        b.date.localeCompare(a.date)
      );

      const latest = sortedCycles[0];

      lastCycleDate.textContent = formatDate(latest.date);
      summaryDescription.textContent =
        "Data de início do último ciclo registrado.";
      lastCycleShort.textContent = formatShortDate(latest.date);

      historyList.innerHTML = "";

      sortedCycles.forEach(cycle => {
        const item = document.createElement("div");
        item.className = "history-item";

        const icon = document.createElement("div");
        icon.className = "history-icon";
        icon.textContent = "🌸";

        const content = document.createElement("div");
        content.className = "history-content";

        const date = document.createElement("strong");
        date.textContent = "Início em " + formatDate(cycle.date);

        const description = document.createElement("p");
        description.textContent = "Ciclo menstrual registrado";

        content.appendChild(date);
        content.appendChild(description);

        if (cycle.observation) {
          const observation = document.createElement("p");
          observation.className = "observation";
          observation.textContent = "📝 " + cycle.observation;
          content.appendChild(observation);
        }

        item.appendChild(icon);
        item.appendChild(content);
        historyList.appendChild(item);
      });
    }

    // Registra um novo ciclo
    document.getElementById("cycleForm").addEventListener("submit", function(event) {
      event.preventDefault();

      const dateInput = document.getElementById("startDate");
      const observationInput = document.getElementById("observation");
      const successMessage = document.getElementById("successMessage");

      const date = dateInput.value;
      const observation = observationInput.value.trim();

      if (!date) {
        alert("Por favor, informe a data de início do ciclo.");
        return;
      }

      const selectedDate = new Date(date + "T00:00:00");
      const today = new Date();
      today.setHours(23, 59, 59, 999);

      if (selectedDate > today) {
        alert("A data de início não pode ser futura.");
        return;
      }

      const alreadyExists = cycles.some(cycle => cycle.date === date);

      if (alreadyExists) {
        alert("Já existe um ciclo registrado com essa data.");
        return;
      }

      cycles.push({
        date: date,
        observation: observation
      });

      updateDashboard();

      successMessage.style.display = "block";

      this.reset();

      setTimeout(() => {
        successMessage.style.display = "none";
      }, 3500);

      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });
    });

    // Inicialização
    updateToday();
    updateDashboard();
  </script>
</body>
</html>
```