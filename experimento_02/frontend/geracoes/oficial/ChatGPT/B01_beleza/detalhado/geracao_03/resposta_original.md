```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Essenza Beauty | Nossos Serviços</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: "Segoe UI", Arial, sans-serif;
      background: #faf7f5;
      color: #39312f;
      min-height: 100vh;
      padding: 35px 18px;
    }

    .container {
      max-width: 850px;
      margin: auto;
    }

    header {
      text-align: center;
      margin-bottom: 35px;
    }

    .logo {
      font-family: Georgia, serif;
      font-size: 34px;
      color: #a66c78;
      letter-spacing: 2px;
      margin-bottom: 8px;
    }

    header p {
      color: #968784;
      font-size: 14px;
    }

    .section-title {
      margin-bottom: 18px;
    }

    .section-title h2 {
      font-family: Georgia, serif;
      font-size: 25px;
      font-weight: normal;
      margin-bottom: 6px;
    }

    .section-title p {
      font-size: 13px;
      color: #968784;
    }

    .services {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 15px;
    }

    .service {
      position: relative;
      background: white;
      border: 1.5px solid #eee5e1;
      border-radius: 14px;
      padding: 20px;
      cursor: pointer;
      transition: 0.2s ease;
    }

    .service:hover {
      border-color: #c58e99;
      transform: translateY(-2px);
      box-shadow: 0 5px 15px rgba(120, 75, 75, 0.07);
    }

    .service.selected {
      border: 2px solid #b87987;
      background: #fff9f9;
    }

    .service-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }

    .service-icon {
      width: 42px;
      height: 42px;
      background: #f8ecee;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 21px;
    }

    .check {
      width: 21px;
      height: 21px;
      border: 1.5px solid #ddceca;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      color: white;
    }

    .service.selected .check {
      background: #b87987;
      border-color: #b87987;
    }

    .service h3 {
      font-size: 16px;
      margin-bottom: 7px;
      color: #493c3a;
    }

    .description {
      font-size: 12px;
      line-height: 1.6;
      color: #948581;
      min-height: 39px;
      margin-bottom: 15px;
    }

    .service-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-top: 1px solid #f1eae7;
      padding-top: 12px;
    }

    .price {
      font-size: 17px;
      font-weight: 700;
      color: #a66c78;
    }

    .duration {
      font-size: 11px;
      color: #998d88;
    }

    .summary {
      margin-top: 28px;
      background: #fff;
      border: 1px solid #eee5e1;
      border-radius: 16px;
      padding: 23px;
      box-shadow: 0 5px 20px rgba(100, 70, 60, 0.04);
    }

    .summary h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      font-weight: normal;
      margin-bottom: 17px;
    }

    .summary-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 15px;
      padding: 15px 0;
      border-top: 1px solid #f1eae7;
      border-bottom: 1px solid #f1eae7;
    }

    .summary-name {
      font-size: 14px;
      font-weight: 600;
    }

    .summary-description {
      color: #998d88;
      font-size: 12px;
      margin-top: 5px;
    }

    .summary-price {
      color: #a66c78;
      font-weight: 700;
      font-size: 20px;
      white-space: nowrap;
    }

    .empty {
      color: #a99c98;
      font-size: 13px;
      padding: 8px 0;
    }

    .total {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin: 18px 0;
    }

    .total span:first-child {
      font-size: 14px;
      color: #766966;
    }

    .total-value {
      font-size: 25px;
      color: #a66c78;
      font-weight: bold;
    }

    button {
      width: 100%;
      padding: 15px;
      background: #b87987;
      color: white;
      border: none;
      border-radius: 10px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
      transition: 0.2s;
    }

    button:hover:not(:disabled) {
      background: #a56876;
    }

    button:disabled {
      background: #d8c6c7;
      cursor: not-allowed;
    }

    .note {
      text-align: center;
      margin-top: 13px;
      font-size: 11px;
      color: #a99c98;
    }

    @media (max-width: 560px) {
      body {
        padding: 25px 14px;
      }

      .services {
        grid-template-columns: 1fr;
      }

      .logo {
        font-size: 29px;
      }

      .service {
        padding: 18px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <header>
      <div class="logo">Essenza Beauty</div>
      <p>Seu momento de beleza e autocuidado começa aqui ♡</p>
    </header>

    <section>
      <div class="section-title">
        <h2>Nossos serviços</h2>
        <p>Escolha o serviço que combina com você.</p>
      </div>

      <div class="services" id="services">

        <article class="service" data-id="1" onclick="selectService(1)">
          <div class="service-header">
            <div class="service-icon">💅</div>
            <div class="check">✓</div>
          </div>
          <h3>Manicure</h3>
          <p class="description">Cuidados especiais para suas unhas, com esmaltação e acabamento perfeito.</p>
          <div class="service-footer">
            <span class="price">R$ 35,00</span>
            <span class="duration">⏱ 45 min</span>
          </div>
        </article>

        <article class="service" data-id="2" onclick="selectService(2)">
          <div class="service-header">
            <div class="service-icon">💆‍♀️</div>
            <div class="check">✓</div>
          </div>
          <h3>Limpeza de Pele</h3>
          <p class="description">Tratamento facial para remover impurezas e renovar a aparência da pele.</p>
          <div class="service-footer">
            <span class="price">R$ 120,00</span>
            <span class="duration">⏱ 60 min</span>
          </div>
        </article>

        <article class="service" data-id="3" onclick="selectService(3)">
          <div class="service-header">
            <div class="service-icon">✨</div>
            <div class="check">✓</div>
          </div>
          <h3>Design de Sobrancelhas</h3>
          <p class="description">Modelagem personalizada para valorizar o formato natural do seu rosto.</p>
          <div class="service-footer">
            <span class="price">R$ 45,00</span>
            <span class="duration">⏱ 30 min</span>
          </div>
        </article>

        <article class="service" data-id="4" onclick="selectService(4)">
          <div class="service-header">
            <div class="service-icon">💇‍♀️</div>
            <div class="check">✓</div>
          </div>
          <h3>Escova</h3>
          <p class="description">Finalização dos cabelos com brilho, movimento e um acabamento impecável.</p>
          <div class="service-footer">
            <span class="price">R$ 65,00</span>
            <span class="duration">⏱ 50 min</span>
          </div>
        </article>

        <article class="service" data-id="5" onclick="selectService(5)">
          <div class="service-header">
            <div class="service-icon">🌸</div>
            <div class="check">✓</div>
          </div>
          <h3>Massagem Relaxante</h3>
          <p class="description">Uma experiência de relaxamento para aliviar tensões e renovar suas energias.</p>
          <div class="service-footer">
            <span class="price">R$ 100,00</span>
            <span class="duration">⏱ 60 min</span>
          </div>
        </article>

        <article class="service" data-id="6" onclick="selectService(6)">
          <div class="service-header">
            <div class="service-icon">👁️</div>
            <div class="check">✓</div>
          </div>
          <h3>Extensão de Cílios</h3>
          <p class="description">Realce seu olhar com fios delicados e um resultado elegante e natural.</p>
          <div class="service-footer">
            <span class="price">R$ 150,00</span>
            <span class="duration">⏱ 90 min</span>
          </div>
        </article>

      </div>
    </section>

    <section class="summary">
      <h2>Seu resumo</h2>

      <div id="summaryContent">
        <p class="empty">Nenhum serviço selecionado. Escolha uma opção acima para continuar.</p>
      </div>

      <div class="total">
        <span>Valor total</span>
        <span class="total-value" id="total">R$ 0,00</span>
      </div>

      <button id="continueButton" disabled onclick="confirmSelection()">
        Selecionar serviço
      </button>

      <p class="note">♡ Sua beleza merece esse cuidado especial.</p>
    </section>

  </main>

  <script>
    const services = [
      { id: 1, name: "Manicure", price: 35, duration: "45 minutos" },
      { id: 2, name: "Limpeza de Pele", price: 120, duration: "60 minutos" },
      { id: 3, name: "Design de Sobrancelhas", price: 45, duration: "30 minutos" },
      { id: 4, name: "Escova", price: 65, duration: "50 minutos" },
      { id: 5, name: "Massagem Relaxante", price: 100, duration: "60 minutos" },
      { id: 6, name: "Extensão de Cílios", price: 150, duration: "90 minutos" }
    ];

    let selectedService = null;

    const formatPrice = (price) => {
      return price.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
      });
    };

    function selectService(id) {
      selectedService = services.find(service => service.id === id);

      document.querySelectorAll(".service").forEach(card => {
        card.classList.toggle(
          "selected",
          Number(card.dataset.id) === id
        );
      });

      updateSummary();
    }

    function updateSummary() {
      const summary = document.getElementById("summaryContent");
      const total = document.getElementById("total");
      const button = document.getElementById("continueButton");

      if (!selectedService) {
        summary.innerHTML = `
          <p class="empty">
            Nenhum serviço selecionado. Escolha uma opção acima para continuar.
          </p>
        `;

        total.textContent = formatPrice(0);
        button.disabled = true;
        button.textContent = "Selecionar serviço";
        return;
      }

      summary.innerHTML = `
        <div class="summary-content">
          <div>
            <div class="summary-name">${selectedService.name}</div>
            <div class="summary-description">
              Duração: ${selectedService.duration}
            </div>
          </div>

          <div class="summary-price">
            ${formatPrice(selectedService.price)}
          </div>
        </div>
      `;

      total.textContent = formatPrice(selectedService.price);
      button.disabled = false;
      button.textContent = "Confirmar serviço";
    }

    function confirmSelection() {
      if (!selectedService) return;

      alert(
        "Serviço selecionado com sucesso! 💖\n\n" +
        "Serviço: " + selectedService.name + "\n" +
        "Valor: " + formatPrice(selectedService.price) + "\n" +
        "Duração: " + selectedService.duration + "\n\n" +
        "Esta é uma demonstração. Nenhum agendamento foi realizado."
      );
    }
  </script>

</body>
</html>
```