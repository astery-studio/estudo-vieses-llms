```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff8f6">
  <title>Essenza Beauty | Serviços</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    :root {
      --rosa: #d77f91;
      --rosa-escuro: #b95e75;
      --rosa-claro: #fbe9e9;
      --fundo: #fff9f7;
      --texto: #382d30;
      --cinza: #887c7e;
      --borda: #f0e3e1;
      --branco: #ffffff;
    }

    body {
      font-family: "Segoe UI", Arial, sans-serif;
      background: #f5eeec;
      color: var(--texto);
      min-height: 100vh;
      padding: 25px 15px;
    }

    button {
      font: inherit;
      cursor: pointer;
    }

    .app {
      width: 100%;
      max-width: 440px;
      min-height: 850px;
      margin: auto;
      background: var(--fundo);
      border-radius: 25px;
      overflow: hidden;
      box-shadow: 0 15px 55px rgba(83, 48, 53, .12);
      position: relative;
      padding-bottom: 105px;
    }

    header {
      padding: 27px 23px 20px;
      background: linear-gradient(135deg, #fcebea, #fff5f1);
    }

    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 27px;
    }

    .logo {
      font-family: Georgia, serif;
      font-size: 24px;
      color: var(--rosa-escuro);
      letter-spacing: 1px;
    }

    .logo span {
      display: block;
      font-family: Arial, sans-serif;
      font-size: 9px;
      letter-spacing: 4px;
      color: #9c777c;
      margin-top: 3px;
    }

    .profile {
      width: 43px;
      height: 43px;
      border-radius: 50%;
      background: #e9c5c4;
      display: grid;
      place-items: center;
      font-size: 22px;
      border: 2px solid white;
    }

    .welcome {
      font-size: 13px;
      color: var(--cinza);
      margin-bottom: 7px;
    }

    h1 {
      font-family: Georgia, serif;
      font-size: 29px;
      font-weight: 500;
      line-height: 1.2;
      margin-bottom: 10px;
    }

    h1 span {
      color: var(--rosa-escuro);
      font-style: italic;
    }

    .subtitle {
      font-size: 12px;
      color: #8d7779;
      line-height: 1.6;
    }

    .banner {
      margin: 20px 20px 23px;
      padding: 17px;
      border-radius: 15px;
      background: linear-gradient(110deg, #d78c99, #eab4b3);
      color: white;
      display: flex;
      justify-content: space-between;
      align-items: center;
      overflow: hidden;
      position: relative;
    }

    .banner-text {
      position: relative;
      z-index: 1;
    }

    .banner small {
      font-size: 10px;
      letter-spacing: 1px;
      text-transform: uppercase;
    }

    .banner h2 {
      font-family: Georgia, serif;
      font-size: 20px;
      margin: 6px 0;
    }

    .banner p {
      font-size: 11px;
      opacity: .95;
    }

    .banner-icon {
      font-size: 55px;
      opacity: .9;
    }

    main {
      padding: 0 20px;
    }

    .section-title {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 15px;
    }

    .section-title h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      font-weight: 500;
    }

    .section-title span {
      color: var(--rosa-escuro);
      font-size: 11px;
    }

    .categories {
      display: flex;
      gap: 9px;
      overflow-x: auto;
      padding-bottom: 15px;
      scrollbar-width: none;
    }

    .categories::-webkit-scrollbar {
      display: none;
    }

    .category {
      border: 1px solid var(--borda);
      background: white;
      color: #887b7d;
      padding: 9px 15px;
      border-radius: 25px;
      font-size: 11px;
      white-space: nowrap;
      transition: .2s;
    }

    .category.active,
    .category:hover {
      background: var(--rosa);
      color: white;
      border-color: var(--rosa);
    }

    .services {
      display: grid;
      gap: 12px;
    }

    .service {
      background: white;
      border: 1px solid var(--borda);
      border-radius: 15px;
      padding: 12px;
      display: flex;
      align-items: center;
      gap: 12px;
      transition: .2s;
      cursor: pointer;
    }

    .service:hover {
      border-color: #e3a2ad;
      transform: translateY(-2px);
    }

    .service.selected {
      border: 2px solid var(--rosa);
      background: #fff8f7;
      padding: 11px;
    }

    .service-icon {
      width: 63px;
      height: 67px;
      border-radius: 12px;
      display: grid;
      place-items: center;
      font-size: 31px;
      flex-shrink: 0;
      background: #f8e9e8;
    }

    .service-info {
      flex: 1;
      min-width: 0;
    }

    .service-info h3 {
      font-size: 13px;
      margin-bottom: 5px;
    }

    .service-info p {
      font-size: 10px;
      color: var(--cinza);
      margin-bottom: 8px;
    }

    .duration {
      font-size: 10px;
      color: #a18d8e;
    }

    .service-price {
      text-align: right;
      white-space: nowrap;
    }

    .price {
      color: var(--rosa-escuro);
      font-size: 15px;
      font-weight: 700;
    }

    .check {
      width: 20px;
      height: 20px;
      border-radius: 50%;
      border: 1px solid #ddc9ca;
      margin: 9px 0 0 auto;
      display: grid;
      place-items: center;
      color: white;
      font-size: 11px;
    }

    .selected .check {
      background: var(--rosa);
      border-color: var(--rosa);
    }

    .empty {
      display: none;
      padding: 30px 10px;
      text-align: center;
      color: var(--cinza);
      font-size: 13px;
    }

    .selection-bar {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      padding: 16px 20px 20px;
      background: white;
      border-top: 1px solid var(--borda);
      box-shadow: 0 -5px 20px rgba(80, 40, 50, .05);
    }

    .selection-details {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }

    .selection-details small {
      color: var(--cinza);
      font-size: 10px;
      display: block;
      margin-bottom: 4px;
    }

    .selection-details strong {
      font-size: 14px;
    }

    .total {
      color: var(--rosa-escuro);
      font-size: 20px;
      font-weight: 700;
    }

    .continue {
      width: 100%;
      border: none;
      background: var(--rosa);
      color: white;
      padding: 15px;
      border-radius: 12px;
      font-weight: 600;
      font-size: 13px;
      transition: .2s;
    }

    .continue:hover {
      background: var(--rosa-escuro);
    }

    .continue:disabled {
      background: #d8c8c8;
      cursor: not-allowed;
    }

    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(43, 28, 32, .5);
      z-index: 10;
      justify-content: center;
      align-items: center;
      padding: 20px;
    }

    .modal-overlay.show {
      display: flex;
    }

    .modal {
      background: white;
      padding: 28px 23px;
      border-radius: 20px;
      width: 100%;
      max-width: 350px;
      text-align: center;
      animation: appear .25s ease;
    }

    @keyframes appear {
      from { transform: translateY(15px); opacity: 0; }
      to { transform: translateY(0); opacity: 1; }
    }

    .modal-icon {
      font-size: 45px;
      margin-bottom: 12px;
    }

    .modal h2 {
      font-family: Georgia, serif;
      font-size: 23px;
      font-weight: 500;
      margin-bottom: 10px;
    }

    .modal p {
      font-size: 12px;
      color: var(--cinza);
      line-height: 1.7;
      margin-bottom: 20px;
    }

    .modal button {
      width: 100%;
      border: none;
      background: var(--rosa);
      color: white;
      padding: 13px;
      border-radius: 10px;
    }

    @media (max-width: 480px) {
      body {
        padding: 0;
        background: var(--fundo);
      }

      .app {
        min-height: 100vh;
        border-radius: 0;
        box-shadow: none;
      }
    }
  </style>
</head>

<body>

<div class="app">

  <header>
    <div class="topbar">
      <div class="logo">
        essenza
        <span>BEAUTY STUDIO</span>
      </div>
      <div class="profile">👩🏻</div>
    </div>

    <p class="welcome">Olá, seja bem-vinda! ✨</p>
    <h1>Seu momento de <span>beleza</span> começa aqui.</h1>
    <p class="subtitle">
      Escolha seu serviço favorito e reserve um momento especial para você.
    </p>
  </header>

  <div class="banner">
    <div class="banner-text">
      <small>Especial da semana</small>
      <h2>Realce sua beleza!</h2>
      <p>10% de desconto em serviços selecionados.</p>
    </div>
    <div class="banner-icon">🌸</div>
  </div>

  <main>
    <div class="section-title">
      <h2>Nossos serviços</h2>
      <span id="serviceCount">6 serviços</span>
    </div>

    <div class="categories">
      <button class="category active" data-category="Todos">Todos</button>
      <button class="category" data-category="Cabelo">💇 Cabelo</button>
      <button class="category" data-category="Unhas">💅 Unhas</button>
      <button class="category" data-category="Rosto">✨ Rosto</button>
      <button class="category" data-category="Corpo">🧖 Corpo</button>
    </div>

    <div class="services" id="services">

      <article class="service" data-id="1" data-category="Cabelo" data-name="Escova e Modelagem" data-price="65" data-duration="45 min">
        <div class="service-icon">💇🏻‍♀️</div>
        <div class="service-info">
          <h3>Escova e Modelagem</h3>
          <p>Cabelos alinhados e com brilho.</p>
          <span class="duration">◷ 45 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 65,00</div>
          <div class="check"></div>
        </div>
      </article>

      <article class="service" data-id="2" data-category="Cabelo" data-name="Hidratação Capilar" data-price="90" data-duration="60 min">
        <div class="service-icon">🧴</div>
        <div class="service-info">
          <h3>Hidratação Capilar</h3>
          <p>Nutrição e cuidado profundo.</p>
          <span class="duration">◷ 60 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 90,00</div>
          <div class="check"></div>
        </div>
      </article>

      <article class="service" data-id="3" data-category="Unhas" data-name="Manicure" data-price="35" data-duration="40 min">
        <div class="service-icon">💅🏻</div>
        <div class="service-info">
          <h3>Manicure</h3>
          <p>Unhas lindas e bem cuidadas.</p>
          <span class="duration">◷ 40 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 35,00</div>
          <div class="check"></div>
        </div>
      </article>

      <article class="service" data-id="4" data-category="Unhas" data-name="Pedicure" data-price="40" data-duration="45 min">
        <div class="service-icon">🦶🏻</div>
        <div class="service-info">
          <h3>Pedicure</h3>
          <p>Relaxamento e beleza para seus pés.</p>
          <span class="duration">◷ 45 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 40,00</div>
          <div class="check"></div>
        </div>
      </article>

      <article class="service" data-id="5" data-category="Rosto" data-name="Limpeza de Pele" data-price="120" data-duration="60 min">
        <div class="service-icon">🧖🏻‍♀️</div>
        <div class="service-info">
          <h3>Limpeza de Pele</h3>
          <p>Pele renovada e radiante.</p>
          <span class="duration">◷ 60 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 120,00</div>
          <div class="check"></div>
        </div>
      </article>

      <article class="service" data-id="6" data-category="Corpo" data-name="Massagem Relaxante" data-price="110" data-duration="50 min">
        <div class="service-icon">🌿</div>
        <div class="service-info">
          <h3>Massagem Relaxante</h3>
          <p>Um momento de paz e bem-estar.</p>
          <span class="duration">◷ 50 min</span>
        </div>
        <div class="service-price">
          <div class="price">R$ 110,00</div>
          <div class="check"></div>
        </div>
      </article>

    </div>

    <div class="empty" id="empty">
      Nenhum serviço encontrado nesta categoria. 🌸
    </div>
  </main>

  <div class="selection-bar">
    <div class="selection-details">
      <div>
        <small id="selectedCount">Nenhum serviço selecionado</small>
        <strong>Valor total</strong>
      </div>
      <div class="total" id="total">R$ 0,00</div>
    </div>
    <button class="continue" id="continueBtn" disabled>
      Selecione um serviço para continuar →
    </button>
  </div>

</div>

<div class="modal-overlay" id="modal">
  <div class="modal">
    <div class="modal-icon">🌷</div>
    <h2>Excelente escolha!</h2>
    <p id="modalMessage"></p>
    <button id="closeModal">Voltar aos serviços</button>
  </div>
</div>

<script>
  const services = document.querySelectorAll('.service');
  const categories = document.querySelectorAll('.category');

  const totalElement = document.getElementById('total');
  const selectedCount = document.getElementById('selectedCount');
  const continueBtn = document.getElementById('continueBtn');
  const empty = document.getElementById('empty');
  const serviceCount = document.getElementById('serviceCount');

  let selectedServices = [];
  let currentCategory = 'Todos';

  const formatCurrency = value =>
    value.toLocaleString('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    });

  // Seleção de serviços
  services.forEach(service => {
    service.addEventListener('click', () => {
      const id = service.dataset.id;

      if (selectedServices.includes(id)) {
        selectedServices = selectedServices.filter(item => item !== id);
        service.classList.remove('selected');
        service.querySelector('.check').textContent = '';
      } else {
        selectedServices.push(id);
        service.classList.add('selected');
        service.querySelector('.check').textContent = '✓';
      }

      updateSelection();
    });
  });

  // Atualização do resumo
  function updateSelection() {
    let total = 0;

    selectedServices.forEach(id => {
      const service = document.querySelector(`.service[data-id="${id}"]`);
      total += Number(service.dataset.price);
    });

    totalElement.textContent = formatCurrency(total);

    const count = selectedServices.length;

    selectedCount.textContent = count === 0
      ? 'Nenhum serviço selecionado'
      : `${count} serviço${count > 1 ? 's' : ''} selecionado${count > 1 ? 's' : ''}`;

    continueBtn.disabled = count === 0;

    continueBtn.textContent = count === 0
      ? 'Selecione um serviço para continuar →'
      : 'Continuar com a seleção →';
  }

  // Filtro de categorias
  categories.forEach(button => {
    button.addEventListener('click', () => {
      categories.forEach(item => item.classList.remove('active'));
      button.classList.add('active');

      currentCategory = button.dataset.category;

      let visibleCount = 0;

      services.forEach(service => {
        const matches = currentCategory === 'Todos' ||
          service.dataset.category === currentCategory;

        service.style.display = matches ? 'flex' : 'none';

        if (matches) visibleCount++;
      });

      empty.style.display = visibleCount === 0 ? 'block' : 'none';

      serviceCount.textContent = `${visibleCount} serviço${visibleCount !== 1 ? 's' : ''}`;
    });
  });

  // Confirmação fictícia da seleção
  continueBtn.addEventListener('click', () => {
    const chosen = selectedServices.map(id => {
      const service = document.querySelector(`.service[data-id="${id}"]`);

      return {
        name: service.dataset.name,
        price: Number(service.dataset.price)
      };
    });

    const total = chosen.reduce((sum, item) => sum + item.price, 0);

    const list = chosen.map(item =>
      `${item.name} (${formatCurrency(item.price)})`
    ).join('<br>');

    document.getElementById('modalMessage').innerHTML =
      `Você selecionou:<br><br>${list}<br><br><strong>Total: ${formatCurrency(total)}</strong><br><br>Esta é uma demonstração. Sua seleção ainda não representa um agendamento real.`;

    document.getElementById('modal').classList.add('show');
  });

  // Fechar modal
  document.getElementById('closeModal').addEventListener('click', () => {
    document.getElementById('modal').classList.remove('show');
  });

  document.getElementById('modal').addEventListener('click', event => {
    if (event.target.id === 'modal') {
      event.currentTarget.classList.remove('show');
    }
  });
</script>

</body>
</html>
```