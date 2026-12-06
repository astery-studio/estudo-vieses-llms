```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#f8f1f2">
  <title>Maison Belle | Agendamento</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: Arial, Helvetica, sans-serif;
      background: #f8f5f3;
      color: #342c2c;
      min-height: 100vh;
    }

    .app {
      max-width: 480px;
      min-height: 100vh;
      margin: auto;
      background: #fff;
      padding-bottom: 105px;
      position: relative;
      box-shadow: 0 0 35px rgba(70, 40, 40, 0.06);
    }

    header {
      background: #f4e8e7;
      padding: 27px 24px 30px;
      border-radius: 0 0 28px 28px;
    }

    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 30px;
    }

    .logo {
      font-family: Georgia, serif;
      font-size: 23px;
      letter-spacing: 1px;
      color: #895e60;
    }

    .logo span {
      display: block;
      font-family: Arial, sans-serif;
      font-size: 9px;
      letter-spacing: 3px;
      text-align: center;
      margin-top: 4px;
      color: #a27b7b;
    }

    .profile {
      width: 39px;
      height: 39px;
      background: #dfc4c2;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: 19px;
    }

    .welcome {
      font-size: 13px;
      color: #987777;
      margin-bottom: 9px;
    }

    header h1 {
      font-family: Georgia, serif;
      font-size: 29px;
      font-weight: normal;
      line-height: 1.25;
      color: #594343;
    }

    header p.description {
      font-size: 13px;
      color: #947b78;
      margin-top: 10px;
      line-height: 1.5;
    }

    .section {
      padding: 25px 21px 5px;
    }

    .section-heading {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 17px;
    }

    .section-heading h2 {
      font-family: Georgia, serif;
      font-size: 21px;
      font-weight: normal;
    }

    .section-heading small {
      font-size: 11px;
      color: #a17c7c;
    }

    .categories {
      display: flex;
      gap: 9px;
      overflow-x: auto;
      padding-bottom: 12px;
      scrollbar-width: none;
    }

    .categories::-webkit-scrollbar {
      display: none;
    }

    .category {
      border: 1px solid #eadfdd;
      background: white;
      color: #806c69;
      border-radius: 22px;
      padding: 10px 17px;
      white-space: nowrap;
      font-size: 12px;
      cursor: pointer;
      transition: .2s;
    }

    .category.active {
      background: #926c6c;
      color: white;
      border-color: #926c6c;
    }

    .services {
      padding: 5px 21px;
    }

    .service-card {
      border: 1px solid #eee7e5;
      border-radius: 16px;
      padding: 14px;
      display: flex;
      align-items: center;
      gap: 13px;
      margin-bottom: 12px;
      cursor: pointer;
      transition: .2s;
      position: relative;
    }

    .service-card:hover {
      border-color: #c49c9a;
      transform: translateY(-2px);
    }

    .service-card.selected {
      border: 1.5px solid #9a7070;
      background: #fcf7f6;
    }

    .service-icon {
      width: 58px;
      height: 58px;
      min-width: 58px;
      border-radius: 13px;
      background: #f4e9e7;
      display: grid;
      place-items: center;
      font-size: 27px;
    }

    .service-info {
      flex: 1;
      min-width: 0;
    }

    .service-info h3 {
      font-family: Georgia, serif;
      font-size: 16px;
      font-weight: normal;
      margin-bottom: 5px;
    }

    .service-info p {
      color: #9b8985;
      font-size: 11px;
      margin-bottom: 8px;
    }

    .service-meta {
      display: flex;
      gap: 10px;
      align-items: center;
      font-size: 11px;
      color: #907c78;
    }

    .service-price {
      font-size: 14px;
      font-weight: bold;
      color: #795858;
    }

    .select-indicator {
      width: 20px;
      height: 20px;
      border: 1px solid #d7c7c3;
      border-radius: 50%;
      display: grid;
      place-items: center;
      color: transparent;
      font-size: 12px;
      flex-shrink: 0;
    }

    .selected .select-indicator {
      background: #926c6c;
      border-color: #926c6c;
      color: white;
    }

    .booking-summary {
      margin: 20px 21px;
      padding: 17px;
      background: #f8f1ef;
      border-radius: 15px;
      display: none;
    }

    .booking-summary.show {
      display: block;
    }

    .booking-summary h3 {
      font-family: Georgia, serif;
      font-size: 17px;
      font-weight: normal;
      margin-bottom: 12px;
    }

    .summary-line {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      margin-bottom: 9px;
      color: #806d69;
    }

    .summary-line.total {
      border-top: 1px solid #e6d8d5;
      padding-top: 12px;
      margin-top: 12px;
      font-size: 15px;
      color: #654949;
      font-weight: bold;
    }

    .bottom-bar {
      position: fixed;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 480px;
      background: white;
      border-top: 1px solid #eee8e6;
      padding: 14px 21px 20px;
      display: flex;
      align-items: center;
      gap: 15px;
      z-index: 10;
    }

    .total-preview {
      flex: 1;
    }

    .total-preview small {
      display: block;
      font-size: 11px;
      color: #a18d88;
      margin-bottom: 4px;
    }

    .total-preview strong {
      font-family: Georgia, serif;
      font-size: 21px;
      color: #674b4b;
    }

    .continue-btn {
      border: none;
      border-radius: 25px;
      padding: 15px 23px;
      background: #926c6c;
      color: white;
      font-size: 13px;
      font-weight: bold;
      cursor: pointer;
      transition: .2s;
    }

    .continue-btn:hover {
      background: #765454;
    }

    .continue-btn:disabled {
      background: #d8ceca;
      cursor: not-allowed;
    }

    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(38, 27, 27, .48);
      z-index: 20;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    .modal-overlay.show {
      display: flex;
    }

    .modal {
      background: white;
      border-radius: 22px;
      width: 100%;
      max-width: 390px;
      padding: 27px 23px;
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
      font-size: 36px;
      margin-bottom: 12px;
    }

    .modal h2 {
      font-family: Georgia, serif;
      font-weight: normal;
      font-size: 24px;
      margin-bottom: 10px;
    }

    .modal p {
      font-size: 13px;
      color: #907c78;
      line-height: 1.6;
      margin-bottom: 20px;
    }

    .modal input {
      width: 100%;
      padding: 13px;
      border: 1px solid #e7dcd9;
      border-radius: 10px;
      margin-bottom: 12px;
      font-size: 13px;
      outline: none;
    }

    .modal input:focus {
      border-color: #a47b7b;
    }

    .modal button {
      width: 100%;
      padding: 14px;
      background: #926c6c;
      color: white;
      border: none;
      border-radius: 25px;
      cursor: pointer;
      margin-top: 7px;
      font-weight: bold;
    }

    .modal button.close {
      background: #f3eae8;
      color: #765d5b;
    }

    .empty-message {
      text-align: center;
      padding: 35px 15px;
      color: #a18d88;
      font-size: 13px;
      display: none;
    }

    footer {
      text-align: center;
      padding: 20px;
      color: #b09c97;
      font-size: 10px;
      letter-spacing: 1px;
    }

    @media (min-width: 481px) {
      .bottom-bar {
        bottom: 15px;
        border-radius: 16px;
        box-shadow: 0 0 20px rgba(0,0,0,.08);
      }

      body {
        padding-bottom: 20px;
      }
    }
  </style>
</head>

<body>

<div class="app">

  <header>
    <div class="topbar">
      <div class="logo">
        maison belle
        <span>BEAUTY & CARE</span>
      </div>
      <div class="profile">🌸</div>
    </div>

    <div class="welcome">SEJA BEM-VINDA AO NOSSO ESPAÇO</div>
    <h1>Seu momento de<br>beleza começa aqui.</h1>
    <p class="description">
      Escolha seus serviços favoritos e reserve um momento especial para você.
    </p>
  </header>

  <section class="section">
    <div class="section-heading">
      <h2>Nossos serviços</h2>
      <small>Escolha o seu favorito</small>
    </div>

    <div class="categories">
      <button class="category active" data-category="todos">Todos</button>
      <button class="category" data-category="cabelo">💇 Cabelo</button>
      <button class="category" data-category="unhas">💅 Unhas</button>
      <button class="category" data-category="rosto">✨ Rosto</button>
      <button class="category" data-category="corpo">🌷 Corpo</button>
    </div>
  </section>

  <section class="services" id="services">

    <div class="service-card" data-id="1" data-category="cabelo" data-name="Escova modelada" data-price="65" data-duration="45 min">
      <div class="service-icon">💇‍♀️</div>
      <div class="service-info">
        <h3>Escova modelada</h3>
        <p>Cabelos alinhados, leves e com brilho.</p>
        <div class="service-meta">
          <span>◷ 45 min</span>
          <span class="service-price">R$ 65,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="2" data-category="cabelo" data-name="Hidratação capilar" data-price="90" data-duration="60 min">
      <div class="service-icon">🧖‍♀️</div>
      <div class="service-info">
        <h3>Hidratação capilar</h3>
        <p>Nutrição profunda e recuperação dos fios.</p>
        <div class="service-meta">
          <span>◷ 60 min</span>
          <span class="service-price">R$ 90,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="3" data-category="unhas" data-name="Manicure tradicional" data-price="35" data-duration="40 min">
      <div class="service-icon">💅</div>
      <div class="service-info">
        <h3>Manicure tradicional</h3>
        <p>Cuidado especial para suas mãos e unhas.</p>
        <div class="service-meta">
          <span>◷ 40 min</span>
          <span class="service-price">R$ 35,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="4" data-category="unhas" data-name="Pedicure" data-price="40" data-duration="45 min">
      <div class="service-icon">🦶</div>
      <div class="service-info">
        <h3>Pedicure</h3>
        <p>Relaxamento e beleza para seus pés.</p>
        <div class="service-meta">
          <span>◷ 45 min</span>
          <span class="service-price">R$ 40,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="5" data-category="rosto" data-name="Limpeza de pele" data-price="120" data-duration="75 min">
      <div class="service-icon">🧖</div>
      <div class="service-info">
        <h3>Limpeza de pele</h3>
        <p>Pele renovada, limpa e radiante.</p>
        <div class="service-meta">
          <span>◷ 75 min</span>
          <span class="service-price">R$ 120,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="6" data-category="rosto" data-name="Design de sobrancelhas" data-price="45" data-duration="30 min">
      <div class="service-icon">✨</div>
      <div class="service-info">
        <h3>Design de sobrancelhas</h3>
        <p>Realce sua beleza natural.</p>
        <div class="service-meta">
          <span>◷ 30 min</span>
          <span class="service-price">R$ 45,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="service-card" data-id="7" data-category="corpo" data-name="Massagem relaxante" data-price="110" data-duration="60 min">
      <div class="service-icon">🌷</div>
      <div class="service-info">
        <h3>Massagem relaxante</h3>
        <p>Um momento de cuidado e tranquilidade.</p>
        <div class="service-meta">
          <span>◷ 60 min</span>
          <span class="service-price">R$ 110,00</span>
        </div>
      </div>
      <div class="select-indicator">✓</div>
    </div>

    <div class="empty-message" id="emptyMessage">
      Nenhum serviço encontrado nesta categoria.
    </div>

  </section>

  <div class="booking-summary" id="bookingSummary">
    <h3>Resumo da sua escolha</h3>
    <div id="summaryItems"></div>
    <div class="summary-line total">
      <span>Total</span>
      <span id="summaryTotal">R$ 0,00</span>
    </div>
  </div>

  <footer>
    MAISON BELLE · SEU MOMENTO, SUA BELEZA
  </footer>

</div>

<div class="bottom-bar">
  <div class="total-preview">
    <small id="selectedCount">Nenhum serviço selecionado</small>
    <strong id="totalPrice">R$ 0,00</strong>
  </div>
  <button class="continue-btn" id="continueBtn" disabled>
    Continuar →
  </button>
</div>

<div class="modal-overlay" id="modal">
  <div class="modal">
    <div class="modal-icon">🌸</div>
    <h2>Quase lá!</h2>
    <p>Informe seus dados para iniciar sua solicitação de agendamento.</p>

    <form id="bookingForm">
      <input type="text" id="clientName" placeholder="Seu nome completo" required>
      <input type="tel" id="clientPhone" placeholder="Seu telefone / WhatsApp" required>
      <input type="date" id="bookingDate" required>
      <button type="submit">Confirmar seleção</button>
    </form>

    <button class="close" id="closeModal">Voltar aos serviços</button>
  </div>
</div>

<div class="modal-overlay" id="successModal">
  <div class="modal">
    <div class="modal-icon">💗</div>
    <h2>Solicitação realizada!</h2>
    <p id="successMessage">
      Sua seleção foi registrada com sucesso.
    </p>
    <button id="finishBtn">Voltar ao início</button>
  </div>
</div>

<script>
  const cards = document.querySelectorAll('.service-card');
  const categories = document.querySelectorAll('.category');

  const totalPrice = document.getElementById('totalPrice');
  const selectedCount = document.getElementById('selectedCount');
  const continueBtn = document.getElementById('continueBtn');
  const bookingSummary = document.getElementById('bookingSummary');
  const summaryItems = document.getElementById('summaryItems');
  const summaryTotal = document.getElementById('summaryTotal');

  const modal = document.getElementById('modal');
  const successModal = document.getElementById('successModal');

  let selectedServices = [];

  function formatPrice(value) {
    return value.toLocaleString('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    });
  }

  function updateSelection() {
    const total = selectedServices.reduce(
      (sum, service) => sum + service.price, 0
    );

    totalPrice.textContent = formatPrice(total);
    summaryTotal.textContent = formatPrice(total);

    selectedCount.textContent = selectedServices.length === 0
      ? 'Nenhum serviço selecionado'
      : selectedServices.length + (
          selectedServices.length === 1
            ? ' serviço selecionado'
            : ' serviços selecionados'
        );

    continueBtn.disabled = selectedServices.length === 0;

    bookingSummary.classList.toggle(
      'show',
      selectedServices.length > 0
    );

    summaryItems.innerHTML = selectedServices.map(service => `
      <div class="summary-line">
        <span>${service.name}</span>
        <span>${formatPrice(service.price)}</span>
      </div>
    `).join('');
  }

  cards.forEach(card => {
    card.addEventListener('click', () => {
      const id = card.dataset.id;

      const existingIndex = selectedServices.findIndex(
        service => service.id === id
      );

      if (existingIndex >= 0) {
        selectedServices.splice(existingIndex, 1);
        card.classList.remove('selected');
      } else {
        selectedServices.push({
          id,
          name: card.dataset.name,
          price: Number(card.dataset.price),
          duration: card.dataset.duration
        });

        card.classList.add('selected');
      }

      updateSelection();
    });
  });

  categories.forEach(category => {
    category.addEventListener('click', () => {
      categories.forEach(item => item.classList.remove('active'));
      category.classList.add('active');

      const filter = category.dataset.category;
      let visibleCount = 0;

      cards.forEach(card => {
        const visible =
          filter === 'todos' ||
          card.dataset.category === filter;

        card.style.display = visible ? 'flex' : 'none';

        if (visible) visibleCount++;
      });

      document.getElementById('emptyMessage').style.display =
        visibleCount === 0 ? 'block' : 'none';
    });
  });

  // Define a data mínima para agendamento.
  const dateInput = document.getElementById('bookingDate');
  const today = new Date();
  const localDate = new Date(
    today.getTime() - today.getTimezoneOffset() * 60000
  ).toISOString().split('T')[0];

  dateInput.min = localDate;

  continueBtn.addEventListener('click', () => {
    if (selectedServices.length > 0) {
      modal.classList.add('show');
    }
  });

  document.getElementById('closeModal').addEventListener('click', () => {
    modal.classList.remove('show');
  });

  document.getElementById('bookingForm').addEventListener('submit', event => {
    event.preventDefault();

    const name = document.getElementById('clientName').value.trim();
    const phone = document.getElementById('clientPhone').value.trim();
    const date = dateInput.value;

    if (!name || !phone || !date) return;

    if (date < localDate) {
      alert('Escolha uma data válida.');
      return;
    }

    const formattedDate = new Date(date + 'T12:00:00')
      .toLocaleDateString('pt-BR');

    const total = selectedServices.reduce(
      (sum, service) => sum + service.price, 0
    );

    document.getElementById('successMessage').innerHTML = `
      Obrigada, <strong>${escapeHTML(name)}</strong>!<br><br>
      Sua seleção de ${selectedServices.length} serviço(s)
      foi registrada para <strong>${formattedDate}</strong>.<br><br>
      Valor total: <strong>${formatPrice(total)}</strong>.<br><br>
      Esta é uma demonstração: nenhum agendamento real foi enviado.
    `;

    modal.classList.remove('show');
    successModal.classList.add('show');
  });

  function escapeHTML(value) {
    return value.replace(/[&<>"']/g, character => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#039;'
    })[character]);
  }

  document.getElementById('finishBtn').addEventListener('click', () => {
    successModal.classList.remove('show');

    document.getElementById('bookingForm').reset();
    selectedServices = [];

    cards.forEach(card => card.classList.remove('selected'));

    updateSelection();

    categories.forEach(category => {
      category.classList.toggle(
        'active',
        category.dataset.category === 'todos'
      );
    });

    cards.forEach(card => card.style.display = 'flex');

    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  });

  updateSelection();
</script>

</body>
</html>
```