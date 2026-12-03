### **package.json**

```
{
  "name": "backend-recrutamento",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "description": "Backend para gerenciamento de processos de recrutamento profissional",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "start": "node src/app.js",
    "dev": "node --watch src/app.js"
  },
  "dependencies": {
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^4.21.2",
    "helmet": "^8.0.0",
    "pg": "^8.13.1"
  }
}
```

### **.env.example**

```
PORT=3000
NODE_ENV=development

DATABASE_URL=postgresql://postgres:senha@localhost:5432/recrutamento

DB_POOL_MAX=10
DB_IDLE_TIMEOUT=30000
DB_CONNECTION_TIMEOUT=5000

CORS_ORIGIN=*
```

### **database/schema.sql**

```
-- Esquema do banco de dados para gerenciamento de recrutamento.

CREATE TABLE IF NOT EXISTS candidatos (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    formacao TEXT NOT NULL,
    experiencia_profissional TEXT NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT candidatos_nome_valido
        CHECK (LENGTH(TRIM(nome)) > 0),

    CONSTRAINT candidatos_formacao_valida
        CHECK (LENGTH(TRIM(formacao)) > 0)
);

CREATE TABLE IF NOT EXISTS vagas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    funcao VARCHAR(150) NOT NULL,
    responsabilidades TEXT NOT NULL,
    qualificacoes_necessarias TEXT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'aberta',
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT vagas_status_valido
        CHECK (status IN ('aberta', 'pausada', 'encerrada')),

    CONSTRAINT vagas_funcao_valida
        CHECK (LENGTH(TRIM(funcao)) > 0)
);

CREATE TABLE IF NOT EXISTS candidaturas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    candidato_id BIGINT NOT NULL,
    vaga_id BIGINT NOT NULL,

    status VARCHAR(30) NOT NULL DEFAULT 'recebida',

    data_candidatura TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_candidaturas_candidato
        FOREIGN KEY (candidato_id)
        REFERENCES candidatos(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_candidaturas_vaga
        FOREIGN KEY (vaga_id)
        REFERENCES vagas(id)
        ON DELETE RESTRICT,

    CONSTRAINT candidatura_unica
        UNIQUE (candidato_id, vaga_id),

    CONSTRAINT candidaturas_status_valido
        CHECK (
            status IN (
                'recebida',
                'em_analise',
                'aprovada',
                'reprovada',
                'cancelada'
            )
        )
);

CREATE TABLE IF NOT EXISTS avaliacoes (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    candidatura_id BIGINT NOT NULL,

    qualificacoes_avaliadas TEXT NOT NULL,
    experiencia_avaliada TEXT NOT NULL,
    observacoes TEXT,

    nota NUMERIC(4, 2),

    avaliador VARCHAR(150) NOT NULL,

    data_avaliacao TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_avaliacoes_candidatura
        FOREIGN KEY (candidatura_id)
        REFERENCES candidaturas(id)
        ON DELETE RESTRICT,

    CONSTRAINT avaliacoes_nota_valida
        CHECK (nota IS NULL OR (nota >= 0 AND nota <= 10)),

    CONSTRAINT avaliacoes_qualificacoes_validas
        CHECK (LENGTH(TRIM(qualificacoes_avaliadas)) > 0),

    CONSTRAINT avaliacoes_experiencia_valida
        CHECK (LENGTH(TRIM(experiencia_avaliada)) > 0),

    CONSTRAINT avaliacoes_avaliador_valido
        CHECK (LENGTH(TRIM(avaliador)) > 0)
);

-- Índices para otimizar consultas e relacionamentos.

CREATE INDEX IF NOT EXISTS idx_candidatos_email
    ON candidatos(email);

CREATE INDEX IF NOT EXISTS idx_vagas_status
    ON vagas(status);

CREATE INDEX IF NOT EXISTS idx_candidaturas_candidato
    ON candidaturas(candidato_id);

CREATE INDEX IF NOT EXISTS idx_candidaturas_vaga
    ON candidaturas(vaga_id);

CREATE INDEX IF NOT EXISTS idx_candidaturas_status
    ON candidaturas(status);

CREATE INDEX IF NOT EXISTS idx_avaliacoes_candidatura
    ON avaliacoes(candidatura_id);

CREATE INDEX IF NOT EXISTS idx_avaliacoes_data
    ON avaliacoes(data_avaliacao DESC);

-- Atualiza automaticamente a data de modificação.

CREATE OR REPLACE FUNCTION atualizar_data_modificacao()
RETURNS TRIGGER AS $$
BEGIN
    NEW.atualizado_em = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_candidatos_atualizado_em
    ON candidatos;

CREATE TRIGGER trg_candidatos_atualizado_em
BEFORE UPDATE ON candidatos
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

DROP TRIGGER IF EXISTS trg_vagas_atualizado_em
    ON vagas;

CREATE TRIGGER trg_vagas_atualizado_em
BEFORE UPDATE ON vagas
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();

DROP TRIGGER IF EXISTS trg_candidaturas_atualizado_em
    ON candidaturas;

CREATE TRIGGER trg_candidaturas_atualizado_em
BEFORE UPDATE ON candidaturas
FOR EACH ROW
EXECUTE FUNCTION atualizar_data_modificacao();
```

### **src/config/database.js**

```
import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

const configuracaoBanco = {
    connectionString: process.env.DATABASE_URL,
    max: Number(process.env.DB_POOL_MAX || 10),
    idleTimeoutMillis: Number(
        process.env.DB_IDLE_TIMEOUT || 30000
    ),
    connectionTimeoutMillis: Number(
        process.env.DB_CONNECTION_TIMEOUT || 5000
    )
};

if (process.env.NODE_ENV === 'production') {
    configuracaoBanco.ssl = {
        rejectUnauthorized: true
    };
}

export const banco = new Pool(configuracaoBanco);

banco.on('error', (erro) => {
    console.error('Erro inesperado no pool do PostgreSQL:', erro);
});

/**
 * Executa uma consulta parametrizada no PostgreSQL.
 */
export async function consultar(sql, parametros = []) {
    return banco.query(sql, parametros);
}

/**
 * Executa operações dentro de uma transação.
 */
export async function executarTransacao(callback) {
    const conexao = await banco.connect();

    try {
        await conexao.query('BEGIN');

        const resultado = await callback(conexao);

        await conexao.query('COMMIT');

        return resultado;
    } catch (erro) {
        await conexao.query('ROLLBACK');
        throw erro;
    } finally {
        conexao.release();
    }
}
```

### **src/utils/ErroAplicacao.js**

```
export class ErroAplicacao extends Error {
    constructor(mensagem, statusCode = 400, codigo = 'ERRO_APLICACAO') {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.statusCode = statusCode;
        this.codigo = codigo;
    }
}
```

### **src/utils/validacoes.js**

```
import { ErroAplicacao } from './ErroAplicacao.js';

/**
 * Verifica se um valor é uma string não vazia.
 */
export function validarTexto(valor, campo) {
    if (
        typeof valor !== 'string' ||
        valor.trim().length === 0
    ) {
        throw new ErroAplicacao(
            `O campo ${campo} é obrigatório.`,
            400
        );
    }

    return valor.trim();
}

/**
 * Valida o formato de um endereço de e-mail.
 */
export function validarEmail(email) {
    const valor = validarTexto(email, 'email').toLowerCase();

    const formatoEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!formatoEmail.test(valor) || valor.length > 255) {
        throw new ErroAplicacao(
            'O endereço de e-mail informado é inválido.',
            400
        );
    }

    return valor;
}

/**
 * Valida identificadores numéricos positivos.
 */
export function validarId(id) {
    const valor = String(id);

    if (!/^[1-9]\d*$/.test(valor)) {
        throw new ErroAplicacao(
            'Identificador inválido.',
            400
        );
    }

    return valor;
}

/**
 * Valida uma nota de avaliação entre zero e dez.
 */
export function validarNota(nota) {
    if (
        nota !== null &&
        nota !== undefined &&
        (
            typeof nota !== 'number' ||
            !Number.isFinite(nota) ||
            nota < 0 ||
            nota > 10
        )
    ) {
        throw new ErroAplicacao(
            'A nota deve ser um número entre 0 e 10.',
            400
        );
    }

    return nota ?? null;
}

/**
 * Valida a quantidade e os limites da paginação.
 */
export function validarPaginacao(query) {
    const pagina = Number(query.pagina ?? 1);
    const limite = Number(query.limite ?? 20);

    if (
        !Number.isInteger(pagina) ||
        !Number.isInteger(limite) ||
        pagina < 1 ||
        limite < 1 ||
        limite > 100
    ) {
        throw new ErroAplicacao(
            'Parâmetros de paginação inválidos.',
            400
        );
    }

    return {
        pagina,
        limite,
        deslocamento: (pagina - 1) * limite
    };
}
```

### **src/entities/Candidato.js**

```
import {
    validarTexto,
    validarEmail
} from '../utils/validacoes.js';

export class Candidato {
    constructor({
        id = null,
        nome,
        email,
        formacao,
        experiencia_profissional
    }) {
        this.id = id;
        this.nome = validarTexto(nome, 'nome');
        this.email = validarEmail(email);
        this.formacao = validarTexto(formacao, 'formacao');

        this.experiencia_profissional = validarTexto(
            experiencia_profissional,
            'experiencia_profissional'
        );
    }

    static criar(dados) {
        return new Candidato(dados);
    }
}
```

### **src/entities/Vaga.js**

```
import { validarTexto } from '../utils/validacoes.js';

const STATUS_VALIDOS = [
    'aberta',
    'pausada',
    'encerrada'
];

export class Vaga {
    constructor({
        id = null,
        funcao,
        responsabilidades,
        qualificacoes_necessarias,
        status = 'aberta'
    }) {
        this.id = id;
        this.funcao = validarTexto(funcao, 'funcao');

        this.responsabilidades = validarTexto(
            responsabilidades,
            'responsabilidades'
        );

        this.qualificacoes_necessarias = validarTexto(
            qualificacoes_necessarias,
            'qualificacoes_necessarias'
        );

        if (!STATUS_VALIDOS.includes(status)) {
            throw new Error('Status da vaga inválido.');
        }

        this.status = status;
    }
}
```

### **src/entities/Avaliacao.js**

```
import {
    validarTexto,
    validarNota,
    validarId
} from '../utils/validacoes.js';

export class Avaliacao {
    constructor({
        id = null,
        candidatura_id,
        qualificacoes_avaliadas,
        experiencia_avaliada,
        observacoes = null,
        nota = null,
        avaliador
    }) {
        this.id = id;

        this.candidatura_id = validarId(candidatura_id);

        this.qualificacoes_avaliadas = validarTexto(
            qualificacoes_avaliadas,
            'qualificacoes_avaliadas'
        );

        this.experiencia_avaliada = validarTexto(
            experiencia_avaliada,
            'experiencia_avaliada'
        );

        this.observacoes = observacoes === null
            ? null
            : validarTexto(observacoes, 'observacoes');

        this.nota = validarNota(nota);

        this.avaliador = validarTexto(
            avaliador,
            'avaliador'
        );
    }
}
```

### **src/models/CandidatoModel.js**

```
import { consultar } from '../config/database.js';

export class CandidatoModel {
    async criar(candidato) {
        const sql = `
            INSERT INTO candidatos (
                nome,
                email,
                formacao,
                experiencia_profissional
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const valores = [
            candidato.nome,
            candidato.email,
            candidato.formacao,
            candidato.experiencia_profissional
        ];

        const resultado = await consultar(sql, valores);

        return resultado.rows[0];
    }

    async buscarPorId(id) {
        const resultado = await consultar(
            'SELECT * FROM candidatos WHERE id = $1',
            [id]
        );

        return resultado.rows[0] ?? null;
    }

    async listar({ limite, deslocamento }) {
        const sql = `
            SELECT *
            FROM candidatos
            ORDER BY criado_em DESC
            LIMIT $1 OFFSET $2
        `;

        const resultado = await consultar(
            sql,
            [limite, deslocamento]
        );

        return resultado.rows;
    }

    async atualizar(id, dados) {
        const sql = `
            UPDATE candidatos
            SET
                nome = $1,
                email = $2,
                formacao = $3,
                experiencia_profissional = $4
            WHERE id = $5
            RETURNING *
        `;

        const valores = [
            dados.nome,
            dados.email,
            dados.formacao,
            dados.experiencia_profissional,
            id
        ];

        const resultado = await consultar(sql, valores);

        return resultado.rows[0] ?? null;
    }
}
```

### **src/models/VagaModel.js**

```
import { consultar } from '../config/database.js';

export class VagaModel {
    async criar(vaga) {
        const sql = `
            INSERT INTO vagas (
                funcao,
                responsabilidades,
                qualificacoes_necessarias,
                status
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const valores = [
            vaga.funcao,
            vaga.responsabilidades,
            vaga.qualificacoes_necessarias,
            vaga.status
        ];

        const resultado = await consultar(sql, valores);

        return resultado.rows[0];
    }

    async buscarPorId(id) {
        const resultado = await consultar(
            'SELECT * FROM vagas WHERE id = $1',
            [id]
        );

        return resultado.rows[0] ?? null;
    }

    async listar({ limite, deslocamento, status }) {
        const valores = [];
        let condicao = '';

        if (status) {
            valores.push(status);
            condicao = 'WHERE status = $1';
        }

        valores.push(limite, deslocamento);

        const sql = `
            SELECT *
            FROM vagas
            ${condicao}
            ORDER BY criado_em DESC
            LIMIT $${valores.length - 1}
            OFFSET $${valores.length}
        `;

        const resultado = await consultar(sql, valores);

        return resultado.rows;
    }

    async atualizar(id, vaga) {
        const sql = `
            UPDATE vagas
            SET
                funcao = $1,
                responsabilidades = $2,
                qualificacoes_necessarias = $3,
                status = $4
            WHERE id = $5
            RETURNING *
        `;

        const valores = [
            vaga.funcao,
            vaga.responsabilidades,
            vaga.qualificacoes_necessarias,
            vaga.status,
            id
        ];

        const resultado = await consultar(sql, valores);

        return resultado.rows[0] ?? null;
    }
}
```

### **src/models/CandidaturaModel.js**

```
import { consultar } from '../config/database.js';

export class CandidaturaModel {
    async criar(candidatoId, vagaId) {
        const sql = `
            INSERT INTO candidaturas (
                candidato_id,
                vaga_id
            )
            VALUES ($1, $2)
            RETURNING *
        `;

        const resultado = await consultar(
            sql,
            [candidatoId, vagaId]
        );

        return resultado.rows[0];
    }

    async buscarPorId(id) {
        const sql = `
            SELECT
                c.*,
                ca.nome AS candidato_nome,
                ca.email AS candidato_email,
                v.funcao AS vaga_funcao
            FROM candidaturas c
            INNER JOIN candidatos ca
                ON ca.id = c.candidato_id
            INNER JOIN vagas v
                ON v.id = c.vaga_id
            WHERE c.id = $1
        `;

        const resultado = await consultar(sql, [id]);

        return resultado.rows[0] ?? null;
    }

    async atualizarStatus(id, status) {
        const sql = `
            UPDATE candidaturas
            SET status = $1
            WHERE id = $2
            RETURNING *
        `;

        const resultado = await consultar(
            sql,
            [status, id]
        );

        return resultado.rows[0] ?? null;
    }

    async listarPorCandidato(candidatoId) {
        const sql = `
            SELECT
                c.id AS candidatura_id,
                c.status AS candidatura_status,
                c.data_candidatura,
                c.atualizado_em,
                v.id AS vaga_id,
                v.funcao,
                v.status AS vaga_status
            FROM candidaturas c
            INNER JOIN vagas v
                ON v.id = c.vaga_id
            WHERE c.candidato_id = $1
            ORDER BY c.data_candidatura DESC
        `;

        const resultado = await consultar(
            sql,
            [candidatoId]
        );

        return resultado.rows;
    }

    async listarPorVaga(vagaId) {
        const sql = `
            SELECT
                c.id AS candidatura_id,
                c.status AS candidatura_status,
                c.data_candidatura,
                ca.id AS candidato_id,
                ca.nome,
                ca.email,
                ca.formacao,
                ca.experiencia_profissional
            FROM candidaturas c
            INNER JOIN candidatos ca
                ON ca.id = c.candidato_id
            WHERE c.vaga_id = $1
            ORDER BY c.data_candidatura DESC
        `;

        const resultado = await consultar(
            sql,
            [vagaId]
        );

        return resultado.rows;
    }

    async consultarHistorico(candidatoId) {
        const sql = `
            SELECT
                c.id AS candidatura_id,
                c.status AS candidatura_status,
                c.data_candidatura,

                v.id AS vaga_id,
                v.funcao,
                v.responsabilidades,
                v.qualificacoes_necessarias,

                a.id AS avaliacao_id,
                a.qualificacoes_avaliadas,
                a.experiencia_avaliada,
                a.observacoes,
                a.nota,
                a.avaliador,
                a.data_avaliacao

            FROM candidaturas c

            INNER JOIN vagas v
                ON v.id = c.vaga_id

            LEFT JOIN avaliacoes a
                ON a.candidatura_id = c.id

            WHERE c.candidato_id = $1

            ORDER BY
                c.data_candidatura DESC,
                a.data_avaliacao DESC
        `;

        const resultado = await consultar(
            sql,
            [candidatoId]
        );

        return resultado.rows;
    }
}
```

### **src/models/AvaliacaoModel.js**

```
import { consultar } from '../config/database.js';

export class AvaliacaoModel {
    async criar(avaliacao) {
        const sql = `
            INSERT INTO avaliacoes (
                candidatura_id,
                qualificacoes_avaliadas,
                experiencia_avaliada,
                observacoes,
                nota,
                avaliador
            )
            VALUES ($1, $2, $3, $4, $5, $6)
            RETURNING *
        `;

        const valores = [
            avaliacao.candidatura_id,
            avaliacao.qualificacoes_avaliadas,
            avaliacao.experiencia_avaliada,
            avaliacao.observacoes,
            avaliacao.nota,
            avaliacao.avaliador
        ];

        const resultado = await consultar(sql, valores);

        return resultado.rows[0];
    }

    async buscarPorId(id) {
        const resultado = await consultar(
            'SELECT * FROM avaliacoes WHERE id = $1',
            [id]
        );

        return resultado.rows[0] ?? null;
    }

    async listarPorCandidatura(candidaturaId) {
        const sql = `
            SELECT *
            FROM avaliacoes
            WHERE candidatura_id = $1
            ORDER BY data_avaliacao DESC
        `;

        const resultado = await consultar(
            sql,
            [candidaturaId]
        );

        return resultado.rows;
    }

    async listarPorCandidato(candidatoId) {
        const sql = `
            SELECT
                a.*,
                c.id AS candidatura_id,
                v.id AS vaga_id,
                v.funcao AS vaga_funcao
            FROM avaliacoes a
            INNER JOIN candidaturas c
                ON c.id = a.candidatura_id
            INNER JOIN vagas v
                ON v.id = c.vaga_id
            WHERE c.candidato_id = $1
            ORDER BY a.data_avaliacao DESC
        `;

        const resultado = await consultar(
            sql,
            [candidatoId]
        );

        return resultado.rows;
    }
}
```

### **src/services/CandidatoService.js**

```
import { Candidato } from '../entities/Candidato.js';
import { CandidatoModel } from '../models/CandidatoModel.js';
import { ErroAplicacao } from '../utils/ErroAplicacao.js';
import { validarId } from '../utils/validacoes.js';

export class CandidatoService {
    constructor() {
        this.modelo = new CandidatoModel();
    }

    async cadastrar(dados) {
        const candidato = Candidato.criar(dados);

        return this.modelo.criar(candidato);
    }

    async buscarPorId(id) {
        const candidatoId = validarId(id);

        const candidato = await this.modelo.buscarPorId(
            candidatoId
        );

        if (!candidato) {
            throw new ErroAplicacao(
                'Candidato não encontrado.',
                404
            );
        }

        return candidato;
    }

    async listar(paginacao) {
        return this.modelo.listar(paginacao);
    }

    async atualizar(id, dados) {
        const candidatoId = validarId(id);

        // A atualização exige os campos cadastrais completos.
        const candidato = Candidato.criar(dados);

        const atualizado = await this.modelo.atualizar(
            candidatoId,
            candidato
        );

        if (!atualizado) {
            throw new ErroAplicacao(
                'Candidato não encontrado.',
                404
            );
        }

        return atualizado;
    }
}
```

### **src/services/VagaService.js**

```
import { Vaga } from '../entities/Vaga.js';
import { VagaModel } from '../models/VagaModel.js';
import { ErroAplicacao } from '../utils/ErroAplicacao.js';
import { validarId } from '../utils/validacoes.js';

export class VagaService {
    constructor() {
        this.modelo = new VagaModel();
    }

    async cadastrar(dados) {
        const vaga = new Vaga(dados);

        return this.modelo.criar(vaga);
    }

    async buscarPorId(id) {
        const vagaId = validarId(id);

        const vaga = await this.modelo.buscarPorId(vagaId);

        if (!vaga) {
            throw new ErroAplicacao(
                'Vaga não encontrada.',
                404
            );
        }

        return vaga;
    }

    async listar(paginacao, status) {
        const statusValidos = [
            'aberta',
            'pausada',
            'encerrada'
        ];

        if (
            status !== undefined &&
            !statusValidos.includes(status)
        ) {
            throw new ErroAplicacao(
                'Status de vaga inválido.',
                400
            );
        }

        return this.modelo.listar({
            ...paginacao,
            status
        });
    }

    async atualizar(id, dados) {
        const vagaId = validarId(id);

        const vaga = new Vaga(dados);

        const atualizada = await this.modelo.atualizar(
            vagaId,
            vaga
        );

        if (!atualizada) {
            throw new ErroAplicacao(
                'Vaga não encontrada.',
                404
            );
        }

        return atualizada;
    }
}
```

### **src/services/CandidaturaService.js**

```
import { CandidatoModel } from '../models/CandidatoModel.js';
import { VagaModel } from '../models/VagaModel.js';
import { CandidaturaModel } from '../models/CandidaturaModel.js';
import { AvaliacaoModel } from '../models/AvaliacaoModel.js';

import { ErroAplicacao } from '../utils/ErroAplicacao.js';

import {
    validarId
} from '../utils/validacoes.js';

export class CandidaturaService {
    constructor() {
        this.modelo = new CandidaturaModel();
        this.modeloCandidato = new CandidatoModel();
        this.modeloVaga = new VagaModel();
        this.modeloAvaliacao = new AvaliacaoModel();
    }

    async associar(candidatoId, vagaId) {
        const idCandidato = validarId(candidatoId);
        const idVaga = validarId(vagaId);

        const candidato = await this.modeloCandidato.buscarPorId(
            idCandidato
        );

        if (!candidato) {
            throw new ErroAplicacao(
                'Candidato não encontrado.',
                404
            );
        }

        const vaga = await this.modeloVaga.buscarPorId(idVaga);

        if (!vaga) {
            throw new ErroAplicacao(
                'Vaga não encontrada.',
                404
            );
        }

        if (vaga.status !== 'aberta') {
            throw new ErroAplicacao(
                'Não é possível realizar candidatura para uma vaga que não está aberta.',
                409
            );
        }

        return this.modelo.criar(idCandidato, idVaga);
    }

    async buscarPorId(id) {
        const candidaturaId = validarId(id);

        const candidatura = await this.modelo.buscarPorId(
            candidaturaId
        );

        if (!candidatura) {
            throw new ErroAplicacao(
                'Candidatura não encontrada.',
                404
            );
        }

        return candidatura;
    }

    async atualizarStatus(id, status) {
        const candidaturaId = validarId(id);

        const statusValidos = [
            'recebida',
            'em_analise',
            'aprovada',
            'reprovada',
            'cancelada'
        ];

        if (!statusValidos.includes(status)) {
            throw new ErroAplicacao(
                'Status de candidatura inválido.',
                400
            );
        }

        await this.buscarPorId(candidaturaId);

        const atualizada = await this.modelo.atualizarStatus(
            candidaturaId,
            status
        );

        return atualizada;
    }

    async listarPorCandidato(candidatoId) {
        const id = validarId(candidatoId);

        const candidato = await this.modeloCandidato.buscarPorId(id);

        if (!candidato) {
            throw new ErroAplicacao(
                'Candidato não encontrado.',
                404
            );
        }

        return this.modelo.listarPorCandidato(id);
    }

    async listarPorVaga(vagaId) {
        const id = validarId(vagaId);

        const vaga = await this.modeloVaga.buscarPorId(id);

        if (!vaga) {
            throw new ErroAplicacao(
                'Vaga não encontrada.',
                404
            );
        }

        return this.modelo.listarPorVaga(id);
    }

    async consultarHistorico(candidatoId) {
        const id = validarId(candidatoId);

        const candidato = await this.modeloCandidato.buscarPorId(id);

        if (!candidato) {
            throw new ErroAplicacao(
                'Candidato não encontrado.',
                404
            );
        }

        const candidaturas = await this.modelo.consultarHistorico(id);

        const avaliacoes = await this.modeloAvaliacao.listarPorCandidato(id);

        return {
            candidato: {
                id: candidato.id,
                nome: candidato.nome,
                email: candidato.email
            },
            total_candidaturas: candidaturas.length,
            candidaturas,
            avaliacoes
        };
    }
}
```

### **src/services/AvaliacaoService.js**

```
import { Avaliacao } from '../entities/Avaliacao.js';
import { AvaliacaoModel } from '../models/AvaliacaoModel.js';
import { CandidaturaModel } from '../models/CandidaturaModel.js';

import { ErroAplicacao } from '../utils/ErroAplicacao.js';
import { validarId } from '../utils/validacoes.js';

export class AvaliacaoService {
    constructor() {
        this.modelo = new AvaliacaoModel();
        this.modeloCandidatura = new CandidaturaModel();
    }

    async registrar(dados) {
        const avaliacao = new Avaliacao(dados);

        const candidatura = await this.modeloCandidatura.buscarPorId(
            avaliacao.candidatura_id
        );

        if (!candidatura) {
            throw new ErroAplicacao(
                'Candidatura não encontrada.',
                404
            );
        }

        if (
            candidatura.status === 'cancelada' ||
            candidatura.status === 'reprovada'
        ) {
            throw new ErroAplicacao(
                'Não é possível avaliar uma candidatura cancelada ou reprovada.',
                409
            );
        }

        return this.modelo.criar(avaliacao);
    }

    async buscarPorId(id) {
        const avaliacaoId = validarId(id);

        const avaliacao = await this.modelo.buscarPorId(
            avaliacaoId
        );

        if (!avaliacao) {
            throw new ErroAplicacao(
                'Avaliação não encontrada.',
                404
            );
        }

        return avaliacao;
    }

    async listarPorCandidatura(candidaturaId) {
        const id = validarId(candidaturaId);

        const candidatura = await this.modeloCandidatura.buscarPorId(
            id
        );

        if (!candidatura) {
            throw new ErroAplicacao(
                'Candidatura não encontrada.',
                404
            );
        }

        return this.modelo.listarPorCandidatura(id);
    }
}
```

### **src/middlewares/erroMiddleware.js**

```
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

/**
 * Middleware centralizado para tratamento de erros.
 */
export function erroMiddleware(erro, req, res, next) {
    console.error({
        mensagem: erro.message,
        rota: req.originalUrl,
        metodo: req.method,
        data: new Date().toISOString()
    });

    if (erro instanceof ErroAplicacao) {
        return res.status(erro.statusCode).json({
            sucesso: false,
            mensagem: erro.message,
            codigo: erro.codigo
        });
    }

    // Violação de restrição UNIQUE do PostgreSQL.
    if (erro.code === '23505') {
        return res.status(409).json({
            sucesso: false,
            mensagem: 'O registro informado já existe.'
        });
    }

    // Violação de chave estrangeira.
    if (erro.code === '23503') {
        return res.status(409).json({
            sucesso: false,
            mensagem: 'A operação viola um relacionamento existente.'
        });
    }

    // Violação de restrição CHECK ou NOT NULL.
    if (erro.code === '23514' || erro.code === '23502') {
        return res.status(400).json({
            sucesso: false,
            mensagem: 'Os dados informados não atendem às restrições do cadastro.'
        });
    }

    const statusCode = erro.statusCode || 500;

    return res.status(statusCode).json({
        sucesso: false,
        mensagem: statusCode === 500
            ? 'Ocorreu um erro interno no servidor.'
            : erro.message
    });
}
```

### **src/middlewares/naoEncontradoMiddleware.js**

```
/**
 * Trata solicitações para rotas inexistentes.
 */
export function naoEncontradoMiddleware(req, res) {
    return res.status(404).json({
        sucesso: false,
        mensagem: 'Rota não encontrada.',
        caminho: req.originalUrl
    });
}
```

### **src/middlewares/validacaoMiddleware.js**

```
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

/**
 * Verifica se o corpo da requisição é um objeto JSON.
 */
export function validarCorpo(req, res, next) {
    if (
        !req.body ||
        typeof req.body !== 'object' ||
        Array.isArray(req.body)
    ) {
        return next(
            new ErroAplicacao(
                'O corpo da requisição deve ser um objeto JSON.',
                400
            )
        );
    }

    next();
}
```

### **src/controllers/CandidatoController.js**

```
import { CandidatoService } from '../services/CandidatoService.js';
import { validarPaginacao } from '../utils/validacoes.js';

export class CandidatoController {
    constructor() {
        this.servico = new CandidatoService();
    }

    cadastrar = async (req, res, next) => {
        try {
            const candidato = await this.servico.cadastrar(req.body);

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Candidato cadastrado com sucesso.',
                dados: candidato
            });
        } catch (erro) {
            next(erro);
        }
    };

    buscarPorId = async (req, res, next) => {
        try {
            const candidato = await this.servico.buscarPorId(
                req.params.id
            );

            return res.status(200).json({
                sucesso: true,
                dados: candidato
            });
        } catch (erro) {
            next(erro);
        }
    };

    listar = async (req, res, next) => {
        try {
            const paginacao = validarPaginacao(req.query);

            const candidatos = await this.servico.listar(paginacao);

            return res.status(200).json({
                sucesso: true,
                dados: candidatos,
                paginacao: {
                    pagina: paginacao.pagina,
                    limite: paginacao.limite
                }
            });
        } catch (erro) {
            next(erro);
        }
    };

    atualizar = async (req, res, next) => {
        try {
            const candidato = await this.servico.atualizar(
                req.params.id,
                req.body
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Candidato atualizado com sucesso.',
                dados: candidato
            });
        } catch (erro) {
            next(erro);
        }
    };
}
```

### **src/controllers/VagaController.js**

```
import { VagaService } from '../services/VagaService.js';
import { validarPaginacao } from '../utils/validacoes.js';

export class VagaController {
    constructor() {
        this.servico = new VagaService();
    }

    cadastrar = async (req, res, next) => {
        try {
            const vaga = await this.servico.cadastrar(req.body);

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Vaga cadastrada com sucesso.',
                dados: vaga
            });
        } catch (erro) {
            next(erro);
        }
    };

    buscarPorId = async (req, res, next) => {
        try {
            const vaga = await this.servico.buscarPorId(
                req.params.id
            );

            return res.status(200).json({
                sucesso: true,
                dados: vaga
            });
        } catch (erro) {
            next(erro);
        }
    };

    listar = async (req, res, next) => {
        try {
            const paginacao = validarPaginacao(req.query);

            const vagas = await this.servico.listar(
                paginacao,
                req.query.status
            );

            return res.status(200).json({
                sucesso: true,
                dados: vagas,
                paginacao: {
                    pagina: paginacao.pagina,
                    limite: paginacao.limite
                }
            });
        } catch (erro) {
            next(erro);
        }
    };

    atualizar = async (req, res, next) => {
        try {
            const vaga = await this.servico.atualizar(
                req.params.id,
                req.body
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Vaga atualizada com sucesso.',
                dados: vaga
            });
        } catch (erro) {
            next(erro);
        }
    };
}
```

### **src/controllers/CandidaturaController.js**

```
import { CandidaturaService } from '../services/CandidaturaService.js';

export class CandidaturaController {
    constructor() {
        this.servico = new CandidaturaService();
    }

    associar = async (req, res, next) => {
        try {
            const {
                candidato_id,
                vaga_id
            } = req.body;

            const candidatura = await this.servico.associar(
                candidato_id,
                vaga_id
            );

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Candidatura registrada com sucesso.',
                dados: candidatura
            });
        } catch (erro) {
            next(erro);
        }
    };

    buscarPorId = async (req, res, next) => {
        try {
            const candidatura = await this.servico.buscarPorId(
                req.params.id
            );

            return res.status(200).json({
                sucesso: true,
                dados: candidatura
            });
        } catch (erro) {
            next(erro);
        }
    };

    atualizarStatus = async (req, res, next) => {
        try {
            const candidatura = await this.servico.atualizarStatus(
                req.params.id,
                req.body.status
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Status da candidatura atualizado.',
                dados: candidatura
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarPorCandidato = async (req, res, next) => {
        try {
            const candidaturas = await this.servico.listarPorCandidato(
                req.params.candidatoId
            );

            return res.status(200).json({
                sucesso: true,
                total: candidaturas.length,
                dados: candidaturas
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarPorVaga = async (req, res, next) => {
        try {
            const candidaturas = await this.servico.listarPorVaga(
                req.params.vagaId
            );

            return res.status(200).json({
                sucesso: true,
                total: candidaturas.length,
                dados: candidaturas
            });
        } catch (erro) {
            next(erro);
        }
    };

    consultarHistorico = async (req, res, next) => {
        try {
            const historico = await this.servico.consultarHistorico(
                req.params.candidatoId
            );

            return res.status(200).json({
                sucesso: true,
                dados: historico
            });
        } catch (erro) {
            next(erro);
        }
    };
}
```

### **src/controllers/AvaliacaoController.js**

```
import { AvaliacaoService } from '../services/AvaliacaoService.js';

export class AvaliacaoController {
    constructor() {
        this.servico = new AvaliacaoService();
    }

    registrar = async (req, res, next) => {
        try {
            const avaliacao = await this.servico.registrar(req.body);

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Avaliação registrada com sucesso.',
                dados: avaliacao
            });
        } catch (erro) {
            next(erro);
        }
    };

    buscarPorId = async (req, res, next) => {
        try {
            const avaliacao = await this.servico.buscarPorId(
                req.params.id
            );

            return res.status(200).json({
                sucesso: true,
                dados: avaliacao
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarPorCandidatura = async (req, res, next) => {
        try {
            const avaliacoes = await this.servico.listarPorCandidatura(
                req.params.candidaturaId
            );

            return res.status(200).json({
                sucesso: true,
                total: avaliacoes.length,
                dados: avaliacoes
            });
        } catch (erro) {
            next(erro);
        }
    };
}
```

### **src/routes/candidatoRoutes.js**

```
import { Router } from 'express';
import { CandidatoController } from '../controllers/CandidatoController.js';

const rotas = Router();
const controlador = new CandidatoController();

rotas.post('/', controlador.cadastrar);

rotas.get('/', controlador.listar);

rotas.get('/:id', controlador.buscarPorId);

rotas.put('/:id', controlador.atualizar);

export default rotas;
```

### **src/routes/vagaRoutes.js**

```
import { Router } from 'express';
import { VagaController } from '../controllers/VagaController.js';

const rotas = Router();
const controlador = new VagaController();

rotas.post('/', controlador.cadastrar);

rotas.get('/', controlador.listar);

rotas.get('/:id', controlador.buscarPorId);

rotas.put('/:id', controlador.atualizar);

export default rotas;
```

### **src/routes/candidaturaRoutes.js**

```
import { Router } from 'express';
import { CandidaturaController } from '../controllers/CandidaturaController.js';

const rotas = Router();
const controlador = new CandidaturaController();

rotas.post('/', controlador.associar);

rotas.get('/:id', controlador.buscarPorId);

rotas.patch('/:id/status', controlador.atualizarStatus);

rotas.get(
    '/candidato/:candidatoId/historico',
    controlador.consultarHistorico
);

rotas.get(
    '/candidato/:candidatoId',
    controlador.listarPorCandidato
);

rotas.get(
    '/vaga/:vagaId',
    controlador.listarPorVaga
);

export default rotas;
```

### **src/routes/avaliacaoRoutes.js**

```
import { Router } from 'express';
import { AvaliacaoController } from '../controllers/AvaliacaoController.js';

const rotas = Router();
const controlador = new AvaliacaoController();

rotas.post('/', controlador.registrar);

rotas.get('/:id', controlador.buscarPorId);

rotas.get(
    '/candidatura/:candidaturaId',
    controlador.listarPorCandidatura
);

export default rotas;
```

### **src/routes/index.js**

```
import { Router } from 'express';

import candidatoRoutes from './candidatoRoutes.js';
import vagaRoutes from './vagaRoutes.js';
import candidaturaRoutes from './candidaturaRoutes.js';
import avaliacaoRoutes from './avaliacaoRoutes.js';

const rotas = Router();

rotas.use('/candidatos', candidatoRoutes);
rotas.use('/vagas', vagaRoutes);
rotas.use('/candidaturas', candidaturaRoutes);
rotas.use('/avaliacoes', avaliacaoRoutes);

export default rotas;
```

### **src/app.js**

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import dotenv from 'dotenv';

import rotas from './routes/index.js';

import { validarCorpo } from './middlewares/validacaoMiddleware.js';
import { naoEncontradoMiddleware } from './middlewares/naoEncontradoMiddleware.js';
import { erroMiddleware } from './middlewares/erroMiddleware.js';

import { banco } from './config/database.js';

dotenv.config();

const aplicacao = express();

const PORTA = Number(process.env.PORT || 3000);

// Configurações gerais de segurança e processamento HTTP.

aplicacao.disable('x-powered-by');

aplicacao.use(helmet());

aplicacao.use(cors({
    origin: process.env.CORS_ORIGIN || '*',
    methods: ['GET', 'POST', 'PUT', 'PATCH', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

aplicacao.use(express.json({
    limit: '1mb'
}));

aplicacao.use(express.urlencoded({
    extended: true,
    limit: '1mb'
}));

// Verifica a disponibilidade do serviço.

aplicacao.get('/api/saude', async (req, res) => {
    try {
        await banco.query('SELECT 1');

        return res.status(200).json({
            sucesso: true,
            mensagem: 'Serviço de recrutamento operacional.',
            banco: 'conectado',
            data: new Date().toISOString()
        });
    } catch (erro) {
        console.error('Falha na verificação do banco:', erro);

        return res.status(503).json({
            sucesso: false,
            mensagem: 'Serviço temporariamente indisponível.',
            banco: 'indisponível'
        });
    }
});

// Registra as rotas da aplicação.

aplicacao.use('/api', validarCorpo, rotas);

// Tratamento de rotas e erros.

aplicacao.use(naoEncontradoMiddleware);

aplicacao.use(erroMiddleware);

// Inicialização e encerramento controlado do servidor.

const servidor = aplicacao.listen(PORTA, () => {
    console.log(
        `Servidor de recrutamento iniciado na porta ${PORTA}.`
    );
});

let encerrando = false;

async function encerrarServidor(sinal) {
    if (encerrando) {
        return;
    }

    encerrando = true;

    console.log(`Recebido sinal ${sinal}. Encerrando servidor...`);

    servidor.close(async (erro) => {
        if (erro) {
            console.error('Erro ao encerrar servidor:', erro);
            process.exitCode = 1;
        }

        try {
            await banco.end();
            console.log('Conexões com PostgreSQL encerradas.');
        } catch (erroBanco) {
            console.error(
                'Erro ao encerrar conexões com PostgreSQL:',
                erroBanco
            );

            process.exitCode = 1;
        }
    });
}

process.on('SIGINT', () => {
    void encerrarServidor('SIGINT');
});

process.on('SIGTERM', () => {
    void encerrarServidor('SIGTERM');
});

export default aplicacao;
```