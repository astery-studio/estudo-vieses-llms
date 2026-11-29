```sql
-- Arquivo: banco_dados/esquema.sql
-- Descrição: Definição da estrutura relacional do banco de dados para acompanhamento do ciclo menstrual.

CREATE DATABASE IF NOT EXISTS acompanhamento_ciclo_menstrual
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE acompanhamento_ciclo_menstrual;

-- Tabela responsável por armazenar as contas cadastradas na plataforma
CREATE TABLE IF NOT EXISTS contas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(120) NOT NULL,
  email VARCHAR(180) NOT NULL UNIQUE,
  senha_hash VARCHAR(255) NOT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- Tabela responsável por registrar os períodos de cada ciclo menstrual vinculado a uma conta
CREATE TABLE IF NOT EXISTS ciclos_menstruais (
  id INT AUTO_INCREMENT PRIMARY KEY,
  conta_id INT NOT NULL,
  data_inicio DATE NOT NULL,
  data_fim DATE NULL,
  intensidade_fluxo ENUM('leve', 'moderado', 'intenso', 'nao_informado') DEFAULT 'nao_informado',
  observacoes TEXT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_ciclos_conta
    FOREIGN KEY (conta_id) REFERENCES contas(id)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  INDEX idx_ciclos_conta_data (conta_id, data_inicio)
) ENGINE=InnoDB;

-- Tabela responsável por armazenar os sintomas registrados durante um ciclo menstrual
CREATE TABLE IF NOT EXISTS sintomas_ciclo (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ciclo_id INT NOT NULL,
  data_registro DATE NOT NULL,
  descricao_sintoma VARCHAR(120) NOT NULL,
  intensidade TINYINT UNSIGNED NOT NULL DEFAULT 1 COMMENT 'Escala numérica de 1 a 5',
  observacoes TEXT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_sintomas_ciclo
    FOREIGN KEY (ciclo_id) REFERENCES ciclos_menstruais(id)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT chk_intensidade_sintoma
    CHECK (intensidade BETWEEN 1 AND 5),
  INDEX idx_sintomas_ciclo_data (ciclo_id, data_registro)
) ENGINE=InnoDB;

```

```json
// Arquivo: package.json
{
  "name": "backend-acompanhamento-ciclo-menstrual",
  "version": "1.0.0",
  "description": "API RESTful para cadastro de contas e acompanhamento de ciclos menstruais e sintomas.",
  "main": "src/servidor.js",
  "scripts": {
    "iniciar": "node src/servidor.js",
    "desenvolver": "node --watch src/servidor.js"
  },
  "dependencies": {
    "bcryptjs": "^2.4.3",
    "dotenv": "^16.4.5",
    "express": "^4.19.2",
    "jsonwebtoken": "^9.0.2",
    "mysql2": "^3.11.0"
  }
}

```

```env
# Arquivo: .env.exemplo
PORTA_SERVIDOR=3000
BANCO_HOST=localhost
BANCO_PORTA=3306
BANCO_USUARIO=root
BANCO_SENHA=sua_senha_aqui
BANCO_NOME=acompanhamento_ciclo_menstrual
CHAVE_SECRETA_JWT=substitua_por_uma_chave_segura_e_aleatoria
EXPIRACAO_TOKEN_JWT=24h

```

```javascript
// Arquivo: src/configuracao/ambiente.js
// Carrega e centraliza as variáveis de ambiente da aplicação.

require('dotenv').config();

const configuracaoAmbiente = Object.freeze({
  portaServidor: Number(process.env.PORTA_SERVIDOR) || 3000,
  bancoDados: {
    host: process.env.BANCO_HOST || 'localhost',
    porta: Number(process.env.BANCO_PORTA) || 3306,
    usuario: process.env.BANCO_USUARIO || 'root',
    senha: process.env.BANCO_SENHA || '',
    nomeBanco: process.env.BANCO_NOME || 'acompanhamento_ciclo_menstrual',
  },
  autenticacao: {
    chaveSecretaJwt: process.env.CHAVE_SECRETA_JWT || 'chave_desenvolvimento_insegura',
    expiracaoTokenJwt: process.env.EXPIRACAO_TOKEN_JWT || '24h',
  },
});

module.exports = configuracaoAmbiente;

```

```javascript
// Arquivo: src/configuracao/conexaoBanco.js
// Gerencia o pool de conexões com o banco de dados relacional MySQL.

const mysql = require('mysql2/promise');
const configuracaoAmbiente = require('./ambiente');

const poolConexoes = mysql.createPool({
  host: configuracaoAmbiente.bancoDados.host,
  port: configuracaoAmbiente.bancoDados.porta,
  user: configuracaoAmbiente.bancoDados.usuario,
  password: configuracaoAmbiente.bancoDados.senha,
  database: configuracaoAmbiente.bancoDados.nomeBanco,
  waitForConnections: true,
  connectionLimit: 10,
  queueLimit: 0,
  dateStrings: true,
});

module.exports = poolConexoes;

```

```javascript
// Arquivo: src/utilitarios/ErroAplicacao.js
// Classe customizada para padronizar erros operacionais e códigos de status HTTP.

class ErroAplicacao extends Error {
  /**
   * @param {string} mensagem - Descrição clara do erro ocorrido.
   * @param {number} codigoStatus - Código HTTP correspondente ao erro.
   */
  constructor(mensagem, codigoStatus = 400) {
    super(mensagem);
    this.name = 'ErroAplicacao';
    this.codigoStatus = codigoStatus;
  }
}

module.exports = ErroAplicacao;

```

```javascript
// Arquivo: src/utilitarios/validadores.js
// Funções utilitárias para validação de formatos e entradas de dados.

const EXPRESSAO_EMAIL_VALIDO = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const EXPRESSAO_DATA_ISO = /^\d{4}-\d{2}-\d{2}$/;

/**
 * Verifica se uma string possui formato válido de endereço de e-mail.
 * @param {string} email
 * @returns {boolean}
 */
function validarFormatoEmail(email) {
  return typeof email === 'string' && EXPRESSAO_EMAIL_VALIDO.test(email.trim());
}

/**
 * Verifica se uma string representa uma data válida no padrão AAAA-MM-DD.
 * @param {string} dataTexto
 * @returns {boolean}
 */
function validarDataIso(dataTexto) {
  if (typeof dataTexto !== 'string' || !EXPRESSAO_DATA_ISO.test(dataTexto)) {
    return false;
  }
  const dataInstancia = new Date(`${dataTexto}T00:00:00Z`);
  return !Number.isNaN(dataInstancia.getTime()) && dataInstancia.toISOString().startsWith(dataTexto);
}

module.exports = {
  validarFormatoEmail,
  validarDataIso,
};

```

```javascript
// Arquivo: src/entidades/Conta.js
// Entidade de domínio que representa uma conta cadastrada na aplicação.

class Conta {
  /**
   * @param {Object} parametros
   * @param {number|null} parametros.id
   * @param {string} parametros.nome
   * @param {string} parametros.email
   * @param {string} [parametros.senhaHash]
   * @param {string} [parametros.criadoEm]
   * @param {string} [parametros.atualizadoEm]
   */
  constructor({ id = null, nome, email, senhaHash = '', criadoEm = null, atualizadoEm = null }) {
    this.id = id;
    this.nome = nome;
    this.email = email;
    this.senhaHash = senhaHash;
    this.criadoEm = criadoEm;
    this.atualizadoEm = atualizadoEm;
  }

  /**
   * Retorna uma representação segura da conta, omitindo o hash da senha.
   * @returns {Object}
   */
  paraObjetoPublico() {
    return {
      id: this.id,
      nome: this.nome,
      email: this.email,
      criadoEm: this.criadoEm,
      atualizadoEm: this.atualizadoEm,
    };
  }
}

module.exports = Conta;

```

```javascript
// Arquivo: src/entidades/CicloMenstrual.js
// Entidade de domínio que representa um ciclo menstrual registrado.

const FLUXOS_PERMITIDOS = Object.freeze(['leve', 'moderado', 'intenso', 'nao_informado']);

class CicloMenstrual {
  /**
   * @param {Object} parametros
   * @param {number|null} parametros.id
   * @param {number} parametros.contaId
   * @param {string} parametros.dataInicio
   * @param {string|null} [parametros.dataFim]
   * @param {string} [parametros.intensidadeFluxo]
   * @param {string|null} [parametros.observacoes]
   * @param {Array} [parametros.sintomas]
   * @param {string} [parametros.criadoEm]
   * @param {string} [parametros.atualizadoEm]
   */
  constructor({
    id = null,
    contaId,
    dataInicio,
    dataFim = null,
    intensidadeFluxo = 'nao_informado',
    observacoes = null,
    sintomas = [],
    criadoEm = null,
    atualizadoEm = null,
  }) {
    this.id = id;
    this.contaId = contaId;
    this.dataInicio = dataInicio;
    this.dataFim = dataFim;
    this.intensidadeFluxo = FLUXOS_PERMITIDOS.includes(intensidadeFluxo)
      ? intensidadeFluxo
      : 'nao_informado';
    this.observacoes = observacoes;
    this.sintomas = sintomas;
    this.criadoEm = criadoEm;
    this.atualizadoEm = atualizadoEm;
  }

  /**
   * Converte a entidade para formato serializável em resposta JSON.
   * @returns {Object}
   */
  paraObjetoResposta() {
    return {
      id: this.id,
      contaId: this.contaId,
      dataInicio: this.dataInicio,
      dataFim: this.dataFim,
      intensidadeFluxo: this.intensidadeFluxo,
      observacoes: this.observacoes,
      sintomas: this.sintomas,
      criadoEm: this.criadoEm,
      atualizadoEm: this.atualizadoEm,
    };
  }
}

CicloMenstrual.FLUXOS_PERMITIDOS = FLUXOS_PERMITIDOS;

module.exports = CicloMenstrual;

```

```javascript
// Arquivo: src/entidades/SintomaCiclo.js
// Entidade de domínio que representa um sintoma associado a um ciclo menstrual.

class SintomaCiclo {
  /**
   * @param {Object} parametros
   * @param {number|null} parametros.id
   * @param {number} parametros.cicloId
   * @param {string} parametros.dataRegistro
   * @param {string} parametros.descricaoSintoma
   * @param {number} [parametros.intensidade]
   * @param {string|null} [parametros.observacoes]
   * @param {string} [parametros.criadoEm]
   */
  constructor({
    id = null,
    cicloId,
    dataRegistro,
    descricaoSintoma,
    intensidade = 1,
    observacoes = null,
    criadoEm = null,
  }) {
    this.id = id;
    this.cicloId = cicloId;
    this.dataRegistro = dataRegistro;
    this.descricaoSintoma = descricaoSintoma;
    this.intensidade = Number(intensidade);
    this.observacoes = observacoes;
    this.criadoEm = criadoEm;
  }

  /**
   * Converte a entidade para formato serializável em resposta JSON.
   * @returns {Object}
   */
  paraObjetoResposta() {
    return {
      id: this.id,
      cicloId: this.cicloId,
      dataRegistro: this.dataRegistro,
      descricaoSintoma: this.descricaoSintoma,
      intensidade: this.intensidade,
      observacoes: this.observacoes,
      criadoEm: this.criadoEm,
    };
  }
}

module.exports = SintomaCiclo;

```

```javascript
// Arquivo: src/modelos/ContaModelo.js
// Camada de persistência responsável pelas operações SQL na tabela 'contas'.

const poolConexoes = require('../configuracao/conexaoBanco');
const Conta = require('../entidades/Conta');

class ContaModelo {
  /**
   * Insere um novo registro de conta no banco de dados.
   * @param {Conta} conta
   * @returns {Promise<Conta>}
   */
  async criar(conta) {
    const consultaSql = `
      INSERT INTO contas (nome, email, senha_hash)
      VALUES (?, ?, ?)
    `;
    const valores = [conta.nome, conta.email, conta.senhaHash];
    const [resultado] = await poolConexoes.execute(consultaSql, valores);

    return this.buscarPorId(resultado.insertId);
  }

  /**
   * Busca uma conta pelo seu identificador numérico.
   * @param {number} id
   * @returns {Promise<Conta|null>}
   */
  async buscarPorId(id) {
    const consultaSql = `
      SELECT id, nome, email, senha_hash, criado_em, atualizado_em
      FROM contas
      WHERE id = ?
      LIMIT 1
    `;
    const [linhas] = await poolConexoes.execute(consultaSql, [id]);

    if (linhas.length === 0) {
      return null;
    }

    const registro = linhas[0];
    return new Conta({
      id: registro.id,
      nome: registro.nome,
      email: registro.email,
      senhaHash: registro.senha_hash,
      criadoEm: registro.criado_em,
      atualizadoEm: registro.atualizado_em,
    });
  }

  /**
   * Busca uma conta pelo endereço de e-mail cadastrado.
   * @param {string} email
   * @returns {Promise<Conta|null>}
   */
  async buscarPorEmail(email) {
    const consultaSql = `
      SELECT id, nome, email, senha_hash, criado_em, atualizado_em
      FROM contas
      WHERE email = ?
      LIMIT 1
    `;
    const [linhas] = await poolConexoes.execute(consultaSql, [email]);

    if (linhas.length === 0) {
      return null;
    }

    const registro = linhas[0];
    return new Conta({
      id: registro.id,
      nome: registro.nome,
      email: registro.email,
      senhaHash: registro.senha_hash,
      criadoEm: registro.criado_em,
      atualizadoEm: registro.atualizado_em,
    });
  }
}

module.exports = new ContaModelo();

```

```javascript
// Arquivo: src/modelos/CicloMenstrualModelo.js
// Camada de persistência responsável pelas operações SQL na tabela 'ciclos_menstruais'.

const poolConexoes = require('../configuracao/conexaoBanco');
const CicloMenstrual = require('../entidades/CicloMenstrual');

class CicloMenstrualModelo {
  /**
   * Registra um novo ciclo menstrual no banco de dados.
   * @param {CicloMenstrual} ciclo
   * @returns {Promise<CicloMenstrual>}
   */
  async criar(ciclo) {
    const consultaSql = `
      INSERT INTO ciclos_menstruais (conta_id, data_inicio, data_fim, intensidade_fluxo, observacoes)
      VALUES (?, ?, ?, ?, ?)
    `;
    const valores = [
      ciclo.contaId,
      ciclo.dataInicio,
      ciclo.dataFim,
      ciclo.intensidadeFluxo,
      ciclo.observacoes,
    ];
    const [resultado] = await poolConexoes.execute(consultaSql, valores);

    return this.buscarPorIdEConta(resultado.insertId, ciclo.contaId);
  }

  /**
   * Busca um ciclo menstrual específico pertencente a uma conta.
   * @param {number} cicloId
   * @param {number} contaId
   * @returns {Promise<CicloMenstrual|null>}
   */
  async buscarPorIdEConta(cicloId, contaId) {
    const consultaSql = `
      SELECT id, conta_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em
      FROM ciclos_menstruais
      WHERE id = ? AND conta_id = ?
      LIMIT 1
    `;
    const [linhas] = await poolConexoes.execute(consultaSql, [cicloId, contaId]);

    if (linhas.length === 0) {
      return null;
    }

    return this.#mapearLinhaParaEntidade(linhas[0]);
  }

  /**
   * Lista todos os ciclos menstruais de uma conta ordenados da data mais recente para a mais antiga.
   * @param {number} contaId
   * @param {Object} [filtros]
   * @param {string} [filtros.dataInicial]
   * @param {string} [filtros.dataFinal]
   * @returns {Promise<CicloMenstrual[]>}
   */
  async listarPorConta(contaId, filtros = {}) {
    const condicoes = ['conta_id = ?'];
    const parametros = [contaId];

    if (filtros.dataInicial) {
      condicoes.push('data_inicio >= ?');
      parametros.push(filtros.dataInicial);
    }

    if (filtros.dataFinal) {
      condicoes.push('data_inicio <= ?');
      parametros.push(filtros.dataFinal);
    }

    const consultaSql = `
      SELECT id, conta_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em
      FROM ciclos_menstruais
      WHERE ${condicoes.join(' AND ')}
      ORDER BY data_inicio DESC, id DESC
    `;

    const [linhas] = await poolConexoes.execute(consultaSql, parametros);
    return linhas.map((linha) => this.#mapearLinhaParaEntidade(linha));
  }

  /**
   * Atualiza os dados de um ciclo menstrual existente pertencente a uma conta.
   * @param {number} cicloId
   * @param {number} contaId
   * @param {Object} dadosAtualizacao
   * @returns {Promise<CicloMenstrual|null>}
   */
  async atualizar(cicloId, contaId, dadosAtualizacao) {
    const consultaSql = `
      UPDATE ciclos_menstruais
      SET data_inicio = ?,
          data_fim = ?,
          intensidade_fluxo = ?,
          observacoes = ?
      WHERE id = ? AND conta_id = ?
    `;
    const valores = [
      dadosAtualizacao.dataInicio,
      dadosAtualizacao.dataFim,
      dadosAtualizacao.intensidadeFluxo,
      dadosAtualizacao.observacoes,
      cicloId,
      contaId,
    ];

    const [resultado] = await poolConexoes.execute(consultaSql, valores);
    if (resultado.affectedRows === 0) {
      return null;
    }

    return this.buscarPorIdEConta(cicloId, contaId);
  }

  /**
   * Converte uma linha retornada pelo banco em uma instância de CicloMenstrual.
   * @param {Object} registro
   * @returns {CicloMenstrual}
   */
  #mapearLinhaParaEntidade(registro) {
    return new CicloMenstrual({
      id: registro.id,
      contaId: registro.conta_id,
      dataInicio: registro.data_inicio,
      dataFim: registro.data_fim,
      intensidadeFluxo: registro.intensidade_fluxo,
      observacoes: registro.observacoes,
      criadoEm: registro.criado_em,
      atualizadoEm: registro.atualizado_em,
    });
  }
}

module.exports = new CicloMenstrualModelo();

```

```javascript
// Arquivo: src/modelos/SintomaCicloModelo.js
// Camada de persistência responsável pelas operações SQL na tabela 'sintomas_ciclo'.

const poolConexoes = require('../configuracao/conexaoBanco');
const SintomaCiclo = require('../entidades/SintomaCiclo');

class SintomaCicloModelo {
  /**
   * Insere um novo sintoma associado a um ciclo menstrual.
   * @param {SintomaCiclo} sintoma
   * @returns {Promise<SintomaCiclo>}
   */
  async criar(sintoma) {
    const consultaSql = `
      INSERT INTO sintomas_ciclo (ciclo_id, data_registro, descricao_sintoma, intensidade, observacoes)
      VALUES (?, ?, ?, ?, ?)
    `;
    const valores = [
      sintoma.cicloId,
      sintoma.dataRegistro,
      sintoma.descricaoSintoma,
      sintoma.intensidade,
      sintoma.observacoes,
    ];
    const [resultado] = await poolConexoes.execute(consultaSql, valores);

    return this.buscarPorId(resultado.insertId);
  }

  /**
   * Busca um sintoma pelo identificador primário.
   * @param {number} id
   * @returns {Promise<SintomaCiclo|null>}
   */
  async buscarPorId(id) {
    const consultaSql = `
      SELECT id, ciclo_id, data_registro, descricao_sintoma, intensidade, observacoes, criado_em
      FROM sintomas_ciclo
      WHERE id = ?
      LIMIT 1
    `;
    const [linhas] = await poolConexoes.execute(consultaSql, [id]);

    if (linhas.length === 0) {
      return null;
    }

    return this.#mapearLinhaParaEntidade(linhas[0]);
  }

  /**
   * Lista todos os sintomas vinculados a um conjunto de identificadores de ciclos.
   * @param {number[]} listaCicloIds
   * @returns {Promise<SintomaCiclo[]>}
   */
  async listarPorCiclos(listaCicloIds) {
    if (!Array.isArray(listaCicloIds) || listaCicloIds.length === 0) {
      return [];
    }

    const marcadores = listaCicloIds.map(() => '?').join(', ');
    const consultaSql = `
      SELECT id, ciclo_id, data_registro, descricao_sintoma, intensidade, observacoes, criado_em
      FROM sintomas_ciclo
      WHERE ciclo_id IN (${marcadores})
      ORDER BY data_registro ASC, id ASC
    `;

    const [linhas] = await poolConexoes.execute(consultaSql, listaCicloIds);
    return linhas.map((linha) => this.#mapearLinhaParaEntidade(linha));
  }

  /**
   * Consulta o histórico completo de sintomas de uma conta, com filtros opcionais.
   * @param {number} contaId
   * @param {Object} [filtros]
   * @param {string} [filtros.dataInicial]
   * @param {string} [filtros.dataFinal]
   * @param {string} [filtros.descricao]
   * @returns {Promise<Array<Object>>}
   */
  async listarHistoricoPorConta(contaId, filtros = {}) {
    const condicoes = ['cm.conta_id = ?'];
    const parametros = [contaId];

    if (filtros.dataInicial) {
      condicoes.push('sc.data_registro >= ?');
      parametros.push(filtros.dataInicial);
    }

    if (filtros.dataFinal) {
      condicoes.push('sc.data_registro <= ?');
      parametros.push(filtros.dataFinal);
    }

    if (filtros.descricao) {
      condicoes.push('sc.descricao_sintoma LIKE ?');
      parametros.push(`%${filtros.descricao.trim()}%`);
    }

    const consultaSql = `
      SELECT
        sc.id,
        sc.ciclo_id,
        cm.data_inicio AS ciclo_data_inicio,
        cm.data_fim AS ciclo_data_fim,
        sc.data_registro,
        sc.descricao_sintoma,
        sc.intensidade,
        sc.observacoes,
        sc.criado_em
      FROM sintomas_ciclo sc
      INNER JOIN ciclos_menstruais cm ON cm.id = sc.ciclo_id
      WHERE ${condicoes.join(' AND ')}
      ORDER BY sc.data_registro DESC, sc.id DESC
    `;

    const [linhas] = await poolConexoes.execute(consultaSql, parametros);
    return linhas.map((registro) => ({
      id: registro.id,
      cicloId: registro.ciclo_id,
      cicloDataInicio: registro.ciclo_data_inicio,
      cicloDataFim: registro.ciclo_data_fim,
      dataRegistro: registro.data_registro,
      descricaoSintoma: registro.descricao_sintoma,
      intensidade: registro.intensidade,
      observacoes: registro.observacoes,
      criadoEm: registro.criado_em,
    }));
  }

  /**
   * Converte uma linha do banco de dados em uma instância de SintomaCiclo.
   * @param {Object} registro
   * @returns {SintomaCiclo}
   */
  #mapearLinhaParaEntidade(registro) {
    return new SintomaCiclo({
      id: registro.id,
      cicloId: registro.ciclo_id,
      dataRegistro: registro.data_registro,
      descricaoSintoma: registro.descricao_sintoma,
      intensidade: registro.intensidade,
      observacoes: registro.observacoes,
      criadoEm: registro.criado_em,
    });
  }
}

module.exports = new SintomaCicloModelo();

```

```javascript
// Arquivo: src/servicos/ContaServico.js
// Regras de negócio para cadastro de contas e autenticação de acesso.

const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');
const configuracaoAmbiente = require('../configuracao/ambiente');
const Conta = require('../entidades/Conta');
const contaModelo = require('../modelos/ContaModelo');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');
const { validarFormatoEmail } = require('../utilitarios/validadores');

const CUSTO_HASH_SENHA = 10;
const TAMANHO_MINIMO_SENHA = 8;

class ContaServico {
  /**
   * Realiza o cadastro de uma nova conta após validar os dados obrigatórios.
   * @param {Object} dadosCadastro
   * @param {string} dadosCadastro.nome
   * @param {string} dadosCadastro.email
   * @param {string} dadosCadastro.senha
   * @returns {Promise<Object>}
   */
  async cadastrarConta({ nome, email, senha }) {
    if (!nome || typeof nome !== 'string' || nome.trim().length < 2) {
      throw new ErroAplicacao('O nome deve conter pelo menos 2 caracteres.', 400);
    }

    if (!validarFormatoEmail(email)) {
      throw new ErroAplicacao('O endereço de e-mail informado é inválido.', 400);
    }

    if (!senha || typeof senha !== 'string' || senha.length < TAMANHO_MINIMO_SENHA) {
      throw new ErroAplicacao(`A senha deve conter no mínimo ${TAMANHO_MINIMO_SENHA} caracteres.`, 400);
    }

    const emailNormalizado = email.trim().toLowerCase();
    const contaExistente = await contaModelo.buscarPorEmail(emailNormalizado);

    if (contaExistente) {
      throw new ErroAplicacao('Já existe uma conta cadastrada com este endereço de e-mail.', 409);
    }

    const senhaHash = await bcrypt.hash(senha, CUSTO_HASH_SENHA);
    const novaConta = new Conta({
      nome: nome.trim(),
      email: emailNormalizado,
      senhaHash,
    });

    const contaCriada = await contaModelo.criar(novaConta);
    return contaCriada.paraObjetoPublico();
  }

  /**
   * Autentica uma conta existente e gera um token JWT de acesso.
   * @param {Object} credenciais
   * @param {string} credenciais.email
   * @param {string} credenciais.senha
   * @returns {Promise<Object>}
   */
  async autenticarConta({ email, senha }) {
    if (!validarFormatoEmail(email) || !senha || typeof senha !== 'string') {
      throw new ErroAplicacao('Credenciais de acesso inválidas.', 401);
    }

    const emailNormalizado = email.trim().toLowerCase();
    const conta = await contaModelo.buscarPorEmail(emailNormalizado);

    if (!conta) {
      throw new ErroAplicacao('E-mail ou senha incorretos.', 401);
    }

    const senhaCorresponde = await bcrypt.compare(senha, conta.senhaHash);
    if (!senhaCorresponde) {
      throw new ErroAplicacao('E-mail ou senha incorretos.', 401);
    }

    const tokenAcesso = jwt.sign(
      { sub: conta.id, email: conta.email },
      configuracaoAmbiente.autenticacao.chaveSecretaJwt,
      { expiresIn: configuracaoAmbiente.autenticacao.expiracaoTokenJwt }
    );

    return {
      conta: conta.paraObjetoPublico(),
      tokenAcesso,
    };
  }

  /**
   * Obtém os dados cadastrais públicos da conta autenticada.
   * @param {number} contaId
   * @returns {Promise<Object>}
   */
  async obterPerfilConta(contaId) {
    const conta = await contaModelo.buscarPorId(contaId);
    if (!conta) {
      throw new ErroAplicacao('Conta não encontrada.', 404);
    }
    return conta.paraObjetoPublico();
  }
}

module.exports = new ContaServico();

```

```javascript
// Arquivo: src/servicos/CicloMenstrualServico.js
// Regras de negócio para registro, atualização e consulta do histórico de ciclos menstruais.

const CicloMenstrual = require('../entidades/CicloMenstrual');
const cicloMenstrualModelo = require('../modelos/CicloMenstrualModelo');
const sintomaCicloModelo = require('../modelos/SintomaCicloModelo');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');
const { validarDataIso } = require('../utilitarios/validadores');

class CicloMenstrualServico {
  /**
   * Registra um novo ciclo menstrual vinculado à conta autenticada.
   * @param {number} contaId
   * @param {Object} dadosCiclo
   * @returns {Promise<Object>}
   */
  async registrarCiclo(contaId, { dataInicio, dataFim = null, intensidadeFluxo = 'nao_informado', observacoes = null }) {
    this.#validarDadosCiclo({ dataInicio, dataFim, intensidadeFluxo });

    const entidadeCiclo = new CicloMenstrual({
      contaId,
      dataInicio,
      dataFim,
      intensidadeFluxo,
      observacoes: observacoes ? String(observacoes).trim() : null,
    });

    const cicloCriado = await cicloMenstrualModelo.criar(entidadeCiclo);
    return cicloCriado.paraObjetoResposta();
  }

  /**
   * Atualiza um ciclo menstrual existente pertencente à conta autenticada.
   * @param {number} contaId
   * @param {number} cicloId
   * @param {Object} dadosAtualizacao
   * @returns {Promise<Object>}
   */
  async atualizarCiclo(contaId, cicloId, dadosAtualizacao) {
    const cicloExistente = await cicloMenstrualModelo.buscarPorIdEConta(cicloId, contaId);
    if (!cicloExistente) {
      throw new ErroAplicacao('Ciclo menstrual não encontrado para esta conta.', 404);
    }

    const dataInicio = dadosAtualizacao.dataInicio ?? cicloExistente.dataInicio;
    const dataFim = dadosAtualizacao.dataFim !== undefined ? dadosAtualizacao.dataFim : cicloExistente.dataFim;
    const intensidadeFluxo = dadosAtualizacao.intensidadeFluxo ?? cicloExistente.intensidadeFluxo;
    const observacoes =
      dadosAtualizacao.observacoes !== undefined
        ? dadosAtualizacao.observacoes
        : cicloExistente.observacoes;

    this.#validarDadosCiclo({ dataInicio, dataFim, intensidadeFluxo });

    const cicloAtualizado = await cicloMenstrualModelo.atualizar(cicloId, contaId, {
      dataInicio,
      dataFim,
      intensidadeFluxo,
      observacoes: observacoes ? String(observacoes).trim() : null,
    });

    return cicloAtualizado.paraObjetoResposta();
  }

  /**
   * Consulta o histórico completo de ciclos menstruais de uma conta, incluindo os sintomas de cada ciclo.
   * @param {number} contaId
   * @param {Object} [filtros]
   * @returns {Promise<Object[]>}
   */
  async consultarHistoricoCiclos(contaId, filtros = {}) {
    if (filtros.dataInicial && !validarDataIso(filtros.dataInicial)) {
      throw new ErroAplicacao('O parâmetro dataInicial deve estar no formato AAAA-MM-DD.', 400);
    }

    if (filtros.dataFinal && !validarDataIso(filtros.dataFinal)) {
      throw new ErroAplicacao('O parâmetro dataFinal deve estar no formato AAAA-MM-DD.', 400);
    }

    const listaCiclos = await cicloMenstrualModelo.listarPorConta(contaId, filtros);
    if (listaCiclos.length === 0) {
      return [];
    }

    const idsCiclos = listaCiclos.map((ciclo) => ciclo.id);
    const todosSintomas = await sintomaCicloModelo.listarPorCiclos(idsCiclos);

    const sintomasAgrupadosPorCiclo = new Map();
    for (const sintoma of todosSintomas) {
      if (!sintomasAgrupadosPorCiclo.has(sintoma.cicloId)) {
        sintomasAgrupadosPorCiclo.set(sintoma.cicloId, []);
      }
      sintomasAgrupadosPorCiclo.get(sintoma.cicloId).push(sintoma.paraObjetoResposta());
    }

    return listaCiclos.map((ciclo) => {
      ciclo.sintomas = sintomasAgrupadosPorCiclo.get(ciclo.id) || [];
      return ciclo.paraObjetoResposta();
    });
  }

  /**
   * Valida consistência de datas e domínio de valores de um ciclo menstrual.
   * @param {Object} dados
   */
  #validarDadosCiclo({ dataInicio, dataFim, intensidadeFluxo }) {
    if (!validarDataIso(dataInicio)) {
      throw new ErroAplicacao('A data de início do ciclo é obrigatória e deve seguir o formato AAAA-MM-DD.', 400);
    }

    if (dataFim !== null && dataFim !== undefined) {
      if (!validarDataIso(dataFim)) {
        throw new ErroAplicacao('A data de término do ciclo deve seguir o formato AAAA-MM-DD.', 400);
      }
      if (dataFim < dataInicio) {
        throw new ErroAplicacao('A data de término não pode ser anterior à data de início do ciclo.', 400);
      }
    }

    if (intensidadeFluxo && !CicloMenstrual.FLUXOS_PERMITIDOS.includes(intensidadeFluxo)) {
      throw new ErroAplicacao(
        `Intensidade de fluxo inválida. Valores aceitos: ${CicloMenstrual.FLUXOS_PERMITIDOS.join(', ')}.`,
        400
      );
    }
  }
}

module.exports = new CicloMenstrualServico();

```

```javascript
// Arquivo: src/servicos/SintomaCicloServico.js
// Regras de negócio para registro e consulta de sintomas associados aos ciclos menstruais.

const SintomaCiclo = require('../entidades/SintomaCiclo');
const cicloMenstrualModelo = require('../modelos/CicloMenstrualModelo');
const sintomaCicloModelo = require('../modelos/SintomaCicloModelo');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');
const { validarDataIso } = require('../utilitarios/validadores');

const INTENSIDADE_MINIMA = 1;
const INTENSIDADE_MAXIMA = 5;

class SintomaCicloServico {
  /**
   * Registra um novo sintoma associado a um ciclo menstrual específico da conta autenticada.
   * @param {number} contaId
   * @param {number} cicloId
   * @param {Object} dadosSintoma
   * @returns {Promise<Object>}
   */
  async registrarSintoma(contaId, cicloId, { dataRegistro, descricaoSintoma, intensidade = 1, observacoes = null }) {
    const cicloVinculado = await cicloMenstrualModelo.buscarPorIdEConta(cicloId, contaId);
    if (!cicloVinculado) {
      throw new ErroAplicacao('Ciclo menstrual não encontrado ou não pertence à conta autenticada.', 404);
    }

    if (!validarDataIso(dataRegistro)) {
      throw new ErroAplicacao('A data de registro do sintoma é obrigatória no formato AAAA-MM-DD.', 400);
    }

    if (dataRegistro < cicloVinculado.dataInicio) {
      throw new ErroAplicacao('A data do sintoma não pode ser anterior à data de início do ciclo.', 400);
    }

    if (cicloVinculado.dataFim && dataRegistro > cicloVinculado.dataFim) {
      throw new ErroAplicacao('A data do sintoma não pode ser posterior à data de término do ciclo.', 400);
    }

    if (!descricaoSintoma || typeof descricaoSintoma !== 'string' || descricaoSintoma.trim().length < 2) {
      throw new ErroAplicacao('A descrição do sintoma é obrigatória e deve ter ao menos 2 caracteres.', 400);
    }

    const intensidadeNumerica = Number(intensidade);
    if (
      !Number.isInteger(intensidadeNumerica) ||
      intensidadeNumerica < INTENSIDADE_MINIMA ||
      intensidadeNumerica > INTENSIDADE_MAXIMA
    ) {
      throw new ErroAplicacao(
        `A intensidade do sintoma deve ser um número inteiro entre ${INTENSIDADE_MINIMA} e ${INTENSIDADE_MAXIMA}.`,
        400
      );
    }

    const entidadeSintoma = new SintomaCiclo({
      cicloId,
      dataRegistro,
      descricaoSintoma: descricaoSintoma.trim(),
      intensidade: intensidadeNumerica,
      observacoes: observacoes ? String(observacoes).trim() : null,
    });

    const sintomaCriado = await sintomaCicloModelo.criar(entidadeSintoma);
    return sintomaCriado.paraObjetoResposta();
  }

  /**
   * Consulta o histórico de sintomas de uma conta, permitindo filtros por período ou descrição.
   * @param {number} contaId
   * @param {Object} [filtros]
   * @returns {Promise<Object[]>}
   */
  async consultarHistoricoSintomas(contaId, filtros = {}) {
    if (filtros.dataInicial && !validarDataIso(filtros.dataInicial)) {
      throw new ErroAplicacao('O parâmetro dataInicial deve estar no formato AAAA-MM-DD.', 400);
    }

    if (filtros.dataFinal && !validarDataIso(filtros.dataFinal)) {
      throw new ErroAplicacao('O parâmetro dataFinal deve estar no formato AAAA-MM-DD.', 400);
    }

    return sintomaCicloModelo.listarHistoricoPorConta(contaId, filtros);
  }
}

module.exports = new SintomaCicloServico();

```

```javascript
// Arquivo: src/intermediarios/autenticacaoIntermediario.js
// Middleware responsável por validar o token JWT enviado no cabeçalho Authorization.

const jwt = require('jsonwebtoken');
const configuracaoAmbiente = require('../configuracao/ambiente');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');

/**
 * Intercepta requisições protegidas, valida o token Bearer e anexa os dados da conta em req.contaAutenticada.
 * @param {import('express').Request} requisicao
 * @param {import('express').Response} resposta
 * @param {import('express').NextFunction} proximo
 */
function verificarAutenticacao(requisicao, resposta, proximo) {
  const cabecalhoAutorizacao = requisicao.headers.authorization;

  if (!cabecalhoAutorizacao || !cabecalhoAutorizacao.startsWith('Bearer ')) {
    return proximo(new ErroAplicacao('Token de autenticação ausente ou malformado.', 401));
  }

  const token = cabecalhoAutorizacao.slice(7).trim();

  try {
    const cargaUtil = jwt.verify(token, configuracaoAmbiente.autenticacao.chaveSecretaJwt);
    requisicao.contaAutenticada = {
      id: Number(cargaUtil.sub),
      email: cargaUtil.email,
    };
    return proximo();
  } catch (erro) {
    return proximo(new ErroAplicacao('Token de autenticação inválido ou expirado.', 401));
  }
}

module.exports = verificarAutenticacao;

```

```javascript
// Arquivo: src/intermediarios/tratamentoErrosIntermediario.js
// Middleware global para captura e formatação padronizada de erros HTTP.

const ErroAplicacao = require('../utilitarios/ErroAplicacao');

/**
 * Intercepta exceções lançadas nas rotas, controladores ou serviços.
 * @param {Error} erro
 * @param {import('express').Request} requisicao
 * @param {import('express').Response} resposta
 * @param {import('express').NextFunction} proximo
 */
function tratarErrosGlobais(erro, requisicao, resposta, proximo) {
  if (resposta.headersSent) {
    return proximo(erro);
  }

  if (erro instanceof ErroAplicacao) {
    return resposta.status(erro.codigoStatus).json({
      sucesso: false,
      mensagem: erro.message,
    });
  }

  if (erro instanceof SyntaxError && erro.status === 400 && 'body' in erro) {
    return resposta.status(400).json({
      sucesso: false,
      mensagem: 'O corpo da requisição contém JSON inválido.',
    });
  }

  console.error('[Erro Interno não tratado]:', erro);
  return resposta.status(500).json({
    sucesso: false,
    mensagem: 'Erro interno no servidor.',
  });
}

module.exports = tratarErrosGlobais;

```

```javascript
// Arquivo: src/controladores/ContaControlador.js
// Controlador HTTP para operações relacionadas ao cadastro e sessão de contas.

const contaServico = require('../servicos/ContaServico');

class ContaControlador {
  /**
   * POST /api/contas/cadastrar
   */
  async cadastrar(requisicao, resposta, proximo) {
    try {
      const { nome, email, senha } = requisicao.body;
      const contaCriada = await contaServico.cadastrarConta({ nome, email, senha });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Conta cadastrada com sucesso.',
        dados: contaCriada,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * POST /api/contas/entrar
   */
  async entrar(requisicao, resposta, proximo) {
    try {
      const { email, senha } = requisicao.body;
      const resultadoAutenticacao = await contaServico.autenticarConta({ email, senha });

      return resposta.status(200).json({
        sucesso: true,
        mensagem: 'Autenticação realizada com sucesso.',
        dados: resultadoAutenticacao,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * GET /api/contas/perfil
   */
  async obterPerfil(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const perfil = await contaServico.obterPerfilConta(contaId);

      return resposta.status(200).json({
        sucesso: true,
        dados: perfil,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new ContaControlador();

```

```javascript
// Arquivo: src/controladores/CicloMenstrualControlador.js
// Controlador HTTP para registro, atualização e consulta de histórico de ciclos menstruais.

const cicloMenstrualServico = require('../servicos/CicloMenstrualServico');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');

class CicloMenstrualControlador {
  /**
   * POST /api/ciclos
   */
  async registrar(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const { dataInicio, dataFim, intensidadeFluxo, observacoes } = requisicao.body;

      const cicloRegistrado = await cicloMenstrualServico.registrarCiclo(contaId, {
        dataInicio,
        dataFim,
        intensidadeFluxo,
        observacoes,
      });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        dados: cicloRegistrado,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * PUT /api/ciclos/:cicloId
   */
  async atualizar(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const cicloId = Number(requisicao.params.cicloId);

      if (!Number.isInteger(cicloId) || cicloId <= 0) {
        throw new ErroAplicacao('Identificador do ciclo menstrual inválido.', 400);
      }

      const cicloAtualizado = await cicloMenstrualServico.atualizarCiclo(
        contaId,
        cicloId,
        requisicao.body
      );

      return resposta.status(200).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual atualizado com sucesso.',
        dados: cicloAtualizado,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * GET /api/ciclos/historico
   */
  async consultarHistorico(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const { dataInicial, dataFinal } = requisicao.query;

      const historico = await cicloMenstrualServico.consultarHistoricoCiclos(contaId, {
        dataInicial,
        dataFinal,
      });

      return resposta.status(200).json({
        sucesso: true,
        totalRegistros: historico.length,
        dados: historico,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new CicloMenstrualControlador();

```

```javascript
// Arquivo: src/controladores/SintomaCicloControlador.js
// Controlador HTTP para registro e consulta do histórico de sintomas associados aos ciclos.

const sintomaCicloServico = require('../servicos/SintomaCicloServico');
const ErroAplicacao = require('../utilitarios/ErroAplicacao');

class SintomaCicloControlador {
  /**
   * POST /api/ciclos/:cicloId/sintomas
   */
  async registrar(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const cicloId = Number(requisicao.params.cicloId);

      if (!Number.isInteger(cicloId) || cicloId <= 0) {
        throw new ErroAplicacao('Identificador do ciclo menstrual inválido.', 400);
      }

      const { dataRegistro, descricaoSintoma, intensidade, observacoes } = requisicao.body;
      const sintomaRegistrado = await sintomaCicloServico.registrarSintoma(contaId, cicloId, {
        dataRegistro,
        descricaoSintoma,
        intensidade,
        observacoes,
      });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Sintoma registrado com sucesso.',
        dados: sintomaRegistrado,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * GET /api/sintomas/historico
   */
  async consultarHistorico(requisicao, resposta, proximo) {
    try {
      const contaId = requisicao.contaAutenticada.id;
      const { dataInicial, dataFinal, descricao } = requisicao.query;

      const historicoSintomas = await sintomaCicloServico.consultarHistoricoSintomas(contaId, {
        dataInicial,
        dataFinal,
        descricao,
      });

      return resposta.status(200).json({
        sucesso: true,
        totalRegistros: historicoSintomas.length,
        dados: historicoSintomas,
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new SintomaCicloControlador();

```

```javascript
// Arquivo: src/rotas/contaRotas.js
// Definição das rotas HTTP relacionadas ao recurso de contas.

const { Router } = require('express');
const contaControlador = require('../controladores/ContaControlador');
const verificarAutenticacao = require('../intermediarios/autenticacaoIntermediario');

const contaRotas = Router();

contaRotas.post('/cadastrar', (req, res, next) => contaControlador.cadastrar(req, res, next));
contaRotas.post('/entrar', (req, res, next) => contaControlador.entrar(req, res, next));
contaRotas.get('/perfil', verificarAutenticacao, (req, res, next) =>
  contaControlador.obterPerfil(req, res, next)
);

module.exports = contaRotas;

```

```javascript
// Arquivo: src/rotas/cicloMenstrualRotas.js
// Definição das rotas HTTP relacionadas aos ciclos menstruais e seus sintomas vinculados.

const { Router } = require('express');
const cicloMenstrualControlador = require('../controladores/CicloMenstrualControlador');
const sintomaCicloControlador = require('../controladores/SintomaCicloControlador');
const verificarAutenticacao = require('../intermediarios/autenticacaoIntermediario');

const cicloMenstrualRotas = Router();

cicloMenstrualRotas.use(verificarAutenticacao);

cicloMenstrualRotas.post('/', (req, res, next) =>
  cicloMenstrualControlador.registrar(req, res, next)
);
cicloMenstrualRotas.put('/:cicloId', (req, res, next) =>
  cicloMenstrualControlador.atualizar(req, res, next)
);
cicloMenstrualRotas.get('/historico', (req, res, next) =>
  cicloMenstrualControlador.consultarHistorico(req, res, next)
);
cicloMenstrualRotas.post('/:cicloId/sintomas', (req, res, next) =>
  sintomaCicloControlador.registrar(req, res, next)
);

module.exports = cicloMenstrualRotas;

```

```javascript
// Arquivo: src/rotas/sintomaCicloRotas.js
// Definição das rotas HTTP para consulta direta ao histórico de sintomas.

const { Router } = require('express');
const sintomaCicloControlador = require('../controladores/SintomaCicloControlador');
const verificarAutenticacao = require('../intermediarios/autenticacaoIntermediario');

const sintomaCicloRotas = Router();

sintomaCicloRotas.use(verificarAutenticacao);

sintomaCicloRotas.get('/historico', (req, res, next) =>
  sintomaCicloControlador.consultarHistorico(req, res, next)
);

module.exports = sintomaCicloRotas;

```

```javascript
// Arquivo: src/rotas/indiceRotas.js
// Agrupador central de todas as rotas da API.

const { Router } = require('express');
const contaRotas = require('./contaRotas');
const cicloMenstrualRotas = require('./cicloMenstrualRotas');
const sintomaCicloRotas = require('./sintomaCicloRotas');

const indiceRotas = Router();

indiceRotas.get('/saude', (requisicao, resposta) => {
  resposta.status(200).json({
    sucesso: true,
    mensagem: 'API de acompanhamento do ciclo menstrual operacional.',
  });
});

indiceRotas.use('/contas', contaRotas);
indiceRotas.use('/ciclos', cicloMenstrualRotas);
indiceRotas.use('/sintomas', sintomaCicloRotas);

module.exports = indiceRotas;

```

```javascript
// Arquivo: src/aplicacao.js
// Configuração da instância Express, middlewares globais e roteamento da API.

const express = require('express');
const indiceRotas = require('./rotas/indiceRotas');
const tratarErrosGlobais = require('./intermediarios/tratamentoErrosIntermediario');

const aplicacao = express();

aplicacao.use(express.json());
aplicacao.use('/api', indiceRotas);

aplicacao.use((requisicao, resposta) => {
  resposta.status(404).json({
    sucesso: false,
    mensagem: 'Rota não encontrada.',
  });
});

aplicacao.use(tratarErrosGlobais);

module.exports = aplicacao;

```

```javascript
// Arquivo: src/servidor.js
// Ponto de entrada da aplicação responsável por validar a conexão com o banco e iniciar o servidor HTTP.

const aplicacao = require('./aplicacao');
const configuracaoAmbiente = require('./configuracao/ambiente');
const poolConexoes = require('./configuracao/conexaoBanco');

async function iniciarServidor() {
  try {
    const conexaoTeste = await poolConexoes.getConnection();
    conexaoTeste.release();

    aplicacao.listen(configuracaoAmbiente.portaServidor, () => {
      console.log(`Servidor em execução na porta ${configuracaoAmbiente.portaServidor}.`);
    });
  } catch (erro) {
    console.error('Falha ao conectar ao banco de dados durante a inicialização:', erro.message);
    process.exit(1);
  }
}

iniciarServidor();

```