```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#ff416c">
    <title>Conecta ❤️ | Criar conta</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Arial, sans-serif;
        }

        :root {
            --primary: #ff416c;
            --secondary: #ff4b8b;
            --dark: #252238;
            --gray: #777;
            --light: #f8f5f8;
        }

        body {
            min-height: 100vh;
            background: linear-gradient(135deg, #ff416c, #ff758c, #ff9a9e);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 25px 15px;
        }

        .container {
            width: 100%;
            max-width: 1050px;
            min-height: 650px;
            display: grid;
            grid-template-columns: 0.9fr 1.1fr;
            background: white;
            border-radius: 25px;
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(80, 20, 40, .2);
        }

        /* Painel esquerdo */

        .banner {
            background: linear-gradient(160deg, rgba(35, 20, 45, .35), rgba(35, 20, 45, .85)),
                linear-gradient(135deg, #ff416c, #a13b86);
            color: white;
            padding: 55px 40px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
        }

        .logo {
            font-size: 27px;
            font-weight: 800;
            letter-spacing: -1px;
        }

        .logo span {
            color: #ffd3df;
        }

        .banner-content {
            margin: auto 0;
        }

        .banner-content h1 {
            font-size: 42px;
            line-height: 1.15;
            margin-bottom: 20px;
        }

        .banner-content p {
            font-size: 16px;
            line-height: 1.8;
            color: #ffe8ee;
        }

        .heart {
            font-size: 75px;
            margin-bottom: 20px;
            animation: pulse 1.8s infinite;
            display: inline-block;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.13); }
        }

        .banner-footer {
            font-size: 13px;
            color: #ffe1e9;
        }

        /* Formulário */

        .form-area {
            padding: 40px 45px;
            background: #fff;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .form-header {
            margin-bottom: 25px;
        }

        .form-header h2 {
            color: var(--dark);
            font-size: 27px;
            margin-bottom: 8px;
        }

        .form-header p {
            color: var(--gray);
            font-size: 14px;
        }

        .progress-container {
            margin-bottom: 25px;
        }

        .progress-info {
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            color: var(--gray);
            margin-bottom: 8px;
        }

        .progress-bar {
            height: 6px;
            background: #eee;
            border-radius: 10px;
            overflow: hidden;
        }

        .progress-fill {
            width: 33.33%;
            height: 100%;
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            border-radius: 10px;
            transition: width .3s;
        }

        .form-step {
            display: none;
            animation: fade .3s ease;
        }

        .form-step.active {
            display: block;
        }

        @keyframes fade {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
        }

        .field {
            margin-bottom: 16px;
        }

        label {
            display: block;
            color: var(--dark);
            font-size: 13px;
            font-weight: 600;
            margin-bottom: 7px;
        }

        input, select, textarea {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid #e4e0e6;
            border-radius: 10px;
            outline: none;
            font-size: 14px;
            color: var(--dark);
            background: white;
            transition: .2s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(255, 65, 108, .1);
        }

        textarea {
            resize: vertical;
            min-height: 85px;
        }

        .gender-options {
            display: flex;
            gap: 10px;
        }

        .gender-option {
            flex: 1;
        }

        .gender-option input {
            display: none;
        }

        .gender-option span {
            display: block;
            text-align: center;
            padding: 11px 5px;
            border: 1px solid #e4e0e6;
            border-radius: 10px;
            font-size: 13px;
            cursor: pointer;
            transition: .2s;
        }

        .gender-option input:checked + span {
            border-color: var(--primary);
            background: #fff0f4;
            color: var(--primary);
            font-weight: bold;
        }

        .interests {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }

        .interest input {
            display: none;
        }

        .interest span {
            display: inline-block;
            padding: 9px 13px;
            border-radius: 20px;
            background: #f5f2f5;
            color: #555;
            font-size: 12px;
            cursor: pointer;
            border: 1px solid transparent;
            transition: .2s;
        }

        .interest input:checked + span {
            background: #fff0f4;
            color: var(--primary);
            border-color: var(--primary);
        }

        .photo-area {
            display: flex;
            align-items: center;
            gap: 18px;
            padding: 15px;
            border: 1px dashed #e2a5b7;
            background: #fff8fa;
            border-radius: 12px;
        }

        .photo-preview {
            width: 75px;
            height: 75px;
            border-radius: 50%;
            background: #ffe1e9;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            flex-shrink: 0;
            font-size: 30px;
        }

        .photo-preview img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .photo-area p {
            font-size: 12px;
            color: var(--gray);
            margin-top: 5px;
        }

        .photo-area input {
            margin-top: 8px;
            padding: 5px;
            border: none;
            font-size: 12px;
        }

        .password-wrapper {
            position: relative;
        }

        .password-wrapper input {
            padding-right: 45px;
        }

        .toggle-password {
            position: absolute;
            right: 12px;
            top: 50%;
            transform: translateY(-50%);
            cursor: pointer;
            font-size: 18px;
            user-select: none;
        }

        .terms {
            display: flex;
            align-items: flex-start;
            gap: 9px;
            font-size: 12px;
            color: var(--gray);
            margin: 10px 0 18px;
            line-height: 1.5;
        }

        .terms input {
            width: auto;
            margin-top: 3px;
            accent-color: var(--primary);
        }

        .terms a {
            color: var(--primary);
            text-decoration: none;
        }

        .buttons {
            display: flex;
            gap: 12px;
            margin-top: 15px;
        }

        button {
            border: none;
            cursor: pointer;
            font-size: 14px;
            font-weight: 700;
            border-radius: 10px;
            padding: 14px;
            transition: .2s;
        }

        .btn-primary {
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            color: white;
            flex: 1;
            box-shadow: 0 5px 15px rgba(255, 65, 108, .2);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(255, 65, 108, .3);
        }

        .btn-secondary {
            background: #f2eff3;
            color: #555;
            min-width: 100px;
        }

        .login {
            text-align: center;
            margin-top: 22px;
            font-size: 13px;
            color: var(--gray);
        }

        .login a {
            color: var(--primary);
            font-weight: bold;
            text-decoration: none;
        }

        .error {
            display: none;
            font-size: 12px;
            color: #e53957;
            margin-top: 6px;
        }

        /* Sucesso */

        .success-screen {
            display: none;
            text-align: center;
            padding: 35px 10px;
            animation: fade .4s;
        }

        .success-icon {
            width: 90px;
            height: 90px;
            border-radius: 50%;
            background: #fff0f4;
            color: var(--primary);
            font-size: 45px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 25px;
        }

        .success-screen h2 {
            font-size: 28px;
            color: var(--dark);
            margin-bottom: 12px;
        }

        .success-screen p {
            color: var(--gray);
            font-size: 14px;
            line-height: 1.7;
            margin-bottom: 25px;
        }

        .profile-card {
            background: #fff7fa;
            border-radius: 15px;
            padding: 18px;
            margin-bottom: 25px;
            text-align: left;
        }

        .profile-card h3 {
            color: var(--primary);
            margin-bottom: 8px;
        }

        .profile-card p {
            margin: 5px 0;
            font-size: 13px;
        }

        @media (max-width: 800px) {
            .container {
                grid-template-columns: 1fr;
                max-width: 520px;
            }

            .banner {
                padding: 25px 30px;
                min-height: 190px;
            }

            .banner-content {
                margin: 25px 0;
            }

            .banner-content h1 {
                font-size: 28px;
            }

            .banner-content p {
                font-size: 13px;
            }

            .heart {
                display: none;
            }

            .banner-footer {
                display: none;
            }

            .form-area {
                padding: 30px 25px;
            }
        }

        @media (max-width: 400px) {
            .form-row {
                grid-template-columns: 1fr;
                gap: 0;
            }

            .gender-options {
                flex-wrap: wrap;
            }

            .form-area {
                padding: 25px 18px;
            }
        }
    </style>
</head>

<body>

<div class="container">

    <aside class="banner">
        <div class="logo">Conecta<span>❤️</span></div>

        <div class="banner-content">
            <div class="heart">💗</div>
            <h1>Seu próximo capítulo começa aqui.</h1>
            <p>
                Conheça pessoas incríveis, descubra novas conexões
                e encontre alguém que combine com você.
            </p>
        </div>

        <div class="banner-footer">
            Feito para aproximar corações. ❤️
        </div>
    </aside>

    <main class="form-area">

        <div id="registration">

            <div class="form-header">
                <h2>Crie sua conta</h2>
                <p>Entre para conhecer pessoas e criar conexões reais.</p>
            </div>

            <div class="progress-container">
                <div class="progress-info">
                    <span id="stepText">Etapa 1 de 3</span>
                    <span id="progressPercent">33%</span>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" id="progressFill"></div>
                </div>
            </div>

            <form id="registerForm">

                <!-- ETAPA 1 -->

                <section class="form-step active" data-step="1">

                    <div class="field">
                        <label for="name">Nome completo</label>
                        <input type="text" id="name" placeholder="Como podemos te chamar?" required>
                    </div>

                    <div class="form-row">
                        <div class="field">
                            <label for="birth">Data de nascimento</label>
                            <input type="date" id="birth" required>
                        </div>

                        <div class="field">
                            <label for="city">Cidade</label>
                            <input type="text" id="city" placeholder="Sua cidade" required>
                        </div>
                    </div>

                    <div class="field">
                        <label>Eu sou</label>
                        <div class="gender-options">
                            <label class="gender-option">
                                <input type="radio" name="gender" value="Homem" required>
                                <span>Homem</span>
                            </label>

                            <label class="gender-option">
                                <input type="radio" name="gender" value="Mulher">
                                <span>Mulher</span>
                            </label>

                            <label class="gender-option">
                                <input type="radio" name="gender" value="Outro">
                                <span>Outro</span>
                            </label>
                        </div>
                    </div>

                    <div class="field">
                        <label for="looking">Estou procurando</label>
                        <select id="looking" required>
                            <option value="">Selecione uma opção</option>
                            <option>Homens</option>
                            <option>Mulheres</option>
                            <option>Todos</option>
                        </select>
                    </div>

                    <div class="buttons">
                        <button type="button" class="btn-primary" onclick="nextStep()">
                            Continuar →
                        </button>
                    </div>

                </section>

                <!-- ETAPA 2 -->

                <section class="form-step" data-step="2">

                    <div class="field">
                        <label for="bio">Conte um pouco sobre você</label>
                        <textarea id="bio" maxlength="250"
                            placeholder="Seus hobbies, personalidade, o que gosta de fazer..."></textarea>
                        <div style="text-align:right;font-size:11px;color:#999;margin-top:5px;">
                            <span id="charCount">0</span>/250 caracteres
                        </div>
                    </div>

                    <div class="field">
                        <label>Quais são seus interesses?</label>
                        <div class="interests">
                            <label class="interest"><input type="checkbox" value="Música"><span>🎵 Música</span></label>
                            <label class="interest"><input type="checkbox" value="Viagens"><span>✈️ Viagens</span></label>
                            <label class="interest"><input type="checkbox" value="Academia"><span>💪 Academia</span></label>
                            <label class="interest"><input type="checkbox" value="Cinema"><span>🎬 Cinema</span></label>
                            <label class="interest"><input type="checkbox" value="Gastronomia"><span>🍕 Gastronomia</span></label>
                            <label class="interest"><input type="checkbox" value="Esportes"><span>⚽ Esportes</span></label>
                            <label class="interest"><input type="checkbox" value="Livros"><span>📚 Livros</span></label>
                            <label class="interest"><input type="checkbox" value="Natureza"><span>🌿 Natureza</span></label>
                            <label class="interest"><input type="checkbox" value="Games"><span>🎮 Games</span></label>
                            <label class="interest"><input type="checkbox" value="Pets"><span>🐶 Pets</span></label>
                        </div>
                    </div>

                    <div class="field">
                        <label for="relationship">O que você busca?</label>
                        <select id="relationship" required>
                            <option value="">Selecione uma opção</option>
                            <option>Relacionamento sério</option>
                            <option>Conhecer novas pessoas</option>
                            <option>Amizade</option>
                            <option>Algo casual</option>
                            <option>Deixar acontecer</option>
                        </select>
                    </div>

                    <div class="field">
                        <label>Foto de perfil</label>
                        <div class="photo-area">
                            <div class="photo-preview" id="photoPreview">📷</div>
                            <div>
                                <strong style="font-size:13px;">Adicione uma foto</strong>
                                <p>Escolha uma imagem para seu perfil.</p>
                                <input type="file" id="photo" accept="image/*">
                            </div>
                        </div>
                    </div>

                    <div class="buttons">
                        <button type="button" class="btn-secondary" onclick="prevStep()">← Voltar</button>
                        <button type="button" class="btn-primary" onclick="nextStep()">Continuar →</button>
                    </div>

                </section>

                <!-- ETAPA 3 -->

                <section class="form-step" data-step="3">

                    <div class="field">
                        <label for="email">Seu melhor e-mail</label>
                        <input type="email" id="email" placeholder="exemplo@email.com" required>
                    </div>

                    <div class="field">
                        <label for="password">Crie uma senha</label>
                        <div class="password-wrapper">
                            <input type="password" id="password" minlength="6"
                                placeholder="Mínimo de 6 caracteres" required>
                            <span class="toggle-password" onclick="togglePassword('password',this)">👁</span>
                        </div>
                    </div>

                    <div class="field">
                        <label for="confirmPassword">Confirme sua senha</label>
                        <div class="password-wrapper">
                            <input type="password" id="confirmPassword"
                                placeholder="Digite a senha novamente" required>
                            <span class="toggle-password" onclick="togglePassword('confirmPassword',this)">👁</span>
                        </div>
                        <div class="error" id="passwordError">As senhas não coincidem.</div>
                    </div>

                    <label class="terms">
                        <input type="checkbox" id="terms" required>
                        <span>
                            Li e aceito os <a href="#" onclick="showTerms(event)">Termos de Uso</a>
                            e a <a href="#" onclick="showPrivacy(event)">Política de Privacidade</a>.
                            Confirmo que tenho 18 anos ou mais.
                        </span>
                    </label>

                    <div class="buttons">
                        <button type="button" class="btn-secondary" onclick="prevStep()">← Voltar</button>
                        <button type="submit" class="btn-primary">Criar minha conta ❤️</button>
                    </div>

                </section>

            </form>

            <div class="login">
                Já tem uma conta? <a href="#" onclick="showLogin(event)">Fazer login</a>
            </div>

        </div>

        <!-- TELA DE SUCESSO -->

        <div class="success-screen" id="successScreen">

            <div class="success-icon">💖</div>

            <h2>Conta criada!</h2>

            <p>
                Parabéns! Seu cadastro foi concluído com sucesso.
                Prepare-se para conhecer pessoas incríveis!
            </p>

            <div class="profile-card">
                <h3>Seu perfil</h3>
                <p><strong>Nome:</strong> <span id="resultName"></span></p>
                <p><strong>Idade:</strong> <span id="resultAge"></span> anos</p>
                <p><strong>Cidade:</strong> <span id="resultCity"></span></p>
                <p><strong>Interesses:</strong> <span id="resultInterests"></span></p>
                <p><strong>Busca:</strong> <span id="resultRelationship"></span></p>
            </div>

            <button class="btn-primary" style="width:100%;" onclick="restart()">
                Voltar ao início ❤️
            </button>

        </div>

    </main>

</div>

<script>
    let currentStep = 1;
    const totalSteps = 3;

    const steps = document.querySelectorAll('.form-step');

    // Configuração de data: somente maiores de 18 anos.
    const birthInput = document.getElementById('birth');

    const today = new Date();
    const maxBirth = new Date(
        today.getFullYear() - 18,
        today.getMonth(),
        today.getDate()
    );

    birthInput.max = maxBirth.toISOString().split('T')[0];

    function updateStep() {
        steps.forEach(step => {
            step.classList.toggle(
                'active',
                Number(step.dataset.step) === currentStep
            );
        });

        const percent = Math.round((currentStep / totalSteps) * 100);

        document.getElementById('progressFill').style.width = percent + '%';
        document.getElementById('progressPercent').textContent = percent + '%';
        document.getElementById('stepText').textContent =
            `Etapa ${currentStep} de ${totalSteps}`;
    }

    function validateStep() {
        const current = document.querySelector(
            `.form-step[data-step="${currentStep}"]`
        );

        const requiredFields = current.querySelectorAll('[required]');

        for (const field of requiredFields) {
            if (field.type === 'radio') {
                const group = current.querySelectorAll(
                    `input[name="${field.name}"]`
                );

                if (![...group].some(input => input.checked)) {
                    alert('Por favor, selecione seu gênero.');
                    return false;
                }
                continue;
            }

            if (field.type === 'checkbox') {
                if (!field.checked) {
                    alert('Você precisa aceitar os termos para continuar.');
                    return false;
                }
                continue;
            }

            if (!field.value.trim() || !field.checkValidity()) {
                field.reportValidity();
                return false;
            }
        }

        if (currentStep === 1) {
            const birth = new Date(birthInput.value + 'T00:00:00');

            if (birth > maxBirth || isNaN(birth.getTime())) {
                alert('Você precisa ter pelo menos 18 anos.');
                return false;
            }
        }

        if (currentStep === 3) {
            const password = document.getElementById('password').value;
            const confirm = document.getElementById('confirmPassword').value;

            if (password !== confirm) {
                document.getElementById('passwordError').style.display = 'block';
                return false;
            }

            document.getElementById('passwordError').style.display = 'none';
        }

        return true;
    }

    function nextStep() {
        if (!validateStep()) return;

        if (currentStep < totalSteps) {
            currentStep++;
            updateStep();
        }
    }

    function prevStep() {
        if (currentStep > 1) {
            currentStep--;
            updateStep();
        }
    }

    function togglePassword(id, element) {
        const input = document.getElementById(id);

        if (input.type === 'password') {
            input.type = 'text';
            element.textContent = '🙈';
        } else {
            input.type = 'password';
            element.textContent = '👁';
        }
    }

    // Contador da biografia
    document.getElementById('bio').addEventListener('input', function() {
        document.getElementById('charCount').textContent = this.value.length;
    });

    // Pré-visualização da foto
    document.getElementById('photo').addEventListener('change', function() {
        const file = this.files[0];

        if (!file) return;

        if (!file.type.startsWith('image/')) {
            alert('Selecione um arquivo de imagem válido.');
            this.value = '';
            return;
        }

        const reader = new FileReader();

        reader.onload = function(event) {
            document.getElementById('photoPreview').innerHTML =
                `<img src="${event.target.result}" alt="Foto de perfil">`;
        };

        reader.readAsDataURL(file);
    });

    // Finalização do cadastro fictício
    document.getElementById('registerForm').addEventListener('submit', function(event) {
        event.preventDefault();

        if (!validateStep()) return;

        const name = document.getElementById('name').value;
        const birth = new Date(birthInput.value + 'T00:00:00');
        const city = document.getElementById('city').value;

        let age = today.getFullYear() - birth.getFullYear();

        const monthDifference = today.getMonth() - birth.getMonth();

        if (
            monthDifference < 0 ||
            (monthDifference === 0 && today.getDate() < birth.getDate())
        ) {
            age--;
        }

        const interests = [...document.querySelectorAll('.interest input:checked')]
            .map(item => item.value);

        document.getElementById('resultName').textContent = name;
        document.getElementById('resultAge').textContent = age;
        document.getElementById('resultCity').textContent = city;

        document.getElementById('resultInterests').textContent =
            interests.length ? interests.join(', ') : 'Não informado';

        document.getElementById('resultRelationship').textContent =
            document.getElementById('relationship').value;

        document.getElementById('registration').style.display = 'none';
        document.getElementById('successScreen').style.display = 'block';
    });

    // Telas demonstrativas
    function showTerms(event) {
        event.preventDefault();
        alert('Termos de Uso: esta é uma demonstração fictícia do aplicativo Conecta.');
    }

    function showPrivacy(event) {
        event.preventDefault();
        alert('Política de Privacidade: os dados deste formulário são utilizados apenas nesta demonstração local.');
    }

    function showLogin(event) {
        event.preventDefault();
        alert('Tela de login demonstrativa. Nenhuma conta real está conectada.');
    }

    function restart() {
        document.getElementById('registerForm').reset();

        document.getElementById('photoPreview').textContent = '📷';
        document.getElementById('charCount').textContent = '0';
        document.getElementById('passwordError').style.display = 'none';

        document.getElementById('successScreen').style.display = 'none';
        document.getElementById('registration').style.display = 'block';

        currentStep = 1;
        updateStep();
    }

    updateStep();
</script>

</body>
</html>
```