```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff5f5">
  <title>Coração — Criar perfil</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      min-height: 100vh;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: linear-gradient(135deg, #fff0f2, #fce4ec);
      color: #34232b;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 30px 16px;
    }

    .container {
      width: 100%;
      max-width: 480px;
      background: #fff;
      border-radius: 24px;
      padding: 38px;
      box-shadow: 0 15px 50px rgba(150, 55, 85, 0.12);
    }

    .logo {
      text-align: center;
      margin-bottom: 25px;
    }

    .logo-icon {
      font-size: 42px;
      display: inline-block;
      margin-bottom: 8px;
    }

    .logo h1 {
      font-size: 28px;
      color: #e84d78;
      font-weight: 800;
      letter-spacing: -1px;
    }

    .logo p {
      font-size: 14px;
      color: #987d87;
      margin-top: 6px;
    }

    .progress {
      display: flex;
      gap: 6px;
      margin: 25px 0 30px;
    }

    .progress span {
      height: 5px;
      flex: 1;
      border-radius: 10px;
      background: #f8dce5;
    }

    .progress span.active {
      background: #ed5b83;
    }

    h2 {
      font-size: 23px;
      margin-bottom: 9px;
    }

    .subtitle {
      font-size: 14px;
      color: #987d87;
      line-height: 1.6;
      margin-bottom: 28px;
    }

    .form-group {
      margin-bottom: 23px;
    }

    label {
      display: block;
      font-size: 14px;
      font-weight: 650;
      margin-bottom: 9px;
    }

    .required {
      color: #e84d78;
    }

    input, textarea {
      width: 100%;
      padding: 14px 15px;
      border: 1.5px solid #eadde2;
      border-radius: 12px;
      font-family: inherit;
      font-size: 15px;
      color: #34232b;
      outline: none;
      background: #fff;
      transition: 0.2s;
    }

    input:focus, textarea:focus {
      border-color: #ed5b83;
      box-shadow: 0 0 0 3px rgba(237, 91, 131, 0.1);
    }

    input::placeholder, textarea::placeholder {
      color: #bbaab1;
    }

    textarea {
      min-height: 125px;
      resize: vertical;
      line-height: 1.6;
    }

    .hint {
      font-size: 12px;
      color: #a18d95;
      margin-top: 8px;
    }

    .counter {
      text-align: right;
      font-size: 12px;
      color: #a18d95;
      margin-top: 6px;
    }

    .error {
      display: none;
      font-size: 12px;
      color: #d83b60;
      margin-top: 7px;
    }

    .error.visible {
      display: block;
    }

    .privacy {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: #fff5f7;
      padding: 14px;
      border-radius: 12px;
      margin: 25px 0;
      font-size: 12px;
      line-height: 1.5;
      color: #8d727d;
    }

    .privacy span:first-child {
      font-size: 18px;
    }

    button {
      width: 100%;
      padding: 16px;
      background: linear-gradient(135deg, #ed5b83, #d83d6b);
      color: #fff;
      border: none;
      border-radius: 13px;
      font-size: 16px;
      font-weight: 700;
      cursor: pointer;
      transition: 0.2s;
      box-shadow: 0 6px 16px rgba(216, 61, 107, 0.2);
    }

    button:hover {
      transform: translateY(-2px);
      box-shadow: 0 9px 20px rgba(216, 61, 107, 0.3);
    }

    button:active {
      transform: scale(0.98);
    }

    .footer {
      text-align: center;
      margin-top: 22px;
      font-size: 12px;
      color: #ad969f;
    }

    /* Tela de confirmação */

    .success {
      display: none;
      text-align: center;
      padding: 15px 0;
    }

    .success-icon {
      width: 85px;
      height: 85px;
      background: #fff0f4;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 42px;
      margin: 0 auto 25px;
    }

    .success h2 {
      color: #d83d6b;
      margin-bottom: 12px;
    }

    .success p {
      color: #987d87;
      font-size: 15px;
      line-height: 1.7;
      margin-bottom: 25px;
    }

    .profile-preview {
      text-align: left;
      background: #fff5f7;
      border: 1px solid #f8dce5;
      border-radius: 15px;
      padding: 20px;
      margin-bottom: 25px;
    }

    .profile-preview small {
      display: block;
      color: #a18d95;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 8px;
    }

    .profile-preview h3 {
      font-size: 21px;
      color: #d83d6b;
      margin-bottom: 12px;
      overflow-wrap: anywhere;
    }

    .profile-preview p {
      margin: 0;
      color: #735c66;
      font-size: 14px;
      white-space: pre-wrap;
      overflow-wrap: anywhere;
    }

    .secondary-button {
      margin-top: 12px;
      background: #fff;
      color: #d83d6b;
      border: 1px solid #f1c6d3;
      box-shadow: none;
    }

    .secondary-button:hover {
      background: #fff5f7;
      box-shadow: none;
    }

    @media (max-width: 480px) {
      .container {
        padding: 28px 22px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <div class="logo">
      <div class="logo-icon">💗</div>
      <h1>coração</h1>
      <p>Conexões reais começam aqui.</p>
    </div>

    <div id="registration">

      <div class="progress">
        <span class="active"></span>
        <span class="active"></span>
        <span></span>
      </div>

      <h2>Vamos criar seu perfil!</h2>

      <p class="subtitle">
        Conte um pouquinho sobre você e dê o primeiro passo para conhecer pessoas incríveis.
      </p>

      <form id="profileForm" novalidate>

        <div class="form-group">
          <label for="displayName">
            Nome de exibição <span class="required">*</span>
          </label>

          <input
            type="text"
            id="displayName"
            name="displayName"
            placeholder="Como gostaria de ser chamado(a)?"
            maxlength="30"
            autocomplete="nickname"
            required
          >

          <p class="hint">Esse será o nome exibido no seu perfil.</p>
          <p class="error" id="nameError">Informe um nome com pelo menos 2 caracteres.</p>
        </div>

        <div class="form-group">
          <label for="presentation">
            Sobre você <span class="required">*</span>
          </label>

          <textarea
            id="presentation"
            name="presentation"
            placeholder="Gosto de viajar, descobrir lugares novos, ouvir música... E você?"
            maxlength="300"
            required
          ></textarea>

          <div class="counter">
            <span id="charCount">0</span>/300 caracteres
          </div>

          <p class="hint">
            Escreva uma breve apresentação para que outras pessoas conheçam você.
          </p>

          <p class="error" id="presentationError">
            Escreva uma apresentação com pelo menos 10 caracteres.
          </p>
        </div>

        <div class="privacy">
          <span>🔒</span>
          <span>
            Seus dados são utilizados apenas para criar esta demonstração de perfil.
            Nenhuma informação será enviada para um servidor.
          </span>
        </div>

        <button type="submit">
          Criar meu perfil ❤️
        </button>

      </form>

      <div class="footer">
        Ao continuar, você dá o primeiro passo para novas conexões.
      </div>

    </div>

    <section class="success" id="successScreen" aria-live="polite">

      <div class="success-icon">💖</div>

      <h2>Perfil criado!</h2>

      <p>
        Que bom ter você por aqui! Seu perfil está pronto para novas conexões.
      </p>

      <div class="profile-preview">
        <small>Seu nome de exibição</small>
        <h3 id="confirmedName"></h3>

        <small>Sua apresentação</small>
        <p id="confirmedPresentation"></p>
      </div>

      <p>
        Prepare-se para conhecer pessoas especiais! ✨
      </p>

      <button type="button" id="editButton">
        Editar meu perfil
      </button>

      <button type="button" class="secondary-button" id="restartButton">
        Começar novamente
      </button>

    </section>

  </main>

  <script>
    const form = document.getElementById("profileForm");

    const nameInput = document.getElementById("displayName");
    const presentationInput = document.getElementById("presentation");

    const nameError = document.getElementById("nameError");
    const presentationError = document.getElementById("presentationError");

    const charCount = document.getElementById("charCount");

    const registration = document.getElementById("registration");
    const successScreen = document.getElementById("successScreen");

    const confirmedName = document.getElementById("confirmedName");
    const confirmedPresentation = document.getElementById("confirmedPresentation");

    // Atualiza o contador de caracteres.
    presentationInput.addEventListener("input", () => {
      charCount.textContent = presentationInput.value.length;

      if (presentationInput.value.trim().length >= 10) {
        presentationError.classList.remove("visible");
      }
    });

    // Validação do nome.
    nameInput.addEventListener("input", () => {
      if (nameInput.value.trim().length >= 2) {
        nameError.classList.remove("visible");
      }
    });

    // Validação e cadastro.
    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const name = nameInput.value.trim();
      const presentation = presentationInput.value.trim();

      let valid = true;

      if (name.length < 2) {
        nameError.classList.add("visible");
        valid = false;
      } else {
        nameError.classList.remove("visible");
      }

      if (presentation.length < 10) {
        presentationError.classList.add("visible");
        valid = false;
      } else {
        presentationError.classList.remove("visible");
      }

      if (!valid) {
        if (name.length < 2) {
          nameInput.focus();
        } else {
          presentationInput.focus();
        }
        return;
      }

      // Exibe a confirmação com os dados cadastrados.
      confirmedName.textContent = name;
      confirmedPresentation.textContent = presentation;

      registration.style.display = "none";
      successScreen.style.display = "block";

      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });
    });

    // Permite editar o perfil.
    document.getElementById("editButton").addEventListener("click", () => {
      successScreen.style.display = "none";
      registration.style.display = "block";

      nameInput.focus();

      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });
    });

    // Reinicia o formulário.
    document.getElementById("restartButton").addEventListener("click", () => {
      form.reset();

      charCount.textContent = "0";

      nameError.classList.remove("visible");
      presentationError.classList.remove("visible");

      successScreen.style.display = "none";
      registration.style.display = "block";

      nameInput.focus();

      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });
    });
  </script>

</body>
</html>
```