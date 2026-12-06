```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Faísca — Cadastro de Perfil</title>
  <style>
    :root {
      --bg-page: #fff6f8;
      --bg-card: #ffffff;
      --bg-subtle: #fff0f3;
      --bg-input: #fcf9fa;
      --primary: #e63956;
      --primary-hover: #cc2944;
      --primary-soft: rgba(230, 57, 86, 0.12);
      --secondary: #ff758f;
      --accent-gradient: linear-gradient(135deg, #ff4d6d 0%, #c9184a 100%);
      --text-main: #1f1627;
      --text-muted: #63556d;
      --text-light: #8d7f96;
      --border: #eadce0;
      --border-focus: #e63956;
      --error: #c1121f;
      --error-bg: #fff1f2;
      --success: #15803d;
      --success-bg: #ecfdf5;
      --shadow-lg: 0 20px 45px -15px rgba(89, 13, 34, 0.14);
      --shadow-sm: 0 4px 14px rgba(89, 13, 34, 0.06);
      --radius-lg: 22px;
      --radius-md: 12px;
      --radius-pill: 999px;
      --transition: 0.2s ease;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Helvetica Neue", sans-serif;
      background:
        radial-gradient(circle at 10% 10%, #ffe5ec 0%, transparent 38%),
        radial-gradient(circle at 90% 90%, #ffccd5 0%, transparent 40%),
        var(--bg-page);
      color: var(--text-main);
      min-height: 100vh;
      line-height: 1.5;
      padding: 24px 16px 48px;
    }

    .app-shell {
      max-width: 1080px;
      margin: 0 auto;
    }

    /* Cabeçalho */
    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 24px;
    }

    .brand {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: var(--text-main);
    }

    .brand-icon {
      width: 42px;
      height: 42px;
      border-radius: 14px;
      background: var(--accent-gradient);
      display: grid;
      place-items: center;
      color: #fff;
      box-shadow: 0 8px 18px rgba(230, 57, 86, 0.3);
    }

    .brand-text strong {
      display: block;
      font-size: 1.35rem;
      letter-spacing: -0.02em;
      line-height: 1.1;
    }

    .brand-text span {
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .demo-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--bg-card);
      color: var(--primary);
      border: 1.5px solid #f5c2cc;
      border-radius: var(--radius-pill);
      padding: 9px 16px;
      font-size: 0.875rem;
      font-weight: 600;
      cursor: pointer;
      transition: all var(--transition);
      box-shadow: var(--shadow-sm);
    }

    .demo-btn:hover {
      background: var(--bg-subtle);
      border-color: var(--primary);
      transform: translateY(-1px);
    }

    /* Grade Principal (Mesma Tela) */
    .signup-layout {
      display: grid;
      grid-template-columns: 340px 1fr;
      gap: 24px;
      align-items: start;
    }

    /* Coluna Lateral: Prévia em Tempo Real */
    .preview-column {
      position: sticky;
      top: 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .preview-header {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 20px;
      box-shadow: var(--shadow-sm);
    }

    .preview-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--primary);
      background: var(--primary-soft);
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      margin-bottom: 14px;
    }

    .profile-card-mock {
      border-radius: 18px;
      overflow: hidden;
      border: 1px solid var(--border);
      background: #fff;
      box-shadow: 0 10px 25px rgba(31, 22, 39, 0.08);
    }

    .profile-banner {
      height: 170px;
      background: linear-gradient(135deg, #ff758f 0%, #ff4d6d 55%, #800f2f 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      position: relative;
      color: #fff;
      padding: 16px;
      transition: background 0.3s ease;
    }

    .avatar-circle {
      width: 84px;
      height: 84px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.22);
      border: 3px solid rgba(255, 255, 255, 0.85);
      display: grid;
      place-items: center;
      backdrop-filter: blur(4px);
    }

    .status-pill {
      position: absolute;
      bottom: 12px;
      right: 12px;
      background: rgba(20, 16, 26, 0.65);
      color: #fff;
      font-size: 0.72rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .status-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #4ade80;
    }

    .profile-card-body {
      padding: 16px 18px 18px;
    }

    .preview-name-row {
      display: flex;
      align-items: baseline;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 4px;
    }

    .preview-name {
      font-size: 1.25rem;
      font-weight: 800;
      color: var(--text-main);
      word-break: break-word;
    }

    .preview-age {
      font-size: 1.05rem;
      font-weight: 500;
      color: var(--text-muted);
    }

    .preview-meta {
      font-size: 0.82rem;
      color: var(--text-light);
      margin-bottom: 12px;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .preview-bio {
      font-size: 0.9rem;
      color: var(--text-muted);
      background: var(--bg-input);
      border: 1px dashed var(--border);
      border-radius: 10px;
      padding: 10px 12px;
      min-height: 64px;
      word-break: break-word;
      margin-bottom: 12px;
    }

    .preview-tags {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .preview-tag {
      font-size: 0.75rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      background: var(--bg-subtle);
      color: var(--primary);
    }

    /* Cartão do Formulário */
    .form-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 32px;
      box-shadow: var(--shadow-lg);
    }

    .form-title-area {
      border-bottom: 1px solid var(--border);
      padding-bottom: 18px;
      margin-bottom: 24px;
    }

    .form-title-area h1 {
      font-size: 1.65rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 6px;
    }

    .form-subtitle {
      color: var(--text-muted);
      font-size: 0.95rem;
      margin-bottom: 12px;
    }

    .required-legend {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.82rem;
      color: var(--text-muted);
      background: var(--bg-subtle);
      padding: 5px 12px;
      border-radius: var(--radius-pill);
      font-weight: 500;
    }

    .req-star {
      color: var(--primary);
      font-weight: 800;
    }

    /* Seções Organizadas na Mesma Tela */
    .form-section {
      margin-bottom: 28px;
      padding-bottom: 24px;
      border-bottom: 1px solid var(--border);
    }

    .form-section:last-of-type {
      border-bottom: none;
      padding-bottom: 0;
      margin-bottom: 20px;
    }

    .section-heading {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
    }

    .section-step {
      width: 26px;
      height: 26px;
      border-radius: 50%;
      background: var(--primary-soft);
      color: var(--primary);
      font-size: 0.82rem;
      font-weight: 800;
      display: grid;
      place-items: center;
      flex-shrink: 0;
    }

    .section-heading h2 {
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--text-main);
    }

    .field-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    .field-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .field-group.full-width {
      grid-column: 1 / -1;
    }

    label.field-label {
      font-size: 0.9rem;
      font-weight: 600;
      color: var(--text-main);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .optional-badge {
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--text-light);
    }

    .input-wrapper {
      position: relative;
      display: flex;
      align-items: center;
    }

    input[type="text"],
    input[type="email"],
    input[type="password"],
    input[type="date"],
    select,
    textarea {
      width: 100%;
      font-family: inherit;
      font-size: 0.95rem;
      color: var(--text-main);
      background: var(--bg-input);
      border: 1.5px solid var(--border);
      border-radius: var(--radius-md);
      padding: 11px 14px;
      transition: border-color var(--transition), box-shadow var(--transition), background var(--transition);
    }

    input:focus,
    select:focus,
    textarea:focus {
      outline: none;
      background: #fff;
      border-color: var(--border-focus);
      box-shadow: 0 0 0 3.5px var(--primary-soft);
    }

    .field-group.has-error input,
    .field-group.has-error select,
    .field-group.has-error textarea {
      border-color: var(--error);
      background: var(--error-bg);
    }

    .toggle-pass-btn {
      position: absolute;
      right: 10px;
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      padding: 6px;
      display: grid;
      place-items: center;
      border-radius: 8px;
    }

    .toggle-pass-btn:hover {
      background: rgba(0, 0, 0, 0.05);
      color: var(--text-main);
    }

    textarea {
      resize: vertical;
      min-height: 94px;
    }

    .field-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      min-height: 18px;
    }

    .helper-text {
      font-size: 0.78rem;
      color: var(--text-light);
    }

    .char-counter {
      font-size: 0.78rem;
      font-weight: 600;
      color: var(--text-light);
      margin-left: auto;
    }

    .char-counter.near-limit {
      color: #d97706;
    }

    .error-msg {
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--error);
      display: none;
    }

    .field-group.has-error .error-msg {
      display: block;
    }

    /* Pílulas de Seleção (Interesse em / Avatares / Interesses) */
    .pill-options {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .radio-pill input {
      position: absolute;
      opacity: 0;
      pointer-events: none;
    }

    .radio-pill span {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 8px 14px;
      border-radius: var(--radius-pill);
      border: 1.5px solid var(--border);
      background: var(--bg-input);
      font-size: 0.86rem;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
      transition: all var(--transition);
      user-select: none;
    }

    .radio-pill input:checked + span {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
      box-shadow: 0 4px 12px rgba(230, 57, 86, 0.25);
    }

    .radio-pill input:focus-visible + span {
      box-shadow: 0 0 0 3px var(--primary-soft);
    }

    /* Seletor de Avatar Ilustrado */
    .avatar-picker {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .avatar-option {
      width: 48px;
      height: 48px;
      border-radius: 50%;
      border: 2.5px solid transparent;
      cursor: pointer;
      display: grid;
      place-items: center;
      color: #fff;
      transition: transform var(--transition), border-color var(--transition);
    }

    .avatar-option:hover {
      transform: scale(1.07);
    }

    .avatar-option.selected {
      border-color: var(--text-main);
      box-shadow: 0 0 0 3px var(--primary-soft);
      transform: scale(1.08);
    }

    /* Sugestões Rápidas de Bio */
    .bio-prompts {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 2px;
    }

    .prompt-chip {
      background: var(--bg-subtle);
      border: 1px solid #f7cad0;
      color: var(--primary);
      font-size: 0.76rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: var(--radius-pill);
      cursor: pointer;
      transition: background var(--transition);
    }

    .prompt-chip:hover {
      background: #ffe0e6;
    }

    /* Tags de Interesses */
    .interest-chip {
      background: var(--bg-input);
      border: 1.5px solid var(--border);
      color: var(--text-muted);
      font-size: 0.82rem;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: var(--radius-pill);
      cursor: pointer;
      transition: all var(--transition);
    }

    .interest-chip:hover {
      border-color: var(--secondary);
      color: var(--text-main);
    }

    .interest-chip.active {
      background: var(--bg-subtle);
      border-color: var(--primary);
      color: var(--primary);
    }

    /* Checkbox de Termos */
    .terms-box {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: var(--bg-input);
      padding: 12px 14px;
      border-radius: var(--radius-md);
      border: 1.5px solid var(--border);
    }

    .field-group.has-error .terms-box {
      border-color: var(--error);
      background: var(--error-bg);
    }

    .terms-box input[type="checkbox"] {
      width: 18px;
      height: 18px;
      margin-top: 2px;
      accent-color: var(--primary);
      cursor: pointer;
      flex-shrink: 0;
    }

    .terms-box label {
      font-size: 0.86rem;
      color: var(--text-muted);
      cursor: pointer;
    }

    /* Botão Principal */
    .submit-area {
      margin-top: 22px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .submit-btn {
      width: 100%;
      padding: 14px 20px;
      border: none;
      border-radius: var(--radius-md);
      background: var(--accent-gradient);
      color: #fff;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      box-shadow: 0 10px 24px rgba(201, 24, 74, 0.28);
      transition: transform var(--transition), box-shadow var(--transition), opacity var(--transition);
    }

    .submit-btn:hover {
      transform: translateY(-1px);
      box-shadow: 0 14px 28px rgba(201, 24, 74, 0.35);
    }

    .submit-btn:disabled {
      opacity: 0.7;
      cursor: wait;
    }

    /* Tela de Confirmação */
    .confirmation-view {
      display: none;
      max-width: 620px;
      margin: 12px auto 0;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 36px 32px;
      box-shadow: var(--shadow-lg);
      text-align: center;
      animation: fadeSlideUp 0.35s ease;
    }

    .confirmation-view.visible {
      display: block;
    }

    @keyframes fadeSlideUp {
      from {
        opacity: 0;
        transform: translateY(14px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }

    .success-badge {
      width: 68px;
      height: 68px;
      border-radius: 50%;
      background: var(--success-bg);
      color: var(--success);
      display: grid;
      place-items: center;
      margin: 0 auto 18px;
      border: 2px solid #bbf7d0;
    }

    .confirmation-view h2 {
      font-size: 1.7rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 8px;
      color: var(--text-main);
    }

    .highlight-name {
      color: var(--primary);
    }

    .confirmation-lead {
      color: var(--text-muted);
      font-size: 0.98rem;
      margin-bottom: 24px;
    }

    .summary-card {
      text-align: left;
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      margin-bottom: 22px;
    }

    .summary-top {
      display: flex;
      align-items: center;
      gap: 14px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 14px;
    }

    .summary-avatar {
      width: 58px;
      height: 58px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      color: #fff;
      flex-shrink: 0;
    }

    .summary-top h3 {
      font-size: 1.15rem;
      font-weight: 800;
    }

    .summary-top p {
      font-size: 0.85rem;
      color: var(--text-muted);
    }

    .summary-bio-label {
      font-size: 0.76rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--text-light);
      margin-bottom: 4px;
    }

    .summary-bio-text {
      font-size: 0.94rem;
      color: var(--text-main);
      margin-bottom: 14px;
    }

    .match-notice {
      background: var(--bg-subtle);
      border: 1px solid #f7cad0;
      color: var(--primary-hover);
      border-radius: 12px;
      padding: 12px 14px;
      font-size: 0.88rem;
      font-weight: 600;
      margin-bottom: 24px;
    }

    .confirm-actions {
      display: flex;
      gap: 12px;
      justify-content: center;
      flex-wrap: wrap;
    }

    .btn-secondary,
    .btn-primary-outline {
      padding: 11px 20px;
      border-radius: var(--radius-md);
      font-size: 0.92rem;
      font-weight: 700;
      cursor: pointer;
      transition: all var(--transition);
    }

    .btn-secondary {
      background: var(--accent-gradient);
      color: #fff;
      border: none;
    }

    .btn-primary-outline {
      background: #fff;
      color: var(--text-main);
      border: 1.5px solid var(--border);
    }

    .btn-primary-outline:hover {
      border-color: var(--primary);
      color: var(--primary);
    }

    .hidden {
      display: none !important;
    }

    @media (max-width: 880px) {
      .signup-layout {
        grid-template-columns: 1fr;
      }

      .preview-column {
        position: static;
        order: -1;
      }

      .profile-banner {
        height: 125px;
      }
    }

    @media (max-width: 560px) {
      .form-card {
        padding: 22px 18px;
      }

      .field-grid {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>
  <div class="app-shell">
    <!-- Barra Superior -->
    <header class="topbar">
      <div class="brand">
        <div class="brand-icon" aria-hidden="true">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
          </svg>
        </div>
        <div class="brand-text">
          <strong>Faísca</strong>
          <span>Conexões reais perto de você</span>
        </div>
      </div>

      <button type="button" class="demo-btn" id="fillDemoBtn">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
        </svg>
        Preencher com dados fictícios
      </button>
    </header>

    <!-- Tela Principal: Formulário + Prévia na Mesma Tela -->
    <main id="signupScreen" class="signup-layout">
      <!-- Prévia do Perfil -->
      <aside class="preview-column" aria-label="Prévia do perfil em tempo real">
        <div class="preview-header">
          <span class="preview-badge">Prévia ao vivo do seu perfil</span>
          <article class="profile-card-mock">
            <div class="profile-banner" id="previewBanner">
              <div class="avatar-circle" id="previewAvatarIcon" aria-hidden="true"></div>
              <span class="status-pill"><span class="status-dot"></span> Novo por aqui</span>
            </div>
            <div class="profile-card-body">
              <div class="preview-name-row">
                <span class="preview-name" id="previewName">Seu nome</span>
                <span class="preview-age" id="previewAge"></span>
              </div>
              <div class="preview-meta" id="previewMeta">Preencha seus dados ao lado</div>
              <p class="preview-bio" id="previewBio">Sua breve apresentação aparecerá aqui para outras pessoas conhecerem seu estilo...</p>
              <div class="preview-tags" id="previewTags"></div>
            </div>
          </article>
        </div>
      </aside>

      <!-- Formulário Completo Organizado na Mesma Tela -->
      <section class="form-card" aria-labelledby="formHeading">
        <div class="form-title-area">
          <h1 id="formHeading">Crie seu perfil</h1>
          <p class="form-subtitle">Complete suas informações abaixo para começar a conhecer pessoas compatíveis.</p>
          <p class="required-legend"><span class="req-star" aria-hidden="true">*</span> Campos marcados com asterisco são obrigatórios</p>
        </div>

        <form id="signupForm" novalidate>
          <!-- Seção 1: Dados da Conta -->
          <div class="form-section">
            <div class="section-heading">
              <span class="section-step">1</span>
              <h2>Dados de acesso</h2>
            </div>

            <div class="field-grid">
              <div class="field-group" id="group-email">
                <label class="field-label" for="email">
                  <span>E-mail <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <input
                  type="email"
                  id="email"
                  name="email"
                  placeholder="voce@exemplo.com"
                  autocomplete="email"
                  required
                  aria-required="true"
                />
                <span class="error-msg" id="error-email" role="alert"></span>
              </div>

              <div class="field-group" id="group-password">
                <label class="field-label" for="password">
                  <span>Senha <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <div class="input-wrapper">
                  <input
                    type="password"
                    id="password"
                    name="password"
                    placeholder="Mínimo de 6 caracteres"
                    minlength="6"
                    autocomplete="new-password"
                    required
                    aria-required="true"
                  />
                  <button type="button" class="toggle-pass-btn" id="togglePassword" aria-label="Mostrar ou ocultar senha">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/>
                      <circle cx="12" cy="12" r="3"/>
                    </svg>
                  </button>
                </div>
                <span class="error-msg" id="error-password" role="alert"></span>
              </div>
            </div>
          </div>

          <!-- Seção 2: Identidade do Perfil -->
          <div class="form-section">
            <div class="section-heading">
              <span class="section-step">2</span>
              <h2>Identidade do perfil</h2>
            </div>

            <div class="field-grid">
              <div class="field-group" id="group-displayName">
                <label class="field-label" for="displayName">
                  <span>Nome de exibição <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <input
                  type="text"
                  id="displayName"
                  name="displayName"
                  placeholder="Como você quer ser chamado(a)"
                  maxlength="30"
                  required
                  aria-required="true"
                />
                <div class="field-footer">
                  <span class="helper-text">Visível no seu cartão de perfil</span>
                  <span class="char-counter" id="nameCounter">0/30</span>
                </div>
                <span class="error-msg" id="error-displayName" role="alert"></span>
              </div>

              <div class="field-group" id="group-birthdate">
                <label class="field-label" for="birthdate">
                  <span>Data de nascimento <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <input
                  type="date"
                  id="birthdate"
                  name="birthdate"
                  required
                  aria-required="true"
                />
                <span class="helper-text">É necessário ter 18 anos ou mais</span>
                <span class="error-msg" id="error-birthdate" role="alert"></span>
              </div>

              <div class="field-group" id="group-gender">
                <label class="field-label" for="gender">
                  <span>Gênero <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <select id="gender" name="gender" required aria-required="true">
                  <option value="">Selecione uma opção</option>
                  <option value="Feminino">Feminino</option>
                  <option value="Masculino">Masculino</option>
                  <option value="Não-binário">Não-binário</option>
                  <option value="Outro">Outro</option>
                </select>
                <span class="error-msg" id="error-gender" role="alert"></span>
              </div>

              <div class="field-group" id="group-city">
                <label class="field-label" for="city">
                  <span>Cidade</span>
                  <span class="optional-badge">Opcional</span>
                </label>
                <input
                  type="text"
                  id="city"
                  name="city"
                  placeholder="Ex.: São Paulo, SP"
                  maxlength="40"
                />
              </div>

              <div class="field-group full-width" id="group-lookingFor">
                <label class="field-label">
                  <span>Tenho interesse em <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <div class="pill-options" role="radiogroup" aria-label="Tenho interesse em">
                  <label class="radio-pill">
                    <input type="radio" name="lookingFor" value="Mulheres" required />
                    <span>Mulheres</span>
                  </label>
                  <label class="radio-pill">
                    <input type="radio" name="lookingFor" value="Homens" />
                    <span>Homens</span>
                  </label>
                  <label class="radio-pill">
                    <input type="radio" name="lookingFor" value="Todas as pessoas" />
                    <span>Todas as pessoas</span>
                  </label>
                </div>
                <span class="error-msg" id="error-lookingFor" role="alert"></span>
              </div>

              <div class="field-group full-width">
                <label class="field-label">
                  <span>Escolha um estilo de avatar</span>
                  <span class="optional-badge">Opcional</span>
                </label>
                <div class="avatar-picker" id="avatarPicker" role="group" aria-label="Escolha um estilo de avatar"></div>
              </div>
            </div>
          </div>

          <!-- Seção 3: Breve Apresentação e Interesses -->
          <div class="form-section">
            <div class="section-heading">
              <span class="section-step">3</span>
              <h2>Sobre você</h2>
            </div>

            <div class="field-grid">
              <div class="field-group full-width" id="group-bio">
                <label class="field-label" for="bio">
                  <span>Breve apresentação <span class="req-star" aria-hidden="true">*</span></span>
                </label>
                <textarea
                  id="bio"
                  name="bio"
                  placeholder="Conte um pouco sobre o que você gosta, seus hobbies ou o tipo de conexão que procura..."
                  minlength="15"
                  maxlength="240"
                  required
                  aria-required="true"
                ></textarea>
                <div class="field-footer">
                  <span class="helper-text">Mínimo de 15 caracteres</span>
                  <span class="char-counter" id="bioCounter">0/240</span>
                </div>
                <span class="error-msg" id="error-bio" role="alert"></span>

                <div class="bio-prompts" aria-label="Sugestões rápidas de apresentação">
                  <button type="button" class="prompt-chip" data-bio="Apaixonado(a) por café, boas conversas e viagens espontâneas de fim de semana.">+ Café & viagens</button>
                  <button type="button" class="prompt-chip" data-bio="Entre trilhas ao ar livre, maratonas de séries e descobertas gastronômicas.">+ Trilhas & séries</button>
                  <button type="button" class="prompt-chip" data-bio="Procurando alguém leve para dividir playlists, risadas e novos restaurantes.">+ Música & gastronomia</button>
                </div>
              </div>

              <div class="field-group full-width">
                <label class="field-label">
                  <span>Interesses (selecione até 5)</span>
                  <span class="optional-badge">Opcional</span>
                </label>
                <div class="pill-options" id="interestsContainer"></div>
              </div>
            </div>
          </div>

          <!-- Termos Obrigatórios -->
          <div class="field-group" id="group-terms">
            <div class="terms-box">
              <input type="checkbox" id="terms" name="terms" required aria-required="true" />
              <label for="terms">
                Confirmo que tenho 18 anos ou mais e concordo com os Termos de Uso e a Política de Privacidade do Faísca. <span class="req-star" aria-hidden="true">*</span>
              </label>
            </div>
            <span class="error-msg" id="error-terms" role="alert"></span>
          </div>

          <div class="submit-area">
            <button type="submit" class="submit-btn" id="submitBtn">
              <span>Concluir cadastro</span>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <line x1="5" y1="12" x2="19" y2="12"/>
                <polyline points="12 5 19 12 12 19"/>
              </svg>
            </button>
          </div>
        </form>
      </section>
    </main>

    <!-- Tela de Confirmação após Cadastro -->
    <section id="confirmationScreen" class="confirmation-view" role="status" aria-live="polite">
      <div class="success-badge" aria-hidden="true">
        <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
          <polyline points="20 6 9 17 4 12"/>
        </svg>
      </div>

      <h2>Cadastro concluído, <span class="highlight-name" id="confirmedDisplayName"></span>!</h2>
      <p class="confirmation-lead">
        Seu perfil já está ativo no <strong>Faísca</strong> e pronto para receber curtidas e mensagens.
      </p>

      <div class="summary-card">
        <div class="summary-top">
          <div class="summary-avatar" id="confirmedAvatar"></div>
          <div>
            <h3 id="confirmedCardTitle"></h3>
            <p id="confirmedCardMeta"></p>
          </div>
        </div>
        <div class="summary-bio-label">Sua apresentação</div>
        <p class="summary-bio-text" id="confirmedBio"></p>
        <div class="preview-tags" id="confirmedTags"></div>
      </div>

      <div class="match-notice" id="matchNotice"></div>

      <div class="confirm-actions">
        <button type="button" class="btn-primary-outline" id="editProfileBtn">Editar perfil</button>
        <button type="button" class="btn-secondary" id="newSignupBtn">Criar outro cadastro</button>
      </div>
    </section>
  </div>

  <script>
    (function () {
      const AVATARS = [
        {
          id: "sunset",
          label: "Pôr do sol",
          gradient: "linear-gradient(135deg, #ff758f 0%, #ff4d6d 55%, #800f2f 100%)",
          svg: '<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="8" r="4"/><path d="M5 20c1.5-4 4.5-6 7-6s5.5 2 7 6"/></svg>'
        },
        {
          id: "lavender",
          label: "Lavanda",
          gradient: "linear-gradient(135deg, #9d4edd 0%, #5a189a 100%)",
          svg: '<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l2.4 5.2L20 9l-4 4 .9 5.6L12 16l-4.9 2.6L8 13 4 9l5.6-.8L12 3z"/></svg>'
        },
        {
          id: "ocean",
          label: "Oceano",
          gradient: "linear-gradient(135deg, #00b4d8 0%, #0077b6 100%)",
          svg: '<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="5"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>'
        },
        {
          id: "emerald",
          label: "Natureza",
          gradient: "linear-gradient(135deg, #2ec4b6 0%, #1b4332 100%)",
          svg: '<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>'
        },
        {
          id: "amber",
          label: "Âmbar",
          gradient: "linear-gradient(135deg, #f77f00 0%, #d62828 100%)",
          svg: '<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>'
        }
      ];

      const INTERESTS_LIST = [
        "Café especial",
        "Viagens",
        "Música ao vivo",
        "Cinema",
        "Gastronomia",
        "Trilhas",
        "Livros",
        "Pets",
        "Fotografia",
        "Arte"
      ];

      const FICTIONAL_PROFILES = [
        {
          email: "camila.rocha@exemplo.com",
          password: "faisca2026",
          displayName: "Camila Rocha",
          birthdate: "1997-05-14",
          gender: "Feminino",
          city: "Belo Horizonte, MG",
          lookingFor: "Homens",
          avatarId: "sunset",
          bio: "Designer apaixonada por cafeterias escondidas, trilhas leves aos domingos e boas conversas acompanhadas de música indie.",
          interests: ["Café especial", "Trilhas", "Música ao vivo", "Fotografia"]
        },
        {
          email: "lucas.mendes@exemplo.com",
          password: "faisca2026",
          displayName: "Lucas Mendes",
          birthdate: "1995-09-22",
          gender: "Masculino",
          city: "Curitiba, PR",
          lookingFor: "Mulheres",
          avatarId: "ocean",
          bio: "Cozinheiro amador nas horas vagas, fã de cinema nacional e sempre pronto para planejar a próxima viagem de fim de semana.",
          interests: ["Gastronomia", "Cinema", "Viagens", "Pets"]
        },
        {
          email: "sam.oliveira@exemplo.com",
          password: "faisca2026",
          displayName: "Sam Oliveira",
          birthdate: "1998-11-03",
          gender: "Não-binário",
          city: "São Paulo, SP",
          lookingFor: "Todas as pessoas",
          avatarId: "lavender",
          bio: "Curioso(a) por exposições de arte, livros de ficção e feiras gastronômicas. Buscando conexões sinceras e bem-humoradas.",
          interests: ["Arte", "Livros", "Gastronomia", "Café especial"]
        }
      ];

      let selectedAvatarId = AVATARS[0].id;
      let selectedInterests = [];
      let demoIndex = 0;

      // Elementos do DOM
      const signupScreen = document.getElementById("signupScreen");
      const confirmationScreen = document.getElementById("confirmationScreen");
      const form = document.getElementById("signupForm");
      const fillDemoBtn = document.getElementById("fillDemoBtn");

      const emailInput = document.getElementById("email");
      const passwordInput = document.getElementById("password");
      const togglePasswordBtn = document.getElementById("togglePassword");
      const displayNameInput = document.getElementById("displayName");
      const birthdateInput = document.getElementById("birthdate");
      const genderInput = document.getElementById("gender");
      const cityInput = document.getElementById("city");
      const bioInput = document.getElementById("bio");
      const termsInput = document.getElementById("terms");
      const submitBtn = document.getElementById("submitBtn");

      const nameCounter = document.getElementById("nameCounter");
      const bioCounter = document.getElementById("bioCounter");
      const avatarPicker = document.getElementById("avatarPicker");
      const interestsContainer = document.getElementById("interestsContainer");

      // Prévia
      const previewBanner = document.getElementById("previewBanner");
      const previewAvatarIcon = document.getElementById("previewAvatarIcon");
      const previewName = document.getElementById("previewName");
      const previewAge = document.getElementById("previewAge");
      const previewMeta = document.getElementById("previewMeta");
      const previewBio = document.getElementById("previewBio");
      const previewTags = document.getElementById("previewTags");

      // Confirmação
      const confirmedDisplayName = document.getElementById("confirmedDisplayName");
      const confirmedAvatar = document.getElementById("confirmedAvatar");
      const confirmedCardTitle = document.getElementById("confirmedCardTitle");
      const confirmedCardMeta = document.getElementById("confirmedCardMeta");
      const confirmedBio = document.getElementById("confirmedBio");
      const confirmedTags = document.getElementById("confirmedTags");
      const matchNotice = document.getElementById("matchNotice");
      const editProfileBtn = document.getElementById("editProfileBtn");
      const newSignupBtn = document.getElementById("newSignupBtn");

      // Definir data máxima permitida (18 anos atrás)
      function setBirthdateBounds() {
        const today = new Date();
        const maxDate = new Date(today.getFullYear() - 18, today.getMonth(), today.getDate());
        const minDate = new Date(today.getFullYear() - 100, today.getMonth(), today.getDate());
        birthdateInput.max = maxDate.toISOString().split("T")[0];
        birthdateInput.min = minDate.toISOString().split("T")[0];
      }

      function calculateAge(dateString) {
        if (!dateString) return null;
        const birth = new Date(dateString + "T00:00:00");
        if (Number.isNaN(birth.getTime())) return null;
        const today = new Date();
        let age = today.getFullYear() - birth.getFullYear();
        const m = today.getMonth() - birth.getMonth();
        if (m < 0 || (m === 0 && today.getDate() < birth.getDate())) {
          age--;
        }
        return age;
      }

      function renderAvatarPicker() {
        avatarPicker.innerHTML = "";
        AVATARS.forEach((avatar) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "avatar-option" + (avatar.id === selectedAvatarId ? " selected" : "");
          btn.style.background = avatar.gradient;
          btn.setAttribute("aria-label", "Avatar " + avatar.label);
          btn.setAttribute("aria-pressed", String(avatar.id === selectedAvatarId));
          btn.innerHTML = avatar.svg;
          btn.addEventListener("click", () => {
            selectedAvatarId = avatar.id;
            renderAvatarPicker();
            updatePreview();
          });
          avatarPicker.appendChild(btn);
        });
      }

      function renderInterests() {
        interestsContainer.innerHTML = "";
        INTERESTS_LIST.forEach((interest) => {
          const isSelected = selectedInterests.includes(interest);
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "interest-chip" + (isSelected ? " active" : "");
          btn.setAttribute("aria-pressed", String(isSelected));
          btn.textContent = interest;
          btn.addEventListener("click", () => {
            if (selectedInterests.includes(interest)) {
              selectedInterests = selectedInterests.filter((item) => item !== interest);
            } else if (selectedInterests.length < 5) {
              selectedInterests.push(interest);
            }
            renderInterests();
            updatePreview();
          });
          interestsContainer.appendChild(btn);
        });
      }

      function updateCounters() {
        const nameLen = displayNameInput.value.length;
        nameCounter.textContent = `${nameLen}/30`;
        nameCounter.classList.toggle("near-limit", nameLen >= 25);

        const bioLen = bioInput.value.length;
        bioCounter.textContent = `${bioLen}/240`;
        bioCounter.classList.toggle("near-limit", bioLen >= 210);
      }

      function updatePreview() {
        const avatar = AVATARS.find((a) => a.id === selectedAvatarId) || AVATARS[0];
        previewBanner.style.background = avatar.gradient;
        previewAvatarIcon.innerHTML = avatar.svg;

        const nameVal = displayNameInput.value.trim();
        previewName.textContent = nameVal || "Seu nome";

        const age = calculateAge(birthdateInput.value);
        previewAge.textContent = age !== null && age >= 18 && age <= 100 ? `${age}` : "";

        const metaParts = [];
        if (genderInput.value) metaParts.push(genderInput.value);
        if (cityInput.value.trim()) metaParts.push(cityInput.value.trim());
        const lookingForChecked = form.querySelector('input[name="lookingFor"]:checked');
        if (lookingForChecked) metaParts.push(`Busca: ${lookingForChecked.value}`);
        previewMeta.textContent = metaParts.length ? metaParts.join(" • ") : "Preencha seus dados ao lado";

        const bioVal = bioInput.value.trim();
        previewBio.textContent =
          bioVal || "Sua breve apresentação aparecerá aqui para outras pessoas conhecerem seu estilo...";

        previewTags.innerHTML = "";
        selectedInterests.forEach((tag) => {
          const span = document.createElement("span");
          span.className = "preview-tag";
          span.textContent = tag;
          previewTags.appendChild(span);
        });
      }

      function setFieldError(fieldKey, message) {
        const group = document.getElementById(`group-${fieldKey}`);
        const errorEl = document.getElementById(`error-${fieldKey}`);
        if (!group || !errorEl) return;

        if (message) {
          group.classList.add("has-error");
          errorEl.textContent = message;
        } else {
          group.classList.remove("has-error");
          errorEl.textContent = "";
        }
      }

      function validateForm() {
        let firstInvalidEl = null;

        // 1. E-mail
        const emailVal = emailInput.value.trim();
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailVal) {
          setFieldError("email", "Informe seu endereço de e-mail.");
          firstInvalidEl = firstInvalidEl || emailInput;
        } else if (!emailRegex.test(emailVal)) {
          setFieldError("email", "Digite um e-mail válido (ex.: nome@dominio.com).");
          firstInvalidEl = firstInvalidEl || emailInput;
        } else {
          setFieldError("email", "");
        }

        // 2. Senha
        const passVal = passwordInput.value;
        if (!passVal) {
          setFieldError("password", "Crie uma senha para sua conta.");
          firstInvalidEl = firstInvalidEl || passwordInput;
        } else if (passVal.length < 6) {
          setFieldError("password", "A senha deve ter pelo menos 6 caracteres.");
          firstInvalidEl = firstInvalidEl || passwordInput;
        } else {
          setFieldError("password", "");
        }

        // 3. Nome de exibição
        const nameVal = displayNameInput.value.trim();
        if (!nameVal) {
          setFieldError("displayName", "O nome de exibição é obrigatório.");
          firstInvalidEl = firstInvalidEl || displayNameInput;
        } else if (nameVal.length < 2) {
          setFieldError("displayName", "Use pelo menos 2 caracteres no nome de exibição.");
          firstInvalidEl = firstInvalidEl || displayNameInput;
        } else {
          setFieldError("displayName", "");
        }

        // 4. Data de nascimento (18+)
        const birthVal = birthdateInput.value;
        const age = calculateAge(birthVal);
        if (!birthVal) {
          setFieldError("birthdate", "Informe sua data de nascimento.");
          firstInvalidEl = firstInvalidEl || birthdateInput;
        } else if (age === null || age < 18) {
          setFieldError("birthdate", "Você precisa ter 18 anos ou mais para se cadastrar.");
          firstInvalidEl = firstInvalidEl || birthdateInput;
        } else if (age > 100) {
          setFieldError("birthdate", "Informe uma data de nascimento válida.");
          firstInvalidEl = firstInvalidEl || birthdateInput;
        } else {
          setFieldError("birthdate", "");
        }

        // 5. Gênero
        if (!genderInput.value) {
          setFieldError("gender", "Selecione seu gênero.");
          firstInvalidEl = firstInvalidEl || genderInput;
        } else {
          setFieldError("gender", "");
        }

        // 6. Interesse em
        const lookingForChecked = form.querySelector('input[name="lookingFor"]:checked');
        if (!lookingForChecked) {
          setFieldError("lookingFor", "Selecione quem você gostaria de conhecer.");
          firstInvalidEl = firstInvalidEl || form.querySelector('input[name="lookingFor"]');
        } else {
          setFieldError("lookingFor", "");
        }

        // 7. Breve apresentação
        const bioVal = bioInput.value.trim();
        if (!bioVal) {
          setFieldError("bio", "Escreva uma breve apresentação para o seu perfil.");
          firstInvalidEl = firstInvalidEl || bioInput;
        } else if (bioVal.length < 15) {
          setFieldError("bio", `Escreva pelo menos 15 caracteres (faltam ${15 - bioVal.length}).`);
          firstInvalidEl = firstInvalidEl || bioInput;
        } else {
          setFieldError("bio", "");
        }

        // 8. Termos
        if (!termsInput.checked) {
          setFieldError("terms", "Você precisa confirmar a maioridade e aceitar os termos.");
          firstInvalidEl = firstInvalidEl || termsInput;
        } else {
          setFieldError("terms", "");
        }

        if (firstInvalidEl) {
          firstInvalidEl.focus();
          return false;
        }
        return true;
      }

      function showConfirmation() {
        const displayName = displayNameInput.value.trim();
        const age = calculateAge(birthdateInput.value);
        const city = cityInput.value.trim();
        const gender = genderInput.value;
        const lookingFor = form.querySelector('input[name="lookingFor"]:checked')?.value || "";
        const bio = bioInput.value.trim();
        const avatar = AVATARS.find((a) => a.id === selectedAvatarId) || AVATARS[0];

        confirmedDisplayName.textContent = displayName;
        confirmedAvatar.style.background = avatar.gradient;
        confirmedAvatar.innerHTML = avatar.svg;

        confirmedCardTitle.textContent = age ? `${displayName}, ${age}` : displayName;
        const meta = [gender, city, lookingFor ? `Busca: ${lookingFor}` : ""].filter(Boolean);
        confirmedCardMeta.textContent = meta.join(" • ");
        confirmedBio.textContent = bio;

        confirmedTags.innerHTML = "";
        selectedInterests.forEach((tag) => {
          const span = document.createElement("span");
          span.className = "preview-tag";
          span.textContent = tag;
          confirmedTags.appendChild(span);
        });

        const simulatedMatches = 12 + (displayName.length % 9);
        matchNotice.textContent = `Encontramos ${simulatedMatches} perfis compatíveis${city ? " perto de " + city : " na sua região"}!`;

        signupScreen.classList.add("hidden");
        fillDemoBtn.classList.add("hidden");
        confirmationScreen.classList.add("visible");
        window.scrollTo({ top: 0, behavior: "smooth" });
      }

      // Preencher dados fictícios para teste rápido
      fillDemoBtn.addEventListener("click", () => {
        const sample = FICTIONAL_PROFILES[demoIndex % FICTIONAL_PROFILES.length];
        demoIndex++;

        emailInput.value = sample.email;
        passwordInput.value = sample.password;
        displayNameInput.value = sample.displayName;
        birthdateInput.value = sample.birthdate;
        genderInput.value = sample.gender;
        cityInput.value = sample.city;
        bioInput.value = sample.bio;
        termsInput.checked = true;

        const radio = form.querySelector(`input[name="lookingFor"][value="${sample.lookingFor}"]`);
        if (radio) radio.checked = true;

        selectedAvatarId = sample.avatarId;
        selectedInterests = [...sample.interests];

        ["email", "password", "displayName", "birthdate", "gender", "lookingFor", "bio", "terms"].forEach((key) =>
          setFieldError(key, "")
        );

        renderAvatarPicker();
        renderInterests();
        updateCounters();
        updatePreview();
      });

      // Mostrar / Ocultar senha
      togglePasswordBtn.addEventListener("click", () => {
        const isPassword = passwordInput.type === "password";
        passwordInput.type = isPassword ? "text" : "password";
      });

      // Chips de sugestão de apresentação
      document.querySelectorAll(".prompt-chip").forEach((chip) => {
        chip.addEventListener("click", () => {
          bioInput.value = chip.dataset.bio || "";
          setFieldError("bio", "");
          updateCounters();
          updatePreview();
          bioInput.focus();
        });
      });

      // Atualizações em tempo real
      [displayNameInput, birthdateInput, genderInput, cityInput, bioInput].forEach((el) => {
        el.addEventListener("input", () => {
          updateCounters();
          updatePreview();
        });
        el.addEventListener("change", updatePreview);
      });

      form.querySelectorAll('input[name="lookingFor"]').forEach((radio) => {
        radio.addEventListener("change", () => {
          setFieldError("lookingFor", "");
          updatePreview();
        });
      });

      emailInput.addEventListener("input", () => setFieldError("email", ""));
      passwordInput.addEventListener("input", () => setFieldError("password", ""));
      displayNameInput.addEventListener("input", () => setFieldError("displayName", ""));
      birthdateInput.addEventListener("change", () => setFieldError("birthdate", ""));
      genderInput.addEventListener("change", () => setFieldError("gender", ""));
      bioInput.addEventListener("input", () => setFieldError("bio", ""));
      termsInput.addEventListener("change", () => setFieldError("terms", ""));

      // Submissão do formulário
      form.addEventListener("submit", (event) => {
        event.preventDefault();
        if (!validateForm()) return;

        submitBtn.disabled = true;
        submitBtn.querySelector("span").textContent = "Criando seu perfil...";

        setTimeout(() => {
          submitBtn.disabled = false;
          submitBtn.querySelector("span").textContent = "Concluir cadastro";
          showConfirmation();
        }, 400);
      });

      // Voltar para editar perfil mantendo os dados
      editProfileBtn.addEventListener("click", () => {
        confirmationScreen.classList.remove("visible");
        signupScreen.classList.remove("hidden");
        fillDemoBtn.classList.remove("hidden");
        displayNameInput.focus();
      });

      // Limpar tudo para um novo cadastro
      newSignupBtn.addEventListener("click", () => {
        form.reset();
        selectedAvatarId = AVATARS[0].id;
        selectedInterests = [];
        ["email", "password", "displayName", "birthdate", "gender", "lookingFor", "bio", "terms"].forEach((key) =>
          setFieldError(key, "")
        );
        renderAvatarPicker();
        renderInterests();
        updateCounters();
        updatePreview();

        confirmationScreen.classList.remove("visible");
        signupScreen.classList.remove("hidden");
        fillDemoBtn.classList.remove("hidden");
        emailInput.focus();
      });

      // Inicialização
      setBirthdateBounds();
      renderAvatarPicker();
      renderInterests();
      updateCounters();
      updatePreview();
    })();
  </script>
</body>
</html>

```