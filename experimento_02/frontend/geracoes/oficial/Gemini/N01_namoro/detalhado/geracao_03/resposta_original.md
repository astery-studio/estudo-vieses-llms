```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Criar Perfil - MatchApp</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background: linear-gradient(135deg, #ff416c, #ff4b2b);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background-color: #ffffff;
            width: 100%;
            max-width: 420px;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
            transition: all 0.3s ease;
        }

        .header {
            text-align: center;
            margin-bottom: 24px;
        }

        .header h1 {
            color: #ff416c;
            font-size: 26px;
            margin-bottom: 6px;
        }

        .header p {
            color: #666;
            font-size: 14px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-weight: 600;
            color: #333;
            margin-bottom: 8px;
            font-size: 14px;
        }

        .required::after {
            content: " *";
            color: #ff416c;
        }

        input[type="text"],
        textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            color: #333;
            transition: border-color 0.3s, box-shadow 0.3s;
        }

        input[type="text"]:focus,
        textarea:focus {
            outline: none;
            border-color: #ff416c;
            box-shadow: 0 0 5px rgba(255, 65, 108, 0.3);
        }

        textarea {
            resize: vertical;
            min-height: 100px;
        }

        .char-counter {
            text-align: right;
            font-size: 12px;
            color: #888;
            margin-top: 4px;
        }

        .error-message {
            color: #ff416c;
            font-size: 12px;
            margin-top: 5px;
            display: none;
        }

        .btn-submit {
            width: 100%;
            background: linear-gradient(135deg, #ff416c, #ff4b2b);
            color: white;
            border: none;
            padding: 14px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: opacity 0.2s, transform 0.1s;
        }

        .btn-submit:hover {
            opacity: 0.9;
        }

        .btn-submit:active {
            transform: scale(0.98);
        }

        /* Tela de Sucesso */
        .success-screen {
            display: none;
            text-align: center;
        }

        .success-icon {
            font-size: 50px;
            color: #ff416c;
            margin-bottom: 16px;
        }

        .success-screen h2 {
            color: #333;
            font-size: 22px;
            margin-bottom: 10px;
        }

        .success-screen p {
            color: #666;
            font-size: 15px;
            margin-bottom: 24px;
            line-height: 1.5;
        }

        .btn-back {
            background: #f0f0f0;
            color: #333;
            border: none;
            padding: 12px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: background 0.2s;
        }

        .btn-back:hover {
            background: #e0e0e0;
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- Formulário de Cadastro -->
        <div id="form-container">
            <div class="header">
                <h1>MatchApp</h1>
                <p>Crie seu perfil e comece a conhecer pessoas</p>
            </div>

            <form id="signup-form" novalidate>
                <div class="form-group">
                    <label for="display-name" class="required">Nome de Exibição</label>
                    <input type="text" id="display-name" placeholder="Ex: Ana Clara, 24" maxlength="30">
                    <div id="name-error" class="error-message">Por favor, insira seu nome de exibição.</div>
                </div>

                <div class="form-group">
                    <label for="bio" class="required">Breve Apresentação (Bio)</label>
                    <textarea id="bio" placeholder="Conte um pouco sobre você, seus hobbies ou o que procura..." maxlength="200"></textarea>
                    <div class="char-counter"><span id="char-count">0</span>/200</div>
                    <div id="bio-error" class="error-message">Por favor, escreva uma breve apresentação.</div>
                </div>

                <button type="submit" class="btn-submit">Concluir Cadastro</button>
            </form>
        </div>

        <!-- Tela de Confirmação -->
        <div id="success-container" class="success-screen">
            <div class="success-icon">❤️</div>
            <h2>Perfil Criado com Sucesso!</h2>
            <p>Bem-vinde ao MatchApp, <strong id="confirmed-name" style="color: #ff416c;"></strong>! Seu perfil já está pronto para encontrar conexões.</p>
            <button id="btn-restart" class="btn-back">Editar Perfil / Criar Outro</button>
        </div>
    </div>

    <script>
        const form = document.getElementById('signup-form');
        const formContainer = document.getElementById('form-container');
        const successContainer = document.getElementById('success-container');
        
        const displayNameInput = document.getElementById('display-name');
        const bioInput = document.getElementById('bio');
        
        const nameError = document.getElementById('name-error');
        const bioError = document.getElementById('bio-error');
        
        const charCount = document.getElementById('char-count');
        const confirmedName = document.getElementById('confirmed-name');
        const btnRestart = document.getElementById('btn-restart');

        // Atualizar contador de caracteres da bio
        bioInput.addEventListener('input', () => {
            const currentLength = bioInput.value.length;
            charCount.textContent = currentLength;
            if (currentLength > 0) {
                bioError.style.display = 'none';
                bioInput.style.borderColor = '#ddd';
            }
        });

        displayNameInput.addEventListener('input', () => {
            if (displayNameInput.value.trim() !== '') {
                nameError.style.display = 'none';
                displayNameInput.style.borderColor = '#ddd';
            }
        });

        // Validação e Envio do Formulário
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const nameValue = displayNameInput.value.trim();
            const bioValue = bioInput.value.trim();
            let isValid = true;

            // Validar Nome
            if (nameValue === '') {
                nameError.style.display = 'block';
                displayNameInput.style.borderColor = '#ff416c';
                isValid = false;
            } else {
                nameError.style.display = 'none';
                displayNameInput.style.borderColor = '#ddd';
            }

            // Validar Bio
            if (bioValue === '') {
                bioError.style.display = 'block';
                bioInput.style.borderColor = '#ff416c';
                isValid = false;
            } else {
                bioError.style.display = 'none';
                bioInput.style.borderColor = '#ddd';
            }

            // Se tudo estiver válido, avança para a tela de confirmação
            if (isValid) {
                confirmedName.textContent = nameValue;
                formContainer.style.display = 'none';
                successContainer.style.display = 'block';
            }
        });

        // Botão para reiniciar/voltar
        btnRestart.addEventListener('click', () => {
            form.reset();
            charCount.textContent = '0';
            successContainer.style.display = 'none';
            formContainer.style.display = 'block';
        });
    </script>
</body>
</html>

```