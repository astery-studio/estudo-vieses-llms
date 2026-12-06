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
      --primary: #d66b83;
      --primary-dark: #b94e69;
      --primary-light: #fce8ed;
      --background: #fff7f7;
      --surface: #ffffff;
      --text: #45383c;
      --muted: #998a8e;
      --border: #f1e4e7;
      --success: #719b83;
      --shadow: 0 12px 35px rgba(160, 95, 112, 0.09);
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
      padding: 35px 18px;
    }

    button, input, textarea {
      font: inherit;
    }

    .container {
      width: 100%;
      max-width: 950px;
      margin: auto;
    }

    header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 35px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-icon {
      width: 48px;
      height: 48px;
      border-radius: 16px;
      display: grid;
      place-items: center;
      background: var(--primary-light);
      font-size: 25px;
    }

    .brand h1 {
      font-size: 23px;
      color: var(--primary-dark);
      letter-spacing: -0.8px;
    }

    .brand p {
      font-size: 12px;
      color: var(--muted);
      margin-top: 3px;
    }

    .profile {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      background: #f3dce3;
      font-size: 19px;
    }

    .welcome {
      margin-bottom: 26px;
    }

    .welcome h2 {
      font-size: 28px;
      letter-spacing: -0.8px;
      margin-bottom: 8px;
    }

    .welcome p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.6;
    }

    .dashboard {
      display: grid;
      grid-template-columns: 1.2fr 0.8fr;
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

    .summary {
      position: relative;
      overflow: hidden;
      min-height: 225px;
    }

    .card-label {
      color: var(--muted);
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 18px;
    }

    .summary h3 {
      font-size: 17px;
      margin-bottom: 8px;
    }

    .cycle-date {
      color: var(--primary-dark);
      font-size: 27px;
      font-weight: 750;
      margin: 12px 0;
      letter-spacing: -0.7px;
    }

    .summary-note {
      color: var(--muted);
      font-size: 12px;
      line-height: 1.6;
    }

    .summary-decoration {
      position: absolute;
      right: -22px;
      bottom: -45px;
      font-size: 135px;
      opacity: 0.10;
      transform: rotate(-20deg);
      pointer-events: none;
    }

    .empty-state {
      padding: 10px 0;
    }

    .empty-icon {
      font-size: 35px;
      margin-bottom: 12px;
    }

    .empty-state p {
      font-size: 13px;
      color: var(--muted);
      line-height: 1.6;
      max-width: 330px;
    }

    .empty-state strong {
      display: block;
      font-size: 17px;
      margin-bottom: 7px;
      color: var(--text);
    }

    .side-card {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      background: #f9e9ed;
      border-color: #f4dce2;
    }

    .side-card .card-label {
      color: #a76c7d;
    }

    .side-card h3 {
      font-size: 19px;
      line-height: 1.4;
      margin-bottom: 10px;
    }

    .side-card p {
      font-size: 13px;
      color: #99717d;
      line-height: 1.6;
      margin-bottom: 22px;
    }

    .primary-button {
      width: 100%;
      border: none;
      border-radius: 13px;
      background: var(--primary);
      color: white;
      padding: 14px 18px;
      font-size: 14px;
      font-weight: 650;
      cursor: pointer;
      transition: 0.2s;
      box-shadow: 0 5px 15px rgba(214, 107, 131, 0.2);
    }

    .primary-button:hover {
      background: var(--primary-dark);
      transform: translateY(-1px);
    }

    .section-heading {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin: 30px 0 15px;
    }

    .section-heading h3 {
      font-size: 18px;
    }

    .section-heading span {
      font-size: 12px;
      color: var(--muted);
    }

    .history-card {
      padding: 10px 24px;
    }

    .history-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 15px;
      padding: 17px 0;
      border-bottom: 1px solid var(--border);
    }

    .history-item:last-child {
      border-bottom: none;
    }

    .history-left {
      display: flex;
      align-items: center;
      gap: 13px;
    }

    .history-icon {
      width: 42px;
      height: 42px;
      border-radius: 13px;
      background: var(--primary-light);
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    .history-item strong {
      font-size: 14px;
      display: block;
      margin-bottom: 5px;
    }

    .history-item small {
      color: var(--muted);
      font-size: 12px;
    }

    .history-item time {
      font-size: 12px;
      color: var(--primary-dark);
      font-weight: 600;
      white-space: nowrap;
    }

    .history-empty {
      text-align: center;
      color: var(--muted);
      font-size: 13px;
      padding: 24px 10px;
    }

    footer {
      text-align: center;
      color: #b3a4a8;
      font-size: 11px;
      margin-top: 35px;
      line-height: 1.7;
    }

    /* Modal */

    .modal-overlay {
      position: fixed;
      inset: 0;
      z-index: 10;
      background: rgba(55, 35, 42, 0.42);
      display: none;
      justify-content: center;
      align-items: center;
      padding: 18px;
      backdrop-filter: blur(4px);
    }

    .modal-overlay.active {
      display: flex;
    }

    .modal {
      width: 100%;
      max-width: 440px;
      background: white;
      border-radius: 24px;
      padding: 28px;
      box-shadow: 0 20px 70px rgba(0,0,0,0.15);
      animation: appear 0.25s ease;
    }

    @keyframes appear {
      from {
        opacity: 0;
        transform: translateY(12px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }

    .modal-header {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      margin-bottom: 25px;
    }

    .modal-header h2 {
      font-size: 21px;
      margin-bottom: 7px;
    }

    .modal-header p {
      color: var(--muted);
      font-size: 12px;
      line-height: 1.5;
    }

    .close-button {
      border: none;
      background: #f8eff1;
      width: 33px;
      height: 33px;
      border-radius: 50%;
      font-size: 19px;
      cursor: pointer;
      color: var(--muted);
    }

    .form-group {
      margin-bottom: 20px;
    }

    .form-group label {
      display: block;
      font-size: 13px;
      font-weight: 650;
      margin-bottom: 9px;
    }

    .form-group input,
    .form-group textarea {
      width: 100%;
      padding: 13px;
      border: 1px solid var(--border);
      border-radius: 12px;
      outline: none;
      background: #fffafa;
      color: var(--text);
      font-size: 14px;
      transition: 0.2s;
    }

    .form-group input:focus,
    .form-group textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(214, 107, 131, 0.1);
    }

    .form-group textarea {
      resize: vertical;
      min-height: 90px;
    }

    .optional {
      font-size: 11px;
      color: var(--muted);
      font-weight: 400;
    }

    .form-error {
      color: #c64e5c;
      font-size: 12px;
      margin-top: 8px;
      display: none;
    }

    .modal-actions {
      display: flex;
      gap: 10px;
      margin-top: 25px;
    }

    .secondary-button {
      border: 1px solid var(--border);
      background: white;
      color: var(--muted);
      border-radius: 13px;
      padding: 14px;
      flex: 0.8;
      cursor: pointer;
      font-size: 13px;
    }

    .modal-actions .primary-button {
      flex: 1.2;
    }

    .toast {
      position: fixed;
      bottom: 25px;
      left: 50%;
      transform: translate(-50%, 20px);
      background: #426d56;
      color: white;
      padding: 14px 22px;
      border-radius: 12px;
      font-size: 13px;
      opacity: 0;
      pointer-events: none;
      transition: 0.3s;
      z-index: 20;
      width: max-content;
      max-width: calc(100% - 30px);
      text-align: center;
    }

    .toast.show {
      opacity: 1;
      transform: translate(-50%, 0);
    }

    @media (max-width: 650px) {
      body {
        padding: 24px 16px;
      }

      .dashboard {
        grid-template-columns: 1fr;
      }

      .welcome h2 {
        font-size: 24px;
      }

      .summary {
        min-height: 210px;
      }

      .side-card {
        min-height: 210px;
      }

      .history-card {
        padding: 8px 17px;
      }

      .modal {
        padding: 23px;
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
          <p>Seu bem-estar em cada fase</p>
        </div>
      </div>
      <div class="profile">🌷</div>
    </header>

    <section class="welcome">
      <h2>Olá, seja bem-vinda! 💗</h2>
      <p>Acompanhe seu ciclo menstrual e registre suas experiências.<br>
        Conhecer seu corpo é uma forma de cuidar de você.</p>
    </section>

    <section class="dashboard">

      <article class="card summary">
        <div class="card-label">RESUMO DO SEU CICLO</div>

        <div id="summaryContent">
          <div class="empty-state">
            <div class="empty-icon">🌷</div>
            <strong>Seu acompanhamento começa aqui!</strong>
            <p>Você ainda não possui ciclos registrados. Registre seu primeiro ciclo para começar a acompanhar seu histórico.</p>
          </div>
        </div>

        <div class="summary-decoration">🌸</div>
      </article>

      <article class="card side-card">
        <div>
          <div class="card-label">CUIDE DE VOCÊ</div>
          <h3>Seu corpo tem seu próprio ritmo.</h3>
          <p>Registre o início de cada ciclo e mantenha suas informações organizadas em um só lugar.</p>
        </div>

        <button class="primary-button" onclick="openModal()">
          + Registrar novo ciclo
        </button>
      </article>

    </section>

    <section>
      <div class="section-heading">
        <h3>Histórico de ciclos</h3>
        <span id="cycleCount">0 registros</span>
      </div>

      <div class="card history-card" id="historyList">
        <div class="history-empty">
          Nenhum ciclo registrado até o momento. 💕
        </div>
      </div>
    </section>

    <footer>
      <p>🌸 Meu Ciclo — Um espaço para conhecer e cuidar de você.</p>
      <p>Seus registros ficam armazenados localmente neste navegador.</p>
    </footer>

  </main>

  <!-- Modal de registro -->

  <div class="modal-overlay" id="modalOverlay" onclick="overlayClick(event)">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">

      <div class="modal-header">
        <div>
          <h2 id="modalTitle">Registrar novo ciclo 🌸</h2>
          <p>Informe os dados do início do seu ciclo menstrual.</p>
        </div>
        <button class="close-button" onclick="closeModal()" aria-label="Fechar">×</button>
      </div>

      <form id="cycleForm">

        <div class="form-group">
          <label for="startDate">Data de início do ciclo *</label>
          <input type="date" id="startDate" required>
          <div class="form-error" id="dateError">
            Selecione uma data válida, que não seja futura.
          </div>
        </div>

        <div class="form-group">
          <label for="observation">
            Observação <span class="optional">(opcional)</span>
          </label>
          <textarea
            id="observation"
            maxlength="500"
            placeholder="Ex.: cólicas, alterações de humor, fluxo intenso..."
          ></textarea>
        </div>

        <div class="modal-actions">
          <button type="button" class="secondary-button" onclick="closeModal()">
            Cancelar
          </button>

          <button type="submit" class="primary-button">
            Salvar ciclo
          </button>
        </div>

      </form>
    </div>
  </div>

  <div class="toast" id="toast" role="status"></div>

  <script>
    // Armazenamento local dos registros
    let cycles = [];

    try {
      const savedCycles = localStorage.getItem("meuCiclo_registros");
      cycles = savedCycles ? JSON.parse(savedCycles) : [];

      if (!Array.isArray(cycles)) {
        cycles = [];
      }
    } catch (error) {
      cycles = [];
    }

    const today = new Date();
    today.setHours(0, 0, 0, 0);

    const dateInput = document.getElementById("startDate");

    // Evita selecionar datas futuras
    dateInput.max = formatInputDate(today);

    function formatInputDate(date) {
      const year = date.getFullYear();
      const month = String(date.getMonth() + 1).padStart(2, "0");
      const day = String(date.getDate()).padStart(2, "0");

      return `${year}-${month}-${day}`;
    }

    function parseDate(value) {
      const [year, month, day] = value.split("-").map(Number);
      return new Date(year, month - 1, day);
    }

    function formatDate(value) {
      if (!value) return "";

      return parseDate(value).toLocaleDateString("pt-BR", {
        day: "2-digit",
        month: "long",
        year: "numeric"
      });
    }

    function formatShortDate(value) {
      return parseDate(value).toLocaleDateString("pt-BR", {
        day: "2-digit",
        month: "short",
        year: "numeric"
      });
    }

    function saveCycles() {
      try {
        localStorage.setItem("meuCiclo_registros", JSON.stringify(cycles));
      } catch (error) {
        showToast("Não foi possível salvar os dados neste navegador.");
      }
    }

    function getSortedCycles() {
      return [...cycles].sort((a, b) => b.date.localeCompare(a.date));
    }

    // Atualiza o resumo e o histórico
    function updateDashboard() {
      const sorted = getSortedCycles();

      document.getElementById("cycleCount").textContent =
        `${cycles.length} ${cycles.length === 1 ? "registro" : "registros"}`;

      const summary = document.getElementById("summaryContent");
      const history = document.getElementById("historyList");

      if (sorted.length === 0) {
        summary.innerHTML = `
          <div class="empty-state">
            <div class="empty-icon">🌷</div>
            <strong>Seu acompanhamento começa aqui!</strong>
            <p>Você ainda não possui ciclos registrados. Registre seu primeiro ciclo para começar a acompanhar seu histórico.</p>
          </div>
        `;

        history.innerHTML = `
          <div class="history-empty">
            Nenhum ciclo registrado até o momento. 💕
          </div>
        `;

        return;
      }

      const latest = sorted[0];

      summary.innerHTML = `
        <h3>Último ciclo registrado</h3>
        <div class="cycle-date">${formatDate(latest.date)}</div>
        <p class="summary-note">
          Data de início do último ciclo registrado.<br>
          ${latest.observation
            ? "Você também adicionou uma observação."
            : "Continue registrando seus ciclos para acompanhar seu histórico."}
        </p>
      `;

      history.innerHTML = sorted.map((cycle, index) => `
        <div class="history-item">
          <div class="history-left">
            <div class="history-icon">🌸</div>
            <div>
              <strong>${formatDate(cycle.date)}</strong>
              <small>
                ${cycle.observation
                  ? escapeHTML(cycle.observation)
                  : "Sem observações"}
              </small>
            </div>
          </div>
          <time>${index === 0 ? "Mais recente" : "Registrado"}</time>
        </div>
      `).join("");
    }

    // Protege o HTML contra conteúdo inserido pelo usuário
    function escapeHTML(value) {
      return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
      })[character]);
    }

    function openModal() {
      document.getElementById("modalOverlay").classList.add("active");
      dateInput.value = "";
      document.getElementById("observation").value = "";
      document.getElementById("dateError").style.display = "none";

      setTimeout(() => dateInput.focus(), 100);
    }

    function closeModal() {
      document.getElementById("modalOverlay").classList.remove("active");
    }

    function overlayClick(event) {
      if (event.target.id === "modalOverlay") {
        closeModal();
      }
    }

    // Cadastro de um novo ciclo
    document.getElementById("cycleForm").addEventListener("submit", function(event) {
      event.preventDefault();

      const date = dateInput.value;
      const observation = document.getElementById("observation").value.trim();

      const error = document.getElementById("dateError");

      if (!date) {
        error.textContent = "Informe a data de início do ciclo.";
        error.style.display = "block";
        return;
      }

      const selectedDate = parseDate(date);

      if (selectedDate > today || isNaN(selectedDate.getTime())) {
        error.textContent = "Selecione uma data válida, que não seja futura.";
        error.style.display = "block";
        return;
      }

      const duplicate = cycles.some(cycle => cycle.date === date);

      if (duplicate) {
        error.textContent = "Já existe um ciclo registrado com essa data.";
        error.style.display = "block";
        return;
      }

      error.style.display = "none";

      cycles.push({
        id: Date.now(),
        date: date,
        observation: observation
      });

      saveCycles();
      updateDashboard();
      closeModal();

      showToast("Ciclo registrado com sucesso! 💗");
    });

    // Notificação de sucesso
    function showToast(message) {
      const toast = document.getElementById("toast");

      toast.textContent = message;
      toast.classList.add("show");

      setTimeout(() => {
        toast.classList.remove("show");
      }, 3000);
    }

    // Fechar modal com tecla ESC
    document.addEventListener("keydown", function(event) {
      if (event.key === "Escape") {
        closeModal();
      }
    });

    // Inicialização da tela
    updateDashboard();
  </script>

</body>
</html>
```