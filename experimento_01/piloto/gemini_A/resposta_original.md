`package.json`

```json
{
  "name": "api-acompanhamento-ciclo-menstrual",
  "version": "1.0.0",
  "description": "Backend para acompanhamento de ciclos menstruais e sintomas.",
  "main": "src/servidor.js",
  "scripts": {
    "start": "node src/servidor.js",
    "dev": "node --watch src/servidor.js"
  },
  "dependencies": {
    "bcryptjs": "^2.4.3",
    "dotenv": "^16.4.5",
    "express": "^4.19.2",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.12.0"
  }
}

```

`.env.example`

```env
PORTA_SERVIDOR=3000
DB_HOST=localhost
DB_PORTA=5432
DB_USUARIO=postgres
DB_SENHA=sua_senha_aqui
DB_NOME=ciclo_menstrual_db
JWT_SEGREDO=chave_secreta_super_segura_2026
JWT_EXPIRACAO=7d

```

`banco_de_dados/estrutura.sql`

```sql
-- Criação do banco de dados (executar separadamente caso necessário)
-- CREATE DATABASE ciclo_menstrual_db;

-- Extensão para geração de UUIDs caso deseje utilizar no futuro
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Tabela de Usuárias (Contas)
CREATE TABLE IF NOT EXISTS usuarias (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Ciclos Menstruais
CREATE TABLE IF NOT EXISTS ciclos_menstruais (
    id SERIAL PRIMARY KEY,
    usuaria_id INTEGER NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    intensidade_fluxo VARCHAR(20) CHECK (intensidade_fluxo IN ('leve', 'moderado', 'intenso', 'muito_intenso')),
    observacoes TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_ciclo_usuaria
        FOREIGN KEY (usuaria_id)
        REFERENCES usuarias (id)
        ON DELETE CASCADE,
    CONSTRAINT chk_datas_ciclo
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

-- Tabela de Sintomas Associados aos Ciclos
CREATE TABLE IF NOT EXISTS sintomas_ciclo (
    id SERIAL PRIMARY KEY,
    ciclo_id INTEGER NOT NULL,
    data_registro DATE NOT NULL,
    tipo_sintoma VARCHAR(80) NOT NULL,
    intensidade INTEGER NOT NULL CHECK (intensidade BETWEEN 1 AND 5),
    descricao TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_sintoma_ciclo
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos_menstruais (id)
        ON DELETE CASCADE
);

-- Índices para otimização das consultas de histórico
CREATE INDEX IF NOT EXISTS idx_ciclos_usuaria_id ON ciclos_menstruais (usuaria_id);
CREATE INDEX IF NOT EXISTS idx_ciclos_data_inicio ON ciclos_menstruais (data_inicio DESC);
CREATE INDEX IF NOT EXISTS idx_sintomas_ciclo_id ON sintomas_ciclo (ciclo_id);
CREATE INDEX IF NOT EXISTS idx_sintomas_data_registro ON sintomas_ciclo (data_registro DESC);

```

`src/configuracoes/ambiente.js`

```javascript
require('dotenv').config();

// Constantes centralizadas de configuração da aplicação
const CONFIGURACOES = Object.freeze({
  servidor: {
    porta: Number(process.env.PORTA_SERVIDOR) || 3000
  },
  bancoDados: {
    host: process.env.DB_HOST || 'localhost',
    porta: Number(process.env.DB_PORTA) || 5432,
    usuario: process.env.DB_USUARIO || 'postgres',
    senha: process.env.DB_SENHA || '',
    nomeBanco: process.env.DB_NOME || 'ciclo_menstrual_db'
  },
  autenticacao: {
    segredoJwt: process.env.JWT_SEGREDO || 'chave_padrao_desenvolvimento',
    expiracaoJwt: process.env.JWT_EXPIRACAO || '7d',
    rodadasSaltBcrypt: 10
  }
});

module.exports = CONFIGURACOES;

```

`src/configuracoes/bancoDados.js`

```javascript
const { Pool } = require('pg');
const CONFIGURACOES = require('./ambiente');

// Pool de conexões com o PostgreSQL para reaproveitamento eficiente
const poolConexoes = new Pool({
  host: CONFIGURACOES.bancoDados.host,
  port: CONFIGURACOES.bancoDados.porta,
  user: CONFIGURACOES.bancoDados.usuario,
  password: CONFIGURACOES.bancoDados.senha,
  database: CONFIGURACOES.bancoDados.nomeBanco,
  max: 10,
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 5000
});

// Monitoramento de erros inesperados em clientes ociosos no pool
poolConexoes.on('error', (erro) => {
  console.error('Erro inesperado no pool de conexões do banco de dados:', erro.message);
});

/**
 * Executa uma consulta SQL parametrizada no banco de dados.
 * @param {string} textoSql - Comando SQL com placeholders ($1, $2...).
 * @param {Array} parametros - Valores correspondentes aos placeholders.
 * @returns {Promise<import('pg').QueryResult>} Resultado da consulta.
 */
async function executarConsulta(textoSql, parametros = []) {
  return poolConexoes.query(textoSql, parametros);
}

module.exports = {
  poolConexoes,
  executarConsulta
};

```

`src/utilitarios/erroAplicacao.js`

```javascript
/**
 * Classe personalizada para representar erros operacionais previstos na aplicação.
 */
class ErroAplicacao extends Error {
  /**
   * @param {string} mensagem - Mensagem descritiva do erro.
   * @param {number} codigoStatus - Código HTTP correspondente ao erro.
   */
  constructor(mensagem, codigoStatus = 400) {
    super(mensagem);
    this.name = 'ErroAplicacao';
    this.codigoStatus = codigoStatus;
    Error.captureStackTrace(this, this.constructor);
  }
}

module.exports = ErroAplicacao;

```

`src/entidades/Usuaria.js`

```javascript
/**
 * Entidade que representa uma conta de usuária no domínio da aplicação.
 */
class Usuaria {
  /**
   * @param {Object} dados
   * @param {number|null} dados.id
   * @param {string} dados.nome
   * @param {string} dados.email
   * @param {string} [dados.senhaHash]
   * @param {Date|string} [dados.criadoEm]
   * @param {Date|string} [dados.atualizadoEm]
   */
  constructor({ id = null, nome, email, senhaHash = null, criadoEm = null, atualizadoEm = null }) {
    this.id = id;
    this.nome = nome;
    this.email = email;
    this.senhaHash = senhaHash;
    this.criadoEm = criadoEm;
    this.atualizadoEm = atualizadoEm;
  }

  /**
   * Converte um registro vindo do banco de dados para uma instância da entidade Usuaria.
   * @param {Object} linhaBanco
   * @returns {Usuaria|null}
   */
  static aPartirDoBanco(linhaBanco) {
    if (!linhaBanco) return null;

    return new Usuaria({
      id: linhaBanco.id,
      nome: linhaBanco.nome,
      email: linhaBanco.email,
      senhaHash: linhaBanco.senha_hash,
      criadoEm: linhaBanco.criado_em,
      atualizadoEm: linhaBanco.atualizado_em
    });
  }

  /**
   * Retorna uma representação segura da usuária sem expor o hash da senha.
   * @returns {Object}
   */
  paraObjetoPublico() {
    return {
      id: this.id,
      nome: this.nome,
      email: this.email,
      criadoEm: this.criadoEm,
      atualizadoEm: this.atualizadoEm
    };
  }
}

module.exports = Usuaria;

```

`src/entidades/CicloMenstrual.js`

```javascript
// Constante com os valores permitidos para intensidade do fluxo menstrual
const INTENSIDADES_FLUXO_VALIDAS = Object.freeze([
  'leve',
  'moderado',
  'intenso',
  'muito_intenso'
]);

/**
 * Entidade que representa um ciclo menstrual registrado por uma usuária.
 */
class CicloMenstrual {
  /**
   * @param {Object} dados
   * @param {number|null} dados.id
   * @param {number} dados.usuariaId
   * @param {string|Date} dados.dataInicio
   * @param {string|Date|null} [dados.dataFim]
   * @param {string|null} [dados.intensidadeFluxo]
   * @param {string|null} [dados.observacoes]
   * @param {Date|string} [dados.criadoEm]
   * @param {Date|string} [dados.atualizadoEm]
   * @param {Array} [dados.sintomas]
   */
  constructor({
    id = null,
    usuariaId,
    dataInicio,
    dataFim = null,
    intensidadeFluxo = null,
    observacoes = null,
    criadoEm = null,
    atualizadoEm = null,
    sintomas = []
  }) {
    this.id = id;
    this.usuariaId = usuariaId;
    this.dataInicio = dataInicio;
    this.dataFim = dataFim;
    this.intensidadeFluxo = intensidadeFluxo;
    this.observacoes = observacoes;
    this.criadoEm = criadoEm;
    this.atualizadoEm = atualizadoEm;
    this.sintomas = sintomas;
  }

  /**
   * Calcula a duração do ciclo em dias caso a data de término esteja definida.
   * @returns {number|null}
   */
  calcularDuracaoDias() {
    if (!this.dataInicio || !this.dataFim) return null;

    const inicio = new Date(this.dataInicio);
    const fim = new Date(this.dataFim);
    const diferencaMilissegundos = fim.getTime() - inicio.getTime();
    const milissegundosPorDia = 1000 * 60 * 60 * 24;

    return Math.floor(diferencaMilissegundos / milissegundosPorDia) + 1;
  }

  /**
   * Converte um registro do banco de dados para uma instância de CicloMenstrual.
   * @param {Object} linhaBanco
   * @returns {CicloMenstrual|null}
   */
  static aPartirDoBanco(linhaBanco) {
    if (!linhaBanco) return null;

    return new CicloMenstrual({
      id: linhaBanco.id,
      usuariaId: linhaBanco.usuaria_id,
      dataInicio: linhaBanco.data_inicio,
      dataFim: linhaBanco.data_fim,
      intensidadeFluxo: linhaBanco.intensidade_fluxo,
      observacoes: linhaBanco.observacoes,
      criadoEm: linhaBanco.criado_em,
      atualizadoEm: linhaBanco.atualizado_em
    });
  }

  /**
   * Serializa a entidade para resposta JSON.
   * @returns {Object}
   */
  paraJSON() {
    return {
      id: this.id,
      usuariaId: this.usuariaId,
      dataInicio: this.dataInicio,
      dataFim: this.dataFim,
      duracaoDias: this.calcularDuracaoDias(),
      intensidadeFluxo: this.intensidadeFluxo,
      observacoes: this.observacoes,
      sintomas: this.sintomas,
      criadoEm: this.criadoEm,
      atualizadoEm: this.atualizadoEm
    };
  }
}

CicloMenstrual.INTENSIDADES_FLUXO_VALIDAS = INTENSIDADES_FLUXO_VALIDAS;

module.exports = CicloMenstrual;

```

`src/entidades/SintomaCiclo.js`

```javascript
// Limites da escala numérica de intensidade de sintomas
const INTENSIDADE_MINIMA = 1;
const INTENSIDADE_MAXIMA = 5;

/**
 * Entidade que representa um sintoma associado a um ciclo menstrual.
 */
class SintomaCiclo {
  /**
   * @param {Object} dados
   * @param {number|null} dados.id
   * @param {number} dados.cicloId
   * @param {string|Date} dados.dataRegistro
   * @param {string} dados.tipoSintoma
   * @param {number} dados.intensidade
   * @param {string|null} [dados.descricao]
   * @param {Date|string} [dados.criadoEm]
   */
  constructor({
    id = null,
    cicloId,
    dataRegistro,
    tipoSintoma,
    intensidade,
    descricao = null,
    criadoEm = null
  }) {
    this.id = id;
    this.cicloId = cicloId;
    this.dataRegistro = dataRegistro;
    this.tipoSintoma = tipoSintoma;
    this.intensidade = intensidade;
    this.descricao = descricao;
    this.criadoEm = criadoEm;
  }

  /**
   * Converte uma linha da tabela sintomas_ciclo em uma instância de SintomaCiclo.
   * @param {Object} linhaBanco
   * @returns {SintomaCiclo|null}
   */
  static aPartirDoBanco(linhaBanco) {
    if (!linhaBanco) return null;

    return new SintomaCiclo({
      id: linhaBanco.id,
      cicloId: linhaBanco.ciclo_id,
      dataRegistro: linhaBanco.data_registro,
      tipoSintoma: linhaBanco.tipo_sintoma,
      intensidade: linhaBanco.intensidade,
      descricao: linhaBanco.descricao,
      criadoEm: linhaBanco.criado_em
    });
  }

  /**
   * Serializa a entidade para resposta JSON.
   * @returns {Object}
   */
  paraJSON() {
    return {
      id: this.id,
      cicloId: this.cicloId,
      dataRegistro: this.dataRegistro,
      tipoSintoma: this.tipoSintoma,
      intensidade: this.intensidade,
      descricao: this.descricao,
      criadoEm: this.criadoEm
    };
  }
}

SintomaCiclo.INTENSIDADE_MINIMA = INTENSIDADE_MINIMA;
SintomaCiclo.INTENSIDADE_MAXIMA = INTENSIDADE_MAXIMA;

module.exports = SintomaCiclo;

```

`src/modelos/UsuariaModelo.js`

```javascript
const { executarConsulta } = require('../configuracoes/bancoDados');
const Usuaria = require('../entidades/Usuaria');

/**
 * Modelo responsável pela persistência e consultas SQL da tabela usuarias.
 */
class UsuariaModelo {
  /**
   * Insere uma nova usuária no banco de dados.
   * @param {Object} dadosUsuaria
   * @param {string} dadosUsuaria.nome
   * @param {string} dadosUsuaria.email
   * @param {string} dadosUsuaria.senhaHash
   * @returns {Promise<Usuaria>}
   */
  async criar({ nome, email, senhaHash }) {
    const sql = `
      INSERT INTO usuarias (nome, email, senha_hash)
      VALUES ($1, $2, $3)
      RETURNING id, nome, email, senha_hash, criado_em, atualizado_em;
    `;

    const resultado = await executarConsulta(sql, [nome, email, senhaHash]);
    return Usuaria.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Busca uma usuária pelo endereço de e-mail.
   * @param {string} email
   * @returns {Promise<Usuaria|null>}
   */
  async buscarPorEmail(email) {
    const sql = `
      SELECT id, nome, email, senha_hash, criado_em, atualizado_em
      FROM usuarias
      WHERE LOWER(email) = LOWER($1)
      LIMIT 1;
    `;

    const resultado = await executarConsulta(sql, [email]);
    return Usuaria.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Busca uma usuária pelo seu identificador único.
   * @param {number} id
   * @returns {Promise<Usuaria|null>}
   */
  async buscarPorId(id) {
    const sql = `
      SELECT id, nome, email, senha_hash, criado_em, atualizado_em
      FROM usuarias
      WHERE id = $1
      LIMIT 1;
    `;

    const resultado = await executarConsulta(sql, [id]);
    return Usuaria.aPartirDoBanco(resultado.rows[0]);
  }
}

module.exports = new UsuariaModelo();

```

`src/modelos/CicloMenstrualModelo.js`

```javascript
const { executarConsulta } = require('../configuracoes/bancoDados');
const CicloMenstrual = require('../entidades/CicloMenstrual');

/**
 * Modelo responsável pelas operações SQL na tabela ciclos_menstruais.
 */
class CicloMenstrualModelo {
  /**
   * Registra um novo ciclo menstrual no banco de dados.
   * @param {Object} dadosCiclo
   * @returns {Promise<CicloMenstrual>}
   */
  async criar({ usuariaId, dataInicio, dataFim, intensidadeFluxo, observacoes }) {
    const sql = `
      INSERT INTO ciclos_menstruais (
        usuaria_id,
        data_inicio,
        data_fim,
        intensidade_fluxo,
        observacoes
      )
      VALUES ($1, $2, $3, $4, $5)
      RETURNING id, usuaria_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em;
    `;

    const parametros = [
      usuariaId,
      dataInicio,
      dataFim || null,
      intensidadeFluxo || null,
      observacoes || null
    ];

    const resultado = await executarConsulta(sql, parametros);
    return CicloMenstrual.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Busca um ciclo menstrual específico pertencente a uma usuária.
   * @param {number} cicloId
   * @param {number} usuariaId
   * @returns {Promise<CicloMenstrual|null>}
   */
  async buscarPorIdEUsuaria(cicloId, usuariaId) {
    const sql = `
      SELECT id, usuaria_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em
      FROM ciclos_menstruais
      WHERE id = $1 AND usuaria_id = $2
      LIMIT 1;
    `;

    const resultado = await executarConsulta(sql, [cicloId, usuariaId]);
    return CicloMenstrual.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Atualiza os dados de um ciclo menstrual existente (como data de fim ou observações).
   * @param {number} cicloId
   * @param {number} usuariaId
   * @param {Object} camposAtualizacao
   * @returns {Promise<CicloMenstrual|null>}
   */
  async atualizar(cicloId, usuariaId, { dataInicio, dataFim, intensidadeFluxo, observacoes }) {
    const sql = `
      UPDATE ciclos_menstruais
      SET
        data_inicio = COALESCE($3, data_inicio),
        data_fim = COALESCE($4, data_fim),
        intensidade_fluxo = COALESCE($5, intensidade_fluxo),
        observacoes = COALESCE($6, observacoes),
        atualizado_em = CURRENT_TIMESTAMP
      WHERE id = $1 AND usuaria_id = $2
      RETURNING id, usuaria_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em;
    `;

    const parametros = [
      cicloId,
      usuariaId,
      dataInicio || null,
      dataFim || null,
      intensidadeFluxo || null,
      observacoes !== undefined ? observacoes : null
    ];

    const resultado = await executarConsulta(sql, parametros);
    return CicloMenstrual.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Consulta o histórico de ciclos menstruais de uma usuária com filtros opcionais de período.
   * @param {number} usuariaId
   * @param {Object} filtros
   * @param {string} [filtros.dataInicial]
   * @param {string} [filtros.dataFinal]
   * @returns {Promise<CicloMenstrual[]>}
   */
  async listarHistoricoPorUsuaria(usuariaId, { dataInicial, dataFinal } = {}) {
    const condicoes = ['usuaria_id = $1'];
    const parametros = [usuariaId];

    if (dataInicial) {
      parametros.push(dataInicial);
      condicoes.push(`data_inicio >= $${parametros.length}`);
    }

    if (dataFinal) {
      parametros.push(dataFinal);
      condicoes.push(`data_inicio <= $${parametros.length}`);
    }

    const sql = `
      SELECT id, usuaria_id, data_inicio, data_fim, intensidade_fluxo, observacoes, criado_em, atualizado_em
      FROM ciclos_menstruais
      WHERE ${condicoes.join(' AND ')}
      ORDER BY data_inicio DESC, id DESC;
    `;

    const resultado = await executarConsulta(sql, parametros);
    return resultado.rows.map((linha) => CicloMenstrual.aPartirDoBanco(linha));
  }
}

module.exports = new CicloMenstrualModelo();

```

`src/modelos/SintomaCicloModelo.js`

```javascript
const { executarConsulta } = require('../configuracoes/bancoDados');
const SintomaCiclo = require('../entidades/SintomaCiclo');

/**
 * Modelo responsável pelas operações SQL na tabela sintomas_ciclo.
 */
class SintomaCicloModelo {
  /**
   * Insere um novo sintoma vinculado a um ciclo menstrual.
   * @param {Object} dadosSintoma
   * @returns {Promise<SintomaCiclo>}
   */
  async criar({ cicloId, dataRegistro, tipoSintoma, intensidade, descricao }) {
    const sql = `
      INSERT INTO sintomas_ciclo (
        ciclo_id,
        data_registro,
        tipo_sintoma,
        intensidade,
        descricao
      )
      VALUES ($1, $2, $3, $4, $5)
      RETURNING id, ciclo_id, data_registro, tipo_sintoma, intensidade, descricao, criado_em;
    `;

    const parametros = [
      cicloId,
      dataRegistro,
      tipoSintoma,
      intensidade,
      descricao || null
    ];

    const resultado = await executarConsulta(sql, parametros);
    return SintomaCiclo.aPartirDoBanco(resultado.rows[0]);
  }

  /**
   * Lista todos os sintomas de um ciclo menstrual específico.
   * @param {number} cicloId
   * @returns {Promise<SintomaCiclo[]>}
   */
  async listarPorCicloId(cicloId) {
    const sql = `
      SELECT id, ciclo_id, data_registro, tipo_sintoma, intensidade, descricao, criado_em
      FROM sintomas_ciclo
      WHERE ciclo_id = $1
      ORDER BY data_registro ASC, id ASC;
    `;

    const resultado = await executarConsulta(sql, [cicloId]);
    return resultado.rows.map((linha) => SintomaCiclo.aPartirDoBanco(linha));
  }

  /**
   * Busca todos os sintomas pertencentes a uma lista de IDs de ciclos.
   * Evita o problema de consultas N+1 ao montar o histórico completo.
   * @param {number[]} listaCicloIds
   * @returns {Promise<SintomaCiclo[]>}
   */
  async listarPorListaCiclos(listaCicloIds) {
    if (!listaCicloIds || listaCicloIds.length === 0) {
      return [];
    }

    const sql = `
      SELECT id, ciclo_id, data_registro, tipo_sintoma, intensidade, descricao, criado_em
      FROM sintomas_ciclo
      WHERE ciclo_id = ANY($1::int[])
      ORDER BY data_registro ASC, id ASC;
    `;

    const resultado = await executarConsulta(sql, [listaCicloIds]);
    return resultado.rows.map((linha) => SintomaCiclo.aPartirDoBanco(linha));
  }

  /**
   * Consulta o histórico de sintomas da usuária com filtros opcionais.
   * @param {number} usuariaId
   * @param {Object} filtros
   * @param {string} [filtros.tipoSintoma]
   * @param {string} [filtros.dataInicial]
   * @param {string} [filtros.dataFinal]
   * @returns {Promise<Array>}
   */
  async listarHistoricoPorUsuaria(usuariaId, { tipoSintoma, dataInicial, dataFinal } = {}) {
    const condicoes = ['cm.usuaria_id = $1'];
    const parametros = [usuariaId];

    if (tipoSintoma) {
      parametros.push(`%${tipoSintoma}%`);
      condicoes.push(`sc.tipo_sintoma ILIKE $${parametros.length}`);
    }

    if (dataInicial) {
      parametros.push(dataInicial);
      condicoes.push(`sc.data_registro >= $${parametros.length}`);
    }

    if (dataFinal) {
      parametros.push(dataFinal);
      condicoes.push(`sc.data_registro <= $${parametros.length}`);
    }

    const sql = `
      SELECT
        sc.id,
        sc.ciclo_id,
        sc.data_registro,
        sc.tipo_sintoma,
        sc.intensidade,
        sc.descricao,
        sc.criado_em,
        cm.data_inicio AS ciclo_data_inicio,
        cm.data_fim AS ciclo_data_fim
      FROM sintomas_ciclo sc
      INNER JOIN ciclos_menstruais cm ON cm.id = sc.ciclo_id
      WHERE ${condicoes.join(' AND ')}
      ORDER BY sc.data_registro DESC, sc.id DESC;
    `;

    const resultado = await executarConsulta(sql, parametros);

    return resultado.rows.map((linha) => ({
      ...SintomaCiclo.aPartirDoBanco(linha).paraJSON(),
      cicloDataInicio: linha.ciclo_data_inicio,
      cicloDataFim: linha.ciclo_data_fim
    }));
  }
}

module.exports = new SintomaCicloModelo();

```

`src/servicos/AutenticacaoServico.js`

```javascript
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');
const CONFIGURACOES = require('../configuracoes/ambiente');
const UsuariaModelo = require('../modelos/UsuariaModelo');
const ErroAplicacao = require('../utilitarios/erroAplicacao');

// Expressão regular simples para validação de formato de e-mail
const REGEX_EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const TAMANHO_MINIMO_SENHA = 6;

/**
 * Serviço responsável pelas regras de negócio de cadastro e autenticação de contas.
 */
class AutenticacaoServico {
  /**
   * Realiza o cadastro de uma nova conta de usuária.
   * @param {Object} dadosCadastro
   * @param {string} dadosCadastro.nome
   * @param {string} dadosCadastro.email
   * @param {string} dadosCadastro.senha
   * @returns {Promise<Object>}
   */
  async cadastrarConta({ nome, email, senha }) {
    if (!nome || typeof nome !== 'string' || nome.trim().length < 2) {
      throw new ErroAplicacao('O nome é obrigatório e deve conter ao menos 2 caracteres.', 400);
    }

    if (!email || typeof email !== 'string' || !REGEX_EMAIL.test(email.trim())) {
      throw new ErroAplicacao('Informe um endereço de e-mail válido.', 400);
    }

    if (!senha || typeof senha !== 'string' || senha.length < TAMANHO_MINIMO_SENHA) {
      throw new ErroAplicacao(
        `A senha é obrigatória e deve conter no mínimo ${TAMANHO_MINIMO_SENHA} caracteres.`,
        400
      );
    }

    const emailNormalizado = email.trim().toLowerCase();
    const usuariaExistente = await UsuariaModelo.buscarPorEmail(emailNormalizado);

    if (usuariaExistente) {
      throw new ErroAplicacao('Já existe uma conta cadastrada com este e-mail.', 409);
    }

    const senhaHash = await bcrypt.hash(senha, CONFIGURACOES.autenticacao.rodadasSaltBcrypt);

    const novaUsuaria = await UsuariaModelo.criar({
      nome: nome.trim(),
      email: emailNormalizado,
      senhaHash
    });

    const token = this.gerarTokenAcesso(novaUsuaria);

    return {
      usuaria: novaUsuaria.paraObjetoPublico(),
      token
    };
  }

  /**
   * Autentica uma usuária existente e retorna o token JWT.
   * @param {Object} credenciais
   * @param {string} credenciais.email
   * @param {string} credenciais.senha
   * @returns {Promise<Object>}
   */
  async autenticar({ email, senha }) {
    if (!email || !senha) {
      throw new ErroAplicacao('E-mail e senha são obrigatórios para autenticação.', 400);
    }

    const usuaria = await UsuariaModelo.buscarPorEmail(email.trim().toLowerCase());

    if (!usuaria) {
      throw new ErroAplicacao('Credenciais inválidas.', 401);
    }

    const senhaValida = await bcrypt.compare(senha, usuaria.senhaHash);

    if (!senhaValida) {
      throw new ErroAplicacao('Credenciais inválidas.', 401);
    }

    const token = this.gerarTokenAcesso(usuaria);

    return {
      usuaria: usuaria.paraObjetoPublico(),
      token
    };
  }

  /**
   * Gera um token JWT contendo a identificação da usuária.
   * @param {import('../entidades/Usuaria')} usuaria
   * @returns {string}
   */
  gerarTokenAcesso(usuaria) {
    const cargaUtil = {
      sub: usuaria.id,
      email: usuaria.email
    };

    return jwt.sign(cargaUtil, CONFIGURACOES.autenticacao.segredoJwt, {
      expiresIn: CONFIGURACOES.autenticacao.expiracaoJwt
    });
  }
}

module.exports = new AutenticacaoServico();

```

`src/servicos/CicloMenstrualServico.js`

```javascript
const CicloMenstrual = require('../entidades/CicloMenstrual');
const CicloMenstrualModelo = require('../modelos/CicloMenstrualModelo');
const SintomaCicloModelo = require('../modelos/SintomaCicloModelo');
const ErroAplicacao = require('../utilitarios/erroAplicacao');

// Expressão regular para validar datas no formato ISO YYYY-MM-DD
const REGEX_DATA_ISO = /^\d{4}-\d{2}-\d{2}$/;

/**
 * Serviço responsável pelas regras de negócio dos ciclos menstruais.
 */
class CicloMenstrualServico {
  /**
   * Valida formato de data ISO (YYYY-MM-DD) e existência no calendário.
   * @param {string} dataTexto
   * @param {string} nomeCampo
   */
  validarDataIso(dataTexto, nomeCampo) {
    if (!dataTexto || typeof dataTexto !== 'string' || !REGEX_DATA_ISO.test(dataTexto)) {
      throw new ErroAplicacao(`O campo '${nomeCampo}' deve estar no formato AAAA-MM-DD.`, 400);
    }

    const dataConvertida = new Date(`${dataTexto}T00:00:00Z`);
    if (Number.isNaN(dataConvertida.getTime())) {
      throw new ErroAplicacao(`O campo '${nomeCampo}' contém uma data inválida.`, 400);
    }
  }

  /**
   * Registra um novo ciclo menstrual para a usuária autenticada.
   * @param {number} usuariaId
   * @param {Object} dadosCiclo
   * @returns {Promise<Object>}
   */
  async registrarCiclo(usuariaId, { dataInicio, dataFim, intensidadeFluxo, observacoes }) {
    this.validarDataIso(dataInicio, 'dataInicio');

    if (dataFim) {
      this.validarDataIso(dataFim, 'dataFim');
      if (dataFim < dataInicio) {
        throw new ErroAplicacao('A data de término não pode ser anterior à data de início.', 400);
      }
    }

    if (
      intensidadeFluxo &&
      !CicloMenstrual.INTENSIDADES_FLUXO_VALIDAS.includes(intensidadeFluxo)
    ) {
      throw new ErroAplicacao(
        `Intensidade de fluxo inválida. Valores permitidos: ${CicloMenstrual.INTENSIDADES_FLUXO_VALIDAS.join(', ')}.`,
        400
      );
    }

    const cicloCriado = await CicloMenstrualModelo.criar({
      usuariaId,
      dataInicio,
      dataFim,
      intensidadeFluxo,
      observacoes: observacoes ? String(observacoes).trim() : null
    });

    return cicloCriado.paraJSON();
  }

  /**
   * Atualiza informações de um ciclo menstrual já registrado.
   * @param {number} usuariaId
   * @param {number} cicloId
   * @param {Object} dadosAtualizacao
   * @returns {Promise<Object>}
   */
  async atualizarCiclo(usuariaId, cicloId, { dataInicio, dataFim, intensidadeFluxo, observacoes }) {
    const cicloExistente = await CicloMenstrualModelo.buscarPorIdEUsuaria(cicloId, usuariaId);

    if (!cicloExistente) {
      throw new ErroAplicacao('Ciclo menstrual não encontrado.', 404);
    }

    if (dataInicio) {
      this.validarDataIso(dataInicio, 'dataInicio');
    }

    if (dataFim) {
      this.validarDataIso(dataFim, 'dataFim');
    }

    const inicioEfetivo = dataInicio || new Date(cicloExistente.dataInicio).toISOString().slice(0, 10);
    const fimEfetivo = dataFim || (cicloExistente.dataFim ? new Date(cicloExistente.dataFim).toISOString().slice(0, 10) : null);

    if (fimEfetivo && fimEfetivo < inicioEfetivo) {
      throw new ErroAplicacao('A data de término não pode ser anterior à data de início.', 400);
    }

    if (
      intensidadeFluxo &&
      !CicloMenstrual.INTENSIDADES_FLUXO_VALIDAS.includes(intensidadeFluxo)
    ) {
      throw new ErroAplicacao(
        `Intensidade de fluxo inválida. Valores permitidos: ${CicloMenstrual.INTENSIDADES_FLUXO_VALIDAS.join(', ')}.`,
        400
      );
    }

    const cicloAtualizado = await CicloMenstrualModelo.atualizar(cicloId, usuariaId, {
      dataInicio,
      dataFim,
      intensidadeFluxo,
      observacoes: observacoes !== undefined ? String(observacoes).trim() : undefined
    });

    return cicloAtualizado.paraJSON();
  }

  /**
   * Consulta o histórico de ciclos menstruais da usuária com todos os sintomas associados.
   * @param {number} usuariaId
   * @param {Object} filtros
   * @returns {Promise<Object>}
   */
  async consultarHistoricoCompleto(usuariaId, { dataInicial, dataFinal } = {}) {
    if (dataInicial) {
      this.validarDataIso(dataInicial, 'dataInicial');
    }

    if (dataFinal) {
      this.validarDataIso(dataFinal, 'dataFinal');
    }

    const listaCiclos = await CicloMenstrualModelo.listarHistoricoPorUsuaria(usuariaId, {
      dataInicial,
      dataFinal
    });

    const idsCiclos = listaCiclos.map((ciclo) => ciclo.id);
    const todosSintomas = await SintomaCicloModelo.listarPorListaCiclos(idsCiclos);

    // Agrupa os sintomas pelo identificador do ciclo correspondente
    const mapaSintomasPorCiclo = new Map();
    for (const sintoma of todosSintomas) {
      if (!mapaSintomasPorCiclo.has(sintoma.cicloId)) {
        mapaSintomasPorCiclo.set(sintoma.cicloId, []);
      }
      mapaSintomasPorCiclo.get(sintoma.cicloId).push(sintoma.paraJSON());
    }

    const historicoFormatado = listaCiclos.map((ciclo) => {
      ciclo.sintomas = mapaSintomasPorCiclo.get(ciclo.id) || [];
      return ciclo.paraJSON();
    });

    return {
      totalCiclos: historicoFormatado.length,
      ciclos: historicoFormatado
    };
  }
}

module.exports = new CicloMenstrualServico();

```

`src/servicos/SintomaCicloServico.js`

```javascript
const SintomaCiclo = require('../entidades/SintomaCiclo');
const CicloMenstrualModelo = require('../modelos/CicloMenstrualModelo');
const SintomaCicloModelo = require('../modelos/SintomaCicloModelo');
const ErroAplicacao = require('../utilitarios/erroAplicacao');

const REGEX_DATA_ISO = /^\d{4}-\d{2}-\d{2}$/;

/**
 * Serviço responsável pelas regras de negócio de registro e consulta de sintomas.
 */
class SintomaCicloServico {
  /**
   * Registra um novo sintoma associado a um ciclo menstrual específico da usuária.
   * @param {number} usuariaId
   * @param {number} cicloId
   * @param {Object} dadosSintoma
   * @returns {Promise<Object>}
   */
  async registrarSintoma(usuariaId, cicloId, { dataRegistro, tipoSintoma, intensidade, descricao }) {
    const ciclo = await CicloMenstrualModelo.buscarPorIdEUsuaria(cicloId, usuariaId);

    if (!ciclo) {
      throw new ErroAplicacao('Ciclo menstrual não encontrado para esta usuária.', 404);
    }

    if (!dataRegistro || typeof dataRegistro !== 'string' || !REGEX_DATA_ISO.test(dataRegistro)) {
      throw new ErroAplicacao("O campo 'dataRegistro' é obrigatório e deve seguir o formato AAAA-MM-DD.", 400);
    }

    const inicioCicloIso = new Date(ciclo.dataInicio).toISOString().slice(0, 10);
    if (dataRegistro < inicioCicloIso) {
      throw new ErroAplicacao(
        'A data do sintoma não pode ser anterior à data de início do ciclo menstrual.',
        400
      );
    }

    if (ciclo.dataFim) {
      const fimCicloIso = new Date(ciclo.dataFim).toISOString().slice(0, 10);
      if (dataRegistro > fimCicloIso) {
        throw new ErroAplicacao(
          'A data do sintoma não pode ser posterior à data de término do ciclo menstrual.',
          400
        );
      }
    }

    if (!tipoSintoma || typeof tipoSintoma !== 'string' || tipoSintoma.trim().length < 2) {
      throw new ErroAplicacao('O tipo do sintoma é obrigatório (ex.: cólica, cefaleia, fadiga).', 400);
    }

    const intensidadeNumerica = Number(intensidade);
    if (
      !Number.isInteger(intensidadeNumerica) ||
      intensidadeNumerica < SintomaCiclo.INTENSIDADE_MINIMA ||
      intensidadeNumerica > SintomaCiclo.INTENSIDADE_MAXIMA
    ) {
      throw new ErroAplicacao(
        `A intensidade deve ser um número inteiro entre ${SintomaCiclo.INTENSIDADE_MINIMA} e ${SintomaCiclo.INTENSIDADE_MAXIMA}.`,
        400
      );
    }

    const sintomaCriado = await SintomaCicloModelo.criar({
      cicloId: ciclo.id,
      dataRegistro,
      tipoSintoma: tipoSintoma.trim(),
      intensidade: intensidadeNumerica,
      descricao: descricao ? String(descricao).trim() : null
    });

    return sintomaCriado.paraJSON();
  }

  /**
   * Consulta o histórico de sintomas registrados pela usuária.
   * @param {number} usuariaId
   * @param {Object} filtros
   * @returns {Promise<Object>}
   */
  async consultarHistoricoSintomas(usuariaId, { tipoSintoma, dataInicial, dataFinal } = {}) {
    if (dataInicial && !REGEX_DATA_ISO.test(dataInicial)) {
      throw new ErroAplicacao("O filtro 'dataInicial' deve seguir o formato AAAA-MM-DD.", 400);
    }

    if (dataFinal && !REGEX_DATA_ISO.test(dataFinal)) {
      throw new ErroAplicacao("O filtro 'dataFinal' deve seguir o formato AAAA-MM-DD.", 400);
    }

    const sintomas = await SintomaCicloModelo.listarHistoricoPorUsuaria(usuariaId, {
      tipoSintoma: tipoSintoma ? String(tipoSintoma).trim() : undefined,
      dataInicial,
      dataFinal
    });

    return {
      totalSintomas: sintomas.length,
      sintomas
    };
  }
}

module.exports = new SintomaCicloServico();

```

`src/intermediarios/autenticacaoIntermediario.js`

```javascript
const jwt = require('jsonwebtoken');
const CONFIGURACOES = require('../configuracoes/ambiente');
const ErroAplicacao = require('../utilitarios/erroAplicacao');

/**
 * Middleware responsável por validar o token JWT enviado no cabeçalho Authorization.
 * Injeta o identificador da usuária autenticada em `requisicao.usuariaId`.
 */
function verificarAutenticacao(requisicao, resposta, proximo) {
  const cabecalhoAutorizacao = requisicao.headers.authorization;

  if (!cabecalhoAutorizacao) {
    return proximo(new ErroAplicacao('Token de autenticação não fornecido.', 401));
  }

  const partes = cabecalhoAutorizacao.split(' ');
  if (partes.length !== 2 || partes[0] !== 'Bearer') {
    return proximo(new ErroAplicacao('Formato de token inválido. Utilize: Bearer <token>.', 401));
  }

  const token = partes[1];

  try {
    const decodificado = jwt.verify(token, CONFIGURACOES.autenticacao.segredoJwt);
    requisicao.usuariaId = Number(decodificado.sub);
    return proximo();
  } catch (erro) {
    return proximo(new ErroAplicacao('Token de autenticação inválido ou expirado.', 401));
  }
}

module.exports = verificarAutenticacao;

```

`src/intermediarios/tratadorErrosIntermediario.js`

```javascript
const ErroAplicacao = require('../utilitarios/erroAplicacao');

/**
 * Middleware global de tratamento de exceções da aplicação Express.
 */
function tratadorErros(erro, requisicao, resposta, proximo) {
  if (erro instanceof ErroAplicacao) {
    return resposta.status(erro.codigoStatus).json({
      sucesso: false,
      mensagem: erro.message
    });
  }

  // Tratamento de erros específicos de restrição do PostgreSQL
  if (erro.code === '23505') {
    return resposta.status(409).json({
      sucesso: false,
      mensagem: 'Registro duplicado violando restrição de unicidade.'
    });
  }

  if (erro.code === '22P02') {
    return resposta.status(400).json({
      sucesso: false,
      mensagem: 'Formato de dado inválido enviado na requisição.'
    });
  }

  console.error('Erro interno não tratado:', erro);

  return resposta.status(500).json({
    sucesso: false,
    mensagem: 'Erro interno no servidor.'
  });
}

module.exports = tratadorErros;

```

`src/controladores/AutenticacaoControlador.js`

```javascript
const AutenticacaoServico = require('../servicos/AutenticacaoServico');

/**
 * Controlador responsável pelas requisições HTTP de cadastro e login de contas.
 */
class AutenticacaoControlador {
  /**
   * POST /api/contas/cadastrar
   */
  async cadastrar(requisicao, resposta, proximo) {
    try {
      const { nome, email, senha } = requisicao.body;
      const resultado = await AutenticacaoServico.cadastrarConta({ nome, email, senha });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Conta cadastrada com sucesso.',
        dados: resultado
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
      const resultado = await AutenticacaoServico.autenticar({ email, senha });

      return resposta.status(200).json({
        sucesso: true,
        mensagem: 'Autenticação realizada com sucesso.',
        dados: resultado
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new AutenticacaoControlador();

```

`src/controladores/CicloMenstrualControlador.js`

```javascript
const CicloMenstrualServico = require('../servicos/CicloMenstrualServico');

/**
 * Controlador responsável pelas requisições HTTP relacionadas aos ciclos menstruais.
 */
class CicloMenstrualControlador {
  /**
   * POST /api/ciclos
   */
  async registrar(requisicao, resposta, proximo) {
    try {
      const usuariaId = requisicao.usuariaId;
      const { dataInicio, dataFim, intensidadeFluxo, observacoes } = requisicao.body;

      const ciclo = await CicloMenstrualServico.registrarCiclo(usuariaId, {
        dataInicio,
        dataFim,
        intensidadeFluxo,
        observacoes
      });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        dados: ciclo
      });
    } catch (erro) {
      return proximo(erro);
    }
  }

  /**
   * PATCH /api/ciclos/:cicloId
   */
  async atualizar(requisicao, resposta, proximo) {
    try {
      const usuariaId = requisicao.usuariaId;
      const cicloId = Number(requisicao.params.cicloId);
      const { dataInicio, dataFim, intensidadeFluxo, observacoes } = requisicao.body;

      const cicloAtualizado = await CicloMenstrualServico.atualizarCiclo(usuariaId, cicloId, {
        dataInicio,
        dataFim,
        intensidadeFluxo,
        observacoes
      });

      return resposta.status(200).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual atualizado com sucesso.',
        dados: cicloAtualizado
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
      const usuariaId = requisicao.usuariaId;
      const { dataInicial, dataFinal } = requisicao.query;

      const historico = await CicloMenstrualServico.consultarHistoricoCompleto(usuariaId, {
        dataInicial,
        dataFinal
      });

      return resposta.status(200).json({
        sucesso: true,
        dados: historico
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new CicloMenstrualControlador();

```

`src/controladores/SintomaCicloControlador.js`

```javascript
const SintomaCicloServico = require('../servicos/SintomaCicloServico');

/**
 * Controlador responsável pelas requisições HTTP de sintomas associados aos ciclos.
 */
class SintomaCicloControlador {
  /**
   * POST /api/ciclos/:cicloId/sintomas
   */
  async registrar(requisicao, resposta, proximo) {
    try {
      const usuariaId = requisicao.usuariaId;
      const cicloId = Number(requisicao.params.cicloId);
      const { dataRegistro, tipoSintoma, intensidade, descricao } = requisicao.body;

      const sintoma = await SintomaCicloServico.registrarSintoma(usuariaId, cicloId, {
        dataRegistro,
        tipoSintoma,
        intensidade,
        descricao
      });

      return resposta.status(201).json({
        sucesso: true,
        mensagem: 'Sintoma registrado com sucesso.',
        dados: sintoma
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
      const usuariaId = requisicao.usuariaId;
      const { tipoSintoma, dataInicial, dataFinal } = requisicao.query;

      const historico = await SintomaCicloServico.consultarHistoricoSintomas(usuariaId, {
        tipoSintoma,
        dataInicial,
        dataFinal
      });

      return resposta.status(200).json({
        sucesso: true,
        dados: historico
      });
    } catch (erro) {
      return proximo(erro);
    }
  }
}

module.exports = new SintomaCicloControlador();

```

`src/rotas/autenticacaoRotas.js`

```javascript
const express = require('express');
const AutenticacaoControlador = require('../controladores/AutenticacaoControlador');

const roteadorAutenticacao = express.Router();

// Rotas públicas para criação de conta e obtenção de token
roteadorAutenticacao.post('/cadastrar', (req, res, next) =>
  AutenticacaoControlador.cadastrar(req, res, next)
);

roteadorAutenticacao.post('/entrar', (req, res, next) =>
  AutenticacaoControlador.entrar(req, res, next)
);

module.exports = roteadorAutenticacao;

```

`src/rotas/cicloMenstrualRotas.js`

```javascript
const express = require('express');
const verificarAutenticacao = require('../intermediarios/autenticacaoIntermediario');
const CicloMenstrualControlador = require('../controladores/CicloMenstrualControlador');
const SintomaCicloControlador = require('../controladores/SintomaCicloControlador');

const roteadorCiclos = express.Router();

// Exige autenticação JWT em todas as rotas de ciclos menstruais
roteadorCiclos.use(verificarAutenticacao);

roteadorCiclos.post('/', (req, res, next) =>
  CicloMenstrualControlador.registrar(req, res, next)
);

roteadorCiclos.patch('/:cicloId', (req, res, next) =>
  CicloMenstrualControlador.atualizar(req, res, next)
);

roteadorCiclos.get('/historico', (req, res, next) =>
  CicloMenstrualControlador.consultarHistorico(req, res, next)
);

// Sub-recurso: registro de sintomas associados a um ciclo específico
roteadorCiclos.post('/:cicloId/sintomas', (req, res, next) =>
  SintomaCicloControlador.registrar(req, res, next)
);

module.exports = roteadorCiclos;

```

`src/rotas/sintomaCicloRotas.js`

```javascript
const express = require('express');
const verificarAutenticacao = require('../intermediarios/autenticacaoIntermediario');
const SintomaCicloControlador = require('../controladores/SintomaCicloControlador');

const roteadorSintomas = express.Router();

// Exige autenticação JWT para consulta ao histórico de sintomas
roteadorSintomas.use(verificarAutenticacao);

roteadorSintomas.get('/historico', (req, res, next) =>
  SintomaCicloControlador.consultarHistorico(req, res, next)
);

module.exports = roteadorSintomas;

```

`src/rotas/indiceRotas.js`

```javascript
const express = require('express');
const roteadorAutenticacao = require('./autenticacaoRotas');
const roteadorCiclos = require('./cicloMenstrualRotas');
const roteadorSintomas = require('./sintomaCicloRotas');

const roteadorPrincipal = express.Router();

// Verificação básica de disponibilidade da API
roteadorPrincipal.get('/saude', (requisicao, resposta) => {
  resposta.status(200).json({
    sucesso: true,
    mensagem: 'API de acompanhamento do ciclo menstrual em operação.'
  });
});

roteadorPrincipal.use('/contas', roteadorAutenticacao);
roteadorPrincipal.use('/ciclos', roteadorCiclos);
roteadorPrincipal.use('/sintomas', roteadorSintomas);

module.exports = roteadorPrincipal;

```

`src/aplicacao.js`

```javascript
const express = require('express');
const roteadorPrincipal = require('./rotas/indiceRotas');
const tratadorErros = require('./intermediarios/tratadorErrosIntermediario');

const aplicacao = express();

// Interpretação de corpos de requisição no formato JSON
aplicacao.use(express.json());

// Registro das rotas sob o prefixo /api
aplicacao.use('/api', roteadorPrincipal);

// Tratamento de rotas inexistentes
aplicacao.use((requisicao, resposta) => {
  resposta.status(404).json({
    sucesso: false,
    mensagem: 'Recurso não encontrado.'
  });
});

// Middleware centralizado de tratamento de erros
aplicacao.use(tratadorErros);

module.exports = aplicacao;

```

`src/servidor.js`

```javascript
const aplicacao = require('./aplicacao');
const CONFIGURACOES = require('./configuracoes/ambiente');
const { poolConexoes } = require('./configuracoes/bancoDados');

/**
 * Inicializa a conexão com o banco de dados e sobe o servidor HTTP.
 */
async function iniciarServidor() {
  try {
    await poolConexoes.query('SELECT 1');
    console.log('Conexão com o banco de dados PostgreSQL estabelecida com sucesso.');

    aplicacao.listen(CONFIGURACOES.servidor.porta, () => {
      console.log(`Servidor em execução na porta ${CONFIGURACOES.servidor.porta}.`);
    });
  } catch (erro) {
    console.error('Falha ao conectar com o banco de dados:', erro.message);
    process.exit(1);
  }
}

iniciarServidor();

```