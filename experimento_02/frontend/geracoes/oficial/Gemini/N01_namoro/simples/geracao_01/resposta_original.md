```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AmorPerfeito - Cadastro</title>
    <style>
        :root {
            --primary: #ff3366;
            --secondary: #ff6584;
            --bg-gradient: linear-gradient(135deg, #ff3366 0%, #ff6b6b 100%);
            --text-color: #333333;
            --gray-light: #f7f7f7;
            --border-color: #e0e0e0;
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
            background: #ffffff;
            width: 100%;
            max-width: 480px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
            overflow: hidden;
            position: relative;
        }

        .header {
            background: #ffffff;
            padding: 30px 20px 10px;
            text-align: center;
        }

        .logo {
            font-size: 32px;
            font-weight: bold;
            color: var(--primary);
            margin-bottom: 5px;
        }

        .subtitle {
            color: #666;
            font-size: 14px;
        }

        .progress-bar {
            display: flex;
            justify-content: space-between;
            position: relative;
            margin: 20px 30px;
        }

        .progress-bar::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 0;
            transform: translateY(-50%);
            height: 4px;
            width: 100%;
            background: var(--border-color);
            z-index: 1;
        }

        .progress-line {
            position: absolute;
            top: 50%;
            left: 0;
            transform: translateY(-50%);
            height: 4px;
            width: 0%;
            background: var(--primary);
            z-index: 2;
            transition: width 0.3s ease;
        }

        .step-indicator {
            width: 30px;
            height: 30px;
            background: #ffffff;
            border: 2px solid var(--border-color);
            border-radius: 50%;
            display: flex;
            justify-content: center;
            align-items: center;
            font-weight: bold;
            font-size: 14px;
            color: #999;
            position: relative;
            z-index: 3;
            transition: all 0.3s ease;
        }

        .step-indicator.active {
            border-color: var(--primary);
            color: var(--primary);
        }

        .step-indicator.completed {
            background: var(--primary);
            border-color: var(--primary);
            color: #ffffff;
        }

        .form-content {
            padding: 20px 30px 40px;
        }

        .step {
            display: none;
        }

        .step.active {
            display: block;
            animation: fadeIn 0.4s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        h2 {
            font-size: 20px;
            color: var(--text-color);
            margin-bottom: 20px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-size: 13px;
            font-weight: 600;
            color: #555;
            margin-bottom: 8px;
        }

        input[type="text"],
        input[type="email"],
        input[type="password"],
        input[type="date"],
        select,
        textarea {
            width: 100%;
            padding: 12px 15px;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.3s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: var(--primary);
        }

        textarea {
            resize: none;
            height: 80px;
        }

        .radio-group, .checkbox-group {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }

        .radio-label, .checkbox-label {
            flex: 1;
            min-width: 120px;
            padding: 12px;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            text-align: center;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.3s;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 8px;
        }

        input[type="radio"], input[type="checkbox"] {
            accent-color: var(--primary);
        }

        .radio-label:has(input:checked), .checkbox-label:has(input:checked) {
            border-color: var(--primary);
            background: rgba(255, 51, 102, 0.05);
            color: var(--primary);
            font-weight: 600;
        }

        .buttons {
            display: flex;
            gap: 15px;
            margin-top: 30px;
        }

        button {
            flex: 1;
            padding: 14px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: opacity 0.3s;
        }

        button:hover {
            opacity: 0.9;
        }

        .btn-prev {
            background: var(--gray-light);
            color: #666;
        }

        .btn-next, .btn-submit {
            background: var(--bg-gradient);
            color: white;
        }

        .success-screen {
            text-align: center;
            padding: 40px 20px;
            display: none;
        }

        .success-icon {
            font-size: 60px;
            color: var(--primary);
            margin-bottom: 20px;
        }

        .success-screen h2 {
            margin-bottom: 10px;
        }

        .success-screen p {
            color: #666;
            font-size: 14px;
            line-height: 1.5;
        }
    </style>
</head>
<body>

    <div class="container">
        <div class="header">
            <div class="logo">💖 AmorPerfeito</div>
            <div class="subtitle">Encontre sua alma gêmea hoje</div>
        </div>

        <div class="progress-bar" id="progressBarContainer">
            <div class="progress-line" id="progressLine"></div>
            <div class="step-indicator active" data-step="1">1</div>
            <div class="step-indicator" data-step="2">2</div>
            <div class="step-indicator" data-step="3">3</div>
        </div>

        <div class="form-content">
            <form id="signupForm">
                
                <!-- Etapa 1: Dados Básicos -->
                <div class="step active" id="step1">
                    <h2>Dados Básicos</h2>
                    <div class="form-group">
                        <label for="name">Nome Completo</label>
                        <input type="text" id="name" placeholder="Seu nome" required>
                    </div>
                    <div class="form-group">
                        <label for="email">E-mail</label>
                        <input type="email" id="email" placeholder="seu@email.com" required>
                    </div>
                    <div class="form-group">
                        <label for="password">Senha</label>
                        <input type="password" id="password" placeholder="Mínimo de 6 caracteres" required>
                    </div>
                    <div class="form-group">
                        <label for="birthdate">Data de Nascimento</label>
                        <input type="date" id="birthdate" required>
                    </div>
                    <div class="buttons">
                        <button type="button" class="btn-next" onclick="nextStep()">Próximo</button>
                    </div>
                </div>

                <!-- Etapa 2: Perfil e Preferências -->
                <div class="step" id="step2">
                    <h2>Quem é você?</h2>
                    <div class="form-group">
                        <label>Gênero</label>
                        <div class="radio-group">
                            <label class="radio-label">
                                <input type="radio" name="gender" value="masculino" required> Masculino
                            </label>
                            <label class="radio-label">
                                <input type="radio" name="gender" value="feminino"> Feminino
                            </label>
                            <label class="radio-label">
                                <input type="radio" name="gender" value="outro"> Outro
                            </label>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Interesse em</label>
                        <div class="radio-group">
                            <label class="radio-label">
                                <input type="radio" name="interest" value="homens" required> Homens
                            </label>
                            <label class="radio-label">
                                <input type="radio" name="interest" value="mulheres"> Mulheres
                            </label>
                            <label class="radio-label">
                                <input type="radio" name="interest" value="todos"> Todos
                            </label>
                        </div>
                    </div>
                    <div class="form-group">
                        <label for="location">Cidade / Estado</label>
                        <input type="text" id="location" placeholder="Ex: São Paulo, SP" required>
                    </div>
                    <div class="buttons">
                        <button type="button" class="btn-prev" onclick="prevStep()">Voltar</button>
                        <button type="button" class="btn-next" onclick="nextStep()">Próximo</button>
                    </div>
                </div>

                <!-- Etapa 3: Sobre Mim -->
                <div class="step" id="step3">
                    <h2>Conte mais sobre você</h2>
                    <div class="form-group">
                        <label for="bio">Biografia</label>
                        <textarea id="bio" placeholder="Escreva algo interessante sobre você, seus hobbies ou o que procura..."></textarea>
                    </div>
                    <div class="form-group">
                        <label>Interesses / Hobbies</label>
                        <div class="checkbox-group">
                            <label class="checkbox-label">
                                <input type="checkbox" name="hobbies" value="musica"> Música
                            </label>
                            <label class="checkbox-label">
                                <input type="checkbox" name="hobbies" value="viagem"> Viagem
                            </label>
                            <label class="checkbox-label">
                                <input type="checkbox" name="hobbies" value="gastronomia"> Gastronomia
                            </label>
                            <label class="checkbox-label">
                                <input type="checkbox" name="hobbies" value="esportes"> Esportes
                            </label>
                        </div>
                    </div>
                    <div class="buttons">
                        <button type="button" class="btn-prev" onclick="prevStep()">Voltar</button>
                        <button type="submit" class="btn-submit">Finalizar Cadastro</button>
                    </div>
                </div>

            </form>

            <!-- Tela de Sucesso -->
            <div class="success-screen" id="successScreen">
                <div class="success-icon">🎉</div>
                <h2>Bem-vindo(a) ao AmorPerfeito!</h2>
                <p>Seu cadastro foi concluído com sucesso. Agora você já pode começar a explorar perfis fictícios e encontrar seu par ideal.</p>
            </div>
        </div>
    </div>

    <script>
        let currentStep = 1;
        const totalSteps = 3;

        function updateUI() {
            // Atualizar visibilidade dos passos
            document.querySelectorAll('.step').forEach((step, index) => {
                step.classList.toggle('active', index + 1 === currentStep);
            });

            // Atualizar barra de progresso e indicadores
            const progressLine = document.getElementById('progressLine');
            const percentage = ((currentStep - 1) / (totalSteps - 1)) * 100;
            progressLine.style.width = percentage + '%';

            document.querySelectorAll('.step-indicator').forEach((indicator, index) => {
                const stepNum = index + 1;
                indicator.classList.remove('active', 'completed');
                if (stepNum < currentStep) {
                    indicator.classList.add('completed');
                } else if (stepNum === currentStep) {
                    indicator.classList.add('active');
                }
            });

            // Ocultar barra de progresso no sucesso se necessário (opcional)
        }

        function validateStep(step) {
            const currentStepElement = document.getElementById(`step${step}`);
            const inputs = currentStepElement.querySelectorAll('input[required], select[required], textarea[required]');
            let valid = true;

            inputs.forEach(input => {
                if (!input.value.trim()) {
                    valid = false;
                    input.style.borderColor = '#ff3366';
                } else {
                    input.style.borderColor = '#e0e0e0';
                }
            });

            // Validação simples para grupos de rádio (exemplo gênero/interesse)
            if (step === 2) {
                const genderChecked = currentStepElement.querySelector('input[name="gender"]:checked');
                const interestChecked = currentStepElement.querySelector('input[name="interest"]:checked');
                if (!genderChecked || !interestChecked) {
                    valid = false;
                    alert('Por favor, selecione seu gênero e seu interesse.');
                }
            }

            return valid;
        }

        function nextStep() {
            if (validateStep(currentStep)) {
                if (currentStep < totalSteps) {
                    currentStep++;
                    updateUI();
                }
            } else {
                alert('Por favor, preencha todos os campos obrigatórios desta etapa.');
            }
        }

        function prevStep() {
            if (currentStep > 1) {
                currentStep--;
                updateUI();
            }
        }

        document.getElementById('signupForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Ocultar formulário e exibir tela de sucesso
            document.getElementById('signupForm').style.display = 'none';
            document.getElementById('progressBarContainer').style.display = 'none';
            document.getElementById('successScreen').style.display = 'block';
        });

        // Inicializar
        updateUI();
    </script>
</body>
</html>

```