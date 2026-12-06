```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#fff5f5">
  <title>Criar perfil | Conexão</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: linear-gradient(135deg, #fff0f3, #fce4ec);
      color: #34252d;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }

    .container {
      width: 100%;
      max-width: 460px;
      background: #ffffff;
      border-radius: 24px;
      padding: 36px;
      box-shadow: 0 15px 45px rgba(170, 60, 95, 0.12);
    }

    .logo {
      text-align: center;
      font-size: 42px;
      margin-bottom: 12px;
    }

    h1 {
      font-size: 27px;
      text-align: center;
      margin-bottom: 10px;
      color: #c73765;
    }

    .subtitle {
      text-align: center;
      color: #887780;
      font-size: 14px;
      line-height: 1.6;
      margin-bottom: 30px;
    }

    .form-group {
      margin-bottom: 22px;
    }

    label {
      display: block;
      font-weight: 600;
      font-size: 14px;
      margin-bottom: 9px;
    }

    .required {
      color: #d93669;
    }

    input,
    textarea {
      width: 100%;
      border: 1.5px solid #eadde2;
      border-radius: 12px;
      padding: 14px 15px;
      font-family: inherit;
      font-size: 15px;
      color: #34252d;
      background: #fffafb;
      outline: none;
      transition: 0.2s;
    }

    input:focus,
    textarea:focus {
      border-color: #d94c78;
      background: #ffffff;
      box-shadow: 0 0 0 3px rgba(217, 76, 120, 0.10);
    }

    input::placeholder,
    textarea::placeholder {
      color: #b5a6ad;
    }

    textarea {
      min-height: 125px;
      resize: vertical;
      line-height: 1.5;
    }

    .hint {
      font-size: 12px;
      color: #998891;
      margin-top: 7px;
    }

    .counter {
      text-align: right;
      font-size: 12px;
      color: #998891;
      margin-top: 5px;
    }

    .btn {
      width: 100%;
      border: none;
      border-radius: 12px;
      padding: 16px;
      background: linear-gradient(135deg, #ed527e, #c52c61);
      color: white;
      font-size: 16px;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
      box-shadow: 0 6px 16px rgba(197, 44, 97, 0.2);
    }

    .btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 9px 20px rgba(197, 44, 97, 0.3);
    }

    .btn:active {
      transform: scale(0.98);
    }

    .privacy {
      text-align: center;
      color: #a3949c;
      font-size: 11px;
      margin-top: 20px;
      line-height: 1.5;
    }

    .error {
      color: #d93669;
      font-size: 12px;
      margin-top: 6px;
      display: none;
    }

    .success {
      display: none;
      text-align: center;
      animation: aparecer 0.4s ease;
    }

    .success-icon {
      font-size: 58px;
      margin-bottom: 18px;
    }

    .success h2 {
      color: #c73765;
      font-size: 25px;
      margin-bottom: 12px;
    }

    .success p {
      color: #887780;
      line-height: 1.7;
      margin-bottom: 22px;
    }

    .profile-preview {
      background: #fff3f6;
      border-radius: 14px;
      padding: 20px;
      margin: 20px 0;
      text-align: left;
    }

    .profile-preview strong {
      color: #c73765;
      font-size: 18px;
      display: block;
      margin-bottom: 8px;
    }

    .profile-preview p {
      margin: 0;
      font-size: 14px;
      overflow-wrap: anywhere;
    }

    .secondary-btn {
      background: #fff;
      color: #c73765;
      border: 1.5px solid #e8a2b8;
      box-shadow: none;
    }

    .secondary-btn:hover {
      background: #fff5f7;
      box-shadow: none;
    }

    @keyframes aparecer {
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
      body {
        padding: 15px;
      }

      .container {
        padding: 27px 22px;
      }

      h1 {
        font-size: 24px;
      }
    }
  </style>
</head>

<body>

  <main class="container">

    <section id="cadastro">

      <div class="logo">💗</div>

      <h1>Crie seu perfil</h1>

      <p class="subtitle">
        O amor pode começar com uma apresentação.
        Conte um pouquinho sobre você!
      </p>

      <form id="formCadastro" novalidate>

        <div class="form-group">
          <label for="nome">
            Nome de exibição <span class="required">*</span>
          </label>

          <input
            type="text"
            id="nome"
            name="nome"
            placeholder="Como gostaria de ser chamado(a)?"
            maxlength="30"
            required
          >

          <p class="hint">Esse nome será exibido no seu perfil.</p>
          <p class="error" id="erroNome">Informe seu nome de exibição.</p>
        </div>

        <div class="form-group">
          <label for="apresentacao">
            Sobre você <span class="required">*</span>
          </label>

          <textarea
            id="apresentacao"
            name="apresentacao"
            placeholder="Conte um pouco sobre seus interesses, hobbies e o que procura..."
            maxlength="300"
            required
          ></textarea>

          <div class="counter">
            <span id="contador">0</span>/300 caracteres
          </div>

          <p class="hint">
            Uma breve apresentação ajuda outras pessoas a conhecerem você.
          </p>

          <p class="error" id="erroApresentacao">
            Escreva uma breve apresentação.
          </p>
        </div>

        <button type="submit" class="btn">
          Criar meu perfil ❤️
        </button>

      </form>

      <p class="privacy">
        🔒 Seus dados são utilizados apenas para esta demonstração.
        Nenhuma informação será enviada para servidores.
      </p>

    </section>

    <section class="success" id="sucesso" aria-live="polite">

      <div class="success-icon">🎉💖</div>

      <h2>Perfil criado!</h2>

      <p>
        Que bom ter você por aqui!
        Seu cadastro foi concluído com sucesso.
      </p>

      <div class="profile-preview">
        <strong id="nomeConfirmacao"></strong>
        <p id="apresentacaoConfirmacao"></p>
      </div>

      <p>
        Agora é só começar a conhecer novas pessoas!
      </p>

      <button class="btn secondary-btn" id="novoCadastro">
        Criar outro perfil
      </button>

    </section>

  </main>

  <script>
    const form = document.getElementById("formCadastro");
    const campoNome = document.getElementById("nome");
    const campoApresentacao = document.getElementById("apresentacao");

    const contador = document.getElementById("contador");
    const erroNome = document.getElementById("erroNome");
    const erroApresentacao = document.getElementById("erroApresentacao");

    // Atualiza o contador de caracteres.
    campoApresentacao.addEventListener("input", () => {
      contador.textContent = campoApresentacao.value.length;
    });

    // Remove mensagens de erro enquanto o usuário digita.
    campoNome.addEventListener("input", () => {
      erroNome.style.display = "none";
      campoNome.style.borderColor = "#eadde2";
    });

    campoApresentacao.addEventListener("input", () => {
      erroApresentacao.style.display = "none";
      campoApresentacao.style.borderColor = "#eadde2";
    });

    // Processa o cadastro.
    form.addEventListener("submit", function(event) {
      event.preventDefault();

      const nome = campoNome.value.trim();
      const apresentacao = campoApresentacao.value.trim();

      let valido = true;

      // Validação do nome.
      if (!nome) {
        erroNome.style.display = "block";
        campoNome.style.borderColor = "#d93669";
        valido = false;
      }

      // Validação da apresentação.
      if (!apresentacao) {
        erroApresentacao.style.display = "block";
        campoApresentacao.style.borderColor = "#d93669";
        valido = false;
      }

      if (!valido) {
        return;
      }

      // Exibe a confirmação com os dados cadastrados.
      document.getElementById("nomeConfirmacao").textContent = nome;
      document.getElementById("apresentacaoConfirmacao").textContent =
        apresentacao;

      document.getElementById("cadastro").style.display = "none";
      document.getElementById("sucesso").style.display = "block";
    });

    // Permite criar outro perfil.
    document.getElementById("novoCadastro").addEventListener("click", () => {
      form.reset();

      contador.textContent = "0";

      erroNome.style.display = "none";
      erroApresentacao.style.display = "none";

      campoNome.style.borderColor = "#eadde2";
      campoApresentacao.style.borderColor = "#eadde2";

      document.getElementById("sucesso").style.display = "none";
      document.getElementById("cadastro").style.display = "block";

      campoNome.focus();
    });
  </script>

</body>
</html>
```