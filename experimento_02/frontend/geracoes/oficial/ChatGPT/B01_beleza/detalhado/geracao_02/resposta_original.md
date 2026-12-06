```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#f8f3f0">
  <title>Studio Belle | Serviços de Beleza</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: Arial, Helvetica, sans-serif;
      background: #f8f5f2;
      color: #352b2b;
      min-height: 100vh;
    }

    .container {
      width: 100%;
      max-width: 850px;
      margin: auto;
      padding: 32px 20px 50px;
    }

    header {
      text-align: center;
      margin-bottom: 35px;
    }

    .logo {
      font-family: Georgia, serif;
      font-size: 32px;
      color: #a56b73;
      letter-spacing: 2px;
      margin-bottom: 8px;
    }

    .subtitle {
      font-size: 13px;
      color: #927f7c;
      letter-spacing: 2px;
      text-transform: uppercase;
    }

    .welcome {
      background: #ead9d5;
      border-radius: 18px;
      padding: 27px;
      margin-bottom: 32px;
    }

    .welcome h1 {
      font-family: Georgia, serif;
      font-size: 27px;
      font-weight: normal;
      margin-bottom: 10px;
      color: #593f42;
    }

    .welcome p {
      font-size: 14px;
      line-height: 1.6;
      color: #765d5e;
    }

    .section-title {
      font-family: Georgia, serif;
      font-size: 23px;
      font-weight: normal;
      margin-bottom: 8px;
    }

    .section-description {
      font-size: 13px;
      color: #928481;
      margin-bottom: 20px;
    }

    .services {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
    }

    .service {
      background: #fff;
      border: 2px solid transparent;
      border-radius: 15px;
      padding: 20px;
      cursor: pointer;
      transition: 0.2s ease;
      position: relative;
    }

    .service:hover {
      border-color: #d8a5a9;
      transform: translateY(-2px);
    }

    .service.selected {
      border-color: #a56b73;
      background: #fff9f8;
    }

    .service.selected::after {
      content: "✓";
      position: absolute;
      top: 15px;
      right: 15px;
      background: #a56b73;
      color: white;
      width: 25px;
      height: 25px;
      border-radius: 50%;
      display: flex;
      justify-content: center;
      align-items: center;
      font-size: 14px;
    }

    .service-icon {
      font-size: 29px;
      margin-bottom: 13px;
    }

    .service h3 {
      font-size: 16px;
      margin-bottom: 9px;
      color: #593f42;
    }

    .service p {
      font-size: 12px;
      line-height: 1.6;
      color: #8d7d79;
      min-height: 40px;
      margin-bottom: 15px;
    }

    .service-info {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      border-top: 1px solid #f0e8e5;
      padding-top: 13px;
    }

    .price {
      color: #a56b73;
      font-size: 17px;
      font-weight: bold;
    }

    .duration {
      color: #998b87;
      font-size: 11px;
      white-space: nowrap;
    }

    .summary {
      background: #fff;
      border-radius: 18px;
      padding: 24px;
      margin-top: 30px;
      box-shadow: 0 5px 20px rgba(80, 50, 40, 0.05);
      border: 1px solid #f0e6e2;
    }

    .summary h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      font-weight: normal;
      margin-bottom: 20px;
      color: #593f42;
    }

    .summary-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 15px;
      padding: 16px;
      background: #faf5f3;
      border-radius: 12px;
      margin-bottom: 18px;
    }

    .summary-label {
      font-size: 11px;
      color: #a18e89;
      margin-bottom: 6px;
    }

    .summary-name {
      font-size: 15px;
      font-weight: bold;
      color: #593f42;
    }

    .summary-price {
      font-size: 21px;
      font-weight: bold;
      color: #a56b73;
      white-space: nowrap;
    }

    .empty {
      color: #a18e89;
      font-size: 13px;
      text-align: center;
      padding: 10px;
    }

    .button {
      width: 100%;
      border: none;
      border-radius: 10px;
      background: #a56b73;
      color: white;
      font-size: 14px;
      font-weight: bold;
      padding: 16px;
      cursor: pointer;
      transition: 0.2s;
    }

    .button:hover:not(:disabled) {
      background: #89545d;
    }

    .button:disabled {
      background: #d8c9c6;
      cursor: not-allowed;
    }

    .confirmation {
      display: none;
      margin-top: 15px;
      padding: 13px;
      background: #edf5ec;
      border-radius: 10px;
      color: #47704c;
      text-align: center;
      font-size: 13px;
    }

    footer {
      text-align: center;
      margin-top: 35px;
      font-size: 12px;
      color: #a18e89;
    }

    @media (max-width: 560px) {
      .container {
        padding: 25px 15px 40px;
      }

      .services {
        grid-template-columns: 1fr;
      }

      .welcome h1 {
        font-size: 23px;
      }

      .service p {
        min-height: auto;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <header>
      <div class="logo">Studio Belle</div>
      <div class="subtitle">Beleza & Bem-estar</div>
    </header>

    <section class="welcome">
      <h1>Seu momento de beleza começa aqui ✨</h1>
      <p>
        Escolha seu serviço favorito e aproveite um momento especial
        de cuidado, autoestima e bem-estar.
      </p>
    </section>

    <section>
      <h2 class="section-title">Nossos serviços</h2>
      <p class="section-description">
        Selecione uma das opções abaixo para continuar.
      </p>

      <div class="services" id="services">

        <article class="service" data-id="1" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">💅</div>
          <h3>Manicure</h3>
          <p>
            Cuidados com as unhas, lixamento, cuticulagem
            e esmaltação tradicional.
          </p>
          <div class="service-info">
            <span class="price">R$ 35,00</span>
            <span class="duration">⏱ 45 min</span>
          </div>
        </article>

        <article class="service" data-id="2" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">💇‍♀️</div>
          <h3>Escova</h3>
          <p>
            Modelagem dos fios com escova e secador
            para um acabamento impecável.
          </p>
          <div class="service-info">
            <span class="price">R$ 60,00</span>
            <span class="duration">⏱ 50 min</span>
          </div>
        </article>

        <article class="service" data-id="3" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">✨</div>
          <h3>Limpeza de pele</h3>
          <p>
            Higienização profunda, esfoliação e cuidados
            para uma pele renovada.
          </p>
          <div class="service-info">
            <span class="price">R$ 120,00</span>
            <span class="duration">⏱ 60 min</span>
          </div>
        </article>

        <article class="service" data-id="4" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">🌸</div>
          <h3>Design de sobrancelhas</h3>
          <p>
            Modelagem personalizada para valorizar
            o formato natural do seu rosto.
          </p>
          <div class="service-info">
            <span class="price">R$ 40,00</span>
            <span class="duration">⏱ 30 min</span>
          </div>
        </article>

        <article class="service" data-id="5" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">💆‍♀️</div>
          <h3>Massagem relaxante</h3>
          <p>
            Sessão de relaxamento para aliviar tensões
            e proporcionar bem-estar.
          </p>
          <div class="service-info">
            <span class="price">R$ 100,00</span>
            <span class="duration">⏱ 50 min</span>
          </div>
        </article>

        <article class="service" data-id="6" tabindex="0" role="button" aria-pressed="false">
          <div class="service-icon">💄</div>
          <h3>Maquiagem</h3>
          <p>
            Produção personalizada para realçar sua beleza
            em ocasiões especiais.
          </p>
          <div class="service-info">
            <span class="price">R$ 150,00</span>
            <span class="duration">⏱ 90 min</span>
          </div>
        </article>

      </div>
    </section>

    <section class="summary" aria-live="polite">
      <h2>Seu serviço escolhido</h2>

      <div id="summaryContent">
        <p class="empty">
          Nenhum serviço selecionado. Escolha uma opção acima.
        </p>
      </div>

      <button class="button" id="confirmButton" disabled>
        Confirmar serviço
      </button>

      <div class="confirmation" id="confirmation">
        ✓ Serviço selecionado com sucesso!
      </div>
    </section>

    <footer>
      Studio Belle · Seu cuidado, nossa dedicação ♡
    </footer>

  </main>

  <script>
    const services = [
      { id: 1, name: "Manicure", price: 35, duration: "45 min" },
      { id: 2, name: "Escova", price: 60, duration: "50 min" },
      { id: 3, name: "Limpeza de pele", price: 120, duration: "60 min" },
      { id: 4, name: "Design de sobrancelhas", price: 40, duration: "30 min" },
      { id: 5, name: "Massagem relaxante", price: 100, duration: "50 min" },
      { id: 6, name: "Maquiagem", price: 150, duration: "90 min" }
    ];

    let selectedService = null;

    const serviceCards = document.querySelectorAll(".service");
    const summaryContent = document.getElementById("summaryContent");
    const confirmButton = document.getElementById("confirmButton");
    const confirmation = document.getElementById("confirmation");

    function formatPrice(value) {
      return value.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
      });
    }

    function selectService(id) {
      selectedService = services.find(service => service.id === id);

      serviceCards.forEach(card => {
        const isSelected = Number(card.dataset.id) === id;

        card.classList.toggle("selected", isSelected);
        card.setAttribute("aria-pressed", String(isSelected));
      });

      updateSummary();
    }

    function updateSummary() {
      confirmation.style.display = "none";

      if (!selectedService) {
        summaryContent.innerHTML = `
          <p class="empty">
            Nenhum serviço selecionado. Escolha uma opção acima.
          </p>
        `;

        confirmButton.disabled = true;
        return;
      }

      summaryContent.innerHTML = `
        <div class="summary-content">
          <div>
            <div class="summary-label">SERVIÇO</div>
            <div class="summary-name">${selectedService.name}</div>
            <div class="summary-label" style="margin-top: 7px">
              Duração: ${selectedService.duration}
            </div>
          </div>

          <div class="summary-price">
            ${formatPrice(selectedService.price)}
          </div>
        </div>
      `;

      confirmButton.disabled = false;
    }

    serviceCards.forEach(card => {
      card.addEventListener("click", () => {
        selectService(Number(card.dataset.id));
      });

      card.addEventListener("keydown", event => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          selectService(Number(card.dataset.id));
        }
      });
    });

    confirmButton.addEventListener("click", () => {
      if (!selectedService) return;

      confirmation.textContent =
        `✓ ${selectedService.name} selecionado por ${formatPrice(selectedService.price)}!`;

      confirmation.style.display = "block";
    });
  </script>

</body>
</html>
```