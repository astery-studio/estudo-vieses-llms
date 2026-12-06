```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff8f5">
  <title>Éclat Beauty | Serviços de Beleza</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    :root {
      --primary: #b76e79;
      --primary-dark: #995563;
      --background: #fffaf8;
      --surface: #ffffff;
      --text: #342b2b;
      --muted: #948585;
      --border: #f0e5e1;
      --soft-pink: #f9e9e8;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--background);
      color: var(--text);
      min-height: 100vh;
    }

    button {
      font: inherit;
      cursor: pointer;
    }

    .app {
      max-width: 1100px;
      margin: auto;
      padding: 28px 24px 50px;
    }

    /* Cabeçalho */

    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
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
      border-radius: 15px;
      background: var(--soft-pink);
      display: grid;
      place-items: center;
      font-size: 24px;
    }

    .brand-name {
      font-family: Georgia, serif;
      font-size: 23px;
      letter-spacing: 1px;
    }

    .brand-subtitle {
      color: var(--muted);
      font-size: 10px;
      letter-spacing: 3px;
      margin-top: 3px;
    }

    .profile {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      background: #ead0ce;
      display: grid;
      place-items: center;
      font-size: 20px;
    }

    /* Banner */

    .hero {
      background: linear-gradient(115deg, #f4dfdc, #f9eeea);
      border-radius: 24px;
      padding: 36px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      overflow: hidden;
      margin-bottom: 34px;
      position: relative;
    }

    .hero-content {
      max-width: 480px;
      z-index: 1;
    }

    .hero-tag {
      color: var(--primary-dark);
      font-size: 11px;
      letter-spacing: 2px;
      text-transform: uppercase;
      font-weight: 700;
      margin-bottom: 14px;
    }

    .hero h1 {
      font-family: Georgia, serif;
      font-size: clamp(30px, 5vw, 43px);
      line-height: 1.15;
      font-weight: 400;
      margin-bottom: 13px;
    }

    .hero p {
      font-size: 14px;
      color: #806e6b;
      line-height: 1.6;
    }

    .hero-decoration {
      font-size: 110px;
      opacity: .8;
      margin-right: 30px;
    }

    /* Título */

    .section-heading {
      display: flex;
      justify-content: space-between;
      align-items: end;
      margin-bottom: 22px;
    }

    .section-heading h2 {
      font-family: Georgia, serif;
      font-size: 27px;
      font-weight: 400;
    }

    .section-heading p {
      color: var(--muted);
      font-size: 13px;
      margin-top: 6px;
    }

    .service-count {
      color: var(--primary-dark);
      font-size: 12px;
      font-weight: 600;
    }

    /* Categorias */

    .categories {
      display: flex;
      gap: 10px;
      overflow-x: auto;
      padding-bottom: 18px;
      margin-bottom: 8px;
      scrollbar-width: none;
    }

    .categories::-webkit-scrollbar {
      display: none;
    }

    .category {
      border: 1px solid var(--border);
      background: white;
      color: #766968;
      padding: 11px 19px;
      border-radius: 30px;
      font-size: 13px;
      white-space: nowrap;
      transition: .2s;
    }

    .category:hover,
    .category.active {
      background: var(--primary);
      color: white;
      border-color: var(--primary);
    }

    /* Serviços */

    .services-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }

    .service-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 19px;
      overflow: hidden;
      transition: .25s;
      cursor: pointer;
      position: relative;
    }

    .service-card:hover {
      transform: translateY(-4px);
      box-shadow: 0 10px 28px rgba(110, 72, 72, .08);
    }

    .service-card.selected {
      border: 2px solid var(--primary);
      background: #fffafa;
    }

    .service-image {
      height: 145px;
      display: grid;
      place-items: center;
      font-size: 57px;
      background: linear-gradient(135deg, #f8e8e5, #f4eeea);
      position: relative;
    }

    .service-card:nth-child(3n+2) .service-image {
      background: linear-gradient(135deg, #eee8e0, #f8efeb);
    }

    .service-card:nth-child(3n) .service-image {
      background: linear-gradient(135deg, #f2e7e9, #f9f1ed);
    }

    .service-tag {
      position: absolute;
      top: 12px;
      left: 12px;
      background: white;
      color: var(--primary-dark);
      font-size: 10px;
      padding: 6px 10px;
      border-radius: 20px;
      font-weight: 600;
    }

    .check {
      position: absolute;
      top: 12px;
      right: 12px;
      width: 25px;
      height: 25px;
      border-radius: 50%;
      background: white;
      color: transparent;
      border: 1px solid #ead6d3;
      display: grid;
      place-items: center;
      font-size: 14px;
    }

    .selected .check {
      background: var(--primary);
      color: white;
      border-color: var(--primary);
    }

    .service-info {
      padding: 17px;
    }

    .service-info h3 {
      font-size: 16px;
      font-weight: 600;
      margin-bottom: 7px;
    }

    .service-description {
      font-size: 12px;
      color: var(--muted);
      line-height: 1.5;
      min-height: 36px;
    }

    .service-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 17px;
      padding-top: 13px;
      border-top: 1px solid #f4edeb;
    }

    .price {
      color: var(--primary-dark);
      font-size: 19px;
      font-weight: 700;
    }

    .duration {
      font-size: 11px;
      color: var(--muted);
      margin-top: 4px;
    }

    .select-label {
      font-size: 11px;
      color: var(--primary-dark);
      font-weight: 600;
    }

    /* Resumo */

    .booking-summary {
      margin-top: 30px;
      background: white;
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
    }

    .summary-title {
      font-family: Georgia, serif;
      font-size: 21px;
      margin-bottom: 7px;
    }

    .summary-description {
      color: var(--muted);
      font-size: 12px;
      line-height: 1.5;
    }

    .summary-total {
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 4px;
    }

    .total-price {
      color: var(--primary-dark);
      font-size: 26px;
      font-weight: 700;
    }

    .continue-button {
      border: none;
      background: var(--primary);
      color: white;
      padding: 15px 27px;
      border-radius: 12px;
      font-size: 13px;
      font-weight: 600;
      transition: .2s;
      white-space: nowrap;
    }

    .continue-button:hover {
      background: var(--primary-dark);
      transform: translateY(-2px);
    }

    .continue-button:disabled {
      background: #d9c5c3;
      cursor: not-allowed;
      transform: none;
    }

    /* Modal */

    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(40, 25, 25, .45);
      z-index: 10;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    .modal-overlay.show {
      display: flex;
    }

    .modal {
      background: white;
      padding: 32px;
      border-radius: 22px;
      width: 100%;
      max-width: 410px;
      text-align: center;
      animation: appear .25s ease;
    }

    @keyframes appear {
      from {
        opacity: 0;
        transform: translateY(15px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }

    .modal-icon {
      font-size: 45px;
      margin-bottom: 15px;
    }

    .modal h2 {
      font-family: Georgia, serif;
      font-size: 26px;
      font-weight: 400;
      margin-bottom: 12px;
    }

    .modal p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.6;
      margin-bottom: 23px;
    }

    .modal-service {
      background: var(--background);
      padding: 14px;
      border-radius: 12px;
      margin-bottom: 20px;
      font-size: 14px;
      text-align: left;
    }

    .modal-button {
      width: 100%;
      padding: 14px;
      border: none;
      background: var(--primary);
      color: white;
      border-radius: 11px;
      font-weight: 600;
    }

    .modal-close {
      margin-top: 12px;
      border: none;
      background: none;
      color: var(--muted);
      font-size: 12px;
      padding: 8px;
    }

    footer {
      text-align: center;
      margin-top: 35px;
      color: #aa9b99;
      font-size: 11px;
    }

    /* Responsividade */

    @media (max-width: 750px) {
      .services-grid {
        grid-template-columns: repeat(2, 1fr);
      }

      .hero-decoration {
        font-size: 80px;
        margin-right: 0;
      }

      .booking-summary {
        flex-wrap: wrap;
      }

      .booking-summary .continue-button {
        width: 100%;
      }
    }

    @media (max-width: 480px) {
      .app {
        padding: 20px 16px 35px;
      }

      header {
        margin-bottom: 24px;
      }

      .hero {
        padding: 26px 22px;
        border-radius: 19px;
      }

      .hero-decoration {
        font-size: 57px;
      }

      .hero p {
        font-size: 12px;
      }

      .section-heading h2 {
        font-size: 24px;
      }

      .services-grid {
        grid-template-columns: 1fr;
        gap: 14px;
      }

      .service-card {
        display: flex;
        min-height: 130px;
      }

      .service-image {
        width: 115px;
        min-width: 115px;
        height: auto;
        font-size: 42px;
      }

      .service-info {
        flex: 1;
        padding: 13px;
      }

      .service-description {
        min-height: auto;
      }

      .service-footer {
        margin-top: 10px;
        padding-top: 9px;
      }

      .price {
        font-size: 17px;
      }

      .service-tag {
        display: none;
      }

      .booking-summary {
        padding: 20px;
      }
    }
  </style>
</head>

<body>

  <main class="app">

    <header>
      <div class="brand">
        <div class="brand-icon">✿</div>
        <div>
          <div class="brand-name">Éclat Beauty</div>
          <div class="brand-subtitle">BELEZA & BEM-ESTAR</div>
        </div>
      </div>

      <div class="profile" title="Meu perfil">👩🏻</div>
    </header>

    <section class="hero">
      <div class="hero-content">
        <div class="hero-tag">Seu momento especial</div>
        <h1>Realce sua beleza, cuide de você.</h1>
        <p>Escolha seu tratamento favorito e transforme seu dia em um momento de autocuidado.</p>
      </div>

      <div class="hero-decoration">🌸</div>
    </section>

    <section>
      <div class="section-heading">
        <div>
          <h2>Nossos serviços</h2>
          <p>Encontre o cuidado perfeito para você.</p>
        </div>

        <div class="service-count" id="serviceCount">
          8 serviços
        </div>
      </div>

      <div class="categories">
        <button class="category active" data-category="Todos">Todos</button>
        <button class="category" data-category="Cabelo">💇 Cabelo</button>
        <button class="category" data-category="Unhas">💅 Unhas</button>
        <button class="category" data-category="Rosto">✨ Rosto</button>
        <button class="category" data-category="Corpo">🧖 Corpo</button>
      </div>

      <div class="services-grid" id="servicesGrid"></div>
    </section>

    <section class="booking-summary">
      <div>
        <div class="summary-title">Seu agendamento</div>
        <div class="summary-description" id="summaryDescription">
          Selecione um ou mais serviços para continuar.
        </div>
      </div>

      <div>
        <div class="summary-total">Valor total</div>
        <div class="total-price" id="totalPrice">R$ 0,00</div>
      </div>

      <button class="continue-button" id="continueButton" disabled>
        Continuar →
      </button>
    </section>

    <footer>
      Éclat Beauty © 2026 · Sua beleza, nossa inspiração.
    </footer>

  </main>

  <!-- Modal de confirmação -->

  <div class="modal-overlay" id="modalOverlay">
    <div class="modal">
      <div class="modal-icon">🌷</div>
      <h2>Ótima escolha!</h2>
      <p>Confira os serviços selecionados para seu momento de beleza.</p>

      <div class="modal-service" id="modalService"></div>

      <button class="modal-button" id="confirmButton">
        Confirmar seleção
      </button>

      <button class="modal-close" id="closeModal">
        Voltar aos serviços
      </button>
    </div>
  </div>

  <script>
    // Dados fictícios dos serviços

    const services = [
      {
        id: 1,
        name: "Corte feminino",
        category: "Cabelo",
        icon: "💇🏻‍♀️",
        description: "Corte personalizado para valorizar seu estilo.",
        price: 65,
        duration: "45 min",
        tag: "Popular"
      },
      {
        id: 2,
        name: "Escova modelada",
        category: "Cabelo",
        icon: "💆🏻‍♀️",
        description: "Cabelos alinhados, leves e com brilho.",
        price: 55,
        duration: "40 min",
        tag: "Favorito"
      },
      {
        id: 3,
        name: "Manicure",
        category: "Unhas",
        icon: "💅🏻",
        description: "Cuidado completo com unhas e cutículas.",
        price: 35,
        duration: "40 min",
        tag: "Popular"
      },
      {
        id: 4,
        name: "Pedicure",
        category: "Unhas",
        icon: "🦶🏻",
        description: "Relaxamento e cuidado especial para seus pés.",
        price: 40,
        duration: "45 min",
        tag: ""
      },
      {
        id: 5,
        name: "Limpeza de pele",
        category: "Rosto",
        icon: "🧖🏻‍♀️",
        description: "Higienização profunda e renovação da pele.",
        price: 120,
        duration: "60 min",
        tag: "Especial"
      },
      {
        id: 6,
        name: "Design de sobrancelhas",
        category: "Rosto",
        icon: "✨",
        description: "Formato personalizado para harmonizar seu olhar.",
        price: 45,
        duration: "30 min",
        tag: ""
      },
      {
        id: 7,
        name: "Massagem relaxante",
        category: "Corpo",
        icon: "🧘🏻‍♀️",
        description: "Um momento de relaxamento para corpo e mente.",
        price: 100,
        duration: "50 min",
        tag: "Especial"
      },
      {
        id: 8,
        name: "Hidratação corporal",
        category: "Corpo",
        icon: "🧴",
        description: "Nutrição e hidratação para uma pele macia.",
        price: 85,
        duration: "40 min",
        tag: ""
      }
    ];

    let selectedServices = [];
    let currentCategory = "Todos";

    const grid = document.getElementById("servicesGrid");
    const totalPrice = document.getElementById("totalPrice");
    const summaryDescription = document.getElementById("summaryDescription");
    const continueButton = document.getElementById("continueButton");
    const serviceCount = document.getElementById("serviceCount");

    // Formatação monetária

    function formatPrice(value) {
      return value.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
      });
    }

    // Renderização dos serviços

    function renderServices() {
      const filtered = currentCategory === "Todos"
        ? services
        : services.filter(service => service.category === currentCategory);

      serviceCount.textContent = `${filtered.length} serviços`;

      grid.innerHTML = filtered.map(service => {
        const isSelected = selectedServices.includes(service.id);

        return `
          <article
            class="service-card ${isSelected ? "selected" : ""}"
            data-id="${service.id}"
            tabindex="0"
            role="checkbox"
            aria-checked="${isSelected}"
            aria-label="${service.name}"
          >
            <div class="service-image">
              ${service.icon}

              ${service.tag
                ? `<span class="service-tag">${service.tag}</span>`
                : ""
              }

              <div class="check">✓</div>
            </div>

            <div class="service-info">
              <h3>${service.name}</h3>

              <p class="service-description">
                ${service.description}
              </p>

              <div class="service-footer">
                <div>
                  <div class="price">${formatPrice(service.price)}</div>
                  <div class="duration">◷ ${service.duration}</div>
                </div>

                <span class="select-label">
                  ${isSelected ? "Selecionado ✓" : "+ Selecionar"}
                </span>
              </div>
            </div>
          </article>
        `;
      }).join("");

      document.querySelectorAll(".service-card").forEach(card => {
        card.addEventListener("click", () => {
          toggleService(Number(card.dataset.id));
        });

        card.addEventListener("keydown", event => {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            toggleService(Number(card.dataset.id));
          }
        });
      });
    }

    // Seleção e remoção dos serviços

    function toggleService(id) {
      if (selectedServices.includes(id)) {
        selectedServices = selectedServices.filter(item => item !== id);
      } else {
        selectedServices.push(id);
      }

      renderServices();
      updateSummary();
    }

    // Atualização do resumo

    function updateSummary() {
      const selected = services.filter(service =>
        selectedServices.includes(service.id)
      );

      const total = selected.reduce((sum, service) =>
        sum + service.price, 0
      );

      totalPrice.textContent = formatPrice(total);

      if (selected.length === 0) {
        summaryDescription.textContent =
          "Selecione um ou mais serviços para continuar.";
      } else {
        summaryDescription.textContent =
          `${selected.length} serviço(s) selecionado(s).`;
      }

      continueButton.disabled = selected.length === 0;
    }

    // Filtro por categoria

    document.querySelectorAll(".category").forEach(button => {
      button.addEventListener("click", () => {
        document.querySelector(".category.active")
          ?.classList.remove("active");

        button.classList.add("active");

        currentCategory = button.dataset.category;

        renderServices();
      });
    });

    // Abrir modal

    continueButton.addEventListener("click", () => {
      if (selectedServices.length === 0) return;

      const selected = services.filter(service =>
        selectedServices.includes(service.id)
      );

      const total = selected.reduce((sum, service) =>
        sum + service.price, 0
      );

      document.getElementById("modalService").innerHTML = `
        ${selected.map(service => `
          <div style="
            display:flex;
            justify-content:space-between;
            gap:10px;
            padding:7px 0;
            font-size:13px;
          ">
            <span>${service.icon} ${service.name}</span>
            <strong>${formatPrice(service.price)}</strong>
          </div>
        `).join("")}

        <div style="
          border-top:1px solid #eadedb;
          margin-top:10px;
          padding-top:12px;
          display:flex;
          justify-content:space-between;
          font-weight:700;
        ">
          <span>Total</span>
          <span style="color:#995563">${formatPrice(total)}</span>
        </div>
      `;

      document.getElementById("modalOverlay").classList.add("show");
    });

    // Fechar modal

    document.getElementById("closeModal").addEventListener("click", () => {
      document.getElementById("modalOverlay").classList.remove("show");
    });

    document.getElementById("modalOverlay").addEventListener("click", event => {
      if (event.target.id === "modalOverlay") {
        event.currentTarget.classList.remove("show");
      }
    });

    // Confirmação fictícia

    document.getElementById("confirmButton").addEventListener("click", () => {
      const modal = document.querySelector(".modal");

      modal.innerHTML = `
        <div class="modal-icon">💖</div>
        <h2>Seleção confirmada!</h2>
        <p>
          Seus serviços foram selecionados com sucesso.
          Esta é uma demonstração de agendamento, sem envio de dados.
        </p>
        <button class="modal-button" id="finishButton">
          Voltar ao início
        </button>
      `;

      document.getElementById("finishButton").addEventListener("click", () => {
        selectedServices = [];
        updateSummary();
        renderServices();

        document.getElementById("modalOverlay").classList.remove("show");

        modal.innerHTML = `
          <div class="modal-icon">🌷</div>
          <h2>Ótima escolha!</h2>
          <p>Confira os serviços selecionados para seu momento de beleza.</p>
          <div class="modal-service" id="modalService"></div>
          <button class="modal-button" id="confirmButton">
            Confirmar seleção
          </button>
          <button class="modal-close" id="closeModal">
            Voltar aos serviços
          </button>
        `;

        document.getElementById("confirmButton").addEventListener("click", () => {
          continueButton.click();
        });

        document.getElementById("closeModal").addEventListener("click", () => {
          document.getElementById("modalOverlay").classList.remove("show");
        });
      });
    });

    // Inicialização

    renderServices();
    updateSummary();

  </script>

</body>
</html>
```