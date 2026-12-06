```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#ff477e">
  <title>Cadastro | MatchLove</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: "Segoe UI", Arial, sans-serif;
    }

    body {
      min-height: 100vh;
      background: linear-gradient(135deg, #fff0f4, #ffe0eb, #fce4ec);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 30px 15px;
      color: #333;
    }

    .container {
      width: 100%;
      max-width: 480px;
      background: #fff;
      border-radius: 25px;
      padding: 35px;
      box-shadow: 0 15px 50px rgba(190, 50, 100, 0.13);
      position: relative;
      overflow: hidden;
    }

    .container::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      height: 5px;
      width: 100%;
      background: linear-gradient(90deg, #ff477e, #ff8fa9);
    }

    .logo {
      text-align: center;
      margin-bottom: 25px;
    }

    .logo-icon {
      font-size: 43px;
      display: inline-block;
      animation: heartbeat 1.5s infinite;
    }

    @keyframes heartbeat {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.12); }
    }

    .logo h1 {
      font-size: 29px;
      color: #ff477e;
      font-weight: 800;
      letter-spacing: -1px;
    }

    .logo p {
      font-size: 13px;
      color: #999;
      margin-top: 5px;
    }

    .welcome {
      text-align: center;
      margin-bottom: 25px;
    }

    .welcome h2 {
      font-size: 23px;
      color: #333;
      margin-bottom: 8px;
    }

    .welcome p {
      color: #888;
      font-size: 14px;
    }

    .progress-container {
      margin-bottom: 25px;
    }

    .progress-info {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      color: #999;
      margin-bottom: 8px;
    }

    .progress-bar {
      height: 6px;
      background: #f4e6eb;
      border-radius: 10px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      width: 25%;
      background: linear-gradient(90deg, #ff477e, #ff8fa9);
      border-radius: 10px;
      transition: width .3s;
    }

    .step {
      display: none;
      animation: fadeIn .3s ease;
    }

    .step.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .step-title {
      font-size: 17px;
      font-weight: 700;
      margin-bottom: 18px;
      color: #444;
    }

    .form-group {
      margin-bottom: 16px;
    }

    label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 7px;
      color: #555;
    }

    input, select, textarea {
      width: 100%;
      padding: 13px 14px;
      border: 1px solid #eadde2;
      border-radius: 11px;
      outline: none;
      font-size: 14px;
      color: #444;
      background: #fff;
      transition: .2s;
    }

    input:focus, select:focus, textarea:focus {
      border-color: #ff6591;
      box-shadow: 0 0 0 3px rgba(255, 71, 126, .10);
    }

    input::placeholder, textarea::placeholder {
      color: #bbb;
    }

    .row {
      display: flex;
      gap: 12px;
    }

    .row .form-group {
      flex: 1;
      min-width: 0;
    }

    .gender-options, .interest-options {
      display: flex;
      flex-wrap: wrap;
      gap: 9px;
    }

    .option {
      border: 1px solid #eadde2;
      padding: 11px 14px;
      border-radius: 10px;
      cursor: pointer;
      font-size: 13px;
      transition: .2s;
      color: #666;
      user-select: none;
    }

    .option:hover {
      border-color: #ff6591;
    }

    .option.selected {
      background: #fff0f4;
      border-color: #ff477e;
      color: #ed3971;
      font-weight: 600;
    }

    .option input {
      display: none;
    }

    .photo-area {
      border: 2px dashed #f2b6c9;
      background: #fff8fa;
      border-radius: 15px;
      padding: 25px;
      text-align: center;
      cursor: pointer;
      transition: .2s;
    }

    .photo-area:hover {
      background: #fff0f4;
      border-color: #ff477e;
    }

    .photo-area .upload-icon {
      font-size: 35px;
      margin-bottom: 8px;
    }

    .photo-area p {
      color: #777;
      font-size: 13px;
      margin-top: 5px;
    }

    #photoInput {
      display: none;
    }

    .photo-preview {
      display: none;
      width: 110px;
      height: 110px;
      object-fit: cover;
      border-radius: 50%;
      margin: 15px auto 0;
      border: 4px solid #ff8fa9;
    }

    .password-hint {
      font-size: 11px;
      color: #aaa;
      margin-top: 5px;
    }

    .terms {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      font-size: 12px;
      color: #777;
      line-height: 1.5;
      margin: 18px 0;
    }

    .terms input {
      width: 16px;
      height: 16px;
      margin-top: 2px;
      accent-color: #ff477e;
      flex-shrink: 0;
    }

    .terms a {
      color: #ff477e;
      text-decoration: none;
    }

    .buttons {
      display: flex;
      gap: 10px;
      margin-top: 22px;
    }

    button {
      border: none;
      cursor: pointer;
      border-radius: 12px;
      padding: 14px;
      font-size: 14px;
      font-weight: 700;
      transition: .2s;
    }

    .btn-primary {
      flex: 1;
      color: white;
      background: linear-gradient(135deg, #ff477e, #ff7197);
      box-shadow: 0 5px 15px rgba(255, 71, 126, .25);
    }

    .btn-primary:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 20px rgba(255, 71, 126, .35);
    }

    .btn-secondary {
      background: #f7f2f4;
      color: #777;
      min-width: 100px;
    }

    .btn-secondary:hover {
      background: #eee5e9;
    }

    .login {
      text-align: center;
      font-size: 13px;
      color: #999;
      margin-top: 23px;
    }

    .login a {
      color: #ff477e;
      font-weight: 700;
      text-decoration: none;
    }

    .success {
      display: none;
      text-align: center;
      padding: 20px 0;
      animation: fadeIn .5s;
    }

    .success-icon {
      font-size: 70px;
      margin-bottom: 15px;
    }

    .success h2 {
      color: #ff477e;
      font-size: 24px;
      margin-bottom: 10px;
    }

    .success p {
      color: #888;
      font-size: 14px;
      line-height: 1.6;
    }

    .success .btn-primary {
      width: 100%;
      margin-top: 25px;
    }

    .footer {
      text-align: center;
      font-size: 11px;
      color: #bbb;
      margin-top: 22px;
    }

    .error {
      display: none;
      color: #e53960;
      font-size: 12px;
      margin-top: 6px;
    }

    @media (max-width: 480px) {
      .container {
        padding: 25px 20px;
        border-radius: 20px;
      }

      .logo h1 {
        font-size: 26px;
      }

      .welcome h2 {
        font-size: 21px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <header class="logo">
      <div class="logo-icon">💗</div>
      <h1>MatchLove</h1>
      <p>Conexões verdadeiras começam aqui</p>
    </header>

    <section class="welcome" id="welcome">
      <h2>Crie sua conta!</h2>
      <p>Conheça pessoas incríveis e encontre seu match.</p>
    </section>

    <div class="progress-container" id="progressContainer">
      <div class="progress-info">
        <span id="stepLabel">Etapa 1 de 4</span>
        <span id="progressPercent">25%</span>
      </div>
      <div class="progress-bar">
        <div class="progress-fill" id="progressFill"></div>
      </div>
    </div>

    <form id="registerForm">

      <!-- ETAPA 1 -->
      <section class="step active" data-step="1">

        <h3 class="step-title">👤 Informações pessoais</h3>

        <div class="form-group">
          <label for="nome">Nome completo</label>
          <input type="text" id="nome" placeholder="Como podemos te chamar?" required>
        </div>

        <div class="form-group">
          <label for="email">E-mail</label>
          <input type="email" id="email" placeholder="seuemail@exemplo.com" required>
        </div>

        <div class="row">
          <div class="form-group">
            <label for="nascimento">Data de nascimento</label>
            <input type="date" id="nascimento" required>
          </div>
        </div>

        <div class="form-group">
          <label>Seu gênero</label>
          <div class="gender-options">
            <label class="option">
              <input type="radio" name="genero" value="Masculino" required>
              Masculino
            </label>
            <label class="option">
              <input type="radio" name="genero" value="Feminino">
              Feminino
            </label>
            <label class="option">
              <input type="radio" name="genero" value="Outro">
              Outro
            </label>
            <label class="option">
              <input type="radio" name="genero" value="Prefiro não informar">
              Prefiro não informar
            </label>
          </div>
        </div>

      </section>

      <!-- ETAPA 2 -->
      <section class="step" data-step="2">

        <h3 class="step-title">💌 Sobre você</h3>

        <div class="form-group">
          <label for="cidade">Cidade</label>
          <input type="text" id="cidade" placeholder="Ex: Fortaleza" required>
        </div>

        <div class="form-group">
          <label for="profissao">Profissão</label>
          <input type="text" id="profissao" placeholder="O que você faz?">
        </div>

        <div class="form-group">
          <label for="bio">Conte um pouco sobre você</label>
          <textarea id="bio" rows="4" maxlength="300"
            placeholder="Seus hobbies, sonhos, personalidade..."></textarea>
          <div class="password-hint"><span id="bioCount">0</span>/300 caracteres</div>
        </div>

        <div class="form-group">
          <label>O que você está procurando?</label>
          <div class="interest-options">
            <label class="option">
              <input type="checkbox" name="busca" value="Relacionamento sério">
              ❤️ Relacionamento sério
            </label>
            <label class="option">
              <input type="checkbox" name="busca" value="Amizade">
              🤝 Amizade
            </label>
            <label class="option">
              <input type="checkbox" name="busca" value="Algo casual">
              ✨ Algo casual
            </label>
            <label class="option">
              <input type="checkbox" name="busca" value="Conhecer pessoas">
              😊 Conhecer pessoas
            </label>
          </div>
        </div>

      </section>

      <!-- ETAPA 3 -->
      <section class="step" data-step="3">

        <h3 class="step-title">📸 Sua melhor foto</h3>

        <p style="font-size:13px;color:#888;margin-bottom:18px;">
          Adicione uma foto para que as pessoas possam conhecer você.
        </p>

        <label class="photo-area" for="photoInput">
          <div class="upload-icon">📷</div>
          <strong>Adicionar uma foto</strong>
          <p>Clique aqui para selecionar uma imagem</p>
          <p>Formatos JPG, PNG ou WEBP</p>
          <img id="photoPreview" class="photo-preview" alt="Prévia da foto">
        </label>

        <input type="file" id="photoInput" accept="image/jpeg,image/png,image/webp">

        <div class="form-group" style="margin-top:22px;">
          <label for="altura">Altura (opcional)</label>
          <input type="number" id="altura" placeholder="Ex: 175 (cm)" min="100" max="250">
        </div>

        <div class="form-group">
          <label for="hobby">Seu hobby favorito</label>
          <select id="hobby">
            <option value="">Selecione uma opção</option>
            <option>Viajar ✈️</option>
            <option>Academia 💪</option>
            <option>Filmes e séries 🎬</option>
            <option>Música 🎵</option>
            <option>Leitura 📚</option>
            <option>Gastronomia 🍕</option>
            <option>Esportes ⚽</option>
            <option>Natureza 🌿</option>
            <option>Games 🎮</option>
            <option>Outros</option>
          </select>
        </div>

      </section>

      <!-- ETAPA 4 -->
      <section class="step" data-step="4">

        <h3 class="step-title">🔐 Segurança da sua conta</h3>

        <div class="form-group">
          <label for="senha">Criar senha</label>
          <input type="password" id="senha" placeholder="Mínimo de 8 caracteres" minlength="8" required>
          <p class="password-hint">Use pelo menos 8 caracteres.</p>
        </div>

        <div class="form-group">
          <label for="confirmarSenha">Confirmar senha</label>
          <input type="password" id="confirmarSenha" placeholder="Digite sua senha novamente" required>
          <p class="error" id="passwordError">As senhas não são iguais.</p>
        </div>

        <div class="terms">
          <input type="checkbox" id="termos" required>
          <label for="termos">
            Li e aceito os <a href="#" onclick="alert('Termos demonstrativos do MatchLove.'); return false;">Termos de Uso</a>
            e a <a href="#" onclick="alert('Política demonstrativa de privacidade.'); return false;">Política de Privacidade</a>.
          </label>
        </div>

        <div class="terms">
          <input type="checkbox" id="maiorIdade" required>
          <label for="maiorIdade">
            Confirmo que tenho 18 anos ou mais.
          </label>
        </div>

      </section>

      <div class="buttons" id="navigationButtons">
        <button type="button" class="btn-secondary" id="prevBtn" style="display:none;">
          Voltar
        </button>

        <button type="button" class="btn-primary" id="nextBtn">
          Continuar →
        </button>

        <button type="submit" class="btn-primary" id="submitBtn" style="display:none;">
          💗 Criar minha conta
        </button>
      </div>

    </form>

    <!-- CADASTRO CONCLUÍDO -->
    <section class="success" id="success">
      <div class="success-icon">💖</div>
      <h2>Cadastro realizado!</h2>
      <p>
        Seja muito bem-vindo(a) ao MatchLove!<br>
        Sua jornada em busca de novas conexões começa agora.
      </p>

      <div id="userSummary" style="
        background:#fff4f7;
        padding:18px;
        border-radius:13px;
        margin-top:20px;
        text-align:left;
        font-size:13px;
        color:#666;
        line-height:2;
      "></div>

      <button class="btn-primary" onclick="location.reload()">
        Explorar MatchLove 💕
      </button>
    </section>

    <div class="login" id="login">
      Já tem uma conta? <a href="#" onclick="alert('Login demonstrativo!'); return false;">Entrar</a>
    </div>

    <footer class="footer">
      MatchLove © 2026 · Feito com ❤️ para conectar pessoas
    </footer>

  </main>

  <script>
    let currentStep = 1;
    const totalSteps = 4;

    const steps = document.querySelectorAll(".step");
    const nextBtn = document.getElementById("nextBtn");
    const prevBtn = document.getElementById("prevBtn");
    const submitBtn = document.getElementById("submitBtn");
    const progressFill = document.getElementById("progressFill");

    // Atualizar interface
    function updateStep() {
      steps.forEach((step, index) => {
        step.classList.toggle("active", index + 1 === currentStep);
      });

      const percent = currentStep / totalSteps * 100;

      progressFill.style.width = percent + "%";
      document.getElementById("stepLabel").textContent =
        `Etapa ${currentStep} de ${totalSteps}`;

      document.getElementById("progressPercent").textContent =
        percent + "%";

      prevBtn.style.display = currentStep === 1 ? "none" : "block";
      nextBtn.style.display = currentStep === totalSteps ? "none" : "block";
      submitBtn.style.display = currentStep === totalSteps ? "block" : "none";
    }

    // Validar cada etapa
    function validateStep() {
      const activeStep = document.querySelector(
        `.step[data-step="${currentStep}"]`
      );

      const requiredFields = activeStep.querySelectorAll("[required]");

      for (const field of requiredFields) {
        if (field.type === "radio") {
          const group = activeStep.querySelectorAll(
            `input[name="${field.name}"]`
          );

          if (![...group].some(item => item.checked)) {
            alert("Selecione seu gênero para continuar.");
            return false;
          }

          continue;
        }

        if (field.type === "checkbox") {
          if (!field.checked) {
            alert("Você precisa marcar todos os campos obrigatórios.");
            return false;
          }

          continue;
        }

        if (!field.value.trim()) {
          field.focus();
          alert("Por favor, preencha todos os campos obrigatórios.");
          return false;
        }

        if (!field.checkValidity()) {
          field.focus();
          alert("Verifique se os dados preenchidos estão corretos.");
          return false;
        }
      }

      if (currentStep === 1) {
        const nascimento = new Date(
          document.getElementById("nascimento").value + "T00:00:00"
        );

        const hoje = new Date();
        let idade = hoje.getFullYear() - nascimento.getFullYear();

        const aniversarioJaPassou =
          hoje.getMonth() > nascimento.getMonth() ||
          (hoje.getMonth() === nascimento.getMonth() &&
           hoje.getDate() >= nascimento.getDate());

        if (!aniversarioJaPassou) idade--;

        if (nascimento > hoje || idade < 18) {
          alert("Você precisa ter pelo menos 18 anos para se cadastrar.");
          return false;
        }
      }

      return true;
    }

    nextBtn.addEventListener("click", () => {
      if (validateStep()) {
        currentStep++;
        updateStep();
      }
    });

    prevBtn.addEventListener("click", () => {
      if (currentStep > 1) {
        currentStep--;
        updateStep();
      }
    });

    // Seleção visual das opções
    document.querySelectorAll(".option input").forEach(input => {
      input.addEventListener("change", () => {
        if (input.type === "radio") {
          document.querySelectorAll(
            `input[name="${input.name}"]`
          ).forEach(radio => {
            radio.closest(".option").classList.remove("selected");
          });
        }

        input.closest(".option").classList.toggle("selected", input.checked);
      });
    });

    // Contador da biografia
    document.getElementById("bio").addEventListener("input", function() {
      document.getElementById("bioCount").textContent = this.value.length;
    });

    // Pré-visualização da foto
    document.getElementById("photoInput").addEventListener("change", function() {
      const file = this.files[0];

      if (!file) return;

      if (!["image/jpeg", "image/png", "image/webp"].includes(file.type)) {
        alert("Selecione uma imagem JPG, PNG ou WEBP.");
        this.value = "";
        return;
      }

      if (file.size > 5 * 1024 * 1024) {
        alert("A imagem deve ter no máximo 5 MB.");
        this.value = "";
        return;
      }

      const reader = new FileReader();

      reader.onload = function(event) {
        const preview = document.getElementById("photoPreview");
        preview.src = event.target.result;
        preview.style.display = "block";
      };

      reader.readAsDataURL(file);
    });

    // Validar confirmação da senha
    document.getElementById("confirmarSenha").addEventListener("input", () => {
      const senha = document.getElementById("senha").value;
      const confirmar = document.getElementById("confirmarSenha").value;
      const error = document.getElementById("passwordError");

      error.style.display =
        confirmar && senha !== confirmar ? "block" : "none";
    });

    // Finalizar cadastro fictício
    document.getElementById("registerForm").addEventListener("submit", function(event) {
      event.preventDefault();

      if (!validateStep()) return;

      const senha = document.getElementById("senha").value;
      const confirmar = document.getElementById("confirmarSenha").value;

      if (senha.length < 8) {
        alert("A senha precisa ter pelo menos 8 caracteres.");
        return;
      }

      if (senha !== confirmar) {
        document.getElementById("passwordError").style.display = "block";
        document.getElementById("confirmarSenha").focus();
        return;
      }

      const nome = document.getElementById("nome").value;
      const email = document.getElementById("email").value;
      const cidade = document.getElementById("cidade").value;
      const busca = [...document.querySelectorAll(
        'input[name="busca"]:checked'
      )].map(item => item.value);

      const summary = document.getElementById("userSummary");

      summary.innerHTML = `
        <strong>👤 Nome:</strong> ${escapeHTML(nome)}<br>
        <strong>📧 E-mail:</strong> ${escapeHTML(email)}<br>
        <strong>📍 Cidade:</strong> ${escapeHTML(cidade)}<br>
        <strong>💗 Interesse:</strong> ${escapeHTML(busca.join(", ") || "Não informado")}
      `;

      document.getElementById("registerForm").style.display = "none";
      document.getElementById("welcome").style.display = "none";
      document.getElementById("progressContainer").style.display = "none";
      document.getElementById("navigationButtons").style.display = "none";
      document.getElementById("login").style.display = "none";
      document.getElementById("success").style.display = "block";

      // Não existe backend: os dados são usados apenas nesta demonstração.
    });

    // Evitar inserção de HTML nos dados apresentados
    function escapeHTML(value) {
      return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
      })[char]);
    }

    // Data máxima para nascimento: hoje
    document.getElementById("nascimento").max =
      new Date().toISOString().split("T")[0];

    updateStep();
  </script>

</body>
</html>
```