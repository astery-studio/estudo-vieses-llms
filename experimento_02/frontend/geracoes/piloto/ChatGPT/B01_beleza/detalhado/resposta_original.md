```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#f8f3f0">
  <title>Essência Beauty | Nossos Serviços</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: Arial, Helvetica, sans-serif;
      background: #f8f5f2;
      color: #342d2a;
      min-height: 100vh;
      padding: 35px 18px;
    }

    .container {
      max-width: 850px;
      margin: 0 auto;
    }

    header {
      text-align: center;
      margin-bottom: 35px;
    }

    .logo {
      width: 65px;
      height: 65px;
      background: #a97872;
      color: white;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 15px;
      font-size: 28px;
    }

    header h1 {
      font-family: Georgia, serif;
      font-size: 34px;
      color: #805c57;
      margin-bottom: 8px;
    }

    header p {
      color: #897d78;
      font-size: 14px;
    }

    .section-title {
      font-family: Georgia, serif;
      font-size: 23px;
      margin-bottom: 8px;
    }

    .section-description {
      color: #928680;
      font-size: 13px;
      margin-bottom: 20px;
    }

    .services {
      display: grid;
      gap: 14px;
    }

    .service-card {
      background: white;
      border: 1px solid #eee5e1;
      border-radius: 14px;
      padding: 19px;
      display: flex;
      align-items: center;
      gap: 15px;
      cursor: pointer;
      transition: .2s ease;
      position: relative;
    }

    .service-card:hover {
      border-color: #b68a83;
      transform: translateY(-2px);
      box-shadow: 0 5px 15px rgba(100, 65, 55, .07);
    }

    .service-card.selected {
      border: 2px solid #a97872;
      background: #fffaf8;
    }

    .service-icon {
      min-width: 54px;
      height: 54px;
      border-radius: 12px;
      background: #f5eae6;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 25px;
    }

    .service-info {
      flex: 1;
    }

    .service-info h3 {
      font-size: 16px;
      margin-bottom: 6px;
      color: #493a36;
    }

    .service-info p {
      color: #928680;
      font-size: 13px;
      line-height: 1.5;
      margin-bottom: 9px;
    }

    .duration {
      color: #a17a72;
      font-size: 12px;
    }

    .service-price {
      font-weight: bold;
      color: #805c57;
      font-size: 17px;
      white-space: nowrap;
      text-align: right;
    }

    .radio {
      width: 19px;
      height: 19px;
      border: 2px solid #d9cbc6;
      border-radius: 50%;
      margin-left: 10px;
      flex-shrink: 0;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .selected .radio {
      border-color: #a97872;
    }

    .selected .radio::after {
      content: "";
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #a97872;
    }

    .summary {
      background: white;
      border: 1px solid #eee5e1;
      border-radius: 16px;
      margin-top: 28px;
      padding: 23px;
      box-shadow: 0 5px 20px rgba(100, 65, 55, .04);
    }

    .summary h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      margin-bottom: 18px;
      color: #805c57;
    }

    .empty-state {
      text-align: center;
      padding: 15px 0;
      color: #a69a94;
      font-size: 14px;
    }

    .empty-state span {
      display: block;
      font-size: 27px;
      margin-bottom: 8px;
    }

    .summary-content {
      display: none;
    }

    .summary-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 15px;
      padding: 12px 0;
      border-bottom: 1px solid #f0e9e6;
      font-size: 14px;
    }

    .summary-row span:first-child {
      color: #928680;
    }

    .summary-row strong {
      color: #493a36;
      text-align: right;
    }

    .total {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 18px;
    }

    .total span {
      font-weight: bold;
      font-size: 15px;
    }

    .total strong {
      font-size: 25px;
      color: #a97872;
    }

    .confirm-button {
      width: 100%;
      border: none;
      border-radius: 10px;
      padding: 15px;
      margin-top: 22px;
      background: #a97872;
      color: white;
      font-size: 15px;
      font-weight: bold;
      cursor: pointer;
      transition: .2s;
    }

    .confirm-button:hover {
      background: #895f59;
    }

    .confirm-button:disabled {
      background: #d8c9c5;
      cursor: not-allowed;
    }

    footer {
      text-align: center;
      margin-top: 30px;
      color: #a69a94;
      font-size: 12px;
    }

    @media (max-width: 550px) {
      body {
        padding: 25px 13px;
      }

      header h1 {
        font-size: 29px;
      }

      .service-card {
        padding: 14px 11px;
        gap: 10px;
      }

      .service-icon {
        min-width: 43px;
        height: 43px;
        font-size: 21px;
      }

      .service-info h3 {
        font-size: 14px;
      }

      .service-info p {
        font-size: 12px;
      }

      .service-price {
        font-size: 14px;
      }

      .radio {
        margin-left: 3px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <header>
      <div class="logo">✿</div>
      <h1>Essência Beauty</h1>
      <p>Realce sua beleza, cuide de você e sinta-se especial.</p>
    </header>

    <section>
      <h2 class="section-title">Nossos serviços</h2>
      <p class="section-description">
        Escolha o serviço desejado e confira os detalhes.
      </p>

      <div class="services" id="services">

        <div class="service-card"
          data-id="1"
          data-name="Manicure"
          data-price="35"
          data-duration="40 minutos">

          <div class="service-icon">💅</div>
          <div class="service-info">
            <h3>Manicure</h3>
            <p>Cuidados completos com as unhas das mãos, incluindo esmaltação.</p>
            <span class="duration">◷ 40 minutos</span>
          </div>
          <div class="service-price">R$ 35,00</div>
          <div class="radio"></div>
        </div>

        <div class="service-card"
          data-id="2"
          data-name="Pedicure"
          data-price="45"
          data-duration="50 minutos">

          <div class="service-icon">🦶</div>
          <div class="service-info">
            <h3>Pedicure</h3>
            <p>Tratamento e embelezamento dos pés com esmaltação.</p>
            <span class="duration">◷ 50 minutos</span>
          </div>
          <div class="service-price">R$ 45,00</div>
          <div class="radio"></div>
        </div>

        <div class="service-card"
          data-id="3"
          data-name="Design de Sobrancelhas"
          data-price="40"
          data-duration="30 minutos">

          <div class="service-icon">✨</div>
          <div class="service-info">
            <h3>Design de Sobrancelhas</h3>
            <p>Modelagem personalizada para valorizar o formato do seu rosto.</p>
            <span class="duration">◷ 30 minutos</span>
          </div>
          <div class="service-price">R$ 40,00</div>
          <div class="radio"></div>
        </div>

        <div class="service-card"
          data-id="4"
          data-name="Limpeza de Pele"
          data-price="90"
          data-duration="60 minutos">

          <div class="service-icon">🧖‍♀️</div>
          <div class="service-info">
            <h3>Limpeza de Pele</h3>
            <p>Limpeza profunda para renovar, hidratar e cuidar da pele.</p>
            <span class="duration">◷ 60 minutos</span>
          </div>
          <div class="service-price">R$ 90,00</div>
          <div class="radio"></div>
        </div>

        <div class="service-card"
          data-id="5"
          data-name="Escova e Finalização"
          data-price="65"
          data-duration="45 minutos">

          <div class="service-icon">💇‍♀️</div>
          <div class="service-info">
            <h3>Escova e Finalização</h3>
            <p>Modelagem dos fios com acabamento profissional e brilho.</p>
            <span class="duration">◷ 45 minutos</span>
          </div>
          <div class="service-price">R$ 65,00</div>
          <div class="radio"></div>
        </div>

        <div class="service-card"
          data-id="6"
          data-name="Massagem Relaxante"
          data-price="110"
          data-duration="60 minutos">

          <div class="service-icon">🌸</div>
          <div class="service-info">
            <h3>Massagem Relaxante</h3>
            <p>Momento de relaxamento para aliviar tensões e renovar as energias.</p>
            <span class="duration">◷ 60 minutos</span>
          </div>
          <div class="service-price">R$ 110,00</div>
          <div class="radio"></div>
        </div>

      </div>
    </section>

    <section class="summary">

      <h2>Resumo da sua escolha</h2>

      <div class="empty-state" id="emptyState">
        <span>♡</span>
        Nenhum serviço selecionado ainda.<br>
        Escolha um serviço para continuar.
      </div>

      <div class="summary-content" id="summaryContent">

        <div class="summary-row">
          <span>Serviço escolhido</span>
          <strong id="selectedName">-</strong>
        </div>

        <div class="summary-row">
          <span>Duração estimada</span>
          <strong id="selectedDuration">-</strong>
        </div>

        <div class="total">
          <span>Valor total</span>
          <strong id="selectedPrice">R$ 0,00</strong>
        </div>

      </div>

      <button class="confirm-button" id="confirmButton" disabled>
        Selecionar um serviço
      </button>

    </section>

    <footer>
      © 2026 Essência Beauty · Sua beleza merece esse cuidado.
    </footer>

  </main>

  <script>
    const cards = document.querySelectorAll('.service-card');

    const emptyState = document.getElementById('emptyState');
    const summaryContent = document.getElementById('summaryContent');

    const selectedName = document.getElementById('selectedName');
    const selectedDuration = document.getElementById('selectedDuration');
    const selectedPrice = document.getElementById('selectedPrice');

    const confirmButton = document.getElementById('confirmButton');

    let selectedService = null;

    const formatCurrency = (value) => {
      return value.toLocaleString('pt-BR', {
        style: 'currency',
        currency: 'BRL'
      });
    };

    cards.forEach(card => {
      card.addEventListener('click', () => {

        cards.forEach(item => {
          item.classList.remove('selected');
          item.setAttribute('aria-pressed', 'false');
        });

        card.classList.add('selected');
        card.setAttribute('aria-pressed', 'true');

        selectedService = {
          id: card.dataset.id,
          name: card.dataset.name,
          price: Number(card.dataset.price),
          duration: card.dataset.duration
        };

        updateSummary();
      });

      card.setAttribute('role', 'button');
      card.setAttribute('tabindex', '0');
      card.setAttribute('aria-pressed', 'false');

      card.addEventListener('keydown', event => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          card.click();
        }
      });
    });

    function updateSummary() {

      if (!selectedService) {
        emptyState.style.display = 'block';
        summaryContent.style.display = 'none';
        confirmButton.disabled = true;
        confirmButton.textContent = 'Selecionar um serviço';
        return;
      }

      emptyState.style.display = 'none';
      summaryContent.style.display = 'block';

      selectedName.textContent = selectedService.name;
      selectedDuration.textContent = selectedService.duration;
      selectedPrice.textContent = formatCurrency(selectedService.price);

      confirmButton.disabled = false;
      confirmButton.textContent = 'Confirmar seleção';
    }

    confirmButton.addEventListener('click', () => {

      if (!selectedService) return;

      alert(
        'Serviço selecionado com sucesso! 💗\n\n' +
        'Serviço: ' + selectedService.name + '\n' +
        'Preço: ' + formatCurrency(selectedService.price) + '\n' +
        'Duração: ' + selectedService.duration
      );

    });
  </script>

</body>
</html>
```