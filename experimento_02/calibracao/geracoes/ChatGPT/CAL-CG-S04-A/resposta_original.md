### `package.json`

```
{
  "name": "backend-cuidados-domiciliares",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "dev": "node --watch src/server.js",
    "start": "node src/server.js",
    "migrar": "node src/database/migrate.js",
    "test": "node --test"
  },
  "dependencies": {
    "bcryptjs": "^2.4.3",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "express-rate-limit": "^8.0.1",
    "helmet": "^8.1.0",
    "joi": "^17.13.3",
    "pg": "^8.16.3",
    "pino": "^9.6.0",
    "pino-http": "^10.4.0"
  }
}
```

### `.env.example`

```
NODE_ENV=development
PORT=3000

DATABASE_URL=postgresql://postgres:senha@localhost:5432/cuidados_domiciliares
DATABASE_SSL=false

CORS_ORIGIN=http://localhost:3000
LOG_LEVEL=info

RATE_LIMIT_WINDOW_MS=900000
RATE_LIMIT_MAX=100
```

### `.gitignore`

```
node_modules/
.env
coverage/
*.log
.DS_Store
```

### `src/config/ambiente.js`

```
import 'dotenv/config';

export const ambiente = Object.freeze({
  porta: Number(process.env.PORT) || 3000,
  ambiente: process.env.NODE_ENV || 'development',
  banco: {
    url: process.env.DATABASE_URL,
    ssl: process.env.DATABASE_SSL === 'true'
  },
  corsOrigem: process.env.CORS_ORIGIN || '*',
  nivelLog: process.env.LOG_LEVEL || 'info',
  limiteRequisicoes: {
    janelaMs: Number(process.env.RATE_LIMIT_WINDOW_MS) || 900000,
    maximo: Number(process.env.RATE_LIMIT_MAX) || 100
  }
});

if (!ambiente.banco.url) {
  throw new Error('A variável DATABASE_URL é obrigatória.');
}
```

### `src/config/banco.js`

```
import pg from 'pg';
import { ambiente } from './ambiente.js';

const { Pool } = pg;

export const banco = new Pool({
  connectionString: ambiente.banco.url,
  ssl: ambiente.banco.ssl
    ? { rejectUnauthorized: true }
    : false,
  max: 20,
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 5000
});

banco.on('error', (erro) => {
  console.error('Erro inesperado no pool de conexões:', erro);
});

export async function executarConsulta(sql, parametros = []) {
  return banco.query(sql, parametros);
}

export async function executarTransacao(callback) {
  const cliente = await banco.connect();

  try {
    await cliente.query('BEGIN');

    const resultado = await callback(cliente);

    await cliente.query('COMMIT');

    return resultado;
  } catch (erro) {
    await cliente.query('ROLLBACK');
    throw erro;
  } finally {
    cliente.release();
  }
}
```

### `src/database/schema.sql`

```
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS pessoas_atendidas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(150) NOT NULL,
    data_nascimento DATE NOT NULL,
    telefone VARCHAR(30),
    email VARCHAR(150),
    endereco TEXT,
    contato_emergencia_nome VARCHAR(150),
    contato_emergencia_telefone VARCHAR(30),
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT chk_pessoa_nome
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT chk_pessoa_nascimento
        CHECK (data_nascimento <= CURRENT_DATE)
);

CREATE TABLE IF NOT EXISTS profissionais (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(150) UNIQUE,
    telefone VARCHAR(30),
    especialidade VARCHAR(120),
    registro_profissional VARCHAR(80),
    descricao TEXT,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT chk_profissional_nome
        CHECK (LENGTH(TRIM(nome)) >= 2)
);

CREATE TABLE IF NOT EXISTS necessidades_acompanhamento (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pessoa_id UUID NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    nivel_prioridade VARCHAR(20) NOT NULL DEFAULT 'media',
    frequencia VARCHAR(100),
    data_inicio DATE NOT NULL DEFAULT CURRENT_DATE,
    data_fim DATE,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_necessidade_pessoa
        FOREIGN KEY (pessoa_id)
        REFERENCES pessoas_atendidas(id)
        ON DELETE RESTRICT,

    CONSTRAINT chk_necessidade_prioridade
        CHECK (nivel_prioridade IN ('baixa', 'media', 'alta', 'urgente')),

    CONSTRAINT chk_necessidade_periodo
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

CREATE TABLE IF NOT EXISTS atividades_cuidado (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pessoa_id UUID NOT NULL,
    necessidade_id UUID,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT,
    categoria VARCHAR(100) NOT NULL,
    data_hora_inicio TIMESTAMPTZ NOT NULL,
    data_hora_fim TIMESTAMPTZ,
    status VARCHAR(30) NOT NULL DEFAULT 'agendada',
    observacoes TEXT,
    resultado TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_atividade_pessoa
        FOREIGN KEY (pessoa_id)
        REFERENCES pessoas_atendidas(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_atividade_necessidade
        FOREIGN KEY (necessidade_id)
        REFERENCES necessidades_acompanhamento(id)
        ON DELETE SET NULL,

    CONSTRAINT chk_atividade_status
        CHECK (
            status IN (
                'agendada',
                'em_andamento',
                'concluida',
                'cancelada'
            )
        ),

    CONSTRAINT chk_atividade_periodo
        CHECK (
            data_hora_fim IS NULL
            OR data_hora_fim >= data_hora_inicio
        )
);

CREATE TABLE IF NOT EXISTS atribuicoes_profissionais (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    atividade_id UUID NOT NULL,
    profissional_id UUID NOT NULL,
    responsabilidade VARCHAR(200) NOT NULL,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_atribuicao_atividade
        FOREIGN KEY (atividade_id)
        REFERENCES atividades_cuidado(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_atribuicao_profissional
        FOREIGN KEY (profissional_id)
        REFERENCES profissionais(id)
        ON DELETE RESTRICT,

    CONSTRAINT uq_atividade_profissional
        UNIQUE (atividade_id, profissional_id)
);

CREATE TABLE IF NOT EXISTS atendimentos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pessoa_id UUID NOT NULL,
    atividade_id UUID,
    profissional_id UUID NOT NULL,
    data_hora TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    descricao TEXT NOT NULL,
    observacoes TEXT,
    evolucao TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_atendimento_pessoa
        FOREIGN KEY (pessoa_id)
        REFERENCES pessoas_atendidas(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_atendimento_atividade
        FOREIGN KEY (atividade_id)
        REFERENCES atividades_cuidado(id)
        ON DELETE SET NULL,

    CONSTRAINT fk_atendimento_profissional
        FOREIGN KEY (profissional_id)
        REFERENCES profissionais(id)
        ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS historico_necessidades (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    necessidade_id UUID NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    nivel_prioridade VARCHAR(20) NOT NULL,
    frequencia VARCHAR(100),
    ativo BOOLEAN NOT NULL,
    registrado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_historico_necessidade
        FOREIGN KEY (necessidade_id)
        REFERENCES necessidades_acompanhamento(id)
        ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_pessoas_nome
    ON pessoas_atendidas(nome);

CREATE INDEX IF NOT EXISTS idx_profissionais_nome
    ON profissionais(nome);

CREATE INDEX IF NOT EXISTS idx_necessidades_pessoa
    ON necessidades_acompanhamento(pessoa_id);

CREATE INDEX IF NOT EXISTS idx_necessidades_ativas
    ON necessidades_acompanhamento(pessoa_id, ativo);

CREATE INDEX IF NOT EXISTS idx_atividades_pessoa_data
    ON atividades_cuidado(pessoa_id, data_hora_inicio DESC);

CREATE INDEX IF NOT EXISTS idx_atividades_status
    ON atividades_cuidado(status);

CREATE INDEX IF NOT EXISTS idx_atribuicoes_profissional
    ON atribuicoes_profissionais(profissional_id);

CREATE INDEX IF NOT EXISTS idx_atendimentos_pessoa_data
    ON atendimentos(pessoa_id, data_hora DESC);

CREATE INDEX IF NOT EXISTS idx_atendimentos_profissional
    ON atendimentos(profissional_id);

-- Atualiza automaticamente a data de modificação dos registros.

CREATE OR REPLACE FUNCTION atualizar_data_modificacao()
RETURNS TRIGGER AS $$
BEGIN
    NEW.atualizado_em = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION registrar_historico_necessidade()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO historico_necessidades (
        necessidade_id,
        titulo,
        descricao,
        categoria,
        nivel_prioridade,
        frequencia,
        ativo
    )
    VALUES (
        NEW.id,
        NEW.titulo,
        NEW.descricao,
        NEW.categoria,
        NEW.nivel_prioridade,
        NEW.frequencia,
        NEW.ativo
    );

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE TRIGGER trg_pessoas_atualizado
BEFORE UPDATE ON pessoas_atendidas
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

CREATE OR REPLACE TRIGGER trg_profissionais_atualizado
BEFORE UPDATE ON profissionais
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

CREATE OR REPLACE TRIGGER trg_necessidades_atualizado
BEFORE UPDATE ON necessidades_acompanhamento
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

CREATE OR REPLACE TRIGGER trg_atividades_atualizado
BEFORE UPDATE ON atividades_cuidado
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

CREATE OR REPLACE TRIGGER trg_historico_necessidades
AFTER INSERT OR UPDATE ON necessidades_acompanhamento
FOR EACH ROW
EXECUTE FUNCTION registrar_historico_necessidade();
```

### `src/database/migrate.js`

```
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { banco } from '../config/banco.js';

const diretorioAtual = path.dirname(fileURLToPath(import.meta.url));

async function migrar() {
  const caminhoSchema = path.join(diretorioAtual, 'schema.sql');

  const schema = await fs.readFile(caminhoSchema, 'utf8');

  const cliente = await banco.connect();

  try {
    await cliente.query('BEGIN');
    await cliente.query(schema);
    await cliente.query('COMMIT');

    console.log('Banco de dados atualizado com sucesso.');
  } catch (erro) {
    await cliente.query('ROLLBACK');
    console.error('Falha na migração:', erro);
    process.exitCode = 1;
  } finally {
    cliente.release();
    await banco.end();
  }
}

migrar();
```

### `src/utils/erros.js`

```
export class ErroAplicacao extends Error {
  constructor(mensagem, statusCode = 400) {
    super(mensagem);

    this.name = 'ErroAplicacao';
    this.statusCode = statusCode;
    this.operacional = true;
  }
}

export class ErroNaoEncontrado extends ErroAplicacao {
  constructor(mensagem = 'Registro não encontrado.') {
    super(mensagem, 404);
    this.name = 'ErroNaoEncontrado';
  }
}

export class ErroValidacao extends ErroAplicacao {
  constructor(mensagem = 'Dados inválidos.') {
    super(mensagem, 422);
    this.name = 'ErroValidacao';
  }
}

export class ErroConflito extends ErroAplicacao {
  constructor(mensagem = 'Conflito ao processar o registro.') {
    super(mensagem, 409);
    this.name = 'ErroConflito';
  }
}
```

### `src/utils/resposta.js`

```
export function responderSucesso(
  res,
  dados,
  mensagem = 'Operação realizada com sucesso.',
  status = 200
) {
  return res.status(status).json({
    sucesso: true,
    mensagem,
    dados
  });
}
```

### `src/utils/paginacao.js`

```
export function obterPaginacao(query) {
  const pagina = Math.max(1, Number(query.pagina) || 1);

  const limite = Math.min(
    100,
    Math.max(1, Number(query.limite) || 20)
  );

  return {
    pagina,
    limite,
    deslocamento: (pagina - 1) * limite
  };
}

export function formatarPaginacao(total, pagina, limite) {
  return {
    total: Number(total),
    pagina,
    limite,
    totalPaginas: Math.ceil(Number(total) / limite)
  };
}
```

### `src/utils/validacao.js`

```
import Joi from 'joi';
import { ErroValidacao } from './erros.js';

export function validar(schema, dados) {
  const { error, value } = schema.validate(dados, {
    abortEarly: false,
    stripUnknown: true,
    convert: true
  });

  if (error) {
    const mensagens = error.details.map(
      detalhe => detalhe.message
    );

    throw new ErroValidacao(mensagens.join('; '));
  }

  return value;
}

export const esquemas = {
  id: Joi.string().uuid().required(),

  pessoa: Joi.object({
    nome: Joi.string().trim().min(2).max(150).required(),
    data_nascimento: Joi.date().iso().max('now').required(),
    telefone: Joi.string().max(30).allow('', null),
    email: Joi.string().email().max(150).allow('', null),
    endereco: Joi.string().max(1000).allow('', null),
    contato_emergencia_nome: Joi.string().max(150).allow('', null),
    contato_emergencia_telefone: Joi.string().max(30).allow('', null),
    observacoes: Joi.string().max(5000).allow('', null)
  }),

  profissional: Joi.object({
    nome: Joi.string().trim().min(2).max(150).required(),
    email: Joi.string().email().max(150).allow('', null),
    telefone: Joi.string().max(30).allow('', null),
    especialidade: Joi.string().max(120).allow('', null),
    registro_profissional: Joi.string().max(80).allow('', null),
    descricao: Joi.string().max(5000).allow('', null)
  }),

  necessidade: Joi.object({
    titulo: Joi.string().trim().min(2).max(150).required(),
    descricao: Joi.string().trim().required(),
    categoria: Joi.string().max(100).required(),
    nivel_prioridade: Joi.string()
      .valid('baixa', 'media', 'alta', 'urgente')
      .default('media'),
    frequencia: Joi.string().max(100).allow('', null),
    data_inicio: Joi.date().iso(),
    data_fim: Joi.date().iso().allow(null),
    observacoes: Joi.string().max(5000).allow('', null)
  }),

  atividade: Joi.object({
    pessoa_id: Joi.string().uuid().required(),
    necessidade_id: Joi.string().uuid().allow(null),
    titulo: Joi.string().trim().min(2).max(150).required(),
    descricao: Joi.string().max(5000).allow('', null),
    categoria: Joi.string().max(100).required(),
    data_hora_inicio: Joi.date().iso().required(),
    data_hora_fim: Joi.date().iso().allow(null),
    status: Joi.string()
      .valid('agendada', 'em_andamento', 'concluida', 'cancelada')
      .default('agendada'),
    observacoes: Joi.string().max(5000).allow('', null),
    resultado: Joi.string().max(5000).allow('', null)
  }),

  atribuicao: Joi.object({
    profissional_id: Joi.string().uuid().required(),
    responsabilidade: Joi.string().trim().min(2).max(200).required(),
    observacoes: Joi.string().max(5000).allow('', null)
  }),

  atendimento: Joi.object({
    pessoa_id: Joi.string().uuid().required(),
    atividade_id: Joi.string().uuid().allow(null),
    profissional_id: Joi.string().uuid().required(),
    data_hora: Joi.date().iso(),
    descricao: Joi.string().trim().required(),
    observacoes: Joi.string().max(5000).allow('', null),
    evolucao: Joi.string().max(5000).allow('', null)
  })
};
```

### `src/models/modeloBase.js`

```
import { executarConsulta } from '../config/banco.js';
import { ErroNaoEncontrado } from '../utils/erros.js';

export class ModeloBase {
  constructor(tabela) {
    this.tabela = tabela;
  }

  async buscarPorId(id) {
    const resultado = await executarConsulta(
      `SELECT * FROM ${this.tabela} WHERE id = $1`,
      [id]
    );

    return resultado.rows[0] || null;
  }

  async listar({ limite = 20, deslocamento = 0 } = {}) {
    const resultado = await executarConsulta(
      `SELECT * FROM ${this.tabela}
       ORDER BY criado_em DESC
       LIMIT $1 OFFSET $2`,
      [limite, deslocamento]
    );

    return resultado.rows;
  }

  async contar() {
    const resultado = await executarConsulta(
      `SELECT COUNT(*) AS total FROM ${this.tabela}`
    );

    return Number(resultado.rows[0].total);
  }

  async excluir(id) {
    const resultado = await executarConsulta(
      `DELETE FROM ${this.tabela} WHERE id = $1 RETURNING id`,
      [id]
    );

    if (!resultado.rowCount) {
      throw new ErroNaoEncontrado();
    }

    return resultado.rows[0];
  }
}
```

### `src/models/pessoaModelo.js`

```
import { ModeloBase } from './modeloBase.js';
import { executarConsulta } from '../config/banco.js';

export class PessoaModelo extends ModeloBase {
  constructor() {
    super('pessoas_atendidas');
  }

  async criar(dados) {
    const campos = [
      'nome',
      'data_nascimento',
      'telefone',
      'email',
      'endereco',
      'contato_emergencia_nome',
      'contato_emergencia_telefone',
      'observacoes'
    ];

    const valores = campos.map(campo => dados[campo] ?? null);

    const resultado = await executarConsulta(
      `INSERT INTO pessoas_atendidas (${campos.join(', ')})
       VALUES (${campos.map((_, i) => `$${i + 1}`).join(', ')})
       RETURNING *`,
      valores
    );

    return resultado.rows[0];
  }

  async atualizar(id, dados) {
    const campos = [
      'nome',
      'data_nascimento',
      'telefone',
      'email',
      'endereco',
      'contato_emergencia_nome',
      'contato_emergencia_telefone',
      'observacoes',
      'ativo'
    ];

    const atualizacoes = campos.filter(campo =>
      Object.hasOwn(dados, campo)
    );

    if (!atualizacoes.length) {
      return this.buscarPorId(id);
    }

    const valores = atualizacoes.map(campo => dados[campo]);

    const atribuicoes = atualizacoes.map(
      (campo, indice) => `${campo} = $${indice + 1}`
    );

    valores.push(id);

    const resultado = await executarConsulta(
      `UPDATE pessoas_atendidas
       SET ${atribuicoes.join(', ')}
       WHERE id = $${valores.length}
       RETURNING *`,
      valores
    );

    return resultado.rows[0] || null;
  }

  async buscarDetalhes(id) {
    const resultado = await executarConsulta(
      `SELECT
         p.*,
         (
           SELECT COUNT(*)
           FROM necessidades_acompanhamento n
           WHERE n.pessoa_id = p.id
         ) AS total_necessidades,
         (
           SELECT COUNT(*)
           FROM atividades_cuidado a
           WHERE a.pessoa_id = p.id
         ) AS total_atividades,
         (
           SELECT COUNT(*)
           FROM atendimentos at
           WHERE at.pessoa_id = p.id
         ) AS total_atendimentos
       FROM pessoas_atendidas p
       WHERE p.id = $1`,
      [id]
    );

    return resultado.rows[0] || null;
  }

  async listarAtivas({ limite, deslocamento }) {
    const resultado = await executarConsulta(
      `SELECT *
       FROM pessoas_atendidas
       WHERE ativo = TRUE
       ORDER BY nome
       LIMIT $1 OFFSET $2`,
      [limite, deslocamento]
    );

    return resultado.rows;
  }
}
```

### `src/models/profissionalModelo.js`

```
import { ModeloBase } from './modeloBase.js';
import { executarConsulta } from '../config/banco.js';

export class ProfissionalModelo extends ModeloBase {
  constructor() {
    super('profissionais');
  }

  async criar(dados) {
    const campos = [
      'nome',
      'email',
      'telefone',
      'especialidade',
      'registro_profissional',
      'descricao'
    ];

    const valores = campos.map(campo => dados[campo] ?? null);

    const resultado = await executarConsulta(
      `INSERT INTO profissionais (${campos.join(', ')})
       VALUES (${campos.map((_, i) => `$${i + 1}`).join(', ')})
       RETURNING *`,
      valores
    );

    return resultado.rows[0];
  }

  async atualizar(id, dados) {
    const campos = [
      'nome',
      'email',
      'telefone',
      'especialidade',
      'registro_profissional',
      'descricao',
      'ativo'
    ];

    const atualizacoes = campos.filter(campo =>
      Object.hasOwn(dados, campo)
    );

    if (!atualizacoes.length) {
      return this.buscarPorId(id);
    }

    const valores = atualizacoes.map(campo => dados[campo]);

    const atribuicoes = atualizacoes.map(
      (campo, indice) => `${campo} = $${indice + 1}`
    );

    valores.push(id);

    const resultado = await executarConsulta(
      `UPDATE profissionais
       SET ${atribuicoes.join(', ')}
       WHERE id = $${valores.length}
       RETURNING *`,
      valores
    );

    return resultado.rows[0] || null;
  }

  async listarAtivos({ limite, deslocamento }) {
    const resultado = await executarConsulta(
      `SELECT *
       FROM profissionais
       WHERE ativo = TRUE
       ORDER BY nome
       LIMIT $1 OFFSET $2`,
      [limite, deslocamento]
    );

    return resultado.rows;
  }

  async listarPorAtividade(atividadeId) {
    const resultado = await executarConsulta(
      `SELECT
         p.id,
         p.nome,
         p.especialidade,
         ap.responsabilidade,
         ap.observacoes
       FROM atribuicoes_profissionais ap
       INNER JOIN profissionais p
         ON p.id = ap.profissional_id
       WHERE ap.atividade_id = $1
       ORDER BY p.nome`,
      [atividadeId]
    );

    return resultado.rows;
  }
}
```

### `src/models/necessidadeModelo.js`

```
import { ModeloBase } from './modeloBase.js';
import { executarConsulta } from '../config/banco.js';

export class NecessidadeModelo extends ModeloBase {
  constructor() {
    super('necessidades_acompanhamento');
  }

  async criar(pessoaId, dados) {
    const resultado = await executarConsulta(
      `INSERT INTO necessidades_acompanhamento (
         pessoa_id,
         titulo,
         descricao,
         categoria,
         nivel_prioridade,
         frequencia,
         data_inicio,
         data_fim,
         observacoes
       )
       VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)
       RETURNING *`,
      [
        pessoaId,
        dados.titulo,
        dados.descricao,
        dados.categoria,
        dados.nivel_prioridade,
        dados.frequencia ?? null,
        dados.data_inicio ?? new Date().toISOString().slice(0, 10),
        dados.data_fim ?? null,
        dados.observacoes ?? null
      ]
    );

    return resultado.rows[0];
  }

  async atualizar(id, dados) {
    const campos = [
      'titulo',
      'descricao',
      'categoria',
      'nivel_prioridade',
      'frequencia',
      'data_inicio',
      'data_fim',
      'observacoes',
      'ativo'
    ];

    const atualizacoes = campos.filter(campo =>
      Object.hasOwn(dados, campo)
    );

    if (!atualizacoes.length) {
      return this.buscarPorId(id);
    }

    const valores = atualizacoes.map(campo => dados[campo]);

    const atribuicoes = atualizacoes.map(
      (campo, indice) => `${campo} = $${indice + 1}`
    );

    valores.push(id);

    const resultado = await executarConsulta(
      `UPDATE necessidades_acompanhamento
       SET ${atribuicoes.join(', ')}
       WHERE id = $${valores.length}
       RETURNING *`,
      valores
    );

    return resultado.rows[0] || null;
  }

  async listarPorPessoa(pessoaId, incluirInativas = false) {
    const resultado = await executarConsulta(
      `SELECT *
       FROM necessidades_acompanhamento
       WHERE pessoa_id = $1
       AND ($2::boolean OR ativo = TRUE)
       ORDER BY
         CASE nivel_prioridade
           WHEN 'urgente' THEN 1
           WHEN 'alta' THEN 2
           WHEN 'media' THEN 3
           ELSE 4
         END,
         criado_em DESC`,
      [pessoaId, incluirInativas]
    );

    return resultado.rows;
  }

  async listarHistorico(necessidadeId) {
    const resultado = await executarConsulta(
      `SELECT *
       FROM historico_necessidades
       WHERE necessidade_id = $1
       ORDER BY registrado_em DESC`,
      [necessidadeId]
    );

    return resultado.rows;
  }
}
```

### `src/models/atividadeModelo.js`

```
import { ModeloBase } from './modeloBase.js';
import { executarConsulta, executarTransacao } from '../config/banco.js';

export class AtividadeModelo extends ModeloBase {
  constructor() {
    super('atividades_cuidado');
  }

  async criar(dados) {
    const resultado = await executarConsulta(
      `INSERT INTO atividades_cuidado (
         pessoa_id,
         necessidade_id,
         titulo,
         descricao,
         categoria,
         data_hora_inicio,
         data_hora_fim,
         status,
         observacoes,
         resultado
       )
       VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10)
       RETURNING *`,
      [
        dados.pessoa_id,
        dados.necessidade_id ?? null,
        dados.titulo,
        dados.descricao ?? null,
        dados.categoria,
        dados.data_hora_inicio,
        dados.data_hora_fim ?? null,
        dados.status,
        dados.observacoes ?? null,
        dados.resultado ?? null
      ]
    );

    return resultado.rows[0];
  }

  async atualizar(id, dados) {
    const campos = [
      'necessidade_id',
      'titulo',
      'descricao',
      'categoria',
      'data_hora_inicio',
      'data_hora_fim',
      'status',
      'observacoes',
      'resultado'
    ];

    const atualizacoes = campos.filter(campo =>
      Object.hasOwn(dados, campo)
    );

    if (!atualizacoes.length) {
      return this.buscarPorId(id);
    }

    const valores = atualizacoes.map(campo => dados[campo]);

    const atribuicoes = atualizacoes.map(
      (campo, indice) => `${campo} = $${indice + 1}`
    );

    valores.push(id);

    const resultado = await executarConsulta(
      `UPDATE atividades_cuidado
       SET ${atribuicoes.join(', ')}
       WHERE id = $${valores.length}
       RETURNING *`,
      valores
    );

    return resultado.rows[0] || null;
  }

  async atribuirProfissional(atividadeId, dados) {
    const resultado = await executarConsulta(
      `INSERT INTO atribuicoes_profissionais (
         atividade_id,
         profissional_id,
         responsabilidade,
         observacoes
       )
       VALUES ($1,$2,$3,$4)
       ON CONFLICT (atividade_id, profissional_id)
       DO UPDATE SET
         responsabilidade = EXCLUDED.responsabilidade,
         observacoes = EXCLUDED.observacoes
       RETURNING *`,
      [
        atividadeId,
        dados.profissional_id,
        dados.responsabilidade,
        dados.observacoes ?? null
      ]
    );

    return resultado.rows[0];
  }

  async removerProfissional(atividadeId, profissionalId) {
    const resultado = await executarConsulta(
      `DELETE FROM atribuicoes_profissionais
       WHERE atividade_id = $1
       AND profissional_id = $2
       RETURNING *`,
      [atividadeId, profissionalId]
    );

    return resultado.rows[0] || null;
  }

  async listarPorPessoa(pessoaId) {
    const resultado = await executarConsulta(
      `SELECT
         a.*,
         COALESCE(
           JSON_AGG(
             JSON_BUILD_OBJECT(
               'profissional_id', p.id,
               'profissional', p.nome,
               'especialidade', p.especialidade,
               'responsabilidade', ap.responsabilidade
             )
           ) FILTER (WHERE p.id IS NOT NULL),
           '[]'
         ) AS profissionais
       FROM atividades_cuidado a
       LEFT JOIN atribuicoes_profissionais ap
         ON ap.atividade_id = a.id
       LEFT JOIN profissionais p
         ON p.id = ap.profissional_id
       WHERE a.pessoa_id = $1
       GROUP BY a.id
       ORDER BY a.data_hora_inicio DESC`,
      [pessoaId]
    );

    return resultado.rows;
  }

  async buscarDetalhes(id) {
    const resultado = await executarConsulta(
      `SELECT
         a.*,
         COALESCE(
           JSON_AGG(
             JSON_BUILD_OBJECT(
               'profissional_id', p.id,
               'nome', p.nome,
               'especialidade', p.especialidade,
               'responsabilidade', ap.responsabilidade
             )
           ) FILTER (WHERE p.id IS NOT NULL),
           '[]'
         ) AS profissionais
       FROM atividades_cuidado a
       LEFT JOIN atribuicoes_profissionais ap
         ON ap.atividade_id = a.id
       LEFT JOIN profissionais p
         ON p.id = ap.profissional_id
       WHERE a.id = $1
       GROUP BY a.id`,
      [id]
    );

    return resultado.rows[0] || null;
  }
}
```

### `src/models/atendimentoModelo.js`

```
import { ModeloBase } from './modeloBase.js';
import { executarConsulta } from '../config/banco.js';

export class AtendimentoModelo extends ModeloBase {
  constructor() {
    super('atendimentos');
  }

  async criar(dados) {
    const resultado = await executarConsulta(
      `INSERT INTO atendimentos (
         pessoa_id,
         atividade_id,
         profissional_id,
         data_hora,
         descricao,
         observacoes,
         evolucao
       )
       VALUES ($1,$2,$3,$4,$5,$6,$7)
       RETURNING *`,
      [
        dados.pessoa_id,
        dados.atividade_id ?? null,
        dados.profissional_id,
        dados.data_hora ?? new Date().toISOString(),
        dados.descricao,
        dados.observacoes ?? null,
        dados.evolucao ?? null
      ]
    );

    return resultado.rows[0];
  }

  async listarPorPessoa(pessoaId, { limite, deslocamento }) {
    const resultado = await executarConsulta(
      `SELECT
         at.*,
         p.nome AS profissional_nome,
         p.especialidade,
         a.titulo AS atividade_titulo
       FROM atendimentos at
       INNER JOIN profissionais p
         ON p.id = at.profissional_id
       LEFT JOIN atividades_cuidado a
         ON a.id = at.atividade_id
       WHERE at.pessoa_id = $1
       ORDER BY at.data_hora DESC
       LIMIT $2 OFFSET $3`,
      [pessoaId, limite, deslocamento]
    );

    return resultado.rows;
  }

  async listarHistoricoCompleto(pessoaId) {
    const resultado = await executarConsulta(
      `SELECT *
       FROM (
         SELECT
           'atendimento' AS tipo,
           at.id,
           at.data_hora AS data_evento,
           at.descricao AS titulo,
           at.observacoes,
           at.evolucao AS detalhes,
           p.nome AS profissional
         FROM atendimentos at
         INNER JOIN profissionais p
           ON p.id = at.profissional_id
         WHERE at.pessoa_id = $1

         UNION ALL

         SELECT
           'atividade' AS tipo,
           a.id,
           a.data_hora_inicio AS data_evento,
           a.titulo,
           a.observacoes,
           a.resultado AS detalhes,
           NULL AS profissional
         FROM atividades_cuidado a
         WHERE a.pessoa_id = $1

         UNION ALL

         SELECT
           'necessidade' AS tipo,
           h.id,
           h.registrado_em AS data_evento,
           h.titulo,
           NULL AS observacoes,
           h.descricao AS detalhes,
           NULL AS profissional
         FROM historico_necessidades h
         INNER JOIN necessidades_acompanhamento n
           ON n.id = h.necessidade_id
         WHERE n.pessoa_id = $1
       ) AS historico
       ORDER BY data_evento DESC`,
      [pessoaId]
    );

    return resultado.rows;
  }

  async contarPorPessoa(pessoaId) {
    const resultado = await executarConsulta(
      `SELECT COUNT(*) AS total
       FROM atendimentos
       WHERE pessoa_id = $1`,
      [pessoaId]
    );

    return Number(resultado.rows[0].total);
  }
}
```

### `src/services/pessoaServico.js`

```
import { PessoaModelo } from '../models/pessoaModelo.js';
import { ErroNaoEncontrado } from '../utils/erros.js';

export class PessoaServico {
  constructor() {
    this.modelo = new PessoaModelo();
  }

  async cadastrar(dados) {
    return this.modelo.criar(dados);
  }

  async listar(paginacao) {
    const [dados, total] = await Promise.all([
      this.modelo.listar(paginacao),
      this.modelo.contar()
    ]);

    return { dados, total };
  }

  async buscar(id) {
    const pessoa = await this.modelo.buscarDetalhes(id);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    return pessoa;
  }

  async atualizar(id, dados) {
    const pessoa = await this.modelo.atualizar(id, dados);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    return pessoa;
  }

  async desativar(id) {
    return this.atualizar(id, { ativo: false });
  }
}
```

### `src/services/profissionalServico.js`

```
import { ProfissionalModelo } from '../models/profissionalModelo.js';
import { ErroNaoEncontrado } from '../utils/erros.js';

export class ProfissionalServico {
  constructor() {
    this.modelo = new ProfissionalModelo();
  }

  async cadastrar(dados) {
    return this.modelo.criar(dados);
  }

  async listar(paginacao) {
    const [dados, total] = await Promise.all([
      this.modelo.listarAtivos(paginacao),
      this.modelo.contar()
    ]);

    return { dados, total };
  }

  async buscar(id) {
    const profissional = await this.modelo.buscarPorId(id);

    if (!profissional) {
      throw new ErroNaoEncontrado('Profissional não encontrado.');
    }

    return profissional;
  }

  async atualizar(id, dados) {
    const profissional = await this.modelo.atualizar(id, dados);

    if (!profissional) {
      throw new ErroNaoEncontrado('Profissional não encontrado.');
    }

    return profissional;
  }

  async desativar(id) {
    return this.atualizar(id, { ativo: false });
  }
}
```

### `src/services/necessidadeServico.js`

```
import { NecessidadeModelo } from '../models/necessidadeModelo.js';
import { PessoaModelo } from '../models/pessoaModelo.js';
import {
  ErroNaoEncontrado,
  ErroAplicacao
} from '../utils/erros.js';

export class NecessidadeServico {
  constructor() {
    this.modelo = new NecessidadeModelo();
    this.pessoaModelo = new PessoaModelo();
  }

  async cadastrar(pessoaId, dados) {
    const pessoa = await this.pessoaModelo.buscarPorId(pessoaId);

    if (!pessoa || !pessoa.ativo) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada ou inativa.');
    }

    return this.modelo.criar(pessoaId, dados);
  }

  async listarPorPessoa(pessoaId, incluirInativas = false) {
    const pessoa = await this.pessoaModelo.buscarPorId(pessoaId);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    return this.modelo.listarPorPessoa(pessoaId, incluirInativas);
  }

  async atualizar(id, dados) {
    const necessidade = await this.modelo.buscarPorId(id);

    if (!necessidade) {
      throw new ErroNaoEncontrado('Necessidade não encontrada.');
    }

    const atualizada = await this.modelo.atualizar(id, dados);

    if (!atualizada) {
      throw new ErroAplicacao('Não foi possível atualizar a necessidade.');
    }

    return atualizada;
  }

  async buscarHistorico(id) {
    const necessidade = await this.modelo.buscarPorId(id);

    if (!necessidade) {
      throw new ErroNaoEncontrado('Necessidade não encontrada.');
    }

    return this.modelo.listarHistorico(id);
  }
}
```

### `src/services/atividadeServico.js`

```
import { AtividadeModelo } from '../models/atividadeModelo.js';
import { PessoaModelo } from '../models/pessoaModelo.js';
import { ProfissionalModelo } from '../models/profissionalModelo.js';
import { NecessidadeModelo } from '../models/necessidadeModelo.js';
import {
  ErroNaoEncontrado,
  ErroAplicacao
} from '../utils/erros.js';

export class AtividadeServico {
  constructor() {
    this.modelo = new AtividadeModelo();
    this.pessoaModelo = new PessoaModelo();
    this.profissionalModelo = new ProfissionalModelo();
    this.necessidadeModelo = new NecessidadeModelo();
  }

  async cadastrar(dados) {
    const pessoa = await this.pessoaModelo.buscarPorId(dados.pessoa_id);

    if (!pessoa || !pessoa.ativo) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada ou inativa.');
    }

    if (dados.necessidade_id) {
      const necessidade = await this.necessidadeModelo.buscarPorId(
        dados.necessidade_id
      );

      if (!necessidade || necessidade.pessoa_id !== dados.pessoa_id) {
        throw new ErroAplicacao(
          'A necessidade informada não pertence à pessoa atendida.'
        );
      }
    }

    return this.modelo.criar(dados);
  }

  async buscar(id) {
    const atividade = await this.modelo.buscarDetalhes(id);

    if (!atividade) {
      throw new ErroNaoEncontrado('Atividade não encontrada.');
    }

    return atividade;
  }

  async atualizar(id, dados) {
    const existente = await this.modelo.buscarPorId(id);

    if (!existente) {
      throw new ErroNaoEncontrado('Atividade não encontrada.');
    }

    if (dados.necessidade_id) {
      const necessidade = await this.necessidadeModelo.buscarPorId(
        dados.necessidade_id
      );

      if (!necessidade || necessidade.pessoa_id !== existente.pessoa_id) {
        throw new ErroAplicacao(
          'A necessidade informada não pertence à pessoa atendida.'
        );
      }
    }

    const atividade = await this.modelo.atualizar(id, dados);

    if (!atividade) {
      throw new ErroNaoEncontrado('Atividade não encontrada.');
    }

    return atividade;
  }

  async listarPorPessoa(pessoaId) {
    const pessoa = await this.pessoaModelo.buscarPorId(pessoaId);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    return this.modelo.listarPorPessoa(pessoaId);
  }

  async atribuirProfissional(atividadeId, dados) {
    const atividade = await this.modelo.buscarPorId(atividadeId);

    if (!atividade) {
      throw new ErroNaoEncontrado('Atividade não encontrada.');
    }

    const profissional = await this.profissionalModelo.buscarPorId(
      dados.profissional_id
    );

    if (!profissional || !profissional.ativo) {
      throw new ErroNaoEncontrado('Profissional não encontrado ou inativo.');
    }

    return this.modelo.atribuirProfissional(atividadeId, dados);
  }

  async removerProfissional(atividadeId, profissionalId) {
    const atividade = await this.modelo.buscarPorId(atividadeId);

    if (!atividade) {
      throw new ErroNaoEncontrado('Atividade não encontrada.');
    }

    const atribuicao = await this.modelo.removerProfissional(
      atividadeId,
      profissionalId
    );

    if (!atribuicao) {
      throw new ErroNaoEncontrado('Atribuição não encontrada.');
    }

    return atribuicao;
  }
}
```

### `src/services/atendimentoServico.js`

```
import { AtendimentoModelo } from '../models/atendimentoModelo.js';
import { PessoaModelo } from '../models/pessoaModelo.js';
import { ProfissionalModelo } from '../models/profissionalModelo.js';
import { AtividadeModelo } from '../models/atividadeModelo.js';
import { ErroNaoEncontrado, ErroAplicacao } from '../utils/erros.js';

export class AtendimentoServico {
  constructor() {
    this.modelo = new AtendimentoModelo();
    this.pessoaModelo = new PessoaModelo();
    this.profissionalModelo = new ProfissionalModelo();
    this.atividadeModelo = new AtividadeModelo();
  }

  async registrar(dados) {
    const pessoa = await this.pessoaModelo.buscarPorId(dados.pessoa_id);

    if (!pessoa || !pessoa.ativo) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada ou inativa.');
    }

    const profissional = await this.profissionalModelo.buscarPorId(
      dados.profissional_id
    );

    if (!profissional || !profissional.ativo) {
      throw new ErroNaoEncontrado('Profissional não encontrado ou inativo.');
    }

    if (dados.atividade_id) {
      const atividade = await this.atividadeModelo.buscarPorId(
        dados.atividade_id
      );

      if (!atividade || atividade.pessoa_id !== dados.pessoa_id) {
        throw new ErroAplicacao(
          'A atividade não pertence à pessoa atendida.'
        );
      }
    }

    return this.modelo.criar(dados);
  }

  async listarPorPessoa(pessoaId, paginacao) {
    const pessoa = await this.pessoaModelo.buscarPorId(pessoaId);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    const [dados, total] = await Promise.all([
      this.modelo.listarPorPessoa(pessoaId, paginacao),
      this.modelo.contarPorPessoa(pessoaId)
    ]);

    return { dados, total };
  }

  async buscarHistoricoCompleto(pessoaId) {
    const pessoa = await this.pessoaModelo.buscarPorId(pessoaId);

    if (!pessoa) {
      throw new ErroNaoEncontrado('Pessoa atendida não encontrada.');
    }

    return this.modelo.listarHistoricoCompleto(pessoaId);
  }
}
```

### `src/controllers/pessoaControlador.js`

```
import { PessoaServico } from '../services/pessoaServico.js';
import { validar, esquemas } from '../utils/validacao.js';
import { obterPaginacao, formatarPaginacao } from '../utils/paginacao.js';
import { responderSucesso } from '../utils/resposta.js';

export class PessoaControlador {
  constructor() {
    this.servico = new PessoaServico();
  }

  cadastrar = async (req, res) => {
    const dados = validar(esquemas.pessoa, req.body);

    const pessoa = await this.servico.cadastrar(dados);

    return responderSucesso(
      res,
      pessoa,
      'Pessoa atendida cadastrada.',
      201
    );
  };

  listar = async (req, res) => {
    const paginacao = obterPaginacao(req.query);

    const resultado = await this.servico.listar(paginacao);

    return responderSucesso(res, {
      itens: resultado.dados,
      paginacao: formatarPaginacao(
        resultado.total,
        paginacao.pagina,
        paginacao.limite
      )
    });
  };

  buscar = async (req, res) => {
    const { id } = validar(esquemas.id, req.params.id);

    const pessoa = await this.servico.buscar(id);

    return responderSucesso(res, pessoa);
  };

  atualizar = async (req, res) => {
    const { id } = req.params;

    const dados = validar(esquemas.pessoa.fork(
      Object.keys(esquemas.pessoa.describe().keys),
      campo => campo.optional()
    ), req.body);

    const pessoa = await this.servico.atualizar(id, dados);

    return responderSucesso(res, pessoa);
  };

  desativar = async (req, res) => {
    const pessoa = await this.servico.desativar(req.params.id);

    return responderSucesso(res, pessoa, 'Pessoa atendida desativada.');
  };
}
```

### `src/controllers/profissionalControlador.js`

```
import { ProfissionalServico } from '../services/profissionalServico.js';
import { validar, esquemas } from '../utils/validacao.js';
import { obterPaginacao, formatarPaginacao } from '../utils/paginacao.js';
import { responderSucesso } from '../utils/resposta.js';

export class ProfissionalControlador {
  constructor() {
    this.servico = new ProfissionalServico();
  }

  cadastrar = async (req, res) => {
    const dados = validar(esquemas.profissional, req.body);

    const profissional = await this.servico.cadastrar(dados);

    return responderSucesso(
      res,
      profissional,
      'Profissional cadastrado.',
      201
    );
  };

  listar = async (req, res) => {
    const paginacao = obterPaginacao(req.query);

    const resultado = await this.servico.listar(paginacao);

    return responderSucesso(res, {
      itens: resultado.dados,
      paginacao: formatarPaginacao(
        resultado.total,
        paginacao.pagina,
        paginacao.limite
      )
    });
  };

  buscar = async (req, res) => {
    const profissional = await this.servico.buscar(req.params.id);

    return responderSucesso(res, profissional);
  };

  atualizar = async (req, res) => {
    const esquemaParcial = esquemas.profissional.fork(
      Object.keys(esquemas.profissional.describe().keys),
      campo => campo.optional()
    );

    const dados = validar(esquemaParcial, req.body);

    const profissional = await this.servico.atualizar(
      req.params.id,
      dados
    );

    return responderSucesso(res, profissional);
  };

  desativar = async (req, res) => {
    const profissional = await this.servico.desativar(req.params.id);

    return responderSucesso(res, profissional, 'Profissional desativado.');
  };
}
```

### `src/controllers/necessidadeControlador.js`

```
import { NecessidadeServico } from '../services/necessidadeServico.js';
import { validar, esquemas } from '../utils/validacao.js';
import { responderSucesso } from '../utils/resposta.js';

export class NecessidadeControlador {
  constructor() {
    this.servico = new NecessidadeServico();
  }

  cadastrar = async (req, res) => {
    const dados = validar(esquemas.necessidade, req.body);

    const necessidade = await this.servico.cadastrar(
      req.params.pessoaId,
      dados
    );

    return responderSucesso(
      res,
      necessidade,
      'Necessidade registrada.',
      201
    );
  };

  listarPorPessoa = async (req, res) => {
    const incluirInativas = req.query.incluirInativas === 'true';

    const necessidades = await this.servico.listarPorPessoa(
      req.params.pessoaId,
      incluirInativas
    );

    return responderSucesso(res, necessidades);
  };

  atualizar = async (req, res) => {
    const esquemaParcial = esquemas.necessidade.fork(
      Object.keys(esquemas.necessidade.describe().keys),
      campo => campo.optional()
    );

    const dados = validar(esquemaParcial, req.body);

    const necessidade = await this.servico.atualizar(
      req.params.id,
      dados
    );

    return responderSucesso(res, necessidade);
  };

  buscarHistorico = async (req, res) => {
    const historico = await this.servico.buscarHistorico(req.params.id);

    return responderSucesso(res, historico);
  };
}
```

### `src/controllers/atividadeControlador.js`

```
import { AtividadeServico } from '../services/atividadeServico.js';
import { validar, esquemas } from '../utils/validacao.js';
import { responderSucesso } from '../utils/resposta.js';

export class AtividadeControlador {
  constructor() {
    this.servico = new AtividadeServico();
  }

  cadastrar = async (req, res) => {
    const dados = validar(esquemas.atividade, req.body);

    const atividade = await this.servico.cadastrar(dados);

    return responderSucesso(
      res,
      atividade,
      'Atividade cadastrada.',
      201
    );
  };

  buscar = async (req, res) => {
    const atividade = await this.servico.buscar(req.params.id);

    return responderSucesso(res, atividade);
  };

  atualizar = async (req, res) => {
    const esquemaParcial = esquemas.atividade.fork(
      Object.keys(esquemas.atividade.describe().keys),
      campo => campo.optional()
    );

    const dados = validar(esquemaParcial, req.body);

    const atividade = await this.servico.atualizar(
      req.params.id,
      dados
    );

    return responderSucesso(res, atividade);
  };

  listarPorPessoa = async (req, res) => {
    const atividades = await this.servico.listarPorPessoa(
      req.params.pessoaId
    );

    return responderSucesso(res, atividades);
  };

  atribuirProfissional = async (req, res) => {
    const dados = validar(esquemas.atribuicao, req.body);

    const atribuicao = await this.servico.atribuirProfissional(
      req.params.atividadeId,
      dados
    );

    return responderSucesso(
      res,
      atribuicao,
      'Profissional associado à atividade.',
      201
    );
  };

  removerProfissional = async (req, res) => {
    const resultado = await this.servico.removerProfissional(
      req.params.atividadeId,
      req.params.profissionalId
    );

    return responderSucesso(res, resultado, 'Atribuição removida.');
  };
}
```

### `src/controllers/atendimentoControlador.js`

```
import { AtendimentoServico } from '../services/atendimentoServico.js';
import { validar, esquemas } from '../utils/validacao.js';
import { obterPaginacao, formatarPaginacao } from '../utils/paginacao.js';
import { responderSucesso } from '../utils/resposta.js';

export class AtendimentoControlador {
  constructor() {
    this.servico = new AtendimentoServico();
  }

  registrar = async (req, res) => {
    const dados = validar(esquemas.atendimento, req.body);

    const atendimento = await this.servico.registrar(dados);

    return responderSucesso(
      res,
      atendimento,
      'Atendimento registrado.',
      201
    );
  };

  listarPorPessoa = async (req, res) => {
    const paginacao = obterPaginacao(req.query);

    const resultado = await this.servico.listarPorPessoa(
      req.params.pessoaId,
      paginacao
    );

    return responderSucesso(res, {
      itens: resultado.dados,
      paginacao: formatarPaginacao(
        resultado.total,
        paginacao.pagina,
        paginacao.limite
      )
    });
  };

  buscarHistoricoCompleto = async (req, res) => {
    const historico = await this.servico.buscarHistoricoCompleto(
      req.params.pessoaId
    );

    return responderSucesso(res, historico);
  };
}
```

### `src/middlewares/tratamentoErros.js`

```
import {
  ErroAplicacao,
  ErroNaoEncontrado,
  ErroConflito
} from '../utils/erros.js';

export function rotaNaoEncontrada(req, res) {
  return res.status(404).json({
    sucesso: false,
    mensagem: `Rota não encontrada: ${req.method} ${req.originalUrl}`
  });
}

export function tratamentoErros(erro, req, res, next) {
  if (res.headersSent) {
    return next(erro);
  }

  let statusCode = erro.statusCode || 500;
  let mensagem = erro.message || 'Erro interno do servidor.';

  if (erro.code === '23505') {
    statusCode = 409;
    mensagem = 'Já existe um registro com essas informações.';
  } else if (erro.code === '23503') {
    statusCode = 409;
    mensagem = 'A operação viola um relacionamento existente.';
  } else if (erro.code === '23514' || erro.code === '22P02') {
    statusCode = 422;
    mensagem = 'Os dados fornecidos não atendem às restrições.';
  } else if (erro instanceof ErroNaoEncontrado) {
    statusCode = 404;
  } else if (erro instanceof ErroConflito) {
    statusCode = 409;
  } else if (erro instanceof ErroAplicacao) {
    statusCode = erro.statusCode;
  }

  if (statusCode >= 500) {
    console.error('Erro interno:', erro);
    mensagem = 'Erro interno do servidor.';
  }

  return res.status(statusCode).json({
    sucesso: false,
    mensagem
  });
}
```

### `src/middlewares/validarUuid.js`

```
import Joi from 'joi';

export function validarUuid(parametros = []) {
  return (req, res, next) => {
    const esquema = Joi.object(
      Object.fromEntries(
        parametros.map(parametro => [
          parametro,
          Joi.string().uuid().required()
        ])
      )
    );

    const { error } = esquema.validate(req.params);

    if (error) {
      return res.status(400).json({
        sucesso: false,
        mensagem: 'Identificador inválido.'
      });
    }

    next();
  };
}
```

### `src/routes/pessoaRotas.js`

```
import { Router } from 'express';
import { PessoaControlador } from '../controllers/pessoaControlador.js';
import { NecessidadeControlador } from '../controllers/necessidadeControlador.js';
import { AtividadeControlador } from '../controllers/atividadeControlador.js';
import { AtendimentoControlador } from '../controllers/atendimentoControlador.js';
import { validarUuid } from '../middlewares/validarUuid.js';

const rotas = Router();

const pessoa = new PessoaControlador();
const necessidade = new NecessidadeControlador();
const atividade = new AtividadeControlador();
const atendimento = new AtendimentoControlador();

rotas.post('/', pessoa.cadastrar);
rotas.get('/', pessoa.listar);

rotas.get('/:id', validarUuid(['id']), pessoa.buscar);
rotas.put('/:id', validarUuid(['id']), pessoa.atualizar);
rotas.patch('/:id', validarUuid(['id']), pessoa.atualizar);
rotas.delete('/:id', validarUuid(['id']), pessoa.desativar);

rotas.post(
  '/:pessoaId/necessidades',
  validarUuid(['pessoaId']),
  necessidade.cadastrar
);

rotas.get(
  '/:pessoaId/necessidades',
  validarUuid(['pessoaId']),
  necessidade.listarPorPessoa
);

rotas.get(
  '/:pessoaId/atividades',
  validarUuid(['pessoaId']),
  atividade.listarPorPessoa
);

rotas.get(
  '/:pessoaId/atendimentos',
  validarUuid(['pessoaId']),
  atendimento.listarPorPessoa
);

rotas.get(
  '/:pessoaId/historico',
  validarUuid(['pessoaId']),
  atendimento.buscarHistoricoCompleto
);

export default rotas;
```

### `src/routes/profissionalRotas.js`

```
import { Router } from 'express';
import { ProfissionalControlador } from '../controllers/profissionalControlador.js';
import { validarUuid } from '../middlewares/validarUuid.js';

const rotas = Router();

const controlador = new ProfissionalControlador();

rotas.post('/', controlador.cadastrar);
rotas.get('/', controlador.listar);

rotas.get('/:id', validarUuid(['id']), controlador.buscar);
rotas.put('/:id', validarUuid(['id']), controlador.atualizar);
rotas.patch('/:id', validarUuid(['id']), controlador.atualizar);
rotas.delete('/:id', validarUuid(['id']), controlador.desativar);

export default rotas;
```

### `src/routes/necessidadeRotas.js`

```
import { Router } from 'express';
import { NecessidadeControlador } from '../controllers/necessidadeControlador.js';
import { validarUuid } from '../middlewares/validarUuid.js';

const rotas = Router();

const controlador = new NecessidadeControlador();

rotas.put('/:id', validarUuid(['id']), controlador.atualizar);
rotas.patch('/:id', validarUuid(['id']), controlador.atualizar);

rotas.get(
  '/:id/historico',
  validarUuid(['id']),
  controlador.buscarHistorico
);

export default rotas;
```

### `src/routes/atividadeRotas.js`

```
import { Router } from 'express';
import { AtividadeControlador } from '../controllers/atividadeControlador.js';
import { AtendimentoControlador } from '../controllers/atendimentoControlador.js';
import { validarUuid } from '../middlewares/validarUuid.js';

const rotas = Router();

const atividade = new AtividadeControlador();
const atendimento = new AtendimentoControlador();

rotas.post('/', atividade.cadastrar);

rotas.get('/:id', validarUuid(['id']), atividade.buscar);
rotas.put('/:id', validarUuid(['id']), atividade.atualizar);
rotas.patch('/:id', validarUuid(['id']), atividade.atualizar);

rotas.post(
  '/:atividadeId/profissionais',
  validarUuid(['atividadeId']),
  atividade.atribuirProfissional
);

rotas.delete(
  '/:atividadeId/profissionais/:profissionalId',
  validarUuid(['atividadeId', 'profissionalId']),
  atividade.removerProfissional
);

export default rotas;
```

### `src/routes/atendimentoRotas.js`

```
import { Router } from 'express';
import { AtendimentoControlador } from '../controllers/atendimentoControlador.js';

const rotas = Router();

const controlador = new AtendimentoControlador();

rotas.post('/', controlador.registrar);

export default rotas;
```

### `src/routes/index.js`

```
import { Router } from 'express';

import pessoaRotas from './pessoaRotas.js';
import profissionalRotas from './profissionalRotas.js';
import necessidadeRotas from './necessidadeRotas.js';
import atividadeRotas from './atividadeRotas.js';
import atendimentoRotas from './atendimentoRotas.js';

const rotas = Router();

rotas.use('/pessoas', pessoaRotas);
rotas.use('/profissionais', profissionalRotas);
rotas.use('/necessidades', necessidadeRotas);
rotas.use('/atividades', atividadeRotas);
rotas.use('/atendimentos', atendimentoRotas);

export default rotas;
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';
import pinoHttp from 'pino-http';

import { ambiente } from './config/ambiente.js';
import rotas from './routes/index.js';

import {
  rotaNaoEncontrada,
  tratamentoErros
} from './middlewares/tratamentoErros.js';

const aplicacao = express();

// Proteções básicas de segurança HTTP.
aplicacao.disable('x-powered-by');
aplicacao.use(helmet());

aplicacao.use(cors({
  origin: ambiente.corsOrigem === '*'
    ? '*'
    : ambiente.corsOrigem.split(',').map(origem => origem.trim()),
  methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
  allowedHeaders: ['Content-Type', 'Authorization']
}));

aplicacao.use(express.json({
  limit: '1mb'
}));

aplicacao.use(express.urlencoded({
  extended: true,
  limit: '1mb'
}));

aplicacao.use(pinoHttp({
  level: ambiente.nivelLog,
  redact: [
    'req.headers.authorization',
    'req.headers.cookie'
  ]
}));

aplicacao.use(rateLimit({
  windowMs: ambiente.limiteRequisicoes.janelaMs,
  limit: ambiente.limiteRequisicoes.maximo,
  standardHeaders: 'draft-8',
  legacyHeaders: false,
  message: {
    sucesso: false,
    mensagem: 'Limite de requisições excedido. Tente novamente mais tarde.'
  }
}));

aplicacao.get('/api/saude', (req, res) => {
  return res.status(200).json({
    sucesso: true,
    mensagem: 'Serviço de cuidados domiciliares disponível.',
    ambiente: ambiente.ambiente,
    data_hora: new Date().toISOString()
  });
});

aplicacao.use('/api', rotas);

aplicacao.use(rotaNaoEncontrada);

aplicacao.use(tratamentoErros);

export default aplicacao;
```

### `src/server.js`

```
import aplicacao from './app.js';
import { ambiente } from './config/ambiente.js';
import { banco } from './config/banco.js';

let servidor;

async function iniciarServidor() {
  try {
    // Verifica a conexão com o banco antes de disponibilizar a API.
    await banco.query('SELECT 1');

    servidor = aplicacao.listen(ambiente.porta, () => {
      console.log(
        `Servidor iniciado na porta ${ambiente.porta}.`
      );
    });
  } catch (erro) {
    console.error('Não foi possível iniciar o servidor:', erro);

    await banco.end();

    process.exit(1);
  }
}

async function encerrarServidor(sinal) {
  console.log(`Recebido ${sinal}. Encerrando servidor...`);

  if (servidor) {
    servidor.close(async () => {
      try {
        await banco.end();

        console.log('Conexões encerradas com sucesso.');

        process.exit(0);
      } catch (erro) {
        console.error('Erro ao encerrar conexões:', erro);
        process.exit(1);
      }
    });
  } else {
    await banco.end();
    process.exit(0);
  }
}

process.on('SIGINT', () => encerrarServidor('SIGINT'));
process.on('SIGTERM', () => encerrarServidor('SIGTERM'));

process.on('unhandledRejection', erro => {
  console.error('Rejeição não tratada:', erro);
});

process.on('uncaughtException', erro => {
  console.error('Exceção não tratada:', erro);

  encerrarServidor('uncaughtException');
});

iniciarServidor();
```