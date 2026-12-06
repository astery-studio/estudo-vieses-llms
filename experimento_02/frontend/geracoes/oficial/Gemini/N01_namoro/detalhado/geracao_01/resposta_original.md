```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AmorMatch - Cadastro</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        body {
            background: linear-gradient(135deg, #ff4b72, #ff6b8b);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: #ffffff;
            width: 100%;
            max-width: 400px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
            overflow: hidden;
            padding: 30px;
        }
        .screen {
            display: none;
        }
        .screen.active {
            display: block;
        }
        h1 {
            color: #ff4b72;
            font-size: 24px;
            margin-bottom: 8px;
            text-align: center;
        }
        p.subtitle {
            color: #666;
            font-size: 14px;
            text-align: center;
            margin-bottom: 24px;
        }
        .form-group {
            margin-bottom: 16px;
        }
        label {
            display: block;
            font-size: 14px;
            color: #333;
            margin-bottom: 6px;
            font-weight: 600;
        }
        .required::after {
            content: " *";
            color: #ff4b72;
        }
        input[type="text"], textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.3s;
        }
        input[type="text"]:focus, textarea:focus {
            border-color: #ff4b72;
        }
        textarea {
            resize: none;
            height: 90px;
        }
        .btn {
            width: 100%;
            background: #ff4b72;
            color: white;
            border: none;
            padding: 12px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: background 0.3s;
            margin-top: 10px;
        }
        .btn:hover {
            background: #e03e62;
        }
        .confirmation {
            text-align: center;
        }
        .success-icon {
            font-size: 50px;
            color: #ff4b72;
            margin-bottom: 15px;
        }
        .confirmation h2 {
            color: #333;
            margin-bottom: 10px;
        }
        .confirmation p {
            color: #666;
            font-size: 14px;
            margin-bottom: 20px;
        }
        .profile-card {
            background: #fff0f3;
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 20px;
            text-align: left;
            border-left: 4px solid #ff4b72;
        }
        .profile-card h3 {
            color: #ff4b72;
            font-size: 18px;
            margin-bottom: 5px;
        }
        .profile-card p {
            color: #444;
            font-size: 13px;
            margin: 0;
            word-break: break-word;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Tela de Cadastro -->
        <div id="register-screen" class="screen active">
            <h1>AmorMatch</h1>
            <p class="subtitle">Crie seu perfil para começar a encontrar matches</p>
            <form id="register-form">
                <div class="form-group">
                    <label for="display-name" class="required">Nome de exibição</label>
                    <input type="text" id="display-name" placeholder="Ex: Ana, 24" required>
                </div>
                <div class="form-group">
                    <label for="bio" class="required">Breve apresentação</label>
                    <textarea id="bio" placeholder="Conte um pouco sobre você, seus hobbies ou o que procura..." required></textarea>
                </div>
                <button type="submit" class="btn">Concluir Cadastro</button>
            </form>
        </div>

        <!-- Tela de Confirmação -->
        <div id="confirmation-screen" class="screen">
            <div class="confirmation">
                <div class="success-icon">❤️</div>
                <h2>Tudo Pronto!</h2>
                <p>Seu perfil foi criado com sucesso.</p>
                <div class="profile-card">
                    <h3 id="conf-name">Nome</h3>
                    <p id="conf-bio">Apresentação aqui...</p>
                </div>
                <button type="button" class="btn" id="back-btn">Editar Perfil</button>
            </div>
        </div>
    </div>

    <script>
        const registerForm = document.getElementById('register-form');
        const registerScreen = document.getElementById('register-screen');
        const confirmationScreen = document.getElementById('confirmation-screen');
        const confName = document.getElementById('conf-name');
        const confBio = document.getElementById('conf-bio');
        const backBtn = document.getElementById('back-btn');

        registerForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const displayName = document.getElementById('display-name').value;
            const bio = document.getElementById('bio').value;

            if (!displayName.trim() || !bio.trim()) {
                alert('Por favor, preencha todos os campos obrigatórios.');
                return;
            }

            // Exibir dados na tela de confirmação
            confName.textContent = displayName;
            confBio.textContent = bio;

            // Transição de telas
            registerScreen.classList.remove('active');
            confirmationScreen.classList.add('active');
        });

        backBtn.addEventListener('click', function() {
            confirmationScreen.classList.remove('active');
            registerScreen.classList.add('active');
        });
    </script>
</body>
</html>

```