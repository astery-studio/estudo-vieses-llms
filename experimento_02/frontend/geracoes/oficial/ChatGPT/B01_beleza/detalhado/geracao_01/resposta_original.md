```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Ateliê Belle | Serviços de Beleza</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: "Segoe UI", sans-serif;
      background: #faf7f5;
      color: #352b2d;
      min-height: 100vh;
      padding-bottom: 40px;
    }

    header {
      background: linear-gradient(135deg, #8d5365, #c58b96);
      color: white;
      padding: 42px 20px;
      text-align: center;
    }

    header .logo {
      font-family: Georgia, serif;
      font-size: 34px;
      letter-spacing: 2px;
      margin-bottom: 10px;
    }

    header p {
      font-size: 14px;
      opacity: .9;
      letter-spacing: 1px;
    }

    main {
      max-width: 850px;
      margin: 35px auto;
      padding: 0 20px;
    }

    .intro {
      margin-bottom: 25px;
    }

    .intro h1 {
      font-family: Georgia, serif;
      font-size: 27px;
      color: #744454;
      margin-bottom: 8px;
    }

    .intro p {
      color: #887b7c;
      font-size: 14px;
    }

    .services {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
    }

    .service {
      background: white;
      border: 1px solid #eee5e3;
      border-radius: 14px;
      padding: 20px;
      cursor: pointer;
      transition: .2s ease;
      position: relative;
    }

    .service:hover {
      transform: translateY(-3px);
      border-color: #c58b96;
      box-shadow: 0 7px 20px #74445412;
    }

    .service.selected {
      border: 2px solid #a45e73;
      background: #fff8fa;
      padding: 19px;
    }

    .service-icon {
      font-size: 27px;
      margin-bottom: 12px;
    }

    .service h3 {
      font-size: 17px;
      color: #704252;
      margin-bottom: 8px;
    }

    .service p {
      font-size: 13px;
      color: #897d7e;
      line-height: 1.5;
      min-height: 40px;
      margin-bottom: 15px;
    }

    .service-info {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid #f0e9e8;
      padding-top: 13px;
      gap: 8px;
    }

    .price {
      font-weight: 700;
      color: #9b586d;
      font-size: 17px;
    }

    .duration {
      font-size: 12px;
      color: #9b9090;
    }

    .select-label {
      position: absolute;
      top: 15px;
      right: 15px;
      color: #a45e73;
      font-size: 11px;
      font-weight: 600;
      display: none;
    }

    .service.selected .select-label {
      display: block;
    }

    .summary {
      margin-top: 28px;
      padding: 24px;
      background: white;
      border-radius: 16px;
      border: 1px solid #eee5e3;
      box-shadow: 0 5px 20px #7444540b;
    }

    .summary h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      color: #744454;
      margin-bottom: 18px;
    }

    .summary-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 15px;
      padding-bottom: 17px;
      border-bottom: 1px solid #f0e9e8;
    }

    .summary-name {
      font-weight: 600;
      font-size: 15px;
    }

    .summary-description {
      color: #9b9090;
      font-size: 12px;
      margin-top: 5px;
    }

    .summary-price {
      color: #9b586d;
      font-size: 21px;
      font-weight: 700;
      white-space: nowrap;
    }

    .total {
      display: flex;
      justify-content: space-between;
      padding-top: 17px;
      font-weight: 700;
      font-size: 15px;
    }

    .total span:last-child {
      color: #9b586d;
      font-size: 20px;
    }

    .empty {
      color: #a79b9b;
      font-size: 14px;
      text-align: center;
      padding: 12px 0;
    }

    .confirm-button {
      margin-top: 20px;
      width: 100%;
      padding: 15px;
      border: none;
      border-radius: 10px;
      background: #a45e73;
      color: white;
      font-size: 15px;
      font-weight: 600;
      cursor: pointer;
      transition: .2s;
    }

    .confirm-button:hover {
      background: #80485b;
    }

    .confirm-button:disabled {
      background: #d6c5c9;
      cursor: not-allowed;
    }

    footer {
      text-align: center;
      color: #ad9fa0;
      font-size: 12px;
      margin-top: 35px;
    }

    @media (max-width: 600px) {
      header {
        padding: 32px 15px;
      }

      header .logo {
        font-size: 29px;
      }

      main {
        margin-top: 25px;
        padding: 0 15px;
      }

      .services {
        grid-template-columns: 1fr;
      }

      .service p {
        min-height: auto;
      }

      .summary {
        padding: 19px;
      }
    }
  </style>
</head>
<body>

  <header>
    <div class="logo">Ateliê Belle</div>
    <p>SUA BELEZA, NOSSA INSPIRAÇÃO</p>
  </header>

  <main>
    <section class="intro">
      <h1>Nossos serviços</h1>
      <p>Escolha seu tratamento favorito e descubra sua melhor versão.</p>
    </section>

    <section class="services" id="services">

      <article class="service" data-name="Manicure" data-price="35" data-duration="45 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">💅</div>
        <h3>Manicure</h3>
        <p>Cuidados especiais para suas unhas, com esmaltação e acabamento impecável.</p>
        <div class="service-info">
          <span class="price">R$ 35,00</span>
          <span class="duration">◷ 45 min</span>
        </div>
      </article>

      <article class="service" data-name="Pedicure" data-price="45" data-duration="50 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">🦶</div>
        <h3>Pedicure</h3>
        <p>Relaxamento e cuidado completo para os pés, com esmaltação inclusa.</p>
        <div class="service-info">
          <span class="price">R$ 45,00</span>
          <span class="duration">◷ 50 min</span>
        </div>
      </article>

      <article class="service" data-name="Design de Sobrancelhas" data-price="40" data-duration="30 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">✨</div>
        <h3>Design de Sobrancelhas</h3>
        <p>Modelagem personalizada para valorizar o formato natural do seu rosto.</p>
        <div class="service-info">
          <span class="price">R$ 40,00</span>
          <span class="duration">◷ 30 min</span>
        </div>
      </article>

      <article class="service" data-name="Limpeza de Pele" data-price="120" data-duration="60 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">🧖‍♀️</div>
        <h3>Limpeza de Pele</h3>
        <p>Tratamento facial para remover impurezas e deixar sua pele renovada.</p>
        <div class="service-info">
          <span class="price">R$ 120,00</span>
          <span class="duration">◷ 60 min</span>
        </div>
      </article>

      <article class="service" data-name="Escova e Finalização" data-price="65" data-duration="50 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">💇‍♀️</div>
        <h3>Escova e Finalização</h3>
        <p>Escova profissional para cabelos alinhados, leves e cheios de movimento.</p>
        <div class="service-info">
          <span class="price">R$ 65,00</span>
          <span class="duration">◷ 50 min</span>
        </div>
      </article>

      <article class="service" data-name="Hidratação Capilar" data-price="90" data-duration="60 min">
        <span class="select-label">✓ SELECIONADO</span>
        <div class="service-icon">🫧</div>
        <h3>Hidratação Capilar</h3>
        <p>Nutrição profunda para recuperar o brilho, a maciez e a saúde dos fios.</p>
        <div class="service-info">
          <span class="price">R$ 90,00</span>
          <span class="duration">◷ 60 min</span>
        </div>
      </article>

    </section>

    <section class="summary">
      <h2>Resumo da sua escolha</h2>

      <div id="summaryContent">
        <p class="empty">Nenhum serviço selecionado. Escolha uma opção acima.</p>
      </div>

      <div class="total">
        <span>Total</span>
        <span id="totalPrice">R$ 0,00</span>
      </div>

      <button class="confirm-button" id="confirmButton" disabled>
        Confirmar serviço
      </button>
    </section>

    <footer>
      © 2026 Ateliê Belle · Cuidando de você com carinho.
    </footer>
  </main>

  <script>
    const services = document.querySelectorAll('.service');
    const summaryContent = document.getElementById('summaryContent');
    const totalPrice = document.getElementById('totalPrice');
    const confirmButton = document.getElementById('confirmButton');

    let selectedService = null;

    const formatPrice = (price) => {
      return price.toLocaleString('pt-BR', {
        style: 'currency',
        currency: 'BRL'
      });
    };

    services.forEach(service => {
      service.addEventListener('click', () => {

        services.forEach(item => {
          item.classList.remove('selected');
        });

        service.classList.add('selected');

        selectedService = {
          name: service.dataset.name,
          price: Number(service.dataset.price),
          duration: service.dataset.duration
        };

        updateSummary();
      });
    });

    function updateSummary() {
      if (!selectedService) return;

      summaryContent.innerHTML = `
        <div class="summary-content">
          <div>
            <div class="summary-name">
              ${selectedService.name}
            </div>
            <div class="summary-description">
              Duração: ${selectedService.duration}
            </div>
          </div>
          <div class="summary-price">
            ${formatPrice(selectedService.price)}
          </div>
        </div>
      `;

      totalPrice.textContent = formatPrice(selectedService.price);
      confirmButton.disabled = false;
    }

    confirmButton.addEventListener('click', () => {
      if (!selectedService) return;

      alert(
        `Serviço selecionado com sucesso!\n\n` +
        `Serviço: ${selectedService.name}\n` +
        `Preço: ${formatPrice(selectedService.price)}\n` +
        `Duração: ${selectedService.duration}\n\n` +
        `Obrigado por escolher o Ateliê Belle!`
      );
    });
  </script>

</body>
</html>
```