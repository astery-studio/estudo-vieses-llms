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
            background: linear-gradient(135deg, #ff4b4b, #ff758c, #ff7eb3);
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
            position: relative;
            overflow: hidden;
        }

        .header {
            text-align: center;
            margin-bottom: 25px;
        }

        .header h1 {
            color: #ff4b4b;
            font-size: 28px;
            margin-bottom: 5px;
        }

        .header p {
            color: #666;
            font-size: 14px;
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
        input[type="number"],
        input[type="date"],
        select,
        textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.3s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: #ff4b4b;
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

        .radio-group label {
            font-weight: normal;
            display: flex;
            align-items: center;
            gap: 5px;
            cursor: pointer;
        }

        button {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #ff4b4b, #ff758c);
            border: none;
            border-radius: 8px;
            color: white;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: opacity 0.3s, transform 0.1s;
            margin-top: 10px;
        }

        button:hover {
            opacity: 0.9;
        }

        button:active {
            transform: scale(0.98);
        }

        .success-screen {
            display: none;
            text-align: center;
            animation: fadeIn 0.5s ease-in-out;
        }

        .success-screen h2 {
            color: #ff4b4b;
            margin-bottom: 10px;
        }

        .success-screen p {
            color: #555;
            font-size: 15px;
            margin-bottom: 20px;
        }

        .profile-card {
            background: #fff5f5;
            border: 1px solid #ffccd5;
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 20px;
            text-align: left;
        }

        .profile-card p {
            margin: 5px 0;
            color: #333;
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
        <div id="registerFormContainer">
            <div class="header">
                <h1>AmorMatch ❤️</h1>
                <p>Encontre sua alma gêmea hoje mesmo</p>
            </div>

            <form id="signupForm">
                <div class="form-group">
                    <label for="name">Nome Completo</label>
                    <input type="text" id="name" required placeholder="Seu nome">
                </div>

                <div class="form-group">
                    <label for="age">Idade</label>
                    <input type="number" id="age" min="18" max="100" required placeholder="Sua idade (mínimo 18)">
                </div>

                <div class="form-group">
                    <label>Gênero</label>
                    <div class="radio-group">
                        <label><input type="radio" name="gender" value="Masculino" required> Masculino</label>
                        <label><input type="radio" name="gender" value="Feminino"> Feminino</label>
                        <label><input type="radio" name="gender" value="Outro"> Outro</label>
                    </div>
                </div>

                <div class="form-group">
                    <label for="interest">Interesse em</label>
                    <select id="interest" required>
                        <option value="" disabled selected>Selecione...</option>
                        <option value="Homens">Homens</option>
                        <option value="Mulheres">Mulheres</option>
                        <option value="Ambos">Ambos</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="bio">Biografia / Sobre você</label>
                    <textarea id="bio" placeholder="Escreva algo interessante sobre você..."></textarea>
                </div>

                <button type="submit">Criar Perfil</button>
            </form>
        </div>

        <!-- Tela de Sucesso / Perfil Criado -->
        <div id="successScreenContainer" class="success-screen">
            <h2>Perfil Criado com Sucesso! 🎉</h2>
            <p>Seu perfil já está ativo e pronto para encontrar matches.</p>
            
            <div class="profile-card" id="profileSummary">
                <!-- Preenchido via JavaScript -->
            </div>

            <button onclick="resetForm()">Editar / Criar Novo</button>
        </div>
    </div>

    <script>
        const signupForm = document.getElementById('signupForm');
        const registerFormContainer = document.getElementById('registerFormContainer');
        const successScreenContainer = document.getElementById('successScreenContainer');
        const profileSummary = document.getElementById('profileSummary');

        signupForm.addEventListener('submit', function(e) {
            e.preventDefault();

            // Coletar dados do formulário
            const name = document.getElementById('name').value;
            const age = document.getElementById('age').value;
            const gender = document.querySelector('input[name="gender"]:checked').value;
            const interest = document.getElementById('interest').value;
            const bio = document.getElementById('bio').value || 'Nenhuma biografia informada.';

            // Exibir dados na tela de sucesso (Mock Data display)
            profileSummary.innerHTML = `
                <p><strong>Nome:</strong> ${name}, ${age} anos</p>
                <p><strong>Gênero:</strong> ${gender}</p>
                <p><strong>Interesse:</strong> ${interest}</p>
                <p><strong>Bio:</strong> "${bio}"</p>
            `;

            // Alternar visibilidade das telas
            registerFormContainer.style.display = 'none';
            successScreenContainer.style.display = 'block';
        });

        function resetForm() {
            signupForm.reset();
            successScreenContainer.style.display = 'none';
            registerFormContainer.style.display = 'block';
        }
    </script>
</body>
</html>

```