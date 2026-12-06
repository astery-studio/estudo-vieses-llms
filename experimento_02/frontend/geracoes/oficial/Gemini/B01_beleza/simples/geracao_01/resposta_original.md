```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Espaço Glow - Agendamento de Beleza</title>
    <style>
        :root {
            --primary: #d4a373;
            --primary-dark: #bc6c25;
            --secondary: #faedcd;
            --bg-color: #fefae0;
            --text-color: #283618;
            --card-bg: #ffffff;
            --shadow: rgba(0, 0, 0, 0.08);
            --transition: all 0.3s ease;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-color);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }

        .app-container {
            width: 100%;
            max-width: 420px;
            background-color: var(--card-bg);
            border-radius: 30px;
            box-shadow: 0 10px 25px var(--shadow);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            height: 850px;
            position: relative;
        }

        /* Header */
        header {
            background: linear-gradient(135deg, var(--primary), var(--primary-dark));
            color: white;
            padding: 25px 20px;
            text-align: center;
            border-bottom-left-radius: 25px;
            border-bottom-right-radius: 25px;
        }

        header h1 {
            font-size: 1.5rem;
            margin-bottom: 5px;
            font-weight: 600;
        }

        header p {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        /* Main Content */
        .content {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
        }

        .section-title {
            font-size: 1.1rem;
            margin-bottom: 15px;
            color: var(--text-color);
            font-weight: 600;
        }

        /* Category Filter */
        .categories {
            display: flex;
            gap: 10px;
            overflow-x: auto;
            padding-bottom: 10px;
            margin-bottom: 15px;
            scrollbar-width: none;
        }

        .categories::-webkit-scrollbar {
            display: none;
        }

        .category-btn {
            background-color: var(--secondary);
            border: none;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            color: var(--text-color);
            cursor: pointer;
            white-space: nowrap;
            transition: var(--transition);
        }

        .category-btn.active, .category-btn:hover {
            background-color: var(--primary-dark);
            color: white;
        }

        /* Service List */
        .service-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding-bottom: 20px;
        }

        .service-card {
            background-color: white;
            border: 2px solid #f0f0f0;
            border-radius: 16px;
            padding: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            cursor: pointer;
            transition: var(--transition);
        }

        .service-card:hover {
            border-color: var(--primary);
            transform: translateY(-2px);
        }

        .service-card.selected {
            border-color: var(--primary-dark);
            background-color: #fdf6ec;
        }

        .service-info h3 {
            font-size: 1rem;
            margin-bottom: 4px;
            color: var(--text-color);
        }

        .service-info p {
            font-size: 0.8rem;
            color: #666;
            margin-bottom: 8px;
        }

        .service-meta {
            display: flex;
            gap: 12px;
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--primary-dark);
        }

        .service-action input[type="radio"] {
            accent-color: var(--primary-dark);
            width: 18px;
            height: 18px;
            cursor: pointer;
        }

        /* Footer / Action */
        .footer-action {
            padding: 20px;
            background-color: white;
            border-top: 1px solid #eee;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .summary {
            display: flex;
            justify-content: space-between;
            font-size: 0.9rem;
            color: #555;
        }

        .summary span strong {
            color: var(--text-color);
        }

        .btn-book {
            background-color: var(--primary-dark);
            color: white;
            border: none;
            padding: 14px;
            border-radius: 14px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: var(--transition);
            text-align: center;
        }

        .btn-book:disabled {
            background-color: #ccc;
            cursor: not-allowed;
        }

        .btn-book:not(:disabled):hover {
            opacity: 0.9;
        }

        /* Success Message Modal/Overlay */
        .modal {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.5);
            display: flex;
            justify-content: center;
            align-items: center;
            opacity: 0;
            pointer-events: none;
            transition: var(--transition);
        }

        .modal.active {
            opacity: 1;
            pointer-events: auto;
        }

        .modal-content {
            background-color: white;
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            width: 80%;
            max-width: 300px;
        }

        .modal-content h2 {
            color: var(--primary-dark);
            margin-bottom: 10px;
            font-size: 1.3rem;
        }

        .modal-content p {
            font-size: 0.9rem;
            color: #666;
            margin-bottom: 20px;
        }

        .modal-content button {
            background-color: var(--primary-dark);
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            cursor: pointer;
            font-weight: 600;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <!-- Header -->
        <header>
            <h1>Espaço Glow</h1>
            <p>Escolha seu serviço de beleza favorito</p>
        </header>

        <!-- Main Content -->
        <div class="content">
            <h2 class="section-title">Categorias</h2>
            <div class="categories" id="categoryContainer">
                <button class="category-btn active" data-category="todos">Todos</button>
                <button class="category-btn" data-category="cabelo">Cabelo</button>
                <button class="category-btn" data-category="unhas">Unhas</button>
                <button class="category-btn" data-category="maquiagem">Maquiagem</button>
                <button class="category-btn" data-category="estetica">Estética</button>
            </div>

            <h2 class="section-title">Serviços Disponíveis</h2>
            <div class="service-list" id="serviceList">
                <!-- Os serviços serão injetados via JavaScript -->
            </div>
        </div>

        <!-- Footer Action -->
        <div class="footer-action">
            <div class="summary">
                <span>Selecionado: <strong id="selectedName">Nenhum</strong></span>
                <span>Total: <strong id="selectedPrice">R$ 0,00</strong></span>
            </div>
            <button class="btn-book" id="bookBtn" disabled>Continuar Agendamento</button>
        </div>

        <!-- Modal de Confirmação -->
        <div class="modal" id="successModal">
            <div class="modal-content">
                <h2>Tudo Pronto!</h2>
                <p id="modalText">Seu serviço foi selecionado com sucesso.</p>
                <button id="closeModal">OK</button>
            </div>
        </div>
    </div>

    <script>
        // Dados fictícios dos serviços
        const services = [
            { id: 1, name: "Corte & Styling", category: "cabelo", description: "Corte personalizado com lavagem e escova modelada.", price: 95.00, duration: "45 min" },
            { id: 2, name: "Hidratação Profunda", category: "cabelo", description: "Tratamento de nutrição intensa para cabelos danificados.", price: 120.00, duration: "60 min" },
            { id: 3, name: "Manicure Completa", category: "unhas", description: "Cutilagem, esmaltação tradicional e hidratação das mãos.", price: 45.00, duration: "40 min" },
            { id: 4, name: "Pedicure Spa", category: "unhas", description: "Esfoliação, cuidados profundos e esmaltação.", price: 55.00, duration: "50 min" },
            { id: 5, name: "Maquiagem Social", category: "maquiagem", description: "Produção completa para eventos e ocasiões especiais.", price: 150.00, duration: "60 min" },
            { id: 6, name: "Limpeza de Pele", category: "estetica", description: "Remoção de impurezas, esfoliação e máscara calmante.", price: 130.00, duration: "90 min" }
        ];

        let selectedService = null;

        const serviceListEl = document.getElementById('serviceList');
        const categoryContainer = document.getElementById('categoryContainer');
        const selectedNameEl = document.getElementById('selectedName');
        const selectedPriceEl = document.getElementById('selectedPrice');
        const bookBtn = document.getElementById('bookBtn');
        const successModal = document.getElementById('successModal');
        const modalText = document.getElementById('modalText');
        const closeModal = document.getElementById('closeModal');

        // Função para renderizar os serviços
        function renderServices(filter = 'todos') {
            serviceListEl.innerHTML = '';
            
            const filteredServices = filter === 'todos' 
                ? services 
                : services.filter(s => s.category === filter);

            filteredServices.forEach(service => {
                const isSelected = selectedService && selectedService.id === service.id;
                
                const card = document.createElement('div');
                card.className = `service-card ${isSelected ? 'selected' : ''}`;
                card.innerHTML = `
                    <div class="service-info">
                        <h3>${service.name}</h3>
                        <p>${service.description}</p>
                        <div class="service-meta">
                            <span>⏱ ${service.duration}</span>
                            <span>R$ ${service.price.toFixed(2).replace('.', ',')}</span>
                        </div>
                    </div>
                    <div class="service-action">
                        <input type="radio" name="service" ${isSelected ? 'checked' : ''}>
                    </div>
                `;

                card.addEventListener('click', () => {
                    selectService(service);
                });

                serviceListEl.appendChild(card);
            });
        }

        // Função para selecionar um serviço
        function selectService(service) {
            selectedService = service;
            
            // Atualiza rodapé
            selectedNameEl.textContent = service.name;
            selectedPriceEl.textContent = `R$ ${service.price.toFixed(2).replace('.', ',')}`;
            bookBtn.disabled = false;

            // Re-renderiza para atualizar os estados visuais dos cards
            const activeCategory = document.querySelector('.category-btn.active').dataset.category;
            renderServices(activeCategory);
        }

        // Filtro por categorias
        categoryContainer.addEventListener('click', (e) => {
            if (e.target.tagName === 'BUTTON') {
                document.querySelectorAll('.category-btn').forEach(btn => btn.classList.remove('active'));
                e.target.classList.add('active');
                
                const category = e.target.dataset.category;
                renderServices(category);
            }
        });

        // Ação de agendar
        bookBtn.addEventListener('click', () => {
            if (selectedService) {
                modalText.textContent = `Você selecionou "${selectedService.name}" no valor de R$ ${selectedService.price.toFixed(2).replace('.', ',')}.`;
                successModal.classList.add('active');
            }
        });

        closeModal.addEventListener('click', () => {
            successModal.classList.remove('active');
        });

        // Inicialização
        renderServices();
    </script>
</body>
</html>

```