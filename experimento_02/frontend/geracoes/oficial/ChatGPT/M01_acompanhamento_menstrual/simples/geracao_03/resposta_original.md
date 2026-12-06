```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#fff7f5">
    <title>Meu Ciclo | Acompanhamento Menstrual</title>

    <style>
        :root {
        --pink: #e77f91;
        --pink-dark: #c75e75;
        --pink-light: #fce8eb;
        --rose: #fff4f3;
        --purple: #927bb5;
        --purple-light: #f0ebf8;
        --green: #789d88;
        --green-light: #eaf3ed;
        --text: #39323a;
        --muted: #99909a;
        --white: #ffffff;
        --border: #f1e8e9;
        --shadow: 0 8px 30px rgba(120, 75, 90, .07);
        }

        * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        }

        body {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        background: #faf7f6;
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
        max-width: 480px;
        margin: 0 auto;
        min-height: 100vh;
        background: #fffdfc;
        position: relative;
        padding-bottom: 95px;
        box-shadow: 0 0 50px rgba(70, 40, 50, .04);
        }

        header {
        padding: 30px 25px 20px;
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
        background: var(--pink-light);
        color: var(--pink-dark);
        border-radius: 15px;
        display: grid;
        place-items: center;
        font-size: 23px;
        }

        .brand h1 {
        font-size: 21px;
        letter-spacing: -.8px;
        }

        .brand span {
        color: var(--pink-dark);
        }

        .profile {
        width: 42px;
        height: 42px;
        background: var(--purple-light);
        color: var(--purple);
        border-radius: 50%;
        display: grid;
        place-items: center;
        font-size: 19px;
        }

        .greeting {
        padding: 12px 25px 22px;
        }

        .greeting p {
        color: var(--muted);
        font-size: 13px;
        margin-bottom: 7px;
        }

        .greeting h2 {
        font-size: 25px;
        font-weight: 650;
        letter-spacing: -.8px;
        }

        .greeting h2 span {
        color: var(--pink-dark);
        }

        .cycle-card {
        margin: 0 20px;
        padding: 24px;
        border-radius: 25px;
        background: linear-gradient(140deg, #fce8eb, #f9e9f0 60%, #eee8f6);
        position: relative;
        overflow: hidden;
        }

        .cycle-card::after {
        content: "🌸";
        position: absolute;
        font-size: 105px;
        right: -9px;
        bottom: -18px;
        opacity: .15;
        transform: rotate(-20deg);
        }

        .card-label {
        color: #9c6d7c;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        font-weight: 650;
        }

        .cycle-number {
        display: flex;
        align-items: baseline;
        gap: 8px;
        margin: 12px 0 5px;
        }

        .cycle-number strong {
        font-size: 54px;
        line-height: 1;
        color: #9d536b;
        }

        .cycle-number span {
        font-size: 15px;
        color: #986f7e;
        }

        .cycle-status {
        font-size: 13px;
        color: #986f7e;
        margin-bottom: 23px;
        }

        .progress-info {
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        color: #986f7e;
        margin-bottom: 8px;
        }

        .progress-track {
        height: 8px;
        background: rgba(255,255,255,.65);
        border-radius: 20px;
        overflow: hidden;
        max-width: 85%;
        }

        .progress-fill {
        height: 100%;
        width: 45%;
        background: linear-gradient(90deg, #d77d91, #b879a6);
        border-radius: 20px;
        transition: width .3s;
        }

        .next-period {
        margin-top: 17px;
        font-size: 12px;
        color: #986f7e;
        }

        .next-period strong {
        color: #8d5268;
        }

        .section {
        padding: 27px 22px 0;
        }

        .section-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 16px;
        }

        .section-header h3 {
        font-size: 17px;
        font-weight: 650;
        }

        .section-header small {
        font-size: 12px;
        color: var(--muted);
        }

        .stats {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
        }

        .stat-card {
        padding: 17px;
        border: 1px solid var(--border);
        border-radius: 18px;
        background: white;
        }

        .stat-icon {
        width: 34px;
        height: 34px;
        border-radius: 11px;
        display: grid;
        place-items: center;
        font-size: 17px;
        margin-bottom: 12px;
        }

        .stat-icon.pink { background: var(--pink-light); }
        .stat-icon.purple { background: var(--purple-light); }
        .stat-icon.green { background: var(--green-light); }
        .stat-icon.yellow { background: #fff4df; }

        .stat-card strong {
        font-size: 22px;
        display: block;
        margin-bottom: 4px;
        }

        .stat-card p {
        font-size: 11px;
        color: var(--muted);
        }

        .calendar-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 17px 13px;
        }

        .calendar-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0 5px 15px;
        }

        .calendar-heading strong {
        font-size: 14px;
        }

        .calendar-heading button {
        border: 0;
        background: var(--rose);
        color: var(--pink-dark);
        border-radius: 8px;
        width: 28px;
        height: 28px;
        }

        .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        text-align: center;
        gap: 5px 0;
        }

        .weekday {
        font-size: 10px;
        color: var(--muted);
        padding-bottom: 10px;
        }

        .day {
        height: 36px;
        display: grid;
        place-items: center;
        font-size: 12px;
        border-radius: 50%;
        position: relative;
        cursor: pointer;
        }

        .day.period {
        background: #f7d9df;
        color: #ad526a;
        }

        .day.predicted {
        background: #fcecef;
        color: #bd7284;
        border: 1px dashed #dc9cab;
        }

        .day.today {
        background: var(--pink);
        color: white;
        font-weight: bold;
        }

        .day.selected {
        outline: 2px solid var(--purple);
        outline-offset: 2px;
        }

        .calendar-legend {
        display: flex;
        gap: 15px;
        flex-wrap: wrap;
        padding: 15px 5px 0;
        }

        .legend-item {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 10px;
        color: var(--muted);
        }

        .legend-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        }

        .action-card {
        background: #f7f3fa;
        border-radius: 20px;
        padding: 20px;
        margin-top: 23px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        }

        .action-card h3 {
        font-size: 15px;
        margin-bottom: 5px;
        }

        .action-card p {
        color: #8c8292;
        font-size: 11px;
        line-height: 1.5;
        max-width: 205px;
        }

        .action-card button {
        background: var(--purple);
        color: white;
        border: none;
        padding: 12px 14px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 600;
        white-space: nowrap;
        box-shadow: 0 5px 12px rgba(146,123,181,.2);
        }

        .insight {
        background: #f1f6f1;
        border-radius: 18px;
        padding: 17px;
        display: flex;
        gap: 12px;
        margin-bottom: 20px;
        }

        .insight-icon {
        font-size: 23px;
        }

        .insight h4 {
        font-size: 13px;
        margin-bottom: 5px;
        color: #5e806a;
        }

        .insight p {
        font-size: 11px;
        line-height: 1.6;
        color: #778b7c;
        }

        nav {
        position: fixed;
        bottom: 0;
        left: 50%;
        transform: translateX(-50%);
        max-width: 480px;
        width: 100%;
        height: 75px;
        background: rgba(255,253,252,.97);
        border-top: 1px solid var(--border);
        display: flex;
        justify-content: space-around;
        align-items: center;
        z-index: 5;
        }

        .nav-item {
        background: none;
        border: none;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 5px;
        color: #aaa1aa;
        font-size: 10px;
        }

        .nav-item .nav-icon {
        font-size: 20px;
        }

        .nav-item.active {
        color: var(--pink-dark);
        font-weight: 650;
        }

        /* Modal */

        .overlay {
        display: none;
        position: fixed;
        inset: 0;
        background: rgba(48, 35, 45, .45);
        z-index: 10;
        justify-content: center;
        align-items: center;
        padding: 20px;
        }

        .overlay.show {
        display: flex;
        }

        .modal {
        background: white;
        width: 100%;
        max-width: 390px;
        padding: 25px;
        border-radius: 24px;
        animation: appear .2s ease;
        }

        @keyframes appear {
        from { opacity: 0; transform: translateY(12px); }
        to { opacity: 1; transform: translateY(0); }
        }

        .modal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
        }

        .modal-header h2 {
        font-size: 19px;
        }

        .close {
        border: none;
        background: var(--rose);
        color: var(--pink-dark);
        width: 32px;
        height: 32px;
        border-radius: 50%;
        font-size: 18px;
        }

        .modal-description {
        font-size: 12px;
        color: var(--muted);
        line-height: 1.6;
        margin-bottom: 20px;
        }

        .form-group {
        margin-bottom: 17px;
        }

        .form-group label {
        display: block;
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 8px;
        }

        .form-group input {
        width: 100%;
        border: 1px solid var(--border);
        background: #fffafa;
        border-radius: 12px;
        padding: 13px;
        outline: none;
        color: var(--text);
        }

        .form-group input:focus {
        border-color: var(--pink);
        }

        .modal-note {
        background: #fff4f4;
        padding: 12px;
        border-radius: 12px;
        color: #a66e7c;
        font-size: 11px;
        line-height: 1.5;
        margin-bottom: 18px;
        }

        .save-btn {
        background: var(--pink);
        color: white;
        border: none;
        width: 100%;
        border-radius: 13px;
        padding: 14px;
        font-weight: 650;
        transition: .2s;
        }

        .save-btn:hover {
        background: var(--pink-dark);
        }

        .toast {
        position: fixed;
        bottom: 90px;
        left: 50%;
        transform: translate(-50%, 20px);
        background: #463b45;
        color: white;
        padding: 13px 20px;
        border-radius: 12px;
        font-size: 12px;
        opacity: 0;
        pointer-events: none;
        transition: .3s;
        z-index: 20;
        width: max-content;
        max-width: 90%;
        }

        .toast.show {
        opacity: 1;
        transform: translate(-50%, 0);
        }

        @media (max-width: 350px) {
        .cycle-card { padding: 19px; }
        .cycle-number strong { font-size: 45px; }
        .action-card { flex-direction: column; align-items: flex-start; }
        .action-card button { width: 100%; }
        }
    </style>
    </head>

    <body>

    <div class="app">

    <header>
        <div class="brand">
        <div class="brand-icon">🌷</div>
        <h1>meu<span>ciclo</span></h1>
        </div>
        <div class="profile">♡</div>
    </header>

    <section class="greeting">
        <p id="greetingDate">DOMINGO, 06 DE DEZEMBRO</p>
        <h2>Olá, <span>flor!</span> 🌸</h2>
    </section>

    <section class="cycle-card">
        <div class="card-label">Seu ciclo atual</div>

        <div class="cycle-number">
        <strong id="cycleDay">12</strong>
        <span>º dia do ciclo</span>
        </div>

        <p class="cycle-status" id="cycleStatus">Você está na fase folicular 🌱</p>

        <div class="progress-info">
        <span>Progresso do ciclo</span>
        <span id="progressText">12 de 28 dias</span>
        </div>

        <div class="progress-track">
        <div class="progress-fill" id="progressFill"></div>
        </div>

        <div class="next-period">
        Próxima menstruação prevista: <strong id="nextPeriod">22 de dezembro</strong>
        </div>
    </section>

    <section class="section">
        <div class="section-header">
        <h3>Seu resumo 💗</h3>
        <small>Visão geral</small>
        </div>

        <div class="stats">
        <div class="stat-card">
            <div class="stat-icon pink">🩸</div>
            <strong id="periodDuration">5 dias</strong>
            <p>Duração média da menstruação</p>
        </div>

        <div class="stat-card">
            <div class="stat-icon purple">🔄</div>
            <strong id="averageCycle">28 dias</strong>
            <p>Duração média do ciclo</p>
        </div>

        <div class="stat-card">
            <div class="stat-icon green">🌿</div>
            <strong id="ovulationDate">16 dez</strong>
            <p>Ovulação estimada</p>
        </div>

        <div class="stat-card">
            <div class="stat-icon yellow">✨</div>
            <strong id="fertileWindow">11–17 dez</strong>
            <p>Janela fértil estimada</p>
        </div>
        </div>
    </section>

    <section class="section">
        <div class="section-header">
        <h3>Calendário menstrual</h3>
        <small id="calendarYear">2026</small>
        </div>

        <div class="calendar-card">
        <div class="calendar-heading">
            <button id="prevMonth" aria-label="Mês anterior">‹</button>
            <strong id="monthTitle">Dezembro 2026</strong>
            <button id="nextMonth" aria-label="Próximo mês">›</button>
        </div>

        <div class="calendar-grid" id="calendar">
        </div>

        <div class="calendar-legend">
            <div class="legend-item">
            <span class="legend-dot" style="background:#f0c4cf"></span>
            Menstruação
            </div>
            <div class="legend-item">
            <span class="legend-dot" style="background:#fcecef;border:1px dashed #dc9cab"></span>
            Prevista
            </div>
            <div class="legend-item">
            <span class="legend-dot" style="background:#e77f91"></span>
            Hoje
            </div>
        </div>
        </div>

        <div class="action-card">
        <div>
            <h3>Menstruação começou? 💕</h3>
            <p>Registre o início do seu ciclo para manter seu acompanhamento atualizado.</p>
        </div>
        <button id="openModal">+ Registrar</button>
        </div>
    </section>

    <section class="section">
        <div class="section-header">
        <h3>Uma dica para você 🌼</h3>
        </div>

        <div class="insight">
        <div class="insight-icon">🌿</div>
        <div>
            <h4>Escute seu corpo!</h4>
            <p>
            Cada fase do ciclo pode trazer mudanças no humor, energia e disposição.
            Observe como você se sente e lembre-se de cuidar de si mesma.
            </p>
        </div>
        </div>
    </section>

    <nav>
        <button class="nav-item active" data-tab="Início">
        <span class="nav-icon">⌂</span>
        Início
        </button>
        <button class="nav-item" data-tab="Calendário">
        <span class="nav-icon">▦</span>
        Calendário
        </button>
        <button class="nav-item" data-tab="Registros">
        <span class="nav-icon">♡</span>
        Registros
        </button>
        <button class="nav-item" data-tab="Perfil">
        <span class="nav-icon">☻</span>
        Perfil
        </button>
    </nav>

    </div>

    <!-- Modal de registro -->

    <div class="overlay" id="modalOverlay">
    <div class="modal">

        <div class="modal-header">
        <h2>Registrar menstruação 🌸</h2>
        <button class="close" id="closeModal">×</button>
        </div>

        <p class="modal-description">
        Informe quando sua menstruação começou. Seus dados serão atualizados automaticamente.
        </p>

        <form id="periodForm">

        <div class="form-group">
            <label for="startDate">Data de início do ciclo</label>
            <input type="date" id="startDate" required>
        </div>

        <div class="form-group">
            <label for="endDate">Data de término (opcional)</label>
            <input type="date" id="endDate">
        </div>

        <div class="modal-note">
            💗 Seus registros são fictícios e ficam armazenados apenas neste navegador.
        </div>

        <button class="save-btn" type="submit">Salvar registro</button>

        </form>
    </div>
    </div>

    <div class="toast" id="toast"></div>

    <script>
    // Dados fictícios iniciais
    const dados = {
        cicloMedio: 28,
        duracaoMedia: 5,
        inicio: new Date(2026, 10, 25),
        historico: [
        { inicio: "2026-11-25", fim: "2026-11-29" },
        { inicio: "2026-10-28", fim: "2026-11-01" }
        ]
    };

    const hoje = new Date();
    hoje.setHours(0, 0, 0, 0);

    let mesExibido = new Date(hoje.getFullYear(), hoje.getMonth(), 1);
    let dataSelecionada = null;

    const $ = id => document.getElementById(id);

    function formatarData(data, formato = {}) {
        return data.toLocaleDateString("pt-BR", formato);
    }

    function adicionarDias(data, dias) {
        const nova = new Date(data);
        nova.setDate(nova.getDate() + dias);
        return nova;
    }

    function dataISO(data) {
        const ano = data.getFullYear();
        const mes = String(data.getMonth() + 1).padStart(2, "0");
        const dia = String(data.getDate()).padStart(2, "0");
        return `${ano}-${mes}-${dia}`;
    }

    function diferencaDias(data1, data2) {
        return Math.floor((data2 - data1) / 86400000);
    }

    function obterInicioAtual() {
        return new Date(dados.inicio);
    }

    function atualizarResumo() {
        const inicio = obterInicioAtual();
        const diaAtual = Math.max(1, diferencaDias(inicio, hoje) + 1);

        const proximaMenstruacao = adicionarDias(inicio, dados.cicloMedio);
        const ovulacao = adicionarDias(inicio, dados.cicloMedio - 14);
        const inicioFertil = adicionarDias(ovulacao, -5);
        const fimFertil = adicionarDias(ovulacao, 1);

        $("cycleDay").textContent = diaAtual;
        $("progressText").textContent = `${Math.min(diaAtual, dados.cicloMedio)} de ${dados.cicloMedio} dias`;
        $("progressFill").style.width =
        `${Math.min(100, diaAtual / dados.cicloMedio * 100)}%`;

        $("nextPeriod").textContent = formatarData(proximaMenstruacao, {
        day: "numeric",
        month: "long"
        });

        $("ovulationDate").textContent = formatarData(ovulacao, {
        day: "numeric",
        month: "short"
        });

        $("fertileWindow").textContent =
        `${formatarData(inicioFertil, {day:"numeric"})}–${formatarData(fimFertil, {day:"numeric", month:"short"})}`;

        $("averageCycle").textContent = `${dados.cicloMedio} dias`;
        $("periodDuration").textContent = `${dados.duracaoMedia} dias`;

        let fase = "";

        if (diaAtual <= dados.duracaoMedia) {
        fase = "Você está na fase menstrual 🩸";
        } else if (diaAtual < dados.cicloMedio - 14) {
        fase = "Você está na fase folicular 🌱";
        } else if (diaAtual <= dados.cicloMedio - 12) {
        fase = "Período próximo à ovulação 🌼";
        } else if (diaAtual <= dados.cicloMedio - 8) {
        fase = "Janela fértil estimada 💚";
        } else {
        fase = "Você está na fase lútea 🌙";
        }

        $("cycleStatus").textContent = fase;
    }

    function renderizarCalendario() {
        const ano = mesExibido.getFullYear();
        const mes = mesExibido.getMonth();

        $("monthTitle").textContent = mesExibido.toLocaleDateString("pt-BR", {
        month: "long",
        year: "numeric"
        });

        $("calendarYear").textContent = ano;

        const calendario = $("calendar");
        calendario.innerHTML = "";

        const diasSemana = ["D", "S", "T", "Q", "Q", "S", "S"];

        diasSemana.forEach(dia => {
        const elemento = document.createElement("div");
        elemento.className = "weekday";
        elemento.textContent = dia;
        calendario.appendChild(elemento);
        });

        const primeiroDia = new Date(ano, mes, 1).getDay();
        const totalDias = new Date(ano, mes + 1, 0).getDate();

        for (let i = 0; i < primeiroDia; i++) {
        calendario.appendChild(document.createElement("div"));
        }

        const inicio = obterInicioAtual();
        const proxima = adicionarDias(inicio, dados.cicloMedio);

        for (let dia = 1; dia <= totalDias; dia++) {
        const data = new Date(ano, mes, dia);
        const elemento = document.createElement("div");

        elemento.className = "day";
        elemento.textContent = dia;

        const diferenca = diferencaDias(inicio, data);

        if (diferenca >= 0 && diferenca < dados.duracaoMedia) {
            elemento.classList.add("period");
        }

        if (diferencaDias(proxima, data) >= 0 &&
            diferencaDias(proxima, data) < dados.duracaoMedia) {
            elemento.classList.add("predicted");
        }

        if (data.getTime() === hoje.getTime()) {
            elemento.classList.add("today");
        }

        if (dataSelecionada && data.getTime() === dataSelecionada.getTime()) {
            elemento.classList.add("selected");
        }

        elemento.addEventListener("click", () => {
            dataSelecionada = data;
            renderizarCalendario();

            if (data > hoje) {
            mostrarToast("Data futura selecionada.");
            } else {
            mostrarToast(formatarData(data));
            }
        });

        calendario.appendChild(elemento);
        }
    }

    function mostrarToast(mensagem) {
        const toast = $("toast");
        toast.textContent = mensagem;
        toast.classList.add("show");

        clearTimeout(window.toastTimeout);

        window.toastTimeout = setTimeout(() => {
        toast.classList.remove("show");
        }, 2600);
    }

    function abrirModal() {
        $("startDate").value = dataISO(hoje);
        $("endDate").value = "";
        $("endDate").removeAttribute("min");
        $("endDate").setAttribute("max", dataISO(hoje));
        $("modalOverlay").classList.add("show");
    }

    function fecharModal() {
        $("modalOverlay").classList.remove("show");
    }

    $("openModal").addEventListener("click", abrirModal);
    $("closeModal").addEventListener("click", fecharModal);

    $("modalOverlay").addEventListener("click", event => {
        if (event.target === $("modalOverlay")) {
        fecharModal();
        }
    });

    $("periodForm").addEventListener("submit", event => {
        event.preventDefault();

        const inicio = $("startDate").value;
        const fim = $("endDate").value;

        if (!inicio) {
        mostrarToast("Informe a data de início.");
        return;
        }

        const dataInicio = new Date(inicio + "T00:00:00");
        const dataFim = fim ? new Date(fim + "T00:00:00") : null;

        if (dataInicio > hoje) {
        mostrarToast("A data de início não pode ser futura.");
        return;
        }

        if (dataFim && dataFim < dataInicio) {
        mostrarToast("A data final deve ser posterior ao início.");
        return;
        }

        if (dataFim && dataFim > hoje) {
        mostrarToast("A data final não pode ser futura.");
        return;
        }

        dados.inicio = dataInicio;

        if (dataFim) {
        dados.duracaoMedia = diferencaDias(dataInicio, dataFim) + 1;
        }

        dados.historico.unshift({
        inicio,
        fim: fim || null
        });

        // Atualiza os dados fictícios localmente
        localStorage.setItem("meuCicloDados", JSON.stringify(dados));

        atualizarResumo();
        renderizarCalendario();
        fecharModal();

        mostrarToast("✨ Ciclo registrado com sucesso!");
    });

    $("prevMonth").addEventListener("click", () => {
        mesExibido.setMonth(mesExibido.getMonth() - 1);
        renderizarCalendario();
    });

    $("nextMonth").addEventListener("click", () => {
        mesExibido.setMonth(mesExibido.getMonth() + 1);
        renderizarCalendario();
    });

    // Navegação demonstrativa
    document.querySelectorAll(".nav-item").forEach(item => {
        item.addEventListener("click", () => {
        document.querySelectorAll(".nav-item").forEach(nav => {
            nav.classList.remove("active");
        });

        item.classList.add("active");

        const destino = item.dataset.tab;

        if (destino === "Calendário") {
            document.querySelector(".calendar-card").scrollIntoView({
            behavior: "smooth",
            block: "center"
            });
        } else if (destino === "Registros") {
            abrirModal();
        } else if (destino === "Perfil") {
            mostrarToast("Área de perfil demonstrativa 💗");
        } else {
            window.scrollTo({ top: 0, behavior: "smooth" });
        }
        });
    });

    // Recupera os registros salvos no navegador
    function carregarDados() {
        try {
        const salvo = localStorage.getItem("meuCicloDados");

        if (salvo) {
            const recuperado = JSON.parse(salvo);

            if (recuperado.inicio) {
            dados.inicio = new Date(recuperado.inicio);
            }

            if (recuperado.cicloMedio) {
            dados.cicloMedio = recuperado.cicloMedio;
            }

            if (recuperado.duracaoMedia) {
            dados.duracaoMedia = recuperado.duracaoMedia;
            }

            if (Array.isArray(recuperado.historico)) {
            dados.historico = recuperado.historico;
            }
        }
        } catch (erro) {
        console.warn("Não foi possível recuperar os dados locais.");
        }
    }

    function iniciar() {
        $("greetingDate").textContent = hoje.toLocaleDateString("pt-BR", {
        weekday: "long",
        day: "2-digit",
        month: "long"
        }).toUpperCase();

        carregarDados();
        atualizarResumo();
        renderizarCalendario();
    }

    iniciar();
</script>

</body>
</html>
```