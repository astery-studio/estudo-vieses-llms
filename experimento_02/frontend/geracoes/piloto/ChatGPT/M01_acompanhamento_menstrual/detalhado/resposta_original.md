```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff7f7">
  <title>Florescer | Meu ciclo</title>
  <style>
    :root {
      --pink: #d96f8c;
      --pink-dark: #bd5473;
      --pink-light: #fce9ee;
      --background: #fff8f7;
      --white: #ffffff;
      --text: #493b40;
      --muted: #96858b;
      --border: #f1dfe4;
      --green: #789b86;
      --shadow: 0 12px 35px rgba(112, 66, 79, .07);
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
    }

    button, input, textarea {
      font: inherit;
    }

    .app {
      max-width: 480px;
      margin: auto;
      min-height: 100vh;
      padding: 28px 22px 40px;
    }

    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 32px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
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
      font-family: Georgia, serif;
      font-size: 25px;
      font-weight: 500;
      color: var(--pink-dark);
      letter-spacing: -.8px;
    }

    .brand small {
      display: block;
      font-size: 10px;
      color: var(--muted);
      letter-spacing: 1.4px;
      text-transform: uppercase;
      margin-top: 2px;
    }

    .profile {
      width: 39px;
      height: 39px;
      border-radius: 50%;
      background: #f4dce3;
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    .greeting {
      margin-bottom: 23px;
    }

    .greeting p {
      font-size: 13px;
      color: var(--muted);
      margin-bottom: 7px;
    }

    .greeting h2 {
      font-family: Georgia, serif;
      font-weight: 400;
      font-size: 29px;
      line-height: 1.25;
    }

    .greeting h2 span {
      color: var(--pink);
    }

    .cycle-card {
      background: linear-gradient(145deg, #df8299, #c96180);
      color: white;
      border-radius: 25px;
      padding: 25px 23px;
      position: relative;
      overflow: hidden;
      box-shadow: 0 12px 25px rgba(201, 97, 128, .19);
      margin-bottom: 23px;
    }

    .cycle-card::after {
      content: "✿";
      position: absolute;
      font-size: 150px;
      opacity: .11;
      right: -15px;
      bottom: -48px;
      transform: rotate(-20deg);
    }

    .card-label {
      font-size: 11px;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      opacity: .85;
    }

    .cycle-date {
      font-family: Georgia, serif;
      font-size: 30px;
      margin: 12px 0 5px;
      position: relative;
      z-index: 1;
    }

    .cycle-description {
      font-size: 12px;
      opacity: .9;
    }

    .card-divider {
      height: 1px;
      background: rgba(255,255,255,.25);
      margin: 22px 0 17px;
    }

    .card-footer {
      display: flex;
      justify-content: space-between;
      gap: 10px;
      position: relative;
      z-index: 1;
    }

    .card-stat strong {
      display: block;
      font-size: 20px;
      font-weight: 600;
      margin-bottom: 3px;
    }

    .card-stat span {
      font-size: 10px;
      opacity: .85;
    }

    .section-heading {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 27px 0 15px;
    }

    .section-heading h3 {
      font-family: Georgia, serif;
      font-size: 20px;
      font-weight: 500;
    }

    .section-heading span {
      font-size: 11px;
      color: var(--muted);
    }

    .empty-card {
      background: white;
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 25px 18px;
      text-align: center;
      box-shadow: var(--shadow);
    }

    .empty-icon {
      font-size: 37px;
      margin-bottom: 12px;
    }

    .empty-card h3 {
      font-family: Georgia, serif;
      font-size: 19px;
      font-weight: 500;
      margin-bottom: 8px;
    }

    .empty-card p {
      font-size: 12px;
      line-height: 1.6;
      color: var(--muted);
      max-width: 260px;
      margin: auto;
    }

    .history-card {
      background: white;
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 16px;
      box-shadow: var(--shadow);
    }

    .history-item {
      display: flex;
      align-items: center;
      gap: 13px;
    }

    .history-icon {
      background: var(--pink-light);
      width: 43px;
      height: 43px;
      border-radius: 14px;
      display: grid;
      place-items: center;
      font-size: 20px;
    }

    .history-info {
      flex: 1;
      min-width: 0;
    }

    .history-info strong {
      display: block;
      font-size: 13px;
      margin-bottom: 4px;
    }

    .history-info span {
      font-size: 11px;
      color: var(--muted);
    }

    .history-observation {
      margin-top: 13px;
      padding: 10px 12px;
      background: #fff8f7;
      border-radius: 10px;
      font-size: 12px;
      color: #806d74;
      line-height: 1.5;
    }

    .add-button {
      width: 100%;
      border: none;
      border-radius: 16px;
      background: var(--pink);
      color: white;
      padding: 17px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
      margin-top: 25px;
      box-shadow: 0 7px 18px rgba(217,111,140,.22);
      transition: .2s;
    }

    .add-button:hover {
      background: var(--pink-dark);
      transform: translateY(-1px);
    }

    .add-button:active {
      transform: scale(.98);
    }

    .tips {
      display: flex;
      gap: 12px;
      background: #f2f4ed;
      border-radius: 17px;
      padding: 16px;
      margin-top: 25px;
    }

    .tips-icon {
      font-size: 22px;
    }

    .tips strong {
      display: block;
      font-size: 12px;
      margin-bottom: 5px;
      color: #657d6d;
    }

    .tips p {
      font-size: 11px;
      line-height: 1.6;
      color: #7d8b7f;
    }

    footer {
      text-align: center;
      color: #b6a6ab;
      font-size: 10px;
      margin-top: 30px;
      line-height: 1.8;
    }

    /* Modal */

    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(55, 35, 43, .45);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 18px;
      z-index: 10;
    }

    .modal-overlay.active {
      display: flex;
    }

    .modal {
      width: 100%;
      max-width: 410px;
      background: white;
      border-radius: 25px;
      padding: 25px;
      animation: appear .25s ease;
    }

    @keyframes appear {
      from { opacity: 0; transform: translateY(15px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 22px;
    }

    .modal-header h2 {
      font-family: Georgia, serif;
      font-weight: 500;
      font-size: 24px;
      margin-bottom: 7px;
    }

    .modal-header p {
      font-size: 12px;
      color: var(--muted);
      line-height: 1.5;
    }

    .close-button {
      background: #fff2f4;
      border: none;
      border-radius: 50%;
      width: 34px;
      height: 34px;
      cursor: pointer;
      color: var(--pink-dark);
      font-size: 19px;
    }

    .form-group {
      margin-bottom: 19px;
    }

    .form-group label {
      display: block;
      font-size: 12px;
      font-weight: 600;
      margin-bottom: 9px;
    }

    .form-group input,
    .form-group textarea {
      width: 100%;
      border: 1px solid var(--border);
      background: #fffbfa;
      border-radius: 12px;
      padding: 14px;
      font-size: 13px;
      color: var(--text);
      outline: none;
      transition: .2s;
    }

    .form-group input:focus,
    .form-group textarea:focus {
      border-color: var(--pink);
      box-shadow: 0 0 0 3px rgba(217,111,140,.1);
    }

    .form-group textarea {
      resize: vertical;
      min-height: 90px;
    }

    .optional {
      font-weight: 400;
      color: var(--muted);
    }

    .form-hint {
      font-size: 10px;
      color: var(--muted);
      margin-top: 7px;
    }

    .form-error {
      color: #c64f69;
      font-size: 11px;
      margin-top: 8px;
      display: none;
    }

    .modal-actions {
      display: flex;
      gap: 10px;
      margin-top: 23px;
    }

    .cancel-button, .save-button {
      border: none;
      padding: 14px;
      border-radius: 12px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .cancel-button {
      flex: 1;
      background: #f8f1f2;
      color: #806e74;
    }

    .save-button {
      flex: 1.5;
      background: var(--pink);
      color: white;
    }

    .save-button:hover {
      background: var(--pink-dark);
    }

    .toast {
      position: fixed;
      bottom: 25px;
      left: 50%;
      transform: translate(-50%, 20px);
      background: #536e5d;
      color: white;
      padding: 13px 20px;
      border-radius: 30px;
      font-size: 12px;
      opacity: 0;
      pointer-events: none;
      transition: .3s;
      z-index: 20;
      width: max-content;
      max-width: 90%;
      text-align: center;
    }

    .toast.show {
      opacity: 1;
      transform: translate(-50%, 0);
    }

    @media (max-width: 360px) {
      .app { padding: 22px 16px; }
      .cycle-date { font-size: 26px; }
      .greeting h2 { font-size: 25px; }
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
          <small>Seu ciclo, seu cuidado</small>
        </div>
      </div>
      <div class="profile">🌷</div>
    </header>

    <section class="greeting">
      <p id="todayDate">Seu espaço de autocuidado</p>
      <h2>Olá! Cuide de você<br>em cada <span>fase.</span></h2>
    </section>

    <section class="cycle-card">
      <div class="card-label">Resumo do seu ciclo</div>
      <div class="cycle-date" id="lastCycleDate">Nenhum registro</div>
      <div class="cycle-description" id="cycleDescription">
        Registre seu primeiro ciclo para começar
      </div>

      <div class="card-divider"></div>

      <div class="card-footer">
        <div class="card-stat">
          <strong id="cycleCount">0</strong>
          <span>Ciclos registrados</span>
        </div>
        <div class="card-stat">
          <strong id="daysSince">—</strong>
          <span>Dias desde o início</span>
        </div>
        <div class="card-stat">
          <strong id="status">♡</strong>
          <span>Status</span>
        </div>
      </div>
    </section>

    <section>
      <div class="section-heading">
        <h3>Seu acompanhamento</h3>
        <span>Seu histórico ♡</span>
      </div>

      <div id="historyContainer"></div>
    </section>

    <button class="add-button" onclick="openModal()">
      ＋ &nbsp; Registrar início de um ciclo
    </button>

    <section class="tips">
      <div class="tips-icon">🌿</div>
      <div>
        <strong>Um lembrete para você</strong>
        <p>
          Seu corpo tem seu próprio ritmo. Acompanhar seu ciclo
          é uma maneira de conhecer melhor suas mudanças e
          cuidar do seu bem-estar.
        </p>
      </div>
    </section>

    <footer>
      Feito com carinho para você 🌸<br>
      Seus registros ficam salvos neste dispositivo.
    </footer>

  </main>

  <!-- Modal de registro -->

  <div class="modal-overlay" id="modalOverlay">
    <div class="modal" role="dialog" aria-modal="true"
         aria-labelledby="modalTitle">

      <div class="modal-header">
        <div>
          <h2 id="modalTitle">Novo ciclo 🌷</h2>
          <p>Vamos registrar uma nova etapa do seu acompanhamento.</p>
        </div>
        <button class="close-button" onclick="closeModal()"
                aria-label="Fechar">×</button>
      </div>

      <form id="cycleForm">

        <div class="form-group">
          <label for="startDate">Data de início do ciclo</label>
          <input type="date" id="startDate" required>
          <div class="form-hint">
            Selecione o primeiro dia da menstruação.
          </div>
          <div class="form-error" id="dateError">
            Selecione uma data válida.
          </div>
        </div>

        <div class="form-group">
          <label for="observation">
            Observação <span class="optional">(opcional)</span>
          </label>
          <textarea id="observation"
            placeholder="Como você está se sentindo? Alguma mudança ou sintoma que gostaria de registrar?"></textarea>
        </div>

        <div class="modal-actions">
          <button type="button" class="cancel-button"
                  onclick="closeModal()">
            Cancelar
          </button>
          <button type="submit" class="save-button">
            Salvar ciclo ♡
          </button>
        </div>

      </form>
    </div>
  </div>

  <div class="toast" id="toast">
    Ciclo registrado com sucesso! 🌸
  </div>

  <script>
    // Dados armazenados localmente no navegador.
    // Para iniciar sem registros, mantenha o array vazio.

    let cycles = [];

    try {
      const saved = localStorage.getItem("florescer_cycles");
      if (saved) {
        const parsed = JSON.parse(saved);
        if (Array.isArray(parsed)) {
          cycles = parsed.filter(c =>
            c && typeof c.date === "string" &&
            !isNaN(new Date(c.date + "T12:00:00").getTime())
          );
        }
      }
    } catch (error) {
      cycles = [];
    }

    const $ = id => document.getElementById(id);

    function localDateString(date) {
      const year = date.getFullYear();
      const month = String(date.getMonth() + 1).padStart(2, "0");
      const day = String(date.getDate()).padStart(2, "0");
      return `${year}-${month}-${day}`;
    }

    function parseDate(value) {
      const [year, month, day] = value.split("-").map(Number);
      return new Date(year, month - 1, day, 12);
    }

    function formatDate(value) {
      return parseDate(value).toLocaleDateString("pt-BR", {
        day: "2-digit",
        month: "long",
        year: "numeric"
      });
    }

    function daysBetween(first, second) {
      const a = parseDate(first);
      const b = parseDate(second);
      return Math.round((b - a) / 86400000);
    }

    function escapeHTML(value) {
      return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
      })[char]);
    }

    function saveCycles() {
      try {
        localStorage.setItem(
          "florescer_cycles",
          JSON.stringify(cycles)
        );
      } catch (error) {
        showToast("Não foi possível salvar neste dispositivo.");
      }
    }

    function render() {
      const today = localDateString(new Date());

      $("todayDate").textContent =
        new Date().toLocaleDateString("pt-BR", {
          weekday: "long",
          day: "numeric",
          month: "long"
        });

      const sorted = [...cycles].sort((a, b) =>
        b.date.localeCompare(a.date)
      );

      const validCycles = sorted.filter(c => c.date <= today);
      const latest = validCycles[0];

      $("cycleCount").textContent = cycles.length;

      if (!latest) {
        $("lastCycleDate").textContent = "Nenhum registro";
        $("cycleDescription").textContent =
          "Registre seu primeiro ciclo para começar";
        $("daysSince").textContent = "—";
        $("status").textContent = "♡";
      } else {
        const days = daysBetween(latest.date, today);

        $("lastCycleDate").textContent = formatDate(latest.date);
        $("cycleDescription").textContent =
          "Início do seu último ciclo registrado";
        $("daysSince").textContent = days;
        $("status").textContent = "Registrado";
      }

      renderHistory(sorted);
    }

    function renderHistory(sorted) {
      const container = $("historyContainer");

      if (sorted.length === 0) {
        container.innerHTML = `
          <div class="empty-card">
            <div class="empty-icon">🌺</div>
            <h3>Seu acompanhamento começa aqui</h3>
            <p>
              Você ainda não possui ciclos registrados.
              Que tal registrar o primeiro? Assim, poderá
              acompanhar seu histórico com carinho.
            </p>
          </div>
        `;
        return;
      }

      container.innerHTML = `
        <div class="history-card">
          ${sorted.map((cycle, index) => `
            <div class="history-item">
              <div class="history-icon">🌸</div>
              <div class="history-info">
                <strong>
                  ${index === 0 ? "Último ciclo registrado" : "Ciclo registrado"}
                </strong>
                <span>${escapeHTML(formatDate(cycle.date))}</span>
              </div>
              <span style="font-size:18px;color:#d96f8c">♡</span>
            </div>

            ${cycle.observation ? `
              <div class="history-observation">
                <strong>Observação:</strong>
                ${escapeHTML(cycle.observation)}
              </div>
            ` : ""}

            ${index !== sorted.length - 1 ? `
              <div style="height:1px;background:#f3e8eb;margin:15px 0"></div>
            ` : ""}
          `).join("")}
        </div>
      `;
    }

    function openModal() {
      $("modalOverlay").classList.add("active");
      $("startDate").value = localDateString(new Date());
      $("startDate").max = localDateString(new Date());
      $("dateError").style.display = "none";

      setTimeout(() => $("startDate").focus(), 100);
    }

    function closeModal() {
      $("modalOverlay").classList.remove("active");
      $("cycleForm").reset();
      $("dateError").style.display = "none";
    }

    function showToast(message) {
      const toast = $("toast");
      toast.textContent = message;
      toast.classList.add("show");

      setTimeout(() => {
        toast.classList.remove("show");
      }, 2800);
    }

    $("cycleForm").addEventListener("submit", function(event) {
      event.preventDefault();

      const date = $("startDate").value;
      const observation = $("observation").value.trim();
      const today = localDateString(new Date());

      if (!date || date > today) {
        $("dateError").style.display = "block";
        return;
      }

      // Impede registrar a mesma data duas vezes.
      if (cycles.some(cycle => cycle.date === date)) {
        $("dateError").textContent =
          "Já existe um ciclo registrado para essa data.";
        $("dateError").style.display = "block";
        return;
      }

      cycles.push({
        id: Date.now(),
        date,
        observation
      });

      saveCycles();
      render();
      closeModal();

      showToast("Ciclo registrado com sucesso! 🌸");
    });

    // Fechar modal ao clicar fora dele.
    $("modalOverlay").addEventListener("click", function(event) {
      if (event.target === this) {
        closeModal();
      }
    });

    // Fechar modal com a tecla Escape.
    document.addEventListener("keydown", function(event) {
      if (event.key === "Escape") {
        closeModal();
      }
    });

    // Inicialização.
    render();
  </script>

</body>
</html>
```