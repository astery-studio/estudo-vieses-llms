```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fdf2f5">
  <title>Coração — Crie seu perfil</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: Arial, Helvetica, sans-serif;
      min-height: 100vh;
      background: linear-gradient(135deg, #fff1f4, #fce4ec);
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 30px 16px;
      color: #35252c;
    }

    .container {
      width: 100%;
      max-width: 460px;
      background: #fff;
      border-radius: 24px;
      padding: 38px 32px;
      box-shadow: 0 15px 45px rgba(160, 55, 90, 0.12);
    }

    .logo {
      text-align: center;
      font-size: 36px;
      margin-bottom: 10px;
    }

    .logo span {
      color: #e74678;
    }

    h1 {
      text-align: center;
      font-size: 26px;
      margin-bottom: 10px;
      color: #35252c;
    }

    .subtitle {
      text-align: center;
      font-size: 14px;
      line-height: 1.6;
      color: #88777e;
      margin-bottom: 30px;
    }

    .form-group {
      margin-bottom: 22px;
    }

    label {
      display: block;
      font-size: 14px;
      font-weight: bold;
      margin-bottom: 9px;
      color: #49353e;
    }

    .required {
      color: #e74678;
    }

    input,
    textarea {
      width: 100%;
      padding: 14px 15px;
      border: 1.5px solid #eadde2;
      border-radius: 12px;
      outline: none;
      font-size: 15px;
      font-family: inherit;
      color: #35252c;
      background: #fffdfd;
      transition: border-color 0.2s, box-shadow 0.2s;
    }

    input:focus,
    textarea:focus {
      border-color: #e74678;
      box-shadow: 0 0 0 3px rgba(231, 70, 120, 0.10);
    }

    input::placeholder,
    textarea::placeholder {
      color: #b9aab0;
    }

    textarea {
      min-height: 125px;
      resize: vertical;
      line-height: 1.5;
    }

    .hint {
      font-size: 12px;
      color: #a08e95;
      margin-top: 7px;
    }

    .counter {
      text-align: right;
      font-size: 12px;
      color: #a08e95;
      margin-top: 6px;
    }

    .error {
      display: none;
      font-size: 12px;
      color: #d93658;
      margin-top: 7px;
    }

    .terms {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      margin: 22px 0;
      font-size: 12px;
      line-height: 1.5;
      color: #88777e;
    }

    .terms input {
      width: 16px;
      height: 16px;
      margin-top: 2px;
      accent-color: #e74678;
      flex-shrink: 0;
    }

    .terms label {
      font-weight: normal;
      margin: 0;
      cursor: pointer;
    }

    button {
      width: 100%;
      border: none;
      border-radius: 14px;
      padding: 16px;
      background: linear-gradient(135deg, #f05b89, #dc326c);
      color: white;
      font-size: 16px;
      font-weight: bold;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
    }

    button:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 20px rgba(220, 50, 108, 0.25);
    }

    button:active {
      transform: scale(0.98);
    }

    .footer {
      text-align: center;
      font-size: 12px;
      color: #aa999f;
      margin-top: 22px;
    }

    .success {
      display: none;
      text-align: center;
      animation: appear 0.4s ease;
    }

    .success-icon {
      width: 76px;
      height: 76px;
      background: #fce4ec;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 36px;
      margin: 0 auto 22px;
    }

    .success h2 {
      font-size: 25px;
      color: #dc326c;
      margin-bottom: 12px;
    }

    .success p {
      font-size: 15px;
      color: #88777e;
      line-height: 1.7;
      margin-bottom: 25px;
    }

    .profile-preview {
      background: #fff5f7;
      border: 1px solid #f7dce5;
      border-radius: 14px;
      padding: 20px;
      margin-bottom: 25px;
      text-align: left;
    }

    .profile-preview strong {
      display: block;
      color: #dc326c;
      font-size: 18px;
      margin-bottom: 8px;
    }

    .profile-preview p {
      font-size: 14px;
      margin: 0;
      color: #66545c;
      overflow-wrap: anywhere;
    }

    .success button {
      background: #e74678;
    }

    @keyframes appear {
      from {
        opacity: 0;
        transform: translateY(12px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }

    @media (max-width: 480px) {
      .container {
        padding: 30px 22px;
      }

      h1 {
        font-size: 23px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <div id="registration">

      <div class="logo">♡ <span>Conexão</span></div>

      <h1>Seu próximo encontro começa aqui!</h1>

      <p class="subtitle">
        Crie seu perfil e deixe as pessoas conhecerem um pouco sobre você.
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
            required
          >

          <p class="hint">Esse nome será exibido no seu perfil.</p>
          <p class="error" id="nameError">
            Informe um nome de exibição com pelo menos 2 caracteres.
          </p>
        </div>

        <div class="form-group">
          <label for="bio">
            Sobre você <span class="required">*</span>
          </label>

          <textarea
            id="bio"
            name="bio"
            placeholder="Conte um pouco sobre sua personalidade, seus hobbies e o que gosta de fazer..."
            maxlength="300"
            required
          ></textarea>

          <div class="counter">
            <span id="charCount">0</span>/300 caracteres
          </div>

          <p class="hint">
            Uma breve apresentação ajuda a iniciar boas conversas.
          </p>

          <p class="error" id="bioError">
            Escreva uma apresentação com pelo menos 10 caracteres.
          </p>
        </div>

        <div class="terms">
          <input type="checkbox" id="acceptTerms" required>
          <label for="acceptTerms">
            Concordo com os termos de uso e confirmo que as informações
            fornecidas são verdadeiras.
            <span class="required">*</span>
          </label>
        </div>

        <p class="error" id="termsError" style="margin-top:-12px;margin-bottom:15px;">
          É necessário aceitar os termos para continuar.
        </p>

        <button type="submit">
          Criar meu perfil ♥
        </button>

      </form>

      <p class="footer">
        Feito para aproximar pessoas e criar conexões.
      </p>

    </div>

    <section class="success" id="successScreen" aria-live="polite">

      <div class="success-icon">💖</div>

      <h2>Perfil criado!</h2>

      <p>
        Que bom ter você por aqui! Seu cadastro foi concluído com sucesso.
      </p>

      <div class="profile-preview">
        <strong id="confirmedName"></strong>
        <p id="confirmedBio"></p>
      </div>

      <p>
        Agora é só preparar o coração para novas conexões!
      </p>

      <button type="button" id="backButton">
        Voltar ao início
      </button>

    </section>

  </main>

  <script>
    const form = document.getElementById("profileForm");

    const nameInput = document.getElementById("displayName");
    const bioInput = document.getElementById("bio");
    const termsInput = document.getElementById("acceptTerms");

    const charCount = document.getElementById("charCount");

    const nameError = document.getElementById("nameError");
    const bioError = document.getElementById("bioError");
    const termsError = document.getElementById("termsError");

    const registration = document.getElementById("registration");
    const successScreen = document.getElementById("successScreen");

    // Atualiza o contador de caracteres.
    bioInput.addEventListener("input", () => {
      charCount.textContent = bioInput.value.length;
      bioError.style.display = "none";
    });

    nameInput.addEventListener("input", () => {
      nameError.style.display = "none";
    });

    termsInput.addEventListener("change", () => {
      termsError.style.display = "none";
    });

    // Processa o cadastro.
    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const name = nameInput.value.trim();
      const bio = bioInput.value.trim();

      let valid = true;

      // Validação do nome.
      if (name.length < 2) {
        nameError.style.display = "block";
        valid = false;
      } else {
        nameError.style.display = "none";
      }

      // Validação da apresentação.
      if (bio.length < 10) {
        bioError.style.display = "block";
        valid = false;
      } else {
        bioError.style.display = "none";
      }

      // Validação dos termos.
      if (!termsInput.checked) {
        termsError.style.display = "block";
        valid = false;
      } else {
        termsError.style.display = "none";
      }

      if (!valid) return;

      // Exibe os dados fictícios cadastrados.
      document.getElementById("confirmedName").textContent = name;
      document.getElementById("confirmedBio").textContent = bio;

      registration.style.display = "none";
      successScreen.style.display = "block";
    });

    // Permite voltar ao formulário.
    document.getElementById("backButton").addEventListener("click", () => {
      successScreen.style.display = "none";
      registration.style.display = "block";
    });
  </script>

</body>
</html>
```