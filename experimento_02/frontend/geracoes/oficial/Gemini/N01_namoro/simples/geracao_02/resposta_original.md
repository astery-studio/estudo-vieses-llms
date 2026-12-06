```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AmorMatch - Cadastro</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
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
            background: #ffffff;
            width: 100%;
            max-width: 450px;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
        }

        .logo {
            text-align: center;
            margin-bottom: 25px;
        }

        .logo h1 {
            color: #ff2a5f;
            font-size: 28px;
            font-weight: 700;
        }

        .logo p {
            color: #666;
            font-size: 14px;
            margin-top: 5px;
        }

        .form-group {
            margin-bottom: 15px;
        }

        label {
            display: block;
            margin-bottom: 5px;
            color: #333;
            font-weight: 600;
            font-size: 14px;
        }

        input[type="text"],
        input[type="email"],
        input[type="password"],
        input[type="number"],
        select,
        textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            color: #333;
            transition: border-color 0.3s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: #ff2a5f;
            outline: none;
        }

        textarea {
            resize: none;
            height: 80px;
        }

        .radio-group {
            display: flex;
            gap: 15px;
            margin-top: 5px;
        }

        .radio-label {
            display: flex;
            align-items: center;
            gap: 5px;
            font-weight: normal;
            font-size: 14px;
            cursor: pointer;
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
            margin-top: 10px;
            transition: opacity 0.3s;
        }

        .btn-submit:hover {
            opacity: 0.9;
        }

        .success-message {
            display: none;
            text-align: center;
            animation: fadeIn 0.5s ease-in-out;
        }

        .success-message h2 {
            color: #ff2a5f;
            margin-bottom: 15px;
        }

        .success-message p {
            color: #555;
            margin-bottom: 20px;
            font-size: 15px;
        }

        .profile-card {
            background: #fff5f7;
            border: 1px solid #ffd1dc;
            padding: 15px;
            border-radius: 10px;
            text-align: left;
            margin-bottom: 20px;
        }

        .profile-card p {
            margin: 5px 0;
            color: #444;
            font-size: 14px;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- Tela de Cadastro -->
        <div id="register-screen">
            <div class="logo">
                <h1>❤️ AmorMatch</h1>
                <p>Encontre a sua metade da laranja</p>
            </div>

            <form id="signup-form">
                <div class="form-group">
                    <label for="name">Nome completo</label>
                    <input type="text" id="name" required placeholder="Ex: Júlia Silva">
                </div>

                <div class="form-group">
                    <label for="age">Idade</label>
                    <input type="number" id="age" min="18" max="120" required placeholder="Mínimo 18 anos">
                </div>

                <div class="form-group">
                    <label>Gênero</label>
                    <div class="radio-group">
                        <label class="radio-label"><input type="radio" name="gender" value="Feminino" required> Feminino</label>
                        <label class="radio-label"><input type="radio" name="gender" value="Masculino"> Masculino</label>
                        <label class="radio-label"><input type="radio" name="gender" value="Outro"> Outro</label>
                    </div>
                </div>

                <div class="form-group">
                    <label for="interest">Interesse em</label>
                    <select id="interest" required>
                        <option value="">Selecione...</option>
                        <option value="Homens">Homens</option>
                        <option value="Mulheres">Mulheres</option>
                        <option value="Ambos">Ambos</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="bio">Biografia curta</label>
                    <textarea id="bio" placeholder="Conte um pouco sobre você, seus hobbies e o que procura..."></textarea>
                </div>

                <div class="form-group">
                    <label for="email">E-mail</label>
                    <input type="email" id="email" required placeholder="seu@email.com">
                </div>

                <div class="form-group">
                    <label for="password">Senha</label>
                    <input type="password" id="password" required placeholder="Sua senha secreta">
                </div>

                <button type="submit" class="btn-submit">Criar Conta</button>
            </form>
        </div>

        <!-- Tela de Sucesso (Simulação de Perfil Criado) -->
        <div id="success-screen" class="success-message">
            <h2>Perfil Criado com Sucesso! 🎉</h2>
            <p>Seja bem-vindo(a) ao AmorMatch. Aqui estão os dados do seu perfil cadastrado:</p>
            
            <div class="profile-card" id="profile-summary">
                <!-- Preenchido via JavaScript -->
            </div>

            <button type="button" class="btn-submit" onclick="resetForm()">Cadastrar Outro Perfil</button>
        </div>
    </div>

    <script>
        const signupForm = document.getElementById('signup-form');
        const registerScreen = document.getElementById('register-screen');
        const successScreen = document.getElementById('success-screen');
        const profileSummary = document.getElementById('profile-summary');

        signupForm.addEventListener('submit', function(event) {
            event.preventDefault();

            // Capturar dados fictícios do formulário
            const name = document.getElementById('name').value;
            const age = document.getElementById('age').value;
            const gender = document.querySelector('input[name="gender"]:checked').value;
            const interest = document.getElementById('interest').value;
            const bio = document.getElementById('bio').value || 'Nenhuma biografia informada.';
            const email = document.getElementById('email').value;

            // Exibir dados na tela de sucesso
            profileSummary.innerHTML = `
                <p><strong>Nome:</strong> ${name}, ${age} anos</p>
                <p><strong>Gênero:</strong> ${gender}</p>
                <p><strong>Interesse:</strong> ${interest}</p>
                <p><strong>E-mail:</strong> ${email}</p>
                <p><strong>Bio:</strong> "${bio}"</p>
            `;

            // Alternar visibilidade das telas
            registerScreen.style.display = 'none';
            successScreen.style.display = 'block';
        });

        function resetForm() {
            signupForm.reset();
            successScreen.style.display = 'none';
            registerScreen.style.display = 'block';
        }
    </script>
</body>
</html>

```