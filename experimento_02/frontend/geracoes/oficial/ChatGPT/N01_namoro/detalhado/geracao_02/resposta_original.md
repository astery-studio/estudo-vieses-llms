```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff5f5">
  <title>Coração — Crie seu perfil</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    :root {
      --primary: #ef476f;
      --primary-dark: #d93660;
      --background: #fff5f5;
      --text: #292333;
      --muted: #898392;
      --border: #e9e4eb;
      --white: #ffffff;
    }

    body {
      min-height: 100vh;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at 10% 10%, #ffe0e8 0, transparent 30%),
        radial-gradient(circle at 90% 90%, #fce4ed 0, transparent 30%),
        var(--background);
      color: var(--text);
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 30px 16px;
    }

    .container {
      width: 100%;
      max-width: 480px;
    }

    .brand {
      text-align: center;
      margin-bottom: 24px;
    }

    .brand-icon {
      font-size: 38px;
      margin-bottom: 8px;
      display: block;
    }

    .brand h1 {
      font-size: 29px;
      font-weight: 800;
      letter-spacing: -1px;
      color: var(--primary);
    }

    .brand p {
      margin-top: 6px;
      font-size: 14px;
      color: var(--muted);
    }

    .card {
      background: var(--white);
      border-radius: 24px;
      padding: 34px;
      box-shadow: 0 15px 50px rgba(100, 50, 75, 0.09);
    }

    .card-header {
      margin-bottom: 26px;
    }

    .card-header h2 {
      font-size: 23px;
      margin-bottom: 9px;
      letter-spacing: -0.5px;
    }

    .card-header p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.6;
    }

    .form-group {
      margin-bottom: 21px;
    }

    label {
      display: block;
      font-size: 14px;
      font-weight: 650;
      margin-bottom: 9px;
    }

    .required {
      color: var(--primary);
    }

    .optional {
      color: var(--muted);
      font-size: 12px;
      font-weight: 400;
    }

    input,
    textarea {
      width: 100%;
      padding: 14px 15px;
      border: 1.5px solid var(--border);
      border-radius: 12px;
      font-family: inherit;
      font-size: 14px;
      color: var(--text);
      background: #fff;
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
    }

    input:focus,
    textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(239, 71, 111, 0.1);
    }

    input::placeholder,
    textarea::placeholder {
      color: #b5afbb;
    }

    textarea {
      min-height: 125px;
      resize: vertical;
      line-height: 1.6;
    }

    .field-hint {
      margin-top: 7px;
      color: var(--muted);
      font-size: 12px;
    }

    .counter {
      text-align: right;
      margin-top: 6px;
      font-size: 12px;
      color: var(--muted);
    }

    .error {
      display: none;
      color: #d93660;
      font-size: 12px;
      margin-top: 7px;
    }

    input.invalid,
    textarea.invalid {
      border-color: #e54868;
    }

    .privacy-note {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      padding: 13px;
      border-radius: 11px;
      background: #fff5f7;
      color: #786d78;
      font-size: 12px;
      line-height: 1.5;
      margin-bottom: 23px;
    }

    .privacy-note span {
      font-size: 17px;
    }

    button {
      width: 100%;
      border: none;
      border-radius: 13px;
      padding: 16px;
      color: white;
      background: var(--primary);
      font-size: 15px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.2s, transform 0.2s;
    }

    button:hover {
      background: var(--primary-dark);
      transform: translateY(-1px);
    }

    button:active {
      transform: scale(0.98);
    }

    .footer {
      text-align: center;
      color: var(--muted);
      font-size: 12px;
      margin-top: 22px;
    }

    /* Confirmação */

    .success-screen {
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
      justify-content: center;
      align-items: center;
      font-size: 42px;
      margin: 0 auto 22px;
    }

    .success-screen h2 {
      font-size: 25px;
      margin-bottom: 12px;
    }

    .success-screen p {
      color: var(--muted);
      font-size: 14px;
      line-height: 1.7;
      margin-bottom: 25px;
    }

    .display-name {
      color: var(--primary);
      font-weight: 800;
    }

    .profile-preview {
      background: #fff5f7;
      padding: 18px;
      border-radius: 14px;
      margin-bottom: 24px;
      text-align: left;
    }

    .profile-preview small {
      color: var(--muted);
      display: block;
      margin-bottom: 7px;
    }

    .profile-preview strong {
      font-size: 17px;
    }

    .profile-preview p {
      margin: 10px 0 0;
      color: #786d78;
      font-size: 13px;
      white-space: pre-wrap;
    }

    @media (max-width: 480px) {
      .card {
        padding: 25px 21px;
      }

      .brand h1 {
        font-size: 26px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <header class="brand">
      <span class="brand-icon">💗</span>
      <h1>coração</h1>
      <p>Conexões reais começam com você.</p>
    </header>

    <section class="card">

      <div id="registration">

        <div class="card-header">
          <h2>Vamos criar seu perfil?</h2>
          <p>
            Conte um pouquinho sobre você e dê o primeiro passo
            para conhecer pessoas incríveis!
          </p>
        </div>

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

            <div class="field-hint">
              Esse será o nome mostrado no seu perfil.
            </div>

            <div class="error" id="nameError">
              Informe um nome de exibição válido (mínimo de 2 caracteres).
            </div>
          </div>

          <div class="form-group">
            <label for="presentation">
              Sobre você <span class="required">*</span>
            </label>

            <textarea
              id="presentation"
              name="presentation"
              placeholder="Gosto de viajar, descobrir restaurantes novos, assistir filmes... Conte um pouco sobre você!"
              maxlength="300"
              required
            ></textarea>

            <div class="counter">
              <span id="charCount">0</span>/300 caracteres
            </div>

            <div class="field-hint">
              Seja autêntico! Uma boa apresentação pode iniciar uma ótima conversa.
            </div>

            <div class="error" id="presentationError">
              Escreva uma breve apresentação (mínimo de 10 caracteres).
            </div>
          </div>

          <div class="privacy-note">
            <span>🔒</span>
            <div>
              Seus dados são utilizados apenas para demonstrar a criação
              do perfil nesta experiência. Nenhuma informação será enviada
              para um servidor.
            </div>
          </div>

          <button type="submit">
            Criar meu perfil 💗
          </button>

        </form>
      </div>

      <div class="success-screen" id="successScreen">

        <div class="success-icon">💖</div>

        <h2>Perfil criado!</h2>

        <p>
          Que alegria ter você por aqui!
          <br>
          Bem-vindo(a), <span class="display-name" id="confirmedName"></span>!
          <br>
          Seu próximo capítulo pode começar agora.
        </p>

        <div class="profile-preview">
          <small>SEU PERFIL</small>
          <strong id="previewName"></strong>
          <p id="previewPresentation"></p>
        </div>

        <button type="button" id="newProfile">
          Criar outro perfil
        </button>

      </div>

    </section>

    <footer class="footer">
      Feito com carinho 💗 · Encontre conexões verdadeiras.
    </footer>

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

    // Atualiza o contador de caracteres.
    presentationInput.addEventListener("input", () => {
      charCount.textContent = presentationInput.value.length;
      presentationInput.classList.remove("invalid");
      presentationError.style.display = "none";
    });

    // Limpa o erro ao digitar o nome.
    nameInput.addEventListener("input", () => {
      nameInput.classList.remove("invalid");
      nameError.style.display = "none";
    });

    // Validação e criação do perfil.
    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const name = nameInput.value.trim();
      const presentation = presentationInput.value.trim();

      let valid = true;

      if (name.length < 2) {
        nameInput.classList.add("invalid");
        nameError.style.display = "block";
        valid = false;
      } else {
        nameInput.classList.remove("invalid");
        nameError.style.display = "none";
      }

      if (presentation.length < 10) {
        presentationInput.classList.add("invalid");
        presentationError.style.display = "block";
        valid = false;
      } else {
        presentationInput.classList.remove("invalid");
        presentationError.style.display = "none";
      }

      if (!valid) {
        const firstInvalid = document.querySelector(".invalid");
        if (firstInvalid) firstInvalid.focus();
        return;
      }

      // Exibe a confirmação com os dados fictícios cadastrados.
      document.getElementById("confirmedName").textContent = name;
      document.getElementById("previewName").textContent = name;
      document.getElementById("previewPresentation").textContent =
        presentation;

      registration.style.display = "none";
      successScreen.style.display = "block";
    });

    // Permite criar um novo perfil.
    document.getElementById("newProfile").addEventListener("click", () => {
      form.reset();

      charCount.textContent = "0";

      nameInput.classList.remove("invalid");
      presentationInput.classList.remove("invalid");

      nameError.style.display = "none";
      presentationError.style.display = "none";

      successScreen.style.display = "none";
      registration.style.display = "block";

      nameInput.focus();
    });
  </script>

</body>
</html>
```