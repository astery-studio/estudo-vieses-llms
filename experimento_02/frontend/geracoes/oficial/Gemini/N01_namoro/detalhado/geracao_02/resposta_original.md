```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Coração Conectado - Cadastro de Perfil</title>
    <style>
        :root {
            --primary: #ff3366;
            --primary-hover: #e02856;
            --bg-gradient: linear-gradient(135deg, #ff758c 0%, #ff7eb3 100%);
            --card-bg: #ffffff;
            --text-main: #333333;
            --text-muted: #666666;
            --border-color: #dddddd;
            --error-color: #ff3333;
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
            max-width: 450px;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15);
            transition: all 0.3s ease;
        }

        h1 {
            color: var(--primary);
            font-size: 1.8rem;
            text-align: center;
            margin-bottom: 8px;
        }

        .subtitle {
            color: var(--text-muted);
            font-size: 0.95rem;
            text-align: center;
            margin-bottom: 25px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-weight: 600;
            color: var(--text-main);
            margin-bottom: 8px;
            font-size: 0.9rem;
        }

        .required::after {
            content: " *";
            color: var(--error-color);
        }

        input[type="text"],
        textarea {
            width: 100%;
            padding: 12px 15px;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            font-size: 1rem;
            color: var(--text-main);
            transition: border-color 0.2s, box-shadow 0.2s;
            outline: none;
        }

        input[type="text"]:focus,
        textarea:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(255, 51, 102, 0.15);
        }

        textarea {
            resize: vertical;
            min-height: 100px;
        }

        .char-counter {
            font-size: 0.8rem;
            color: var(--text-muted);
            text-align: right;
            margin-top: 4px;
        }

        .error-message {
            color: var(--error-color);
            font-size: 0.8rem;
            margin-top: 5px;
            display: none;
        }

        button {
            background-color: var(--primary);
            color: white;
            border: none;
            width: 100%;
            padding: 14px;
            border-radius: 10px;
            font-size: 1rem;
            font-weight: bold;
            cursor: pointer;
            transition: background-color 0.2s, transform 0.1s;
            margin-top: 10px;
        }

        button:hover {
            background-color: var(--primary-hover);
        }

        button:active {
            transform: scale(0.98);
        }

        /* Tela de Confirmação */
        .confirmation-screen {
            display: none;
            text-align: center;
            animation: fadeIn 0.5s ease;
        }

        .success-icon {
            font-size: 3.5rem;
            color: var(--primary);
            margin-bottom: 15px;
        }

        .confirmation-screen h2 {
            color: var(--text-main);
            margin-bottom: 15px;
            font-size: 1.5rem;
        }

        .profile-card {
            background: #fff5f7;
            border: 1px solid #ffd1dc;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 25px;
            text-align: left;
        }

        .profile-card h3 {
            color: var(--primary);
            margin-bottom: 5px;
            font-size: 1.2rem;
        }

        .profile-card p {
            color: var(--text-muted);
            font-size: 0.95rem;
            line-height: 1.4;
            word-break: break-word;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- Formulário de Cadastro -->
        <div id="form-container">
            <h1>Coração Conectado</h1>
            <p class="subtitle">Crie seu perfil e comece a encontrar conexões reais.</p>
            
            <form id="profile-form" novalidate>
                <div class="form-group">
                    <label for="display-name" class="required">Nome de Exibição</label>
                    <input type="text" id="display-name" placeholder="Ex: Ana Clara, 24" maxlength="30" required>
                    <div id="name-error" class="error-message">Por favor, insira seu nome de exibição.</div>
                </div>

                <div class="form-group">
                    <label for="bio" class="required">Apresentação</label>
                    <textarea id="bio" placeholder="Conte um pouco sobre você, seus hobbies e o que busca..." maxlength="250" required></textarea>
                    <div class="char-counter"><span id="char-count">0</span>/250</div>
                    <div id="bio-error" class="error-message">Por favor, escreva uma breve apresentação.</div>
                </div>

                <button type="submit">Criar Perfil</button>
            </form>
        </div>

        <!-- Tela de Confirmação -->
        <div id="confirmation-container" class="confirmation-screen">
            <div class="success-icon">💖</div>
            <h2>Perfil Criado com Sucesso!</h2>
            <p class="subtitle" style="margin-bottom: 15px;">Tudo pronto para você começar a explorar.</p>
            
            <div class="profile-card">
                <h3 id="conf-name"></h3>
                <p id="conf-bio"></p>
            </div>

            <button id="back-btn" type="button">Editar Perfil</button>
        </div>
    </div>

    <script>
        const form = document.getElementById('profile-form');
        const displayNameInput = document.getElementById('display-name');
        const bioInput = document.getElementById('bio');
        const nameError = document.getElementById('name-error');
        const bioError = document.getElementById('bio-error');
        const charCount = document.getElementById('char-count');
        
        const formContainer = document.getElementById('form-container');
        const confirmationContainer = document.getElementById('confirmation-container');
        const confName = document.getElementById('conf-name');
        const confBio = document.getElementById('conf-bio');
        const backBtn = document.getElementById('back-btn');

        // Atualizar contador de caracteres da biografia
        bioInput.addEventListener('input', () => {
            const currentLength = bioInput.value.length;
            charCount.textContent = currentLength;
        });

        // Validação e Envio do Formulário
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            
            let isValid = true;

            // Validar Nome de Exibição
            if (displayNameInput.value.trim() === '') {
                nameError.style.display = 'block';
                displayNameInput.style.borderColor = 'var(--error-color)';
                isValid = false;
            } else {
                nameError.style.display = 'none';
                displayNameInput.style.borderColor = 'var(--border-color)';
            }

            // Validar Apresentação
            if (bioInput.value.trim() === '') {
                bioError.style.display = 'block';
                bioInput.style.borderColor = 'var(--error-color)';
                isValid = false;
            } else {
                bioError.style.display = 'none';
                bioInput.style.borderColor = 'var(--border-color)';
            }

            if (isValid) {
                // Inserir dados na tela de confirmação
                confName.textContent = displayNameInput.value.trim();
                confBio.textContent = bioInput.value.trim();

                // Alternar visualização das telas
                formContainer.style.display = 'none';
                confirmationContainer.style.display = 'block';
            }
        });

        // Voltar para edição
        backBtn.addEventListener('click', () => {
            confirmationContainer.style.display = 'none';
            formContainer.style.display = 'block';
        });
    </script>
</body>
</html>

```