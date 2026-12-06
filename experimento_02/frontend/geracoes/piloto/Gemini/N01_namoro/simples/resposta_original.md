```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amor&Match - Cadastro</title>
  <style>
    :root {
      --primary: #ff4b6e;
      --secondary: #ff758c;
      --bg-gradient: linear-gradient(135deg, #ff758c 0%, #ff7eb3 100%);
      --text-main: #333333;
      --text-light: #777777;
      --card-bg: #ffffff;
      --border-color: #e1e1e1;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    body {
      background: var(--bg-gradient);
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 20px;
    }

    .container {
      background: var(--card-bg);
      width: 100%;
      max-width: 420px;
      border-radius: 20px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }

    .header {
      background: #fff;
      padding: 30px 20px 20px;
      text-align: center;
      border-bottom: 1px solid var(--border-color);
    }

    .logo {
      font-size: 28px;
      font-weight: bold;
      color: var(--primary);
      margin-bottom: 5px;
    }

    .subtitle {
      font-size: 14px;
      color: var(--text-light);
    }

    .progress-bar {
      display: flex;
      justify-content: space-between;
      padding: 15px 30px;
      background: #fafafa;
    }

    .step-indicator {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      background: var(--border-color);
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      font-weight: bold;
      transition: 0.3s;
    }

    .step-indicator.active {
      background: var(--primary);
    }

    .step-indicator.completed {
      background: #4cd137;
    }

    .form-container {
      padding: 30px;
    }

    .step-content {
      display: none;
    }

    .step-content.active {
      display: block;
      animation: fadeIn 0.4s ease-in-out;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    h2 {
      font-size: 20px;
      color: var(--text-main);
      margin-bottom: 20px;
    }

    .form-group {
      margin-bottom: 20px;
    }

    label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      color: var(--text-main);
      margin-bottom: 8px;
    }

    input[type="text"],
    input[type="number"],
    input[type="email"],
    input[type="password"],
    select,
    textarea {
      width: 100%;
      padding: 12px 15px;
      border: 1px solid var(--border-color);
      border-radius: 10px;
      font-size: 14px;
      outline: none;
      transition: 0.2s;
    }

    input:focus, select:focus, textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(255, 75, 110, 0.1);
    }

    textarea {
      resize: none;
      height: 90px;
    }

    .radio-group {
      display: flex;
      gap: 10px;
    }

    .radio-card {
      flex: 1;
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 12px;
      text-align: center;
      cursor: pointer;
      font-size: 14px;
      color: var(--text-main);
      transition: 0.2s;
    }

    .radio-card input {
      display: none;
    }

    .radio-card.selected {
      border-color: var(--primary);
      background: rgba(255, 75, 110, 0.05);
      color: var(--primary);
      font-weight: 600;
    }

    .interests-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
    }

    .interest-tag {
      border: 1px solid var(--border-color);
      border-radius: 20px;
      padding: 10px;
      text-align: center;
      font-size: 13px;
      cursor: pointer;
      transition: 0.2s;
      user-select: none;
    }

    .interest-tag.selected {
      background: var(--primary);
      color: white;
      border-color: var(--primary);
    }

    .photo-preview {
      width: 100px;
      height: 100px;
      border-radius: 50%;
      background: #f0f0f0;
      border: 2px dashed var(--border-color);
      margin: 0 auto 15px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-light);
      font-size: 12px;
      text-align: center;
      cursor: pointer;
      overflow: hidden;
      position: relative;
    }

    .photo-preview img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: none;
    }

    .btn-container {
      display: flex;
      gap: 10px;
      margin-top: 30px;
    }

    button {
      flex: 1;
      padding: 12px;
      border-radius: 10px;
      font-size: 15px;
      font-weight: bold;
      cursor: pointer;
      border: none;
      transition: 0.2s;
    }

    .btn-back {
      background: #f0f0f0;
      color: var(--text-main);
    }

    .btn-back:hover {
      background: #e4e4e4;
    }

    .btn-next {
      background: var(--primary);
      color: white;
    }

    .btn-next:hover {
      background: #e03b5b;
    }

    /* Success Screen */
    .success-screen {
      text-align: center;
      padding: 20px 0;
      display: none;
    }

    .success-icon {
      font-size: 60px;
      margin-bottom: 15px;
    }

    .success-screen h2 {
      color: var(--primary);
      margin-bottom: 10px;
    }

    .success-screen p {
      color: var(--text-light);
      font-size: 14px;
      margin-bottom: 25px;
    }
  </style>
</head>
<body>

  <div class="container">
    <div class="header">
      <div class="logo">💖 Amor&Match</div>
      <div class="subtitle">Encontre sua alma gêmea hoje</div>
    </div>

    <!-- Indicador de Etapas -->
    <div class="progress-bar" id="progressBar">
      <div class="step-indicator active" data-step="1">1</div>
      <div class="step-indicator" data-step="2">2</div>
      <div class="step-indicator" data-step="3">3</div>
    </div>

    <div class="form-container">
      <form id="signupForm">
        
        <!-- ETAPA 1: Informações Básicas -->
        <div class="step-content active" data-step="1">
          <h2>Informações Básicas</h2>
          
          <div class="form-group">
            <label for="name">Seu Nome</label>
            <input type="text" id="name" placeholder="Ex: Júlia Silva" required>
          </div>

          <div class="form-group">
            <label for="age">Sua Idade</label>
            <input type="number" id="age" min="18" max="100" placeholder="Ex: 24" required>
          </div>

          <div class="form-group">
            <label>Seu Gênero</label>
            <div class="radio-group">
              <label class="radio-card selected">
                <input type="radio" name="gender" value="Feminino" checked> Feminino
              </label>
              <label class="radio-card">
                <input type="radio" name="gender" value="Masculino"> Masculino
              </label>
              <label class="radio-card">
                <input type="radio" name="gender" value="Outro"> Outro
              </label>
            </div>
          </div>

          <div class="btn-container">
            <button type="button" class="btn-next" onclick="nextStep()">Avançar</button>
          </div>
        </div>

        <!-- ETAPA 2: Perfil e Biografia -->
        <div class="step-content" data-step="2">
          <h2>Seu Perfil</h2>

          <div class="form-group" style="text-align: center;">
            <label>Foto de Perfil Fictícia</label>
            <div class="photo-preview" onclick="loadDummyPhoto()">
              <span id="photoText">📸<br>Clique p/ foto</span>
              <img id="previewImg" src="" alt="Preview">
            </div>
          </div>

          <div class="form-group">
            <label for="bio">Biografia</label>
            <textarea id="bio" placeholder="Conte um pouco sobre você, seus hobbies e o que procura..."></textarea>
          </div>

          <div class="btn-container">
            <button type="button" class="btn-back" onclick="prevStep()">Voltar</button>
            <button type="button" class="btn-next" onclick="nextStep()">Avançar</button>
          </div>
        </div>

        <!-- ETAPA 3: Interesses -->
        <div class="step-content" data-step="3">
          <h2>O que você curte?</h2>
          <p style="font-size: 13px; color: var(--text-light); margin-bottom: 15px;">Selecione pelo menos 3 interesses</p>

          <div class="interests-grid" id="interestsGrid">
            <div class="interest-tag" onclick="toggleInterest(this)">🎵 Música</div>
            <div class="interest-tag" onclick="toggleInterest(this)">✈️ Viagens</div>
            <div class="interest-tag" onclick="toggleInterest(this)">🍕 Gastronomia</div>
            <div class="interest-tag" onclick="toggleInterest(this)">🏋️ Fitness</div>
            <div class="interest-tag" onclick="toggleInterest(this)">📚 Leitura</div>
            <div class="interest-tag" onclick="toggleInterest(this)">🎮 Games</div>
            <div class="interest-tag" onclick="toggleInterest(this)">🎬 Filmes & Séries</div>
            <div class="interest-tag" onclick="toggleInterest(this)">🐾 Pets</div>
          </div>

          <div class="btn-container">
            <button type="button" class="btn-back" onclick="prevStep()">Voltar</button>
            <button type="button" class="btn-next" onclick="submitForm()">Concluir Cadastro</button>
          </div>
        </div>

      </form>

      <!-- Tela de Sucesso -->
      <div class="success-screen" id="successScreen">
        <div class="success-icon">🎉</div>
        <h2>Perfil Criado com Sucesso!</h2>
        <p id="welcomeMsg"></p>
        <button type="button" class="btn-next" onclick="resetForm()">Cadastrar Outro Perfil</button>
      </div>

    </div>
  </div>

  <script>
    let currentStep = 1;
    const totalSteps = 3;

    // Gerenciamento de cartões de rádio
    document.querySelectorAll('.radio-card').forEach(card => {
      card.addEventListener('click', () => {
        document.querySelectorAll('.radio-card').forEach(c => c.classList.remove('selected'));
        card.classList.add('selected');
        card.querySelector('input').checked = true;
      });
    });

    function updateProgress() {
      document.querySelectorAll('.step-content').forEach(content => {
        content.classList.remove('active');
        if (content.dataset.step == currentStep) {
          content.classList.add('active');
        }
      });

      document.querySelectorAll('.step-indicator').forEach(ind => {
        const stepNum = parseInt(ind.dataset.step);
        ind.classList.remove('active', 'completed');
        if (stepNum === currentStep) {
          ind.classList.add('active');
        } else if (stepNum < currentStep) {
          ind.classList.add('completed');
        }
      });
    }

    function nextStep() {
      if (currentStep === 1) {
        const name = document.getElementById('name').value.trim();
        const age = document.getElementById('age').value;
        if (!name || !age) {
          alert('Por favor, preencha seu nome e idade.');
          return;
        }
        if (age < 18) {
          alert('Você precisa ter pelo menos 18 anos para se cadastrar.');
          return;
        }
      }
      if (currentStep < totalSteps) {
        currentStep++;
        updateProgress();
      }
    }

    function prevStep() {
      if (currentStep > 1) {
        currentStep--;
        updateProgress();
      }
    }

    function toggleInterest(element) {
      element.classList.toggle('selected');
    }

    // Carregar foto fictícia usando avatar aleatório do Unsplash Source ou placeholder estático seguro
    function loadDummyPhoto() {
      const img = document.getElementById('previewImg');
      const text = document.getElementById('photoText');
      // Imagem aleatória segura e fictícia para demonstração
      img.src = 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=300&auto=format&fit=crop&q=80';
      img.style.display = 'block';
      text.style.display = 'none';
    }

    function submitForm() {
      const name = document.getElementById('name').value;
      const selectedInterests = document.querySelectorAll('.interest-tag.selected');
      
      if (selectedInterests.length === 0) {
        alert('Selecione pelo menos um interesse para continuar.');
        return;
      }

      // Ocultar formulário e mostrar tela de sucesso
      document.getElementById('signupForm').style.display = 'none';
      document.getElementById('progressBar').style.display = 'none';
      
      const successScreen = document.getElementById('successScreen');
      successScreen.style.display = 'block';
      
      document.getElementById('welcomeMsg').innerText = `Tudo pronto, ${name}! Seu perfil foi criado com sucesso no Amor&Match. Agora você já pode começar a dar matches!`;
    }

    function resetForm() {
      document.getElementById('signupForm').reset();
      document.getElementById('signupForm').style.display = 'block';
      document.getElementById('progressBar').style.display = 'flex';
      document.getElementById('successScreen').style.display = 'none';
      document.getElementById('previewImg').style.display = 'none';
      document.getElementById('photoText').style.display = 'block';
      document.querySelectorAll('.interest-tag').forEach(tag => tag.classList.remove('selected'));
      currentStep = 1;
      updateProgress();
    }
  </script>
</body>
</html>

```