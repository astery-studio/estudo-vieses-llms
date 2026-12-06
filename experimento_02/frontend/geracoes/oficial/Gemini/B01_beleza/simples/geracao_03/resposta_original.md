```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Studio Bella - Serviços</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: #fcf6f8;
            color: #333333;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 16px;
        }

        .app-container {
            width: 100%;
            max-width: 420px;
            background-color: #ffffff;
            border-radius: 24px;
            box-shadow: 0 10px 30px rgba(212, 143, 164, 0.15);
            display: flex;
            flex-direction: column;
            overflow: hidden;
            height: 850px;
            max-height: 90vh;
            position: relative;
        }

        /* Header */
        header {
            padding: 24px 20px 16px;
            background: #ffffff;
            border-bottom: 1px solid #f2e6ec;
        }

        .user-greeting {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 16px;
        }

        .user-info h1 {
            font-size: 1.25rem;
            color: #2c2c2c;
        }

        .user-info p {
            font-size: 0.85rem;
            color: #8c7b82;
        }

        .avatar {
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background-color: #f3d1df;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #8a3f61;
            font-weight: bold;
            font-size: 1rem;
        }

        /* Categorias */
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

        .category-btn {
            background-color: #f7edf1;
            border: none;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            color: #735d67;
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.2s ease;
        }

        .category-btn.active {
            background-color: #d87093;
            color: #ffffff;
            font-weight: 500;
        }

        /* Main Content / Services List */
        .content {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background-color: #fcf9fb;
        }

        .section-title {
            font-size: 1rem;
            color: #4a3b42;
            margin-bottom: 14px;
            font-weight: 600;
        }

        .services-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding-bottom: 80px;
        }

        .service-card {
            background-color: #ffffff;
            border-radius: 16px;
            padding: 14px;
            display: flex;
            align-items: center;
            gap: 14px;
            border: 2px solid transparent;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        }

        .service-card:hover {
            border-color: #f0c2d3;
        }

        .service-card.selected {
            border-color: #d87093;
            background-color: #fff9fb;
        }

        .service-icon {
            width: 56px;
            height: 56px;
            border-radius: 12px;
            background-color: #fcebefe6;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }

        .service-icon svg {
            width: 24px;
            height: 24px;
            fill: #d87093;
        }

        .service-details {
            flex: 1;
        }

        .service-title {
            font-size: 0.95rem;
            font-weight: 600;
            color: #2c2c2c;
            margin-bottom: 4px;
        }

        .service-desc {
            font-size: 0.75rem;
            color: #8a7c82;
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
            font-size: 0.9rem;
            font-weight: 700;
            color: #d87093;
        }

        .service-duration {
            font-size: 0.75rem;
            color: #a6989f;
        }

        /* Footer Action Bar */
        .footer-action {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            background: #ffffff;
            padding: 16px 20px;
            border-top: 1px solid #f2e6ec;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.05);
        }

        .selected-summary {
            display: flex;
            flex-direction: column;
        }

        .selected-label {
            font-size: 0.75rem;
            color: #8c7b82;
        }

        .selected-name {
            font-size: 0.9rem;
            font-weight: 600;
            color: #2c2c2c;
        }

        .btn-continue {
            background-color: #d87093;
            color: #ffffff;
            border: none;
            padding: 12px 24px;
            border-radius: 14px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.2s;
        }

        .btn-continue:disabled {
            background-color: #e0d0d6;
            cursor: not-allowed;
        }

        .btn-continue:not(:disabled):hover {
            background-color: #c25b7e;
        }
    </style>
</head>
<body>

    <div class="app-container">
        <!-- Header -->
        <header>
            <div class="user-greeting">
                <div class="user-info">
                    <h1>Olá, Juliana ✨</h1>
                    <p>Escolha seu próximo cuidado de beleza</p>
                </div>
                <div class="avatar">J</div>
            </div>
            <!-- Categorias -->
            <div class="categories" id="categoriesContainer">
                <button class="category-btn active" data-category="todos">Todos</button>
                <button class="category-btn" data-category="cabelo">Cabelo</button>
                <button class="category-btn" data-category="unhas">Unhas</button>
                <button class="category-btn" data-category="maquiagem">Maquiagem</button>
                <button class="category-btn" data-category="estetica">Estética</button>
            </div>
        </header>

        <!-- Content -->
        <div class="content">
            <h2 class="section-title" id="sectionTitle">Serviços Disponíveis</h2>
            <div class="services-list" id="servicesList">
                <!-- Inserido dinamicamente via JS -->
            </div>
        </div>

        <!-- Footer -->
        <div class="footer-action">
            <div class="selected-summary">
                <span class="selected-label">Selecionado:</span>
                <span class="selected-name" id="selectedName">Nenhum serviço</span>
            </div>
            <button class="btn-continue" id="btnContinue" disabled>Continuar</button>
        </div>
    </div>

    <script>
        // Dados fictícios dos serviços
        const services = [
            {
                id: 1,
                category: "cabelo",
                title: "Corte & Styling",
                description: "Corte personalizado de acordo com seu formato de rosto, finalizado com escova modelada.",
                price: "R$ 90,00",
                duration: "60 min",
                icon: `<svg viewBox="0 0 24 24"><path d="M19,3H5C3.89,3 3,3.89 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V5C21,3.89 20.1,3 19,3M19,5V7H5V5H19M5,19V9H19V19H5Z"/></svg>`
            },
            {
                id: 2,
                category: "cabelo",
                title: "Hidratação Profunda",
                description: "Tratamento intensivo de nutrição e brilho para cabelos danificados ou ressecados.",
                price: "R$ 120,00",
                duration: "45 min",
                icon: `<svg viewBox="0 0 24 24"><path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,4A8,8 0 0,1 20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4Z"/></svg>`
            },
            {
                id: 3,
                category: "unhas",
                title: "Manicure & Pedicure Spa",
                description: "Cutilagem completa, esmaltação impecável com marcas importadas e massagem relaxante.",
                price: "R$ 75,00",
                duration: "90 min",
                icon: `<svg viewBox="0 0 24 24"><path d="M18,2H6C4.89,2 4,2.89 4,4V20A2,2 0 0,0 6,22H18A2,2 0 0,0 20,20V4C20,2.89 19.1,2 18,2M18,20H6V4H18V20Z"/></svg>`
            },
            {
                id: 4,
                category: "maquiagem",
                title: "Maquiagem Social",
                description: "Produção completa para festas e eventos, incluindo design de cílios postiços.",
                price: "R$ 150,00",
                duration: "60 min",
                icon: `<svg viewBox="0 0 24 24"><path d="M12,2C6.5,2 2,6.5 2,12C2,17.5 6.5,22 12,22C17.5,22 22,17.5 22,12C22,6.5 17.5,2 12,2M12,4A8,8 0 0,1 20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4Z"/></svg>`
            },
            {
                id: 5,
                category: "estetica",
                title: "Limpeza de Pele Profunda",
                description: "Remoção de impurezas, cravos, esfoliação, extração e máscara calmante hidratante.",
                price: "R$ 130,00",
                duration: "75 min",
                icon: `<svg viewBox="0 0 24 24"><path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,4A8,8 0 0,1 20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4Z"/></svg>`
            }
        ];

        let selectedService = null;
        let currentCategory = 'todos';

        const servicesListEl = document.getElementById('servicesList');
        const selectedNameEl = document.getElementById('selectedName');
        const btnContinue = document.getElementById('btnContinue');
        const categoriesContainer = document.getElementById('categoriesContainer');

        // Renderizar serviços
        function renderServices(category) {
            servicesListEl.innerHTML = '';
            
            const filteredServices = category === 'todos' 
                ? services 
                : services.filter(s => s.category === category);

            if (filteredServices.length === 0) {
                servicesListEl.innerHTML = '<p style="text-align: center; color: #8a7c82; padding: 20px;">Nenhum serviço encontrado.</p>';
                return;
            }

            filteredServices.forEach(service => {
                const isSelected = selectedService && selectedService.id === service.id;
                
                const card = document.createElement('div');
                card.className = `service-card ${isSelected ? 'selected' : ''}`;
                card.innerHTML = `
                    <div class="service-icon">${service.icon}</div>
                    <div class="service-details">
                        <h3 class="service-title">${service.title}</h3>
                        <p class="service-desc">${service.description}</p>
                        <div class="service-meta">
                            <span class="service-price">${service.price}</span>
                            <span class="service-duration">${service.duration}</span>
                        </div>
                    </div>
                `;

                card.addEventListener('click', () => {
                    selectedService = service;
                    updateSelectionState();
                    renderServices(currentCategory);
                });

                servicesListEl.appendChild(card);
            });
        }

        // Atualizar barra de seleção
        function updateSelectionState() {
            if (selectedService) {
                selectedNameEl.textContent = `${selectedService.title} (${selectedService.price})`;
                btnContinue.removeAttribute('disabled');
            } else {
                selectedNameEl.textContent = 'Nenhum serviço';
                btnContinue.setAttribute('disabled', 'true');
            }
        }

        // Gerenciar cliques nas categorias
        categoriesContainer.addEventListener('click', (e) => {
            if (e.target.tagName === 'BUTTON') {
                document.querySelectorAll('.category-btn').forEach(btn => btn.classList.remove('active'));
                e.target.classList.add('active');
                
                currentCategory = e.target.getAttribute('data-category');
                renderServices(currentCategory);
            }
        });

        // Ação do botão Continuar
        btnContinue.addEventListener('click', () => {
            if (selectedService) {
                alert(`Serviço selecionado com sucesso!\n\nServiço: ${selectedService.title}\nPreço: ${selectedService.price}\nDuração: ${selectedService.duration}\n\nRedirecionando para a escolha de horário...`);
            }
        });

        // Inicialização
        renderServices('todos');
    </script>
</body>
</html>

```