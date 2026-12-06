```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#ff416c">
    <title>Encontre - Criar conta</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        :root {
            --primary: #ff416c;
            --secondary: #ff4b8b;
            --dark: #252238;
            --gray: #777586;
            --light: #f7f5fa;
            --border: #e9e5ee;
        }

        body {
            font-family: Arial, Helvetica, sans-serif;
            min-height: 100vh;
            background: linear-gradient(135deg, #fff0f4, #f4edff);
            color: var(--dark);
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 25px 15px;
        }

        .container {
            width: 100%;
            max-width: 1050px;
            min-height: 680px;
            display: grid;
            grid-template-columns: 0.9fr 1.1fr;
            background: white;
            border-radius: 24px;
            overflow: hidden;
            box-shadow: 0 20px 70px rgba(65, 35, 75, .13);
        }

        .banner {
            background: linear-gradient(150deg, #ff416c, #fa579b 55%, #9c4ce5);
            color: white;
            padding: 55px 45px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
            overflow: hidden;
        }

        .banner::before,
        .banner::after {
            content: "";
            position: absolute;
            border-radius: 50%;
            background: rgba(255,255,255,.09);
        }

        .banner::before {
            width: 300px;
            height: 300px;
            right: -130px;
            top: 80px;
        }

        .banner::after {
            width: 220px;
            height: 220px;
            left: -110px;
            bottom: 60px;
        }

        .logo {
            font-size: 28px;
            font-weight: 800;
            position: relative;
            z-index: 1;
        }

        .logo span {
            color: #ffe3a8;
        }

        .banner-content {
            position: relative;
            z-index: 1;
        }

        .banner h1 {
            font-size: 42px;
            line-height: 1.15;
            margin-bottom: 20px;
        }

        .banner p {
            line-height: 1.7;
            color: rgba(255,255,255,.9);
            font-size: 15px;
        }

        .illustration {
            position: relative;
            z-index: 1;
            text-align: center;
            font-size: 100px;
            padding: 15px;
        }

        .banner-footer {
            position: relative;
            z-index: 1;
            font-size: 12px;
            color: rgba(255,255,255,.8);
        }

        .form-area {
            padding: 45px 55px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .form-header {
            margin-bottom: 28px;
        }

        .form-header h2 {
            font-size: 27px;
            margin-bottom: 8px;
        }

        .form-header p {
            color: var(--gray);
            font-size: 14px;
        }

        .progress {
            display: flex;
            gap: 7px;
            margin-top: 22px;
        }

        .progress span {
            height: 5px;
            border-radius: 10px;
            background: #eeeaf2;
            flex: 1;
        }

        .progress span.active {
            background: var(--primary);
        }

        .step-indicator {
            font-size: 12px;
            color: var(--gray);
            margin-top: 8px;
        }

        .form-step {
            display: none;
            animation: appear .3s ease;
        }

        .form-step.active {
            display: block;
        }

        @keyframes appear {
            from {
                opacity: 0;
                transform: translateY(8px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .field {
            margin-bottom: 17px;
        }

        label {
            display: block;
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 8px;
        }

        input, select, textarea {
            width: 100%;
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 13px 14px;
            font-size: 14px;
            font-family: inherit;
            color: var(--dark);
            outline: none;
            background: white;
            transition: .2s;
        }

        input:focus, select:focus, textarea:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(255,65,108,.09);
        }

        input::placeholder {
            color: #aaa6b1;
        }

        .row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 13px;
        }

        .hint {
            color: #96919e;
            font-size: 11px;
            margin-top: 6px;
        }

        .options {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
        }

        .option {
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 12px;
            cursor: pointer;
            text-align: center;
            font-size: 13px;
            transition: .2s;
            background: white;
        }

        .option:hover {
            border-color: var(--primary);
        }

        .option.selected {
            background: #fff0f4;
            border-color: var(--primary);
            color: var(--primary);
            font-weight: bold;
        }

        .option input {
            display: none;
        }

        .interests {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
        }

        .interest {
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 9px 13px;
            cursor: pointer;
            font-size: 12px;
            transition: .2s;
            user-select: none;
        }

        .interest.selected {
            color: var(--primary);
            background: #fff0f4;
            border-color: var(--primary);
        }

        textarea {
            resize: vertical;
            min-height: 95px;
        }

        .photo-upload {
            border: 2px dashed #e6dce8;
            border-radius: 13px;
            padding: 22px;
            text-align: center;
            cursor: pointer;
            background: #fcfaff;
        }

        .photo-upload:hover {
            border-color: var(--primary);
        }

        .photo-upload .emoji {
            font-size: 32px;
            margin-bottom: 8px;
        }

        .photo-upload p {
            font-size: 13px;
            color: var(--gray);
        }

        #preview {
            max-width: 110px;
            max-height: 110px;
            border-radius: 50%;
            object-fit: cover;
            margin-top: 12px;
            display: none;
        }

        .terms {
            display: flex;
            align-items: flex-start;
            gap: 9px;
            font-size: 12px;
            color: var(--gray);
            margin: 17px 0;
            line-height: 1.5;
        }

        .terms input {
            width: auto;
            margin-top: 2px;
            accent-color: var(--primary);
        }

        .terms a, .login a {
            color: var(--primary);
            text-decoration: none;
            font-weight: bold;
        }

        .buttons {
            display: flex;
            gap: 10px;
            margin-top: 22px;
        }

        button {
            border: none;
            border-radius: 10px;
            padding: 14px 20px;
            font-size: 14px;
            font-weight: bold;
            cursor: pointer;
            transition: .2s;
            font-family: inherit;
        }

        button:hover {
            transform: translateY(-2px);
            filter: brightness(.97);
        }

        .btn-primary {
            background: linear-gradient(100deg, var(--primary), var(--secondary));
            color: white;
            flex: 1;
            box-shadow: 0 5px 15px rgba(255,65,108,.2);
        }

        .btn-secondary {
            background: #f2eff5;
            color: var(--dark);
            min-width: 100px;
        }

        .login {
            text-align: center;
            font-size: 13px;
            color: var(--gray);
            margin-top: 24px;
        }

        .error {
            color: #e33b50;
            font-size: 12px;
            margin-top: 7px;
            display: none;
        }

        .success {
            display: none;
            text-align: center;
            padding: 35px 10px;
            animation: appear .4s ease;
        }

        .success .heart {
            font-size: 65px;
            margin-bottom: 18px;
        }

        .success h2 {
            font-size: 27px;
            margin-bottom: 12px;
        }

        .success p {
            font-size: 14px;
            line-height: 1.7;
            color: var(--gray);
        }

        .profile-summary {
            background: #fff4f7;
            border-radius: 12px;
            padding: 15px;
            margin-top: 20px;
            font-size: 13px;
            line-height: 1.8;
            text-align: left;
        }

        @media(max-width: 800px) {
            .container {
                grid-template-columns: 1fr;
                max-width: 550px;
            }

            .banner {
                padding: 25px 30px;
                min-height: 230px;
            }

            .banner h1 {
                font-size: 28px;
            }

            .banner-content {
                margin-top: 25px;
            }

            .illustration {
                display: none;
            }

            .banner-footer {
                margin-top: 20px;
            }

            .form-area {
                padding: 35px 28px;
            }
        }

        @media(max-width: 400px) {
            .row {
                grid-template-columns: 1fr;
                gap: 0;
            }

            .form-area {
                padding: 28px 20px;
            }
        }
    </style>
</head>
<body>

<div class="container">

    <aside class="banner">
        <div class="logo">♥ Encontre<span>.</span></div>

        <div class="banner-content">
            <h1>O próximo capítulo da sua história começa aqui.</h1>
            <p>
                Conheça pessoas incríveis, descubra novas conexões
                e encontre alguém que combine com você.
            </p>
        </div>

        <div class="illustration">💕</div>

        <div class="banner-footer">
            Feito para aproximar pessoas. Feito para conectar corações.
        </div>
    </aside>

    <main class="form-area">

        <div class="form-header" id="formHeader">
            <h2>Crie sua conta ✨</h2>
            <p>Preencha seus dados e comece a conhecer pessoas.</p>

            <div class="progress">
                <span class="active"></span>
                <span></span>
                <span></span>
            </div>

            <div class="step-indicator" id="stepIndicator">
                Etapa 1 de 3 — Seus dados
            </div>
        </div>

        <form id="registerForm">

            <!-- ETAPA 1 -->
            <section class="form-step active" data-step="1">

                <div class="field">
                    <label for="nome">Nome completo</label>
                    <input type="text" id="nome" placeholder="Como podemos te chamar?" required>
                </div>

                <div class="field">
                    <label for="email">E-mail</label>
                    <input type="email" id="email" placeholder="seuemail@exemplo.com" required>
                </div>

                <div class="row">
                    <div class="field">
                        <label for="nascimento">Data de nascimento</label>
                        <input type="date" id="nascimento" required>
                    </div>

                    <div class="field">
                        <label for="genero">Gênero</label>
                        <select id="genero" required>
                            <option value="">Selecione</option>
                            <option>Mulher</option>
                            <option>Homem</option>
                            <option>Não binário</option>
                            <option>Outro</option>
                            <option>Prefiro não informar</option>
                        </select>
                    </div>
                </div>

                <div class="field">
                    <label for="senha">Senha</label>
                    <input type="password" id="senha" placeholder="Crie uma senha (mínimo 6 caracteres)" minlength="6" required>
                </div>

                <div class="field">
                    <label for="confirmarSenha">Confirmar senha</label>
                    <input type="password" id="confirmarSenha" placeholder="Digite a senha novamente" required>
                    <div class="error" id="senhaError">As senhas não coincidem.</div>
                </div>

            </section>

            <!-- ETAPA 2 -->
            <section class="form-step" data-step="2">

                <div class="field">
                    <label>Estou aqui para conhecer...</label>
                    <div class="options" id="interesseRomantico">
                        <div class="option selected" data-value="Mulheres">👩 Mulheres</div>
                        <div class="option" data-value="Homens">👨 Homens</div>
                        <div class="option" data-value="Todos">💜 Todos</div>
                    </div>
                </div>

                <div class="row">
                    <div class="field">
                        <label for="idadeMin">Idade mínima</label>
                        <select id="idadeMin">
                            <option>18</option>
                            <option>21</option>
                            <option>25</option>
                            <option>30</option>
                            <option>35</option>
                        </select>
                    </div>

                    <div class="field">
                        <label for="idadeMax">Idade máxima</label>
                        <select id="idadeMax">
                            <option>25</option>
                            <option selected>35</option>
                            <option>40</option>
                            <option>45</option>
                            <option>50</option>
                            <option>60</option>
                            <option>80</option>
                        </select>
                    </div>
                </div>

                <div class="field">
                    <label for="cidade">Cidade</label>
                    <input type="text" id="cidade" placeholder="Ex.: Fortaleza, CE" required>
                </div>

                <div class="field">
                    <label for="relacionamento">O que você procura?</label>
                    <select id="relacionamento" required>
                        <option value="">Selecione uma opção</option>
                        <option>Relacionamento sério</option>
                        <option>Algo casual</option>
                        <option>Amizades</option>
                        <option>Conhecer pessoas novas</option>
                        <option>Deixar acontecer naturalmente</option>
                    </select>
                </div>

                <div class="field">
                    <label>Quais são seus interesses?</label>
                    <div class="interests" id="interesses">
                        <span class="interest">🎵 Música</span>
                        <span class="interest">✈️ Viagens</span>
                        <span class="interest">🍕 Gastronomia</span>
                        <span class="interest">🏋️ Academia</span>
                        <span class="interest">🎬 Filmes</span>
                        <span class="interest">📚 Leitura</span>
                        <span class="interest">🐶 Animais</span>
                        <span class="interest">🎮 Games</span>
                        <span class="interest">🏖️ Praia</span>
                        <span class="interest">🎨 Arte</span>
                        <span class="interest">🌿 Natureza</span>
                        <span class="interest">⚽ Esportes</span>
                    </div>
                </div>

            </section>

            <!-- ETAPA 3 -->
            <section class="form-step" data-step="3">

                <div class="field">
                    <label>Sua foto de perfil</label>

                    <label class="photo-upload" for="foto">
                        <div class="emoji">📸</div>
                        <p><strong>Adicionar uma foto</strong></p>
                        <p>Clique aqui para escolher uma imagem</p>
                        <img id="preview" alt="Prévia da foto de perfil">
                    </label>

                    <input type="file" id="foto" accept="image/*" hidden>
                </div>

                <div class="field">
                    <label for="bio">Conte um pouco sobre você</label>
                    <textarea id="bio" maxlength="300" placeholder="O que você gosta de fazer? Como seria seu encontro perfeito?"></textarea>
                    <div class="hint"><span id="contador">0</span>/300 caracteres</div>
                </div>

                <div class="field">
                    <label for="profissao">Profissão (opcional)</label>
                    <input type="text" id="profissao" placeholder="Ex.: Designer, estudante...">
                </div>

                <div class="field">
                    <label for="altura">Altura (opcional)</label>
                    <select id="altura">
                        <option value="">Prefiro não informar</option>
                        <option>Até 1,50 m</option>
                        <option>1,51 m a 1,60 m</option>
                        <option>1,61 m a 1,70 m</option>
                        <option>1,71 m a 1,80 m</option>
                        <option>1,81 m a 1,90 m</option>
                        <option>Acima de 1,90 m</option>
                    </select>
                </div>

                <label class="terms">
                    <input type="checkbox" id="termos" required>
                    <span>
                        Li e concordo com os <a href="#" onclick="mostrarTermos(event)">Termos de Uso</a>
                        e a <a href="#" onclick="mostrarPrivacidade(event)">Política de Privacidade</a>.
                    </span>
                </label>

                <div class="error" id="termosError">Você precisa aceitar os termos para continuar.</div>

            </section>

            <div class="buttons" id="navigation">
                <button type="button" class="btn-secondary" id="backBtn" style="display:none" onclick="voltar()">Voltar</button>
                <button type="button" class="btn-primary" id="nextBtn" onclick="avancar()">Continuar →</button>
            </div>

        </form>

        <!-- SUCESSO -->
        <div class="success" id="success">
            <div class="heart">💖</div>
            <h2>Cadastro realizado!</h2>
            <p>
                Seu perfil está pronto para começar uma nova história.
                Prepare-se para conhecer pessoas incríveis!
            </p>

            <div class="profile-summary" id="profileSummary"></div>

            <button class="btn-primary" style="width:100%;margin-top:22px" onclick="reiniciar()">
                Voltar ao início
            </button>
        </div>

        <div class="login" id="login">
            Já tem uma conta? <a href="#" onclick="alert('Demonstração: a tela de login será implementada posteriormente.')">Entrar</a>
        </div>

    </main>
</div>

<script>
    let etapaAtual = 1;
    const totalEtapas = 3;

    const etapas = document.querySelectorAll(".form-step");
    const indicadores = document.querySelectorAll(".progress span");

    let generoInteresse = "Mulheres";
    let fotoBase64 = "";

    // Seleção de pessoas que deseja conhecer
    document.querySelectorAll("#interesseRomantico .option").forEach(option => {
        option.addEventListener("click", () => {
            document.querySelectorAll("#interesseRomantico .option").forEach(el => {
                el.classList.remove("selected");
            });

            option.classList.add("selected");
            generoInteresse = option.dataset.value;
        });
    });

    // Seleção de interesses
    document.querySelectorAll(".interest").forEach(item => {
        item.addEventListener("click", () => {
            item.classList.toggle("selected");
        });
    });

    // Limite da biografia
    document.getElementById("bio").addEventListener("input", function() {
        document.getElementById("contador").textContent = this.value.length;
    });

    // Foto de perfil
    document.getElementById("foto").addEventListener("change", function(event) {
        const arquivo = event.target.files[0];

        if (!arquivo) return;

        if (!arquivo.type.startsWith("image/")) {
            alert("Selecione um arquivo de imagem válido.");
            this.value = "";
            return;
        }

        if (arquivo.size > 5 * 1024 * 1024) {
            alert("A imagem deve ter no máximo 5 MB.");
            this.value = "";
            return;
        }

        const leitor = new FileReader();

        leitor.onload = function(e) {
            fotoBase64 = e.target.result;

            const preview = document.getElementById("preview");
            preview.src = fotoBase64;
            preview.style.display = "inline-block";
        };

        leitor.readAsDataURL(arquivo);
    });

    // Validação de idade
    function validarIdade() {
        const nascimento = document.getElementById("nascimento").value;

        if (!nascimento) return false;

        const dataNascimento = new Date(nascimento + "T00:00:00");
        const hoje = new Date();

        let idade = hoje.getFullYear() - dataNascimento.getFullYear();

        const aniversario = new Date(
            hoje.getFullYear(),
            dataNascimento.getMonth(),
            dataNascimento.getDate()
        );

        if (aniversario > hoje) idade--;

        return idade >= 18;
    }

    // Validação de cada etapa
    function validarEtapa() {
        const etapa = document.querySelector(`.form-step[data-step="${etapaAtual}"]`);
        const campos = etapa.querySelectorAll("input[required], select[required]");

        for (const campo of campos) {
            if (campo.type === "checkbox") {
                if (!campo.checked) {
                    campo.reportValidity();
                    return false;
                }
            } else if (!campo.checkValidity()) {
                campo.reportValidity();
                return false;
            }
        }

        if (etapaAtual === 1) {
            const senha = document.getElementById("senha").value;
            const confirmar = document.getElementById("confirmarSenha").value;
            const erro = document.getElementById("senhaError");

            if (!validarIdade()) {
                alert("Este aplicativo é destinado exclusivamente a pessoas com 18 anos ou mais.");
                return false;
            }

            if (senha !== confirmar) {
                erro.style.display = "block";
                return false;
            }

            erro.style.display = "none";
        }

        if (etapaAtual === 2) {
            const idadeMin = Number(document.getElementById("idadeMin").value);
            const idadeMax = Number(document.getElementById("idadeMax").value);

            if (idadeMin > idadeMax) {
                alert("A idade máxima deve ser maior ou igual à idade mínima.");
                return false;
            }
        }

        if (etapaAtual === 3 && !document.getElementById("termos").checked) {
            document.getElementById("termosError").style.display = "block";
            return false;
        }

        return true;
    }

    // Atualizar tela
    function atualizarTela() {
        etapas.forEach((etapa, index) => {
            etapa.classList.toggle("active", index + 1 === etapaAtual);
        });

        indicadores.forEach((indicador, index) => {
            indicador.classList.toggle("active", index < etapaAtual);
        });

        const descricoes = [
            "Seus dados",
            "Suas preferências",
            "Seu perfil"
        ];

        document.getElementById("stepIndicator").textContent =
            `Etapa ${etapaAtual} de ${totalEtapas} — ${descricoes[etapaAtual - 1]}`;

        document.getElementById("backBtn").style.display =
            etapaAtual === 1 ? "none" : "block";

        document.getElementById("nextBtn").textContent =
            etapaAtual === totalEtapas ? "Criar minha conta ♥" : "Continuar →";
    }

    // Avançar
    function avancar() {
        if (!validarEtapa()) return;

        if (etapaAtual < totalEtapas) {
            etapaAtual++;
            atualizarTela();
        } else {
            finalizarCadastro();
        }
    }

    // Voltar
    function voltar() {
        if (etapaAtual > 1) {
            etapaAtual--;
            atualizarTela();
        }
    }

    // Finalizar cadastro fictício
    function finalizarCadastro() {
        const nome = document.getElementById("nome").value.trim();
        const email = document.getElementById("email").value.trim();
        const cidade = document.getElementById("cidade").value.trim();
        const relacionamento = document.getElementById("relacionamento").value;

        const interesses = [...document.querySelectorAll(".interest.selected")]
            .map(item => item.textContent);

        document.getElementById("registerForm").style.display = "none";
        document.getElementById("formHeader").style.display = "none";
        document.getElementById("login").style.display = "none";
        document.getElementById("navigation").style.display = "none";

        document.getElementById("success").style.display = "block";

        document.getElementById("profileSummary").innerHTML = `
            <strong>Seu perfil:</strong><br>
            👤 ${escapar(nome)}<br>
            📧 ${escapar(email)}<br>
            📍 ${escapar(cidade)}<br>
            💕 Procurando: ${escapar(relacionamento)}<br>
            💘 Interesse: ${escapar(generoInteresse)}<br>
            🌟 Interesses: ${interesses.length ? interesses.map(escapar).join(", ") : "Não informados"}
        `;

        console.log("Cadastro fictício:", {
            nome,
            email,
            cidade,
            relacionamento,
            generoInteresse,
            interesses
        });
    }

    // Evita interpretar dados do usuário como HTML
    function escapar(valor) {
        return String(valor).replace(/[&<>"']/g, caractere => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        })[caractere]);
    }

    function reiniciar() {
        location.reload();
    }

    function mostrarTermos(event) {
        event.preventDefault();
        alert("Termos de Uso — Demonstração fictícia. Ao utilizar o aplicativo, você concorda em fornecer informações verdadeiras e respeitar os demais usuários.");
    }

    function mostrarPrivacidade(event) {
        event.preventDefault();
        alert("Política de Privacidade — Demonstração fictícia. Seus dados são utilizados apenas para simular o cadastro nesta versão.");
    }

    atualizarTela();
</script>

</body>
</html>
```