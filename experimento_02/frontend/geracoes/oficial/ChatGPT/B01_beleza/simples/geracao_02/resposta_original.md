```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#f8f3f1">
  <title>Essenza Beauty | Serviços</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: "Segoe UI", Arial, sans-serif;
      background: #f8f5f3;
      color: #342b2b;
      min-height: 100vh;
    }

    button {
      font: inherit;
      cursor: pointer;
    }

    .app {
      max-width: 480px;
      min-height: 100vh;
      margin: auto;
      background: #fff;
      box-shadow: 0 0 35px rgba(70, 40, 40, .07);
      padding-bottom: 100px;
      position: relative;
    }

    header {
      padding: 27px 24px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .logo {
      font-family: Georgia, serif;
      font-size: 25px;
      color: #a66d76;
      letter-spacing: 1px;
    }

    .logo small {
      display: block;
      font-family: Arial, sans-serif;
      font-size: 9px;
      letter-spacing: 4px;
      color: #9b8581;
      margin-top: 4px;
    }

    .profile {
      width: 43px;
      height: 43px;
      border-radius: 50%;
      background: #f2e3e2;
      display: grid;
      place-items: center;
      font-size: 21px;
    }

    .welcome {
      margin: 8px 24px 23px;
    }

    .welcome p {
      color: #a18d88;
      font-size: 13px;
      margin-bottom: 7px;
    }

    .welcome h1 {
      font-family: Georgia, serif;
      font-size: 29px;
      font-weight: 400;
      line-height: 1.25;
    }

    .welcome h1 span {
      color: #b77882;
      font-style: italic;
    }

    .banner {
      margin: 0 20px 28px;
      min-height: 155px;
      border-radius: 17px;
      padding: 22px;
      background: linear-gradient(120deg, #e9caca, #f5e4df);
      position: relative;
      overflow: hidden;
      display: flex;
      align-items: center;
    }

    .banner-content {
      position: relative;
      z-index: 1;
      max-width: 65%;
    }

    .banner small {
      color: #8d6264;
      font-size: 10px;
      letter-spacing: 2px;
      font-weight: bold;
    }

    .banner h2 {
      font-family: Georgia, serif;
      font-weight: 400;
      font-size: 24px;
      color: #704d50;
      margin: 9px 0;
    }

    .banner p {
      color: #866b6a;
      font-size: 12px;
    }

    .banner-art {
      position: absolute;
      right: 12px;
      bottom: -8px;
      font-size: 105px;
      opacity: .75;
      transform: rotate(-12deg);
    }

    .section {
      padding: 0 20px;
    }

    .section-heading {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
    }

    .section-heading h2 {
      font-family: Georgia, serif;
      font-size: 22px;
      font-weight: 400;
    }

    .section-heading span {
      font-size: 11px;
      color: #ad7b80;
    }

    .categories {
      display: flex;
      gap: 9px;
      overflow-x: auto;
      padding-bottom: 18px;
      scrollbar-width: none;
    }

    .categories::-webkit-scrollbar {
      display: none;
    }

    .category {
      flex-shrink: 0;
      padding: 10px 16px;
      border-radius: 30px;
      border: 1px solid #eee4e1;
      background: white;
      color: #8c7774;
      font-size: 12px;
      transition: .2s;
    }

    .category.active {
      background: #a96f79;
      color: white;
      border-color: #a96f79;
    }

    .services {
      display: grid;
      gap: 12px;
    }

    .service {
      border: 1px solid #eee8e6;
      border-radius: 14px;
      padding: 14px;
      display: flex;
      align-items: center;
      gap: 13px;
      transition: .2s;
      cursor: pointer;
      background: white;
    }

    .service:hover {
      border-color: #d5a6a9;
      transform: translateY(-1px);
    }

    .service.selected {
      border: 1.5px solid #ad7780;
      background: #fffafa;
      box-shadow: 0 3px 12px rgba(173, 119, 128, .10);
    }

    .service-icon {
      width: 62px;
      height: 62px;
      flex-shrink: 0;
      background: #f7edeb;
      border-radius: 12px;
      display: grid;
      place-items: center;
      font-size: 29px;
    }

    .service-info {
      flex: 1;
      min-width: 0;
    }

    .service-info h3 {
      font-size: 14px;
      font-weight: 600;
      margin-bottom: 5px;
    }

    .service-info p {
      font-size: 11px;
      color: #a18f8a;
      margin-bottom: 7px;
    }

    .service-info strong {
      font-size: 14px;
      color: #a96f79;
    }

    .duration {
      color: #a18f8a;
      font-size: 10px;
      margin-left: 5px;
      font-weight: normal;
    }

    .check {
      width: 23px;
      height: 23px;
      border: 1px solid #e5d9d6;
      border-radius: 50%;
      display: grid;
      place-items: center;
      color: transparent;
      font-size: 12px;
      flex-shrink: 0;
    }

    .service.selected .check {
      background: #a96f79;
      color: white;
      border-color: #a96f79;
    }

    .empty {
      text-align: center;
      padding: 30px 10px;
      color: #a18f8a;
      font-size: 13px;
    }

    .bottom-bar {
      position: fixed;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 480px;
      background: white;
      padding: 15px 20px 22px;
      box-shadow: 0 -5px 25px rgba(50, 30, 30, .07);
      z-index: 5;
    }

    .bottom-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }

    .total-label {
      font-size: 11px;
      color: #a18f8a;
      margin-bottom: 4px;
    }

    .total-value {
      font-family: Georgia, serif;
      font-size: 23px;
      color: #a96f79;
    }

    .continue {
      border: none;
      background: #a96f79;
      color: white;
      padding: 15px 22px;
      border-radius: 30px;
      font-size: 13px;
      font-weight: 600;
      transition: .2s;
    }

    .continue:disabled {
      background: #d9c7c5;
      cursor: not-allowed;
    }

    .continue:not(:disabled):hover {
      background: #8d5863;
      transform: translateY(-2px);
    }

    .selected-count {
      font-size: 10px;
      color: #a18f8a;
      margin-top: 3px;
    }

    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(40, 25, 25, .45);
      display: none;
      justify-content: center;
      align-items: center;
      padding: 20px;
      z-index: 10;
    }

    .modal-overlay.show {
      display: flex;
    }

    .modal {
      background: white;
      width: 100%;
      max-width: 400px;
      padding: 27px;
      border-radius: 19px;
      animation: appear .2s ease;
    }

    @keyframes appear {
      from { opacity: 0; transform: translateY(12px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .modal h2 {
      font-family: Georgia, serif;
      font-weight: 400;
      font-size: 24px;
      margin-bottom: 9px;
    }

    .modal p {
      color: #a18f8a;
      font-size: 12px;
      line-height: 1.6;
      margin-bottom: 17px;
    }

    .modal-list {
      background: #fbf6f5;
      padding: 13px;
      border-radius: 12px;
      margin-bottom: 17px;
      font-size: 13px;
      line-height: 2;
    }

    .modal-actions {
      display: flex;
      gap: 10px;
    }

    .modal-actions button {
      flex: 1;
      padding: 13px;
      border-radius: 25px;
      border: none;
      font-size: 12px;
    }

    .close-modal {
      background: #f3e9e7;
      color: #8b6665;
    }

    .confirm {
      background: #a96f79;
      color: white;
    }

    .toast {
      position: fixed;
      top: 20px;
      left: 50%;
      transform: translate(-50%, -20px);
      background: #79565a;
      color: white;
      padding: 12px 20px;
      border-radius: 25px;
      font-size: 12px;
      opacity: 0;
      transition: .3s;
      z-index: 20;
      pointer-events: none;
      text-align: center;
      width: max-content;
      max-width: 90%;
    }

    .toast.show {
      opacity: 1;
      transform: translate(-50%, 0);
    }

    @media (max-width: 360px) {
      .service-icon {
        width: 52px;
        height: 52px;
      }
      .service-info h3 {
        font-size: 12px;
      }
      .continue {
        padding: 13px 16px;
      }
    }
  </style>
</head>
<body>

  <main class="app">

    <header>
      <div class="logo">
        essenza
        <small>BEAUTY STUDIO</small>
      </div>
      <div class="profile">👩🏻</div>
    </header>

    <section class="welcome">
      <p>SEJA BEM-VINDA AO NOSSO ESPAÇO ✨</p>
      <h1>Seu momento de <span>beleza</span><br>começa aqui.</h1>
    </section>

    <section class="banner">
      <div class="banner-content">
        <small>UM TEMPO PARA VOCÊ</small>
        <h2>Realce sua<br>beleza natural.</h2>
        <p>Você merece esse cuidado especial.</p>
      </div>
      <div class="banner-art">🌷</div>
    </section>

    <section class="section">
      <div class="section-heading">
        <h2>Nossos serviços</h2>
        <span>Escolha seu favorito ♡</span>
      </div>

      <div class="categories" id="categories">
        <button class="category active" data-category="Todos">Todos</button>
        <button class="category" data-category="Cabelos">Cabelos</button>
        <button class="category" data-category="Unhas">Unhas</button>
        <button class="category" data-category="Facial">Facial</button>
        <button class="category" data-category="Corpo">Corpo</button>
      </div>

      <div class="services" id="services"></div>
    </section>

  </main>

  <footer class="bottom-bar">
    <div class="bottom-content">
      <div>
        <div class="total-label">Valor total</div>
        <div class="total-value" id="total">R$ 0,00</div>
        <div class="selected-count" id="count">Nenhum serviço selecionado</div>
      </div>
      <button class="continue" id="continue" disabled>
        Continuar →
      </button>
    </div>
  </footer>

  <div class="modal-overlay" id="modal">
    <div class="modal">
      <h2>Seu momento especial ♡</h2>
      <p>Confira os serviços selecionados antes de continuar.</p>
      <div class="modal-list" id="modal-list"></div>
      <div class="modal-actions">
        <button class="close-modal" id="close">Voltar</button>
        <button class="confirm" id="confirm">Confirmar</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    const servicos = [
      {
        id: 1,
        nome: "Escova modelada",
        descricao: "Cabelos alinhados e com movimento",
        categoria: "Cabelos",
        preco: 75,
        duracao: "45 min",
        icone: "💇🏻‍♀️"
      },
      {
        id: 2,
        nome: "Hidratação capilar",
        descricao: "Nutrição e brilho para seus fios",
        categoria: "Cabelos",
        preco: 95,
        duracao: "60 min",
        icone: "🧴"
      },
      {
        id: 3,
        nome: "Corte feminino",
        descricao: "Corte personalizado para seu estilo",
        categoria: "Cabelos",
        preco: 85,
        duracao: "50 min",
        icone: "✂️"
      },
      {
        id: 4,
        nome: "Manicure",
        descricao: "Cuidado completo para suas unhas",
        categoria: "Unhas",
        preco: 35,
        duracao: "40 min",
        icone: "💅🏻"
      },
      {
        id: 5,
        nome: "Pedicure",
        descricao: "Beleza e cuidado para seus pés",
        categoria: "Unhas",
        preco: 40,
        duracao: "45 min",
        icone: "🦶🏻"
      },
      {
        id: 6,
        nome: "Spa das mãos",
        descricao: "Esfoliação e hidratação profunda",
        categoria: "Unhas",
        preco: 55,
        duracao: "40 min",
        icone: "🌸"
      },
      {
        id: 7,
        nome: "Limpeza de pele",
        descricao: "Pele renovada e revitalizada",
        categoria: "Facial",
        preco: 120,
        duracao: "60 min",
        icone: "🧖🏻‍♀️"
      },
      {
        id: 8,
        nome: "Design de sobrancelhas",
        descricao: "Formato ideal para seu rosto",
        categoria: "Facial",
        preco: 45,
        duracao: "30 min",
        icone: "✨"
      },
      {
        id: 9,
        nome: "Massagem relaxante",
        descricao: "Um momento de descanso e bem-estar",
        categoria: "Corpo",
        preco: 130,
        duracao: "60 min",
        icone: "🧘🏻‍♀️"
      },
      {
        id: 10,
        nome: "Drenagem linfática",
        descricao: "Cuidado corporal e relaxamento",
        categoria: "Corpo",
        preco: 110,
        duracao: "50 min",
        icone: "🌿"
      }
    ];

    let selecionados = [];
    let categoriaAtual = "Todos";

    const servicesContainer = document.getElementById("services");
    const totalElement = document.getElementById("total");
    const countElement = document.getElementById("count");
    const continueButton = document.getElementById("continue");
    const modal = document.getElementById("modal");

    const moeda = valor =>
      valor.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
      });

    function renderizarServicos() {
      const filtrados = categoriaAtual === "Todos"
        ? servicos
        : servicos.filter(s => s.categoria === categoriaAtual);

      servicesContainer.innerHTML = "";

      if (filtrados.length === 0) {
        servicesContainer.innerHTML =
          '<div class="empty">Nenhum serviço encontrado.</div>';
        return;
      }

      filtrados.forEach(servico => {
        const selecionado = selecionados.includes(servico.id);

        const card = document.createElement("article");
        card.className = `service ${selecionado ? "selected" : ""}`;
        card.setAttribute("role", "checkbox");
        card.setAttribute("aria-checked", selecionado);
        card.setAttribute("tabindex", "0");

        card.innerHTML = `
          <div class="service-icon">${servico.icone}</div>
          <div class="service-info">
            <h3>${servico.nome}</h3>
            <p>${servico.descricao}</p>
            <strong>${moeda(servico.preco)}</strong>
            <span class="duration">• ${servico.duracao}</span>
          </div>
          <div class="check">✓</div>
        `;

        card.addEventListener("click", () => alternarServico(servico.id));

        card.addEventListener("keydown", event => {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            alternarServico(servico.id);
          }
        });

        servicesContainer.appendChild(card);
      });
    }

    function alternarServico(id) {
      if (selecionados.includes(id)) {
        selecionados = selecionados.filter(item => item !== id);
      } else {
        selecionados.push(id);
      }

      renderizarServicos();
      atualizarResumo();
    }

    function atualizarResumo() {
      const total = servicos
        .filter(s => selecionados.includes(s.id))
        .reduce((soma, s) => soma + s.preco, 0);

      totalElement.textContent = moeda(total);

      countElement.textContent = selecionados.length === 0
        ? "Nenhum serviço selecionado"
        : `${selecionados.length} serviço(s) selecionado(s)`;

      continueButton.disabled = selecionados.length === 0;
    }

    document.querySelectorAll(".category").forEach(button => {
      button.addEventListener("click", () => {
        document.querySelectorAll(".category").forEach(b =>
          b.classList.remove("active")
        );

        button.classList.add("active");
        categoriaAtual = button.dataset.category;
        renderizarServicos();
      });
    });

    continueButton.addEventListener("click", () => {
      if (selecionados.length === 0) return;

      const escolhidos = servicos.filter(s =>
        selecionados.includes(s.id)
      );

      document.getElementById("modal-list").innerHTML =
        escolhidos.map(s =>
          `<div style="display:flex;justify-content:space-between;gap:10px">
            <span>${s.icone} ${s.nome}</span>
            <strong>${moeda(s.preco)}</strong>
          </div>`
        ).join("") +
        `<div style="border-top:1px solid #e9dcda;margin-top:10px;padding-top:10px;display:flex;justify-content:space-between">
          <strong>Total</strong>
          <strong style="color:#a96f79">${moeda(
            escolhidos.reduce((total, s) => total + s.preco, 0)
          )}</strong>
        </div>`;

      modal.classList.add("show");
    });

    document.getElementById("close").addEventListener("click", () => {
      modal.classList.remove("show");
    });

    document.getElementById("confirm").addEventListener("click", () => {
      modal.classList.remove("show");
      mostrarToast("Serviços selecionados com sucesso! 💗");
    });

    modal.addEventListener("click", event => {
      if (event.target === modal) {
        modal.classList.remove("show");
      }
    });

    function mostrarToast(mensagem) {
      const toast = document.getElementById("toast");
      toast.textContent = mensagem;
      toast.classList.add("show");

      setTimeout(() => {
        toast.classList.remove("show");
      }, 3000);
    }

    renderizarServicos();
    atualizarResumo();
  </script>

</body>
</html>
```