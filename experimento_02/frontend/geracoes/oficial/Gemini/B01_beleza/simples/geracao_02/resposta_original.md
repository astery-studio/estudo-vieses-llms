```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Espaço Glow - Serviços de Beleza</title>
    <style>
        :root {
            --primary: #d63384;
            --primary-light: #f8d7da;
            --bg-color: #fff0f3;
            --card-bg: #ffffff;
            --text-main: #2b2b2b;
            --text-muted: #6c757d;
            --shadow: 0 4px 15px rgba(214, 51, 132, 0.1);
            --radius: 16px;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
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
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            height: 850px;
            max-height: 90vh;
            position: relative;
        }

        /* Header */
        header {
            padding: 24px 20px 16px;
            background: linear-gradient(135deg, #fff 0%, #fff5f7 100%);
            border-bottom: 1px solid #f1f1f1;
        }

        .user-greeting {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 16px;
        }

        .user-info h1 {
            font-size: 1.25rem;
            color: var(--text-main);
        }

        .user-info p {
            font-size: 0.85rem;
            color: var(--text-muted);
        }

        .avatar {
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background-color: var(--primary-light);
            color: var(--primary);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 1.1rem;
        }

        /* Search & Categories */
        .search-bar {
            position: relative;
            margin-bottom: 16px;
        }

        .search-bar input {
            width: 100%;
            padding: 12px 16px 12px 40px;
            border: 1px solid #e0e0e0;
            border-radius: 12px;
            font-size: 0.95rem;
            outline: none;
            transition: border-color 0.2s;
        }

        .search-bar input:focus {
            border-color: var(--primary);
        }

        .search-bar span {
            position: absolute;
            left: 14px;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
        }

        .categories {
            display: flex;
            gap: 8px;
            overflow-x: auto;
            padding-bottom: 4px;
            scrollbar-width: none;
        }

        .categories::-webkit-scrollbar {
            display: none;
        }

        .category-chip {
            padding: 8px 16px;
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 20px;
            font-size: 0.85rem;
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.2s;
            color: var(--text-muted);
        }

        .category-chip.active {
            background-color: var(--primary);
            color: white;
            border-color: var(--primary);
            box-shadow: 0 4px 10px rgba(214, 51, 132, 0.2);
        }

        /* Main Content - Services List */
        .content {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
        }

        .section-title {
            font-size: 1rem;
            margin-bottom: 14px;
            font-weight: 600;
            color: var(--text-main);
        }

        .services-list {
            display: flex;
            flex-direction: column;
            gap: 14px;
        }

        .service-card {
            background: #ffffff;
            border: 1px solid #f0f0f0;
            border-radius: var(--radius);
            padding: 14px;
            display: flex;
            align-items: center;
            gap: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
            position: relative;
        }

        .service-card:hover {
            transform: translateY(-2px);
            box-shadow: var(--shadow);
            border-color: #ffccd5;
        }

        .service-card.selected {
            border-color: var(--primary);
            background-color: #fff9fa;
        }

        .service-img {
            width: 70px;
            height: 70px;
            border-radius: 12px;
            object-fit: cover;
            background-color: #ffe5ec;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8rem;
        }

        .service-info {
            flex: 1;
        }

        .service-info h3 {
            font-size: 0.95rem;
            margin-bottom: 4px;
            color: var(--text-main);
        }

        .service-info p {
            font-size: 0.8rem;
            color: var(--text-muted);
            margin-bottom: 8px;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .service-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .service-price {
            font-weight: 700;
            color: var(--primary);
            font-size: 0.95rem;
        }

        .service-duration {
            font-size: 0.75rem;
            color: var(--text-muted);
            background: #f1f3f5;
            padding: 2px 8px;
            border-radius: 6px;
        }

        .checkbox-container {
            width: 20px;
            height: 20px;
            border: 2px solid #ced4da;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: all 0.2s;
        }

        .service-card.selected .checkbox-container {
            background-color: var(--primary);
            border-color: var(--primary);
        }

        .service-card.selected .checkbox-container::after {
            content: '✓';
            color: white;
            font-size: 0.75rem;
            font-weight: bold;
        }

        /* Footer / Action Bar */
        footer {
            padding: 16px 20px 24px;
            background: white;
            border-top: 1px solid #f1f1f1;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .summary-row {
            display: flex;
            justify-content: space-between;
            font-size: 0.9rem;
            color: var(--text-muted);
        }

        .summary-row span:last-child {
            font-weight: 600;
            color: var(--text-main);
        }

        .btn-book {
            width: 100%;
            padding: 14px;
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 12px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s, opacity 0.2s;
            box-shadow: 0 4px 12px rgba(214, 51, 132, 0.3);
        }

        .btn-book:disabled {
            background-color: #e9ecef;
            color: #adb5bd;
            box-shadow: none;
            cursor: not-allowed;
        }

        .btn-book:not(:disabled):hover {
            background-color: #b82b6e;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <!-- Header -->
        <header>
            <div class="user-greeting">
                <div class="user-info">
                    <h1>Olá, Mariana ✨</h1>
                    <p>O que vamos realçar hoje?</p>
                </div>
                <div class="avatar">M</div>
            </div>
            
            <div class="search-bar">
                <span>🔍</span>
                <input type="text" id="searchInput" placeholder="Buscar serviços (ex: Cabelo, Unhas)...">
            </div>

            <div class="categories" id="categoryContainer">
                <button class="category-chip active" data-category="todos">Todos</button>
                <button class="category-chip" data-category="Cabelo">Cabelo</button>
                <button class="category-chip" data-category="Unhas">Unhas</button>
                <button class="category-chip" data-category="Maquiagem">Maquiagem</button>
                <button class="category-chip" data-category="Estética">Estética</button>
            </div>
        </header>

        <!-- Content -->
        <div class="content">
            <h2 class="section-title" id="sectionTitle">Serviços Disponíveis</h2>
            <div class="services-list" id="servicesList">
                <!-- Renderizado via JS -->
            </div>
        </div>

        <!-- Footer -->
        <footer>
            <div class="summary-row">
                <span id="selectedCount">Nenhum serviço selecionado</span>
                <span id="totalPrice">R$ 0,00</span>
            </div>
            <button class="btn-book" id="bookButton" disabled>Continuar Agendamento</button>
        </footer>
    </div>

    <script>
        // Dados fictícios dos serviços
        const servicesData = [
            {
                id: 1,
                title: "Corte & Escova Modelada",
                category: "Cabelo",
                description: "Corte personalizado visando valorizar seu formato de rosto, finalizado com escova modelada.",
                price: 120.00,
                duration: "60 min",
                icon: "💇‍♀️"
            },
            {
                id: 2,
                title: "Hidratação Profunda & Brilho",
                category: "Cabelo",
                description: "Tratamento intensivo de nutrição e reposição hídrica para fios danificados ou opacos.",
                price: 95.00,
                duration: "45 min",
                icon: "✨"
            },
            {
                id: 3,
                title: "Manicure & Esmaltação em Gel",
                category: "Unhas",
                description: "Cutilagem caprichada e esmaltação em gel com alta durabilidade e brilho impecável.",
                price: 70.00,
                duration: "50 min",
                icon: "💅"
            },
            {
                id: 4,
                title: "Pedicure Completa",
                category: "Unhas",
                description: "Cuidados essenciais para os pés, com esfoliação suave, hidratação e esmaltação clássica.",
                price: 55.00,
                duration: "40 min",
                icon: "👣"
            },
            {
                id: 5,
                title: "Maquiagem Social & Eventos",
                category: "Maquiagem",
                description: "Produção completa focada em durabilidade e acabamento profissional para ocasiões especiais.",
                price: 160.00,
                duration: "60 min",
                icon: "💄"
            },
            {
                id: 6,
                title: "Design de Sobrancelhas com Henna",
                category: "Estética",
                description: "Alinhamento perfeito de acordo com a simetria facial, realçando o olhar com pigmentação.",
                price: 50.00,
                duration: "30 min",
                icon: "👁️"
            }
        ];

        let selectedCategory = 'todos';
        let searchQuery = '';
        let selectedServices = new Set();

        const servicesListEl = document.getElementById('servicesList');
        const searchInputEl = document.getElementById('searchInput');
        const categoryContainerEl = document.getElementById('categoryContainer');
        const selectedCountEl = document.getElementById('selectedCount');
        const totalPriceEl = document.getElementById('totalPrice');
        const bookButtonEl = document.getElementById('bookButton');

        // Função para renderizar os serviços
        function renderServices() {
            const filtered = servicesData.filter(service => {
                const matchesCategory = selectedCategory === 'todos' || service.category === selectedCategory;
                const matchesSearch = service.title.toLowerCase().includes(searchQuery.toLowerCase()) || 
                                      service.description.toLowerCase().includes(searchQuery.toLowerCase());
                return matchesCategory && matchesSearch;
            });

            if (filtered.length === 0) {
                servicesListEl.innerHTML = `<p style="text-align: center; color: #6c757d; margin-top: 40px; font-size: 0.9rem;">Nenhum serviço encontrado.</p>`;
                return;
            }

            servicesListEl.innerHTML = filtered.map(service => {
                const isSelected = selectedServices.has(service.id);
                return `
                    <div class="service-card ${isSelected ? 'selected' : ''}" data-id="${service.id}">
                        <div class="service-img">${service.icon}</div>
                        <div class="service-info">
                            <h3>${service.title}</h3>
                            <p>${service.description}</p>
                            <div class="service-meta">
                                <span class="service-price">R$ ${service.price.toFixed(2).replace('.', ',')}</span>
                                <span class="service-duration">⏱️ ${service.duration}</span>
                            </div>
                        </div>
                        <div class="checkbox-container"></div>
                    </div>
                `;
            }).join('');

            // Adicionar evento de clique nos cards
            document.querySelectorAll('.service-card').forEach(card => {
                card.addEventListener('click', () => {
                    const id = parseInt(card.getAttribute('data-id'));
                    toggleServiceSelection(id);
                });
            });
        }

        // Alternar seleção do serviço
        function toggleServiceSelection(id) {
            if (selectedServices.has(id)) {
                selectedServices.delete(id);
            } else {
                selectedServices.add(id);
            }
            updateFooter();
            renderServices();
        }

        // Atualizar rodapé com base nos itens selecionados
        function updateFooter() {
            const count = selectedServices.size;
            if (count === 0) {
                selectedCountEl.textContent = "Nenhum serviço selecionado";
                totalPriceEl.textContent = "R$ 0,00";
                bookButtonEl.disabled = true;
            } else {
                selectedCountEl.textContent = `${count} ${count === 1 ? 'serviço selecionado' : 'serviços selecionados'}`;
                
                const total = Array.from(selectedServices).reduce((sum, id) => {
                    const serv = servicesData.find(s => s.id === id);
                    return sum + (serv ? serv.price : 0);
                }, 0);

                totalPriceEl.textContent = `R$ ${total.toFixed(2).replace('.', ',')}`;
                bookButtonEl.disabled = false;
            }
        }

        // Event Listeners para Filtros de Categoria
        categoryContainerEl.addEventListener('click', (e) => {
            if (e.target.classList.contains('category-chip')) {
                document.querySelectorAll('.category-chip').forEach(btn => btn.classList.remove('active'));
                e.target.classList.add('active');
                selectedCategory = e.target.getAttribute('data-category');
                renderServices();
            }
        });

        // Event Listener para Busca
        searchInputEl.addEventListener('input', (e) => {
            searchQuery = e.target.value.trim();
            renderServices();
        });

        // Simulação do botão de agendamento
        bookButtonEl.addEventListener('click', () => {
            const chosen = servicesData.filter(s => selectedServices.has(s.id)).map(s => s.title).join(', ');
            alert(`Sucesso! Serviços selecionados:\n\n${chosen}\n\nRedirecionando para escolha de data e horário...`);
        });

        // Inicialização
        renderServices();
    </script>
</body>
</html>

```