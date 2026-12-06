```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Coração Livre | Criar Conta</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
        }

        body {
            min-height: 100vh;
            background: linear-gradient(135deg, #ff416c, #ff4b8b, #ff758c);
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 25px;
            color: #333;
        }

        .container {
            width: 100%;
            max-width: 480px;
            background: #fff;
            border-radius: 24px;
            padding: 35px;
            box-shadow: 0 20px 60px rgba(100, 0, 30, .2);
            animation: aparecer .5s ease;
        }

        @keyframes aparecer {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .logo {
            text-align: center;
            margin-bottom: 25px;
        }

        .logo-icon {
            font-size: 42px;
        }

        .logo h1 {
            color: #ff416c;
            font-size: 29px;
            margin-top: 5px;
        }

        .logo p {
            color: #888;
            font-size: 13px;
            margin-top: 5px;
        }

        .progress-container {
            margin-bottom: 25px;
        }

        .progress-info {
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            color: #888;
            margin-bottom: 8px;
        }

        .progress-bar {
            height: 6px;
            background: #f2e5e9;
            border-radius: 10px;
            overflow: hidden;
        }

        .progress {
            width: 33.33%;
            height: 100%;
            background: linear-gradient(90deg, #ff416c, #ff758c);
            transition: width .3s;
        }

        .step {
            display: none;
            animation: aparecer .3s ease;
        }

        .step.active {
            display: block;
        }

        .step h2 {
            font-size: 21px;
            margin-bottom: 8px;
            color: #292929;
        }

        .step .description {
            font-size: 13px;
            color: #999;
            margin-bottom: 23px;
            line-height: 1.5;
        }

        .form-group {
            margin-bottom: 17px;
        }

        label {
            display: block;
            font-size: 13px;
            font-weight: 600;
            margin-bottom: 7px;
            color: #444;
        }

        input, select, textarea {
            width: 100%;
            padding: 13px 14px;
            border: 1px solid #e5e5e5;
            border-radius: 11px;
            font-size: 14px;
            outline: none;
            background: #fff;
            transition: .2s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: #ff527b;
            box-shadow: 0 0 0 3px rgba(255, 65, 108, .1);
        }

        input[type="file"] {
            padding: 10px;
            font-size: 12px;
        }

        .row {
            display: flex;
            gap: 12px;
        }

        .row .form-group {
            flex: 1;
            min-width: 0;
        }

        .gender-options {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 9px;
        }

        .gender-option {
            border: 1px solid #e5e5e5;
            border-radius: 11px;
            padding: 13px 5px;
            text-align: center;
            cursor: pointer;
            font-size: 12px;
            transition: .2s;
        }

        .gender-option input {
            display: none;
        }

        .gender-option.selected {
            border-color: #ff416c;
            background: #fff0f4;
            color: #ff416c;
            font-weight: bold;
        }

        .interests {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
        }

        .interest {
            border: 1px solid #e5e5e5;
            padding: 9px 13px;
            border-radius: 20px;
            font-size: 12px;
            cursor: pointer;
            transition: .2s;
            background: white;
        }

        .interest.selected {
            background: #fff0f4;
            color: #ff416c;
            border-color: #ff416c;
        }

        .photo-area {
            text-align: center;
            margin: 15px 0 20px;
        }

        .photo-preview {
            width: 125px;
            height: 125px;
            border-radius: 50%;
            margin: 0 auto 12px;
            background: #fff0f4;
            border: 3px dashed #ff9ab2;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            font-size: 38px;
            color: #ff758c;
        }

        .photo-preview img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .photo-area small {
            color: #999;
            font-size: 11px;
        }

        .checkbox-group {
            display: flex;
            gap: 9px;
            align-items: flex-start;
            font-size: 12px;
            color: #777;
            line-height: 1.5;
            margin: 18px 0;
        }

        .checkbox-group input {
            width: auto;
            margin-top: 3px;
            accent-color: #ff416c;
        }

        .buttons {
            display: flex;
            gap: 10px;
            margin-top: 25px;
        }

        button {
            border: none;
            padding: 14px;
            border-radius: 12px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            transition: .2s;
        }

        button:hover {
            transform: translateY(-2px);
        }

        .btn-primary {
            flex: 1;
            color: white;
            background: linear-gradient(90deg, #ff416c, #ff758c);
            box-shadow: 0 5px 15px rgba(255, 65, 108, .2);
        }

        .btn-secondary {
            background: #f3f3f3;
            color: #555;
            padding: 14px 20px;
        }

        .login {
            text-align: center;
            font-size: 12px;
            margin-top: 22px;
            color: #999;
        }

        .login a {
            color: #ff416c;
            text-decoration: none;
            font-weight: bold;
        }

        .success {
            display: none;
            text-align: center;
            padding: 25px 5px;
        }

        .success-icon {
            font-size: 65px;
            margin-bottom: 15px;
        }

        .success h2 {
            color: #ff416c;
            margin-bottom: 10px;
        }

        .success p {
            color: #888;
            font-size: 14px;
            line-height: 1.6;
        }

        .success button {
            width: 100%;
            margin-top: 25px;
        }

        .error {
            display: none;
            color: #e53955;
            font-size: 12px;
            margin-top: 5px;
        }

        @media(max-width: 420px) {
            .container {
                padding: 25px 20px;
            }

            .row {
                gap: 8px;
            }
        }
    </style>
</head>
<body>

<div class="container">

    <div class="logo">
        <div class="logo-icon">❤️</div>
        <h1>Coração Livre</h1>
        <p>Conexões reais começam aqui!</p>
    </div>

    <div id="registration">

        <div class="progress-container">
            <div class="progress-info">
                <span id="stepLabel">Etapa 1 de 3</span>
                <span id="progressPercent">33%</span>
            </div>
            <div class="progress-bar">
                <div class="progress" id="progress"></div>
            </div>
        </div>

        <form id="registerForm">

            <!-- ETAPA 1 -->
            <div class="step active" data-step="1">
                <h2>Vamos nos conhecer! 👋</h2>
                <p class="description">Comece criando sua conta e contando um pouco sobre você.</p>

                <div class="form-group">
                    <label for="nome">Nome completo</label>
                    <input type="text" id="nome" placeholder="Como podemos te chamar?" required>
                </div>

                <div class="form-group">
                    <label for="email">E-mail</label>
                    <input type="email" id="email" placeholder="seuemail@exemplo.com" required>
                </div>

                <div class="form-group">
                    <label for="senha">Senha</label>
                    <input type="password" id="senha" placeholder="Mínimo de 6 caracteres" minlength="6" required>
                </div>

                <div class="form-group">
                    <label for="nascimento">Data de nascimento</label>
                    <input type="date" id="nascimento" required>
                </div>

                <div class="form-group">
                    <label for="cidade">Cidade</label>
                    <input type="text" id="cidade" placeholder="Ex.: Fortaleza - CE" required>
                </div>
            </div>

            <!-- ETAPA 2 -->
            <div class="step" data-step="2">
                <h2>Um pouco sobre você ✨</h2>
                <p class="description">Ajude outras pessoas a conhecerem sua personalidade.</p>

                <div class="form-group">
                    <label>Como você se identifica?</label>
                    <div class="gender-options">
                        <label class="gender-option">
                            <input type="radio" name="genero" value="Masculino" required>
                            👨<br>Homem
                        </label>
                        <label class="gender-option">
                            <input type="radio" name="genero" value="Feminino">
                            👩<br>Mulher
                        </label>
                        <label class="gender-option">
                            <input type="radio" name="genero" value="Outro">
                            🌈<br>Outro
                        </label>
                    </div>
                </div>

                <div class="form-group">
                    <label for="orientacao">Quem você gostaria de conhecer?</label>
                    <select id="orientacao" required>
                        <option value="">Selecione uma opção</option>
                        <option>Homens</option>
                        <option>Mulheres</option>
                        <option>Todos</option>
                    </select>
                </div>

                <div class="row">
                    <div class="form-group">
                        <label for="altura">Altura (cm)</label>
                        <input type="number" id="altura" placeholder="170" min="100" max="250">
                    </div>
                    <div class="form-group">
                        <label for="profissao">Profissão</label>
                        <input type="text" id="profissao" placeholder="Sua profissão">
                    </div>
                </div>

                <div class="form-group">
                    <label for="bio">Fale um pouco sobre você</label>
                    <textarea id="bio" rows="3" maxlength="250" placeholder="Conte seus hobbies, sonhos e o que te faz feliz..."></textarea>
                    <small style="color:#aaa;">Máximo de 250 caracteres.</small>
                </div>
            </div>

            <!-- ETAPA 3 -->
            <div class="step" data-step="3">
                <h2>Seu perfil está quase pronto! 💖</h2>
                <p class="description">Adicione uma foto e escolha seus interesses.</p>

                <div class="photo-area">
                    <div class="photo-preview" id="photoPreview">
                        📷
                    </div>
                    <label for="foto" style="color:#ff416c;cursor:pointer;">+ Adicionar foto de perfil</label>
                    <input type="file" id="foto" accept="image/*" style="display:none;">
                    <small>Escolha uma foto para seu perfil.</small>
                </div>

                <div class="form-group">
                    <label>Quais são seus interesses?</label>
                    <p style="font-size:11px;color:#999;margin-bottom:12px;">Escolha pelo menos um.</p>

                    <div class="interests">
                        <span class="interest">🎵 Música</span>
                        <span class="interest">✈️ Viagens</span>
                        <span class="interest">🏋️ Academia</span>
                        <span class="interest">🍕 Gastronomia</span>
                        <span class="interest">🎬 Filmes</span>
                        <span class="interest">📚 Leitura</span>
                        <span class="interest">🐶 Animais</span>
                        <span class="interest">🎮 Games</span>
                        <span class="interest">🏖️ Praia</span>
                        <span class="interest">🌿 Natureza</span>
                        <span class="interest">💃 Dança</span>
                        <span class="interest">📸 Fotografia</span>
                    </div>
                </div>

                <div class="form-group" style="margin-top:20px;">
                    <label for="relacionamento">O que você procura?</label>
                    <select id="relacionamento" required>
                        <option value="">Selecione uma opção</option>
                        <option>Relacionamento sério</option>
                        <option>Algo casual</option>
                        <option>Amizades</option>
                        <option>Conhecer pessoas novas</option>
                        <option>Deixar acontecer</option>
                    </select>
                </div>

                <div class="checkbox-group">
                    <input type="checkbox" id="termos" required>
                    <label for="termos" style="font-weight:normal;margin:0;">
                        Concordo com os termos de uso e a política de privacidade e confirmo que tenho 18 anos ou mais.
                    </label>
                </div>
            </div>

            <div class="error" id="errorMessage"></div>

            <div class="buttons">
                <button type="button" class="btn-secondary" id="backBtn" style="display:none;" onclick="changeStep(-1)">
                    Voltar
                </button>
                <button type="button" class="btn-primary" id="nextBtn" onclick="changeStep(1)">
                    Continuar →
                </button>
                <button type="submit" class="btn-primary" id="finishBtn" style="display:none;">
                    Criar minha conta ❤️
                </button>
            </div>

        </form>

        <div class="login">
            Já tem uma conta? <a href="#" onclick="alert('Área de login demonstrativa!');return false;">Entrar</a>
        </div>

    </div>

    <!-- SUCESSO -->
    <div class="success" id="success">
        <div class="success-icon">💖</div>
        <h2>Cadastro realizado!</h2>
        <p>
            Seja muito bem-vindo(a), <strong id="successName"></strong>!<br><br>
            Seu perfil foi criado com sucesso nesta demonstração.
            Agora é hora de conhecer pessoas incríveis!
        </p>
        <button class="btn-primary" onclick="showProfile()">Visualizar meu perfil ✨</button>
    </div>

</div>

<script>
    let currentStep = 1;
    const totalSteps = 3;
    const form = document.getElementById('registerForm');

    function updateScreen() {
        document.querySelectorAll('.step').forEach(step => {
            step.classList.toggle(
                'active',
                Number(step.dataset.step) === currentStep
            );
        });

        const percentage = Math.round((currentStep / totalSteps) * 100);

        document.getElementById('progress').style.width = percentage + '%';
        document.getElementById('progressPercent').textContent = percentage + '%';
        document.getElementById('stepLabel').textContent =
            `Etapa ${currentStep} de ${totalSteps}`;

        document.getElementById('backBtn').style.display =
            currentStep === 1 ? 'none' : 'block';

        document.getElementById('nextBtn').style.display =
            currentStep === totalSteps ? 'none' : 'block';

        document.getElementById('finishBtn').style.display =
            currentStep === totalSteps ? 'block' : 'none';

        document.getElementById('errorMessage').style.display = 'none';
    }

    function validateStep() {
        const activeStep = document.querySelector(
            `.step[data-step="${currentStep}"]`
        );

        const fields = activeStep.querySelectorAll(
            'input[required], select[required], textarea[required]'
        );

        for (const field of fields) {
            if (field.type === 'radio') {
                const checked = activeStep.querySelector(
                    `input[name="${field.name}"]:checked`
                );
                if (!checked) {
                    showError('Selecione uma opção para continuar.');
                    return false;
                }
            } else if (field.type === 'checkbox') {
                if (!field.checked) {
                    showError('Você precisa aceitar os termos para continuar.');
                    return false;
                }
            } else if (!field.value.trim()) {
                field.focus();
                showError('Preencha todos os campos obrigatórios.');
                return false;
            } else if (!field.checkValidity()) {
                field.reportValidity();
                return false;
            }
        }

        if (currentStep === 1) {
            const nascimento = new Date(
                document.getElementById('nascimento').value + 'T00:00:00'
            );

            const hoje = new Date();
            let idade = hoje.getFullYear() - nascimento.getFullYear();

            const aniversarioAindaNaoChegou =
                hoje.getMonth() < nascimento.getMonth() ||
                (hoje.getMonth() === nascimento.getMonth() &&
                 hoje.getDate() < nascimento.getDate());

            if (aniversarioAindaNaoChegou) idade--;

            if (nascimento > hoje || idade < 18) {
                showError('Você precisa ter pelo menos 18 anos para se cadastrar.');
                return false;
            }
        }

        if (currentStep === 3) {
            const interests = document.querySelectorAll('.interest.selected');

            if (interests.length === 0) {
                showError('Escolha pelo menos um interesse.');
                return false;
            }
        }

        return true;
    }

    function showError(message) {
        const error = document.getElementById('errorMessage');
        error.textContent = message;
        error.style.display = 'block';
    }

    function changeStep(direction) {
        if (direction === 1 && !validateStep()) return;

        currentStep += direction;

        if (currentStep < 1) currentStep = 1;
        if (currentStep > totalSteps) currentStep = totalSteps;

        updateScreen();
    }

    // Seleção de gênero
    document.querySelectorAll('.gender-option').forEach(option => {
        option.addEventListener('click', () => {
            document.querySelectorAll('.gender-option').forEach(item => {
                item.classList.remove('selected');
            });

            option.classList.add('selected');
            option.querySelector('input').checked = true;
        });
    });

    // Seleção de interesses
    document.querySelectorAll('.interest').forEach(interest => {
        interest.addEventListener('click', () => {
            interest.classList.toggle('selected');
        });
    });

    // Pré-visualização da foto
    document.getElementById('foto').addEventListener('change', function(event) {
        const file = event.target.files[0];

        if (!file) return;

        if (!file.type.startsWith('image/')) {
            showError('Selecione um arquivo de imagem válido.');
            this.value = '';
            return;
        }

        if (file.size > 5 * 1024 * 1024) {
            showError('A imagem deve ter no máximo 5 MB.');
            this.value = '';
            return;
        }

        const reader = new FileReader();

        reader.onload = function(e) {
            document.getElementById('photoPreview').innerHTML =
                `<img src="${e.target.result}" alt="Foto de perfil">`;
        };

        reader.readAsDataURL(file);
    });

    // Finalização do cadastro
    form.addEventListener('submit', function(event) {
        event.preventDefault();

        if (!validateStep()) return;

        const nome = document.getElementById('nome').value.trim();

        const cadastro = {
            nome: nome,
            email: document.getElementById('email').value,
            cidade: document.getElementById('cidade').value,
            genero: document.querySelector('input[name="genero"]:checked').value,
            interesses: Array.from(
                document.querySelectorAll('.interest.selected')
            ).map(item => item.textContent.trim()),
            objetivo: document.getElementById('relacionamento').value
        };

        // Demonstração: dados fictícios apenas em memória.
        document.getElementById('successName').textContent =
            nome.split(' ')[0];

        document.getElementById('registration').style.display = 'none';
        document.getElementById('success').style.display = 'block';

        window.dadosDemonstracao = cadastro;
    });

    function showProfile() {
        const cadastro = window.dadosDemonstracao;

        if (!cadastro) return;

        alert(
            'PERFIL DEMONSTRATIVO\n\n' +
            'Nome: ' + cadastro.nome + '\n' +
            'E-mail: ' + cadastro.email + '\n' +
            'Cidade: ' + cadastro.cidade + '\n' +
            'Gênero: ' + cadastro.genero + '\n' +
            'Interesses: ' + cadastro.interesses.join(', ') + '\n' +
            'Busca: ' + cadastro.objetivo
        );
    }

    // Impede datas futuras no campo de nascimento
    document.getElementById('nascimento').max =
        new Date().toISOString().split('T')[0];

    updateScreen();
</script>

</body>
</html>
```