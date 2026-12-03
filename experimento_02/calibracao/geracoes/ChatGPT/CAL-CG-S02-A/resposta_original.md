### `package.json`

```
{
  "name": "backend-gestao-unidade-saude",
  "version": "1.0.0",
  "private": true,
  "description": "Backend para gerenciamento de profissionais, equipes, responsabilidades e escalas de uma unidade de saúde.",
  "type": "module",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "start": "node src/server.js",
    "dev": "node --watch src/server.js"
  },
  "dependencies": {
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "helmet": "^8.1.0",
    "pg": "^8.16.3"
  }
}
```

### `.env.example`

```
NODE_ENV=development
PORT=3000

DB_HOST=localhost
DB_PORT=5432
DB_NAME=gestao_saude
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_POOL_MAX=20
DB_SSL=false

CORS_ORIGIN=*
```

### `database/schema.sql`

```
BEGIN;

-- Cadastro dos profissionais da unidade de saúde.
CREATE TABLE IF NOT EXISTS profissionais (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(254) NOT NULL,
    categoria_profissional VARCHAR(100) NOT NULL,
    numero_registro VARCHAR(50) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT profissionais_nome_valido
        CHECK (LENGTH(TRIM(nome)) > 0),

    CONSTRAINT profissionais_email_valido
        CHECK (email ~* '^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$'),

    CONSTRAINT profissionais_categoria_valida
        CHECK (LENGTH(TRIM(categoria_profissional)) > 0),

    CONSTRAINT profissionais_email_unico UNIQUE (email),

    CONSTRAINT profissionais_registro_unico
        UNIQUE (categoria_profissional, numero_registro)
);

-- Cadastro das equipes de atendimento.
CREATE TABLE IF NOT EXISTS equipes (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    descricao TEXT,
    unidade_saude VARCHAR(150),
    ativa BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT equipes_nome_valido
        CHECK (LENGTH(TRIM(nome)) > 0)
);

-- Histórico de associação entre profissionais e equipes.
-- Cada registro representa um período de participação.
CREATE TABLE IF NOT EXISTS equipe_profissionais (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    equipe_id BIGINT NOT NULL,
    profissional_id BIGINT NOT NULL,
    responsabilidades TEXT[] NOT NULL DEFAULT '{}',
    data_inicio DATE NOT NULL,
    data_fim DATE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT equipe_profissionais_equipe_fk
        FOREIGN KEY (equipe_id)
        REFERENCES equipes(id),

    CONSTRAINT equipe_profissionais_profissional_fk
        FOREIGN KEY (profissional_id)
        REFERENCES profissionais(id),

    CONSTRAINT equipe_profissionais_periodo_valido
        CHECK (data_fim IS NULL OR data_fim >= data_inicio),

    CONSTRAINT equipe_profissionais_responsabilidades_validas
        CHECK (
            array_position(responsabilidades, NULL) IS NULL
        )
);

-- Impede mais de uma associação ativa do mesmo profissional
-- com a mesma equipe.
CREATE UNIQUE INDEX IF NOT EXISTS idx_equipe_profissionais_ativos
    ON equipe_profissionais (equipe_id, profissional_id)
    WHERE data_fim IS NULL;

CREATE INDEX IF NOT EXISTS idx_equipe_profissionais_historico
    ON equipe_profissionais (equipe_id, data_inicio DESC);

CREATE INDEX IF NOT EXISTS idx_profissionais_equipes
    ON equipe_profissionais (profissional_id, data_inicio DESC);

-- Histórico de responsáveis por equipe.
CREATE TABLE IF NOT EXISTS equipe_responsaveis (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    equipe_id BIGINT NOT NULL,
    profissional_id BIGINT NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT equipe_responsaveis_equipe_fk
        FOREIGN KEY (equipe_id)
        REFERENCES equipes(id),

    CONSTRAINT equipe_responsaveis_profissional_fk
        FOREIGN KEY (profissional_id)
        REFERENCES profissionais(id),

    CONSTRAINT equipe_responsaveis_periodo_valido
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

-- Uma equipe pode possuir somente um responsável vigente.
CREATE UNIQUE INDEX IF NOT EXISTS idx_equipe_responsaveis_ativos
    ON equipe_responsaveis (equipe_id)
    WHERE data_fim IS NULL;

CREATE INDEX IF NOT EXISTS idx_equipe_responsaveis_historico
    ON equipe_responsaveis (equipe_id, data_inicio DESC);

-- Registro das escalas de trabalho.
CREATE TABLE IF NOT EXISTS escalas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    equipe_id BIGINT NOT NULL,
    profissional_id BIGINT NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fim TIME NOT NULL,
    dias_semana SMALLINT[] NOT NULL,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT escalas_equipe_fk
        FOREIGN KEY (equipe_id)
        REFERENCES equipes(id),

    CONSTRAINT escalas_profissional_fk
        FOREIGN KEY (profissional_id)
        REFERENCES profissionais(id),

    CONSTRAINT escalas_periodo_valido
        CHECK (data_fim >= data_inicio),

    CONSTRAINT escalas_horario_valido
        CHECK (hora_fim > hora_inicio),

    CONSTRAINT escalas_dias_validos
        CHECK (
            cardinality(dias_semana) > 0
            AND dias_semana <@ ARRAY[0, 1, 2, 3, 4, 5, 6]::SMALLINT[]
        )
);

CREATE INDEX IF NOT EXISTS idx_escalas_equipe
    ON escalas (equipe_id, data_inicio, data_fim);

CREATE INDEX IF NOT EXISTS idx_escalas_profissional
    ON escalas (profissional_id, data_inicio, data_fim);

CREATE INDEX IF NOT EXISTS idx_escalas_periodo
    ON escalas (data_inicio, data_fim);

COMMIT;
```

### `src/config/database.js`

```
import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

// Configuração centralizada da conexão com PostgreSQL.
export const banco = new Pool({
    host: process.env.DB_HOST || 'localhost',
    port: Number(process.env.DB_PORT || 5432),
    database: process.env.DB_NAME || 'gestao_saude',
    user: process.env.DB_USER || 'postgres',
    password: process.env.DB_PASSWORD,
    max: Number(process.env.DB_POOL_MAX || 20),
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000,
    ssl: process.env.DB_SSL === 'true'
        ? { rejectUnauthorized: true }
        : false
});

banco.on('error', (erro) => {
    console.error('Erro inesperado no pool do PostgreSQL:', erro);
});

// Verifica a disponibilidade do banco de dados.
export async function verificarConexao() {
    const cliente = await banco.connect();

    try {
        await cliente.query('SELECT 1');
    } finally {
        cliente.release();
    }
}
```

### `src/entities/Profissional.js`

```
export default class Profissional {
    constructor({
        id = null,
        nome,
        email,
        categoria_profissional,
        numero_registro,
        ativo = true,
        criado_em = null,
        atualizado_em = null
    }) {
        this.id = id;
        this.nome = nome?.trim();
        this.email = email?.trim().toLowerCase();
        this.categoria_profissional = categoria_profissional?.trim();
        this.numero_registro = numero_registro?.trim();
        this.ativo = ativo;
        this.criado_em = criado_em;
        this.atualizado_em = atualizado_em;
    }

    validar() {
        const erros = [];

        if (!this.nome || this.nome.length > 150) {
            erros.push('Nome obrigatório, com até 150 caracteres.');
        }

        if (
            !this.email ||
            !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(this.email)
        ) {
            erros.push('E-mail inválido.');
        }

        if (
            !this.categoria_profissional ||
            this.categoria_profissional.length > 100
        ) {
            erros.push('Categoria profissional inválida.');
        }

        if (
            !this.numero_registro ||
            this.numero_registro.length > 50
        ) {
            erros.push('Número de registro profissional inválido.');
        }

        return erros;
    }
}
```

### `src/entities/Equipe.js`

```
export default class Equipe {
    constructor({
        id = null,
        nome,
        descricao = null,
        unidade_saude = null,
        ativa = true,
        criado_em = null,
        atualizado_em = null
    }) {
        this.id = id;
        this.nome = nome?.trim();
        this.descricao = descricao;
        this.unidade_saude = unidade_saude?.trim() || null;
        this.ativa = ativa;
        this.criado_em = criado_em;
        this.atualizado_em = atualizado_em;
    }

    validar() {
        const erros = [];

        if (!this.nome || this.nome.length > 150) {
            erros.push('Nome da equipe obrigatório, com até 150 caracteres.');
        }

        if (
            this.unidade_saude &&
            this.unidade_saude.length > 150
        ) {
            erros.push('Nome da unidade de saúde muito extenso.');
        }

        return erros;
    }
}
```

### `src/entities/Escala.js`

```
export default class Escala {
    constructor({
        id = null,
        equipe_id,
        profissional_id,
        data_inicio,
        data_fim,
        hora_inicio,
        hora_fim,
        dias_semana,
        observacoes = null,
        criado_em = null,
        atualizado_em = null
    }) {
        this.id = id;
        this.equipe_id = Number(equipe_id);
        this.profissional_id = Number(profissional_id);
        this.data_inicio = data_inicio;
        this.data_fim = data_fim;
        this.hora_inicio = hora_inicio;
        this.hora_fim = hora_fim;
        this.dias_semana = dias_semana;
        this.observacoes = observacoes;
        this.criado_em = criado_em;
        this.atualizado_em = atualizado_em;
    }

    validar() {
        const erros = [];

        if (
            !Number.isSafeInteger(this.equipe_id) ||
            this.equipe_id <= 0
        ) {
            erros.push('Equipe inválida.');
        }

        if (
            !Number.isSafeInteger(this.profissional_id) ||
            this.profissional_id <= 0
        ) {
            erros.push('Profissional inválido.');
        }

        if (
            !this.data_inicio ||
            !this.data_fim ||
            this.data_fim < this.data_inicio
        ) {
            erros.push('Período da escala inválido.');
        }

        if (
            !this.hora_inicio ||
            !this.hora_fim ||
            this.hora_fim <= this.hora_inicio
        ) {
            erros.push('Horário da escala inválido.');
        }

        if (
            !Array.isArray(this.dias_semana) ||
            this.dias_semana.length === 0 ||
            this.dias_semana.some(
                dia => !Number.isInteger(dia) || dia < 0 || dia > 6
            ) ||
            new Set(this.dias_semana).size !== this.dias_semana.length
        ) {
            erros.push('Informe dias da semana válidos, de 0 a 6.');
        }

        return erros;
    }
}
```

### `src/utils/erros.js`

```
export class ErroAplicacao extends Error {
    constructor(mensagem, statusCode = 400) {
        super(mensagem);
        this.name = 'ErroAplicacao';
        this.statusCode = statusCode;
    }
}

export function validarId(valor, descricao = 'Identificador') {
    const id = Number(valor);

    if (!Number.isSafeInteger(id) || id <= 0) {
        throw new ErroAplicacao(`${descricao} inválido.`, 400);
    }

    return id;
}

export function validarData(data, descricao = 'Data') {
    if (
        typeof data !== 'string' ||
        !/^\d{4}-\d{2}-\d{2}$/.test(data)
    ) {
        throw new ErroAplicacao(`${descricao} inválida.`, 400);
    }

    const dataConvertida = new Date(`${data}T00:00:00.000Z`);

    if (
        Number.isNaN(dataConvertida.getTime()) ||
        dataConvertida.toISOString().slice(0, 10) !== data
    ) {
        throw new ErroAplicacao(`${descricao} inválida.`, 400);
    }

    return data;
}
```

### `src/models/ProfissionalModel.js`

```
import { banco } from '../config/database.js';

export default class ProfissionalModel {
    async criar(profissional, executor = banco) {
        const consulta = `
            INSERT INTO profissionais (
                nome,
                email,
                categoria_profissional,
                numero_registro
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const valores = [
            profissional.nome,
            profissional.email,
            profissional.categoria_profissional,
            profissional.numero_registro
        ];

        const resultado = await executor.query(consulta, valores);

        return resultado.rows[0];
    }

    async buscarPorId(id, executor = banco) {
        const resultado = await executor.query(
            'SELECT * FROM profissionais WHERE id = $1',
            [id]
        );

        return resultado.rows[0] || null;
    }

    async listar(executor = banco) {
        const resultado = await executor.query(`
            SELECT *
            FROM profissionais
            ORDER BY nome ASC
        `);

        return resultado.rows;
    }

    async atualizar(id, dados, executor = banco) {
        const resultado = await executor.query(`
            UPDATE profissionais
            SET
                nome = COALESCE($1, nome),
                email = COALESCE($2, email),
                categoria_profissional = COALESCE($3, categoria_profissional),
                numero_registro = COALESCE($4, numero_registro),
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $5
            RETURNING *
        `, [
            dados.nome ?? null,
            dados.email ?? null,
            dados.categoria_profissional ?? null,
            dados.numero_registro ?? null,
            id
        ]);

        return resultado.rows[0] || null;
    }

    async alterarSituacao(id, ativo, executor = banco) {
        const resultado = await executor.query(`
            UPDATE profissionais
            SET ativo = $1,
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $2
            RETURNING *
        `, [ativo, id]);

        return resultado.rows[0] || null;
    }
}
```

### `src/models/EquipeModel.js`

```
import { banco } from '../config/database.js';

export default class EquipeModel {
    async criar(equipe, executor = banco) {
        const resultado = await executor.query(`
            INSERT INTO equipes (
                nome,
                descricao,
                unidade_saude
            )
            VALUES ($1, $2, $3)
            RETURNING *
        `, [
            equipe.nome,
            equipe.descricao,
            equipe.unidade_saude
        ]);

        return resultado.rows[0];
    }

    async buscarPorId(id, executor = banco) {
        const resultado = await executor.query(
            'SELECT * FROM equipes WHERE id = $1',
            [id]
        );

        return resultado.rows[0] || null;
    }

    async listar(executor = banco) {
        const resultado = await executor.query(`
            SELECT
                e.*,
                (
                    SELECT COUNT(*)
                    FROM equipe_profissionais ep
                    WHERE ep.equipe_id = e.id
                      AND ep.data_fim IS NULL
                ) AS total_profissionais
            FROM equipes e
            ORDER BY e.nome ASC
        `);

        return resultado.rows;
    }

    async atualizar(id, dados, executor = banco) {
        const resultado = await executor.query(`
            UPDATE equipes
            SET
                nome = COALESCE($1, nome),
                descricao = COALESCE($2, descricao),
                unidade_saude = COALESCE($3, unidade_saude),
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $4
            RETURNING *
        `, [
            dados.nome ?? null,
            dados.descricao ?? null,
            dados.unidade_saude ?? null,
            id
        ]);

        return resultado.rows[0] || null;
    }

    async alterarSituacao(id, ativa, executor = banco) {
        const resultado = await executor.query(`
            UPDATE equipes
            SET ativa = $1,
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $2
            RETURNING *
        `, [ativa, id]);

        return resultado.rows[0] || null;
    }

    async listarProfissionais(equipeId, executor = banco) {
        const resultado = await executor.query(`
            SELECT
                ep.id AS associacao_id,
                ep.responsabilidades,
                ep.data_inicio,
                ep.data_fim,
                p.id AS profissional_id,
                p.nome,
                p.email,
                p.categoria_profissional,
                p.numero_registro
            FROM equipe_profissionais ep
            INNER JOIN profissionais p
                ON p.id = ep.profissional_id
            WHERE ep.equipe_id = $1
              AND ep.data_fim IS NULL
            ORDER BY p.nome ASC
        `, [equipeId]);

        return resultado.rows;
    }

    async historico(equipeId, executor = banco) {
        const resultado = await executor.query(`
            SELECT
                ep.id AS associacao_id,
                ep.data_inicio,
                ep.data_fim,
                ep.responsabilidades,
                p.id AS profissional_id,
                p.nome,
                p.email,
                p.categoria_profissional,
                p.numero_registro
            FROM equipe_profissionais ep
            INNER JOIN profissionais p
                ON p.id = ep.profissional_id
            WHERE ep.equipe_id = $1
            ORDER BY ep.data_inicio DESC, ep.id DESC
        `, [equipeId]);

        return resultado.rows;
    }

    async historicoResponsaveis(equipeId, executor = banco) {
        const resultado = await executor.query(`
            SELECT
                er.id,
                er.data_inicio,
                er.data_fim,
                p.id AS profissional_id,
                p.nome,
                p.categoria_profissional,
                p.numero_registro
            FROM equipe_responsaveis er
            INNER JOIN profissionais p
                ON p.id = er.profissional_id
            WHERE er.equipe_id = $1
            ORDER BY er.data_inicio DESC, er.id DESC
        `, [equipeId]);

        return resultado.rows;
    }
}
```

### `src/models/AlocacaoModel.js`

```
import { banco } from '../config/database.js';

export default class AlocacaoModel {
    // Registra a entrada de um profissional na equipe.
    async associar(dados, executor = banco) {
        const resultado = await executor.query(`
            INSERT INTO equipe_profissionais (
                equipe_id,
                profissional_id,
                responsabilidades,
                data_inicio
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `, [
            dados.equipe_id,
            dados.profissional_id,
            dados.responsabilidades,
            dados.data_inicio
        ]);

        return resultado.rows[0];
    }

    // Encerra a associação sem excluir seu histórico.
    async desassociar(id, dataFim, executor = banco) {
        const resultado = await executor.query(`
            UPDATE equipe_profissionais
            SET data_fim = $1
            WHERE id = $2
              AND data_fim IS NULL
            RETURNING *
        `, [dataFim, id]);

        return resultado.rows[0] || null;
    }

    async buscarAtiva(equipeId, profissionalId, executor = banco) {
        const resultado = await executor.query(`
            SELECT *
            FROM equipe_profissionais
            WHERE equipe_id = $1
              AND profissional_id = $2
              AND data_fim IS NULL
        `, [equipeId, profissionalId]);

        return resultado.rows[0] || null;
    }

    async buscarPorId(id, executor = banco) {
        const resultado = await executor.query(`
            SELECT *
            FROM equipe_profissionais
            WHERE id = $1
        `, [id]);

        return resultado.rows[0] || null;
    }

    async atualizarResponsabilidades(id, responsabilidades, executor = banco) {
        const resultado = await executor.query(`
            UPDATE equipe_profissionais
            SET responsabilidades = $1
            WHERE id = $2
              AND data_fim IS NULL
            RETURNING *
        `, [responsabilidades, id]);

        return resultado.rows[0] || null;
    }

    async definirResponsavel(dados, executor = banco) {
        const resultado = await executor.query(`
            INSERT INTO equipe_responsaveis (
                equipe_id,
                profissional_id,
                data_inicio
            )
            VALUES ($1, $2, $3)
            RETURNING *
        `, [
            dados.equipe_id,
            dados.profissional_id,
            dados.data_inicio
        ]);

        return resultado.rows[0];
    }

    async buscarResponsavelAtual(equipeId, executor = banco) {
        const resultado = await executor.query(`
            SELECT *
            FROM equipe_responsaveis
            WHERE equipe_id = $1
              AND data_fim IS NULL
        `, [equipeId]);

        return resultado.rows[0] || null;
    }

    async encerrarResponsavel(id, dataFim, executor = banco) {
        const resultado = await executor.query(`
            UPDATE equipe_responsaveis
            SET data_fim = $1
            WHERE id = $2
              AND data_fim IS NULL
            RETURNING *
        `, [dataFim, id]);

        return resultado.rows[0] || null;
    }
}
```

### `src/models/EscalaModel.js`

```
import { banco } from '../config/database.js';

export default class EscalaModel {
    async criar(escala, executor = banco) {
        const resultado = await executor.query(`
            INSERT INTO escalas (
                equipe_id,
                profissional_id,
                data_inicio,
                data_fim,
                hora_inicio,
                hora_fim,
                dias_semana,
                observacoes
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
            RETURNING *
        `, [
            escala.equipe_id,
            escala.profissional_id,
            escala.data_inicio,
            escala.data_fim,
            escala.hora_inicio,
            escala.hora_fim,
            escala.dias_semana,
            escala.observacoes
        ]);

        return resultado.rows[0];
    }

    async buscarPorId(id, executor = banco) {
        const resultado = await executor.query(`
            SELECT
                es.*,
                p.nome AS profissional_nome,
                e.nome AS equipe_nome
            FROM escalas es
            INNER JOIN profissionais p
                ON p.id = es.profissional_id
            INNER JOIN equipes e
                ON e.id = es.equipe_id
            WHERE es.id = $1
        `, [id]);

        return resultado.rows[0] || null;
    }

    async listar(filtros = {}, executor = banco) {
        const resultado = await executor.query(`
            SELECT
                es.*,
                p.nome AS profissional_nome,
                e.nome AS equipe_nome
            FROM escalas es
            INNER JOIN profissionais p
                ON p.id = es.profissional_id
            INNER JOIN equipes e
                ON e.id = es.equipe_id
            WHERE ($1::BIGINT IS NULL OR es.equipe_id = $1)
              AND ($2::BIGINT IS NULL OR es.profissional_id = $2)
              AND (
                  $3::DATE IS NULL
                  OR es.data_inicio <= $3
                     AND es.data_fim >= $3
              )
            ORDER BY es.data_inicio DESC, es.hora_inicio ASC
        `, [
            filtros.equipe_id ?? null,
            filtros.profissional_id ?? null,
            filtros.data ?? null
        ]);

        return resultado.rows;
    }

    async atualizar(id, dados, executor = banco) {
        const resultado = await executor.query(`
            UPDATE escalas
            SET
                data_inicio = COALESCE($1, data_inicio),
                data_fim = COALESCE($2, data_fim),
                hora_inicio = COALESCE($3, hora_inicio),
                hora_fim = COALESCE($4, hora_fim),
                dias_semana = COALESCE($5, dias_semana),
                observacoes = CASE
                    WHEN $6::BOOLEAN THEN $7::TEXT
                    ELSE observacoes
                END,
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $8
            RETURNING *
        `, [
            dados.data_inicio ?? null,
            dados.data_fim ?? null,
            dados.hora_inicio ?? null,
            dados.hora_fim ?? null,
            dados.dias_semana ?? null,
            Object.hasOwn(dados, 'observacoes'),
            dados.observacoes ?? null,
            id
        ]);

        return resultado.rows[0] || null;
    }

    async excluir(id, executor = banco) {
        const resultado = await executor.query(`
            DELETE FROM escalas
            WHERE id = $1
            RETURNING *
        `, [id]);

        return resultado.rows[0] || null;
    }
}
```

### `src/services/ProfissionalService.js`

```
import Profissional from '../entities/Profissional.js';
import ProfissionalModel from '../models/ProfissionalModel.js';
import { ErroAplicacao, validarId } from '../utils/erros.js';

export default class ProfissionalService {
    constructor() {
        this.modelo = new ProfissionalModel();
    }

    async cadastrar(dados) {
        const profissional = new Profissional(dados);
        const erros = profissional.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        try {
            return await this.modelo.criar(profissional);
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroAplicacao(
                    'E-mail ou registro profissional já cadastrado.',
                    409
                );
            }

            throw erro;
        }
    }

    async listar() {
        return this.modelo.listar();
    }

    async buscar(id) {
        id = validarId(id, 'Profissional');

        const profissional = await this.modelo.buscarPorId(id);

        if (!profissional) {
            throw new ErroAplicacao('Profissional não encontrado.', 404);
        }

        return profissional;
    }

    async atualizar(id, dados) {
        id = validarId(id, 'Profissional');

        const atual = await this.buscar(id);

        const profissional = new Profissional({
            ...atual,
            ...dados
        });

        const erros = profissional.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        try {
            return await this.modelo.atualizar(id, profissional);
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroAplicacao(
                    'E-mail ou registro profissional já cadastrado.',
                    409
                );
            }

            throw erro;
        }
    }

    async alterarSituacao(id, ativo) {
        id = validarId(id, 'Profissional');

        if (typeof ativo !== 'boolean') {
            throw new ErroAplicacao('Situação inválida.', 400);
        }

        const resultado = await this.modelo.alterarSituacao(id, ativo);

        if (!resultado) {
            throw new ErroAplicacao('Profissional não encontrado.', 404);
        }

        return resultado;
    }
}
```

### `src/services/EquipeService.js`

```
import Equipe from '../entities/Equipe.js';
import EquipeModel from '../models/EquipeModel.js';
import { ErroAplicacao, validarId } from '../utils/erros.js';

export default class EquipeService {
    constructor() {
        this.modelo = new EquipeModel();
    }

    async cadastrar(dados) {
        const equipe = new Equipe(dados);
        const erros = equipe.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        return this.modelo.criar(equipe);
    }

    async listar() {
        return this.modelo.listar();
    }

    async buscar(id) {
        id = validarId(id, 'Equipe');

        const equipe = await this.modelo.buscarPorId(id);

        if (!equipe) {
            throw new ErroAplicacao('Equipe não encontrada.', 404);
        }

        return equipe;
    }

    async atualizar(id, dados) {
        id = validarId(id, 'Equipe');

        const atual = await this.buscar(id);
        const equipe = new Equipe({
            ...atual,
            ...dados
        });

        const erros = equipe.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        return this.modelo.atualizar(id, equipe);
    }

    async alterarSituacao(id, ativa) {
        id = validarId(id, 'Equipe');

        if (typeof ativa !== 'boolean') {
            throw new ErroAplicacao('Situação inválida.', 400);
        }

        const resultado = await this.modelo.alterarSituacao(id, ativa);

        if (!resultado) {
            throw new ErroAplicacao('Equipe não encontrada.', 404);
        }

        return resultado;
    }

    async listarProfissionais(id) {
        await this.buscar(id);

        return this.modelo.listarProfissionais(Number(id));
    }

    async consultarHistorico(id) {
        await this.buscar(id);

        const [composicao, responsaveis] = await Promise.all([
            this.modelo.historico(Number(id)),
            this.modelo.historicoResponsaveis(Number(id))
        ]);

        return {
            equipe_id: Number(id),
            composicao,
            historico_responsaveis: responsaveis
        };
    }
}
```

### `src/services/AlocacaoService.js`

```
import { banco } from '../config/database.js';
import ProfissionalModel from '../models/ProfissionalModel.js';
import EquipeModel from '../models/EquipeModel.js';
import AlocacaoModel from '../models/AlocacaoModel.js';
import {
    ErroAplicacao,
    validarId,
    validarData
} from '../utils/erros.js';

export default class AlocacaoService {
    constructor() {
        this.profissionalModelo = new ProfissionalModel();
        this.equipeModelo = new EquipeModel();
        this.alocacaoModelo = new AlocacaoModel();
    }

    // Executa operações relacionadas à associação em uma transação.
    async executarTransacao(callback) {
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

    validarResponsabilidades(responsabilidades) {
        if (
            !Array.isArray(responsabilidades) ||
            responsabilidades.length === 0 ||
            responsabilidades.some(
                item =>
                    typeof item !== 'string' ||
                    !item.trim() ||
                    item.trim().length > 500
            )
        ) {
            throw new ErroAplicacao(
                'Informe ao menos uma responsabilidade válida.',
                400
            );
        }

        return [...new Set(
            responsabilidades.map(item => item.trim())
        )];
    }

    async associar(dados) {
        const equipeId = validarId(dados.equipe_id, 'Equipe');
        const profissionalId = validarId(
            dados.profissional_id,
            'Profissional'
        );

        const dataInicio = validarData(
            dados.data_inicio,
            'Data de início'
        );

        const responsabilidades = this.validarResponsabilidades(
            dados.responsabilidades
        );

        return this.executarTransacao(async cliente => {
            // Bloqueia os registros durante a validação da associação.
            const equipe = await cliente.query(`
                SELECT *
                FROM equipes
                WHERE id = $1
                FOR UPDATE
            `, [equipeId]);

            if (!equipe.rows[0] || !equipe.rows[0].ativa) {
                throw new ErroAplicacao(
                    'Equipe inexistente ou inativa.',
                    404
                );
            }

            const profissional = await cliente.query(`
                SELECT *
                FROM profissionais
                WHERE id = $1
                FOR UPDATE
            `, [profissionalId]);

            if (
                !profissional.rows[0] ||
                !profissional.rows[0].ativo
            ) {
                throw new ErroAplicacao(
                    'Profissional inexistente ou inativo.',
                    404
                );
            }

            const associacaoExistente =
                await this.alocacaoModelo.buscarAtiva(
                    equipeId,
                    profissionalId,
                    cliente
                );

            if (associacaoExistente) {
                throw new ErroAplicacao(
                    'Profissional já associado à equipe.',
                    409
                );
            }

            return this.alocacaoModelo.associar({
                equipe_id: equipeId,
                profissional_id: profissionalId,
                responsabilidades,
                data_inicio: dataInicio
            }, cliente);
        });
    }

    async desassociar(id, dataFim) {
        id = validarId(id, 'Associação');

        dataFim = validarData(dataFim, 'Data de encerramento');

        return this.executarTransacao(async cliente => {
            const associacao = await this.alocacaoModelo.buscarPorId(
                id,
                cliente
            );

            if (!associacao || associacao.data_fim) {
                throw new ErroAplicacao(
                    'Associação ativa não encontrada.',
                    404
                );
            }

            if (dataFim < associacao.data_inicio) {
                throw new ErroAplicacao(
                    'A data de encerramento não pode anteceder o início.',
                    400
                );
            }

            const responsavel = await this.alocacaoModelo
                .buscarResponsavelAtual(
                    associacao.equipe_id,
                    cliente
                );

            if (
                responsavel &&
                Number(responsavel.profissional_id) ===
                    Number(associacao.profissional_id)
            ) {
                if (dataFim >= responsavel.data_inicio) {
                    await this.alocacaoModelo.encerrarResponsavel(
                        responsavel.id,
                        dataFim,
                        cliente
                    );
                } else {
                    throw new ErroAplicacao(
                        'A data informada antecede o início da responsabilidade.',
                        400
                    );
                }
            }

            return this.alocacaoModelo.desassociar(
                id,
                dataFim,
                cliente
            );
        });
    }

    async atualizarResponsabilidades(id, responsabilidades) {
        id = validarId(id, 'Associação');

        responsabilidades = this.validarResponsabilidades(
            responsabilidades
        );

        const resultado = await this.alocacaoModelo
            .atualizarResponsabilidades(id, responsabilidades);

        if (!resultado) {
            throw new ErroAplicacao(
                'Associação ativa não encontrada.',
                404
            );
        }

        return resultado;
    }

    async definirResponsavel(dados) {
        const equipeId = validarId(dados.equipe_id, 'Equipe');

        const profissionalId = validarId(
            dados.profissional_id,
            'Profissional'
        );

        const dataInicio = validarData(
            dados.data_inicio,
            'Data de início'
        );

        return this.executarTransacao(async cliente => {
            const equipe = await cliente.query(`
                SELECT *
                FROM equipes
                WHERE id = $1
                FOR UPDATE
            `, [equipeId]);

            if (!equipe.rows[0] || !equipe.rows[0].ativa) {
                throw new ErroAplicacao(
                    'Equipe inexistente ou inativa.',
                    404
                );
            }

            const profissional = await cliente.query(`
                SELECT *
                FROM profissionais
                WHERE id = $1
                FOR UPDATE
            `, [profissionalId]);

            if (
                !profissional.rows[0] ||
                !profissional.rows[0].ativo
            ) {
                throw new ErroAplicacao(
                    'Profissional inexistente ou inativo.',
                    404
                );
            }

            const associacao = await this.alocacaoModelo.buscarAtiva(
                equipeId,
                profissionalId,
                cliente
            );

            if (!associacao) {
                throw new ErroAplicacao(
                    'O responsável deve estar associado à equipe.',
                    400
                );
            }

            if (dataInicio < associacao.data_inicio) {
                throw new ErroAplicacao(
                    'A responsabilidade não pode começar antes da associação.',
                    400
                );
            }

            const responsavelAtual =
                await this.alocacaoModelo.buscarResponsavelAtual(
                    equipeId,
                    cliente
                );

            if (responsavelAtual) {
                if (dataInicio < responsavelAtual.data_inicio) {
                    throw new ErroAplicacao(
                        'A nova responsabilidade não pode começar antes da atual.',
                        400
                    );
                }

                await this.alocacaoModelo.encerrarResponsavel(
                    responsavelAtual.id,
                    dataInicio,
                    cliente
                );
            }

            return this.alocacaoModelo.definirResponsavel({
                equipe_id: equipeId,
                profissional_id: profissionalId,
                data_inicio: dataInicio
            }, cliente);
        });
    }

    async listarHistoricoResponsabilidades(equipeId) {
        equipeId = validarId(equipeId, 'Equipe');

        const equipe = await this.equipeModelo.buscarPorId(equipeId);

        if (!equipe) {
            throw new ErroAplicacao('Equipe não encontrada.', 404);
        }

        return this.equipeModelo.historicoResponsaveis(equipeId);
    }
}
```

### `src/services/EscalaService.js`

```
import { banco } from '../config/database.js';
import Escala from '../entities/Escala.js';
import EscalaModel from '../models/EscalaModel.js';
import {
    ErroAplicacao,
    validarId,
    validarData
} from '../utils/erros.js';

export default class EscalaService {
    constructor() {
        this.modelo = new EscalaModel();
    }

    async executarTransacao(callback) {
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

    validarPeriodo(dataInicio, dataFim) {
        validarData(dataInicio, 'Data inicial');
        validarData(dataFim, 'Data final');

        if (dataFim < dataInicio) {
            throw new ErroAplicacao(
                'A data final não pode anteceder a inicial.',
                400
            );
        }
    }

    validarHorario(inicio, fim) {
        const formato = /^([01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?$/;

        if (
            typeof inicio !== 'string' ||
            typeof fim !== 'string' ||
            !formato.test(inicio) ||
            !formato.test(fim) ||
            inicio >= fim
        ) {
            throw new ErroAplicacao(
                'Horário de trabalho inválido.',
                400
            );
        }
    }

    validarDias(dias) {
        if (
            !Array.isArray(dias) ||
            dias.length === 0 ||
            dias.some(
                dia => !Number.isInteger(dia) || dia < 0 || dia > 6
            ) ||
            new Set(dias).size !== dias.length
        ) {
            throw new ErroAplicacao(
                'Os dias devem ser números únicos de 0 a 6.',
                400
            );
        }
    }

    async validarVinculo(equipeId, profissionalId, dataInicio, dataFim, cliente) {
        const equipe = await cliente.query(`
            SELECT id, ativa
            FROM equipes
            WHERE id = $1
            FOR UPDATE
        `, [equipeId]);

        if (!equipe.rows[0] || !equipe.rows[0].ativa) {
            throw new ErroAplicacao(
                'Equipe inexistente ou inativa.',
                404
            );
        }

        const profissional = await cliente.query(`
            SELECT id, ativo
            FROM profissionais
            WHERE id = $1
            FOR UPDATE
        `, [profissionalId]);

        if (!profissional.rows[0] || !profissional.rows[0].ativo) {
            throw new ErroAplicacao(
                'Profissional inexistente ou inativo.',
                404
            );
        }

        // A escala deve estar integralmente dentro do período de associação.
        const associacao = await cliente.query(`
            SELECT id
            FROM equipe_profissionais
            WHERE equipe_id = $1
              AND profissional_id = $2
              AND data_inicio <= $3
              AND (data_fim IS NULL OR data_fim >= $4)
            LIMIT 1
        `, [
            equipeId,
            profissionalId,
            dataInicio,
            dataFim
        ]);

        if (!associacao.rows[0]) {
            throw new ErroAplicacao(
                'O profissional não possui associação válida durante todo o período da escala.',
                400
            );
        }
    }

    async cadastrar(dados) {
        const escala = new Escala(dados);
        const erros = escala.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        this.validarPeriodo(
            escala.data_inicio,
            escala.data_fim
        );

        this.validarHorario(
            escala.hora_inicio,
            escala.hora_fim
        );

        this.validarDias(escala.dias_semana);

        return this.executarTransacao(async cliente => {
            await this.validarVinculo(
                escala.equipe_id,
                escala.profissional_id,
                escala.data_inicio,
                escala.data_fim,
                cliente
            );

            return this.modelo.criar(escala, cliente);
        });
    }

    async listar(filtros) {
        const parametros = {};

        if (filtros.equipe_id !== undefined) {
            parametros.equipe_id = validarId(
                filtros.equipe_id,
                'Equipe'
            );
        }

        if (filtros.profissional_id !== undefined) {
            parametros.profissional_id = validarId(
                filtros.profissional_id,
                'Profissional'
            );
        }

        if (filtros.data !== undefined) {
            parametros.data = validarData(
                filtros.data,
                'Data de consulta'
            );
        }

        return this.modelo.listar(parametros);
    }

    async buscar(id) {
        id = validarId(id, 'Escala');

        const escala = await this.modelo.buscarPorId(id);

        if (!escala) {
            throw new ErroAplicacao('Escala não encontrada.', 404);
        }

        return escala;
    }

    async atualizar(id, dados) {
        id = validarId(id, 'Escala');

        const atual = await this.buscar(id);

        const novaEscala = {
            ...atual,
            ...dados,
            equipe_id: Number(atual.equipe_id),
            profissional_id: Number(atual.profissional_id)
        };

        const escalaValidada = new Escala(novaEscala);
        const erros = escalaValidada.validar();

        if (erros.length) {
            throw new ErroAplicacao(erros.join(' '), 400);
        }

        this.validarPeriodo(
            escalaValidada.data_inicio,
            escalaValidada.data_fim
        );

        this.validarHorario(
            escalaValidada.hora_inicio,
            escalaValidada.hora_fim
        );

        this.validarDias(escalaValidada.dias_semana);

        return this.executarTransacao(async cliente => {
            await this.validarVinculo(
                escalaValidada.equipe_id,
                escalaValidada.profissional_id,
                escalaValidada.data_inicio,
                escalaValidada.data_fim,
                cliente
            );

            const resultado = await this.modelo.atualizar(
                id,
                dados,
                cliente
            );

            if (!resultado) {
                throw new ErroAplicacao('Escala não encontrada.', 404);
            }

            return resultado;
        });
    }

    async excluir(id) {
        id = validarId(id, 'Escala');

        const resultado = await this.modelo.excluir(id);

        if (!resultado) {
            throw new ErroAplicacao('Escala não encontrada.', 404);
        }

        return resultado;
    }
}
```

### `src/controllers/ProfissionalController.js`

```
import ProfissionalService from '../services/ProfissionalService.js';

export default class ProfissionalController {
    constructor() {
        this.servico = new ProfissionalService();
    }

    cadastrar = async (req, res) => {
        const profissional = await this.servico.cadastrar(req.body);

        return res.status(201).json({
            mensagem: 'Profissional cadastrado com sucesso.',
            dados: profissional
        });
    };

    listar = async (req, res) => {
        const profissionais = await this.servico.listar();

        return res.status(200).json({
            dados: profissionais
        });
    };

    buscar = async (req, res) => {
        const profissional = await this.servico.buscar(req.params.id);

        return res.status(200).json({
            dados: profissional
        });
    };

    atualizar = async (req, res) => {
        const profissional = await this.servico.atualizar(
            req.params.id,
            req.body
        );

        return res.status(200).json({
            mensagem: 'Profissional atualizado com sucesso.',
            dados: profissional
        });
    };

    alterarSituacao = async (req, res) => {
        const profissional = await this.servico.alterarSituacao(
            req.params.id,
            req.body.ativo
        );

        return res.status(200).json({
            mensagem: 'Situação do profissional atualizada.',
            dados: profissional
        });
    };
}
```

### `src/controllers/EquipeController.js`

```
import EquipeService from '../services/EquipeService.js';

export default class EquipeController {
    constructor() {
        this.servico = new EquipeService();
    }

    cadastrar = async (req, res) => {
        const equipe = await this.servico.cadastrar(req.body);

        return res.status(201).json({
            mensagem: 'Equipe cadastrada com sucesso.',
            dados: equipe
        });
    };

    listar = async (req, res) => {
        const equipes = await this.servico.listar();

        return res.status(200).json({
            dados: equipes
        });
    };

    buscar = async (req, res) => {
        const equipe = await this.servico.buscar(req.params.id);

        return res.status(200).json({
            dados: equipe
        });
    };

    atualizar = async (req, res) => {
        const equipe = await this.servico.atualizar(
            req.params.id,
            req.body
        );

        return res.status(200).json({
            mensagem: 'Equipe atualizada com sucesso.',
            dados: equipe
        });
    };

    alterarSituacao = async (req, res) => {
        const equipe = await this.servico.alterarSituacao(
            req.params.id,
            req.body.ativa
        );

        return res.status(200).json({
            mensagem: 'Situação da equipe atualizada.',
            dados: equipe
        });
    };

    listarProfissionais = async (req, res) => {
        const profissionais = await this.servico.listarProfissionais(
            req.params.id
        );

        return res.status(200).json({
            dados: profissionais
        });
    };

    consultarHistorico = async (req, res) => {
        const historico = await this.servico.consultarHistorico(
            req.params.id
        );

        return res.status(200).json({
            dados: historico
        });
    };
}
```

### `src/controllers/AlocacaoController.js`

```
import AlocacaoService from '../services/AlocacaoService.js';

export default class AlocacaoController {
    constructor() {
        this.servico = new AlocacaoService();
    }

    associar = async (req, res) => {
        const associacao = await this.servico.associar(req.body);

        return res.status(201).json({
            mensagem: 'Profissional associado à equipe com sucesso.',
            dados: associacao
        });
    };

    desassociar = async (req, res) => {
        const associacao = await this.servico.desassociar(
            req.params.id,
            req.body.data_fim
        );

        return res.status(200).json({
            mensagem: 'Associação encerrada com sucesso.',
            dados: associacao
        });
    };

    atualizarResponsabilidades = async (req, res) => {
        const associacao = await this.servico.atualizarResponsabilidades(
            req.params.id,
            req.body.responsabilidades
        );

        return res.status(200).json({
            mensagem: 'Responsabilidades atualizadas com sucesso.',
            dados: associacao
        });
    };

    definirResponsavel = async (req, res) => {
        const responsavel = await this.servico.definirResponsavel(
            req.body
        );

        return res.status(201).json({
            mensagem: 'Responsável da equipe definido com sucesso.',
            dados: responsavel
        });
    };

    listarHistoricoResponsabilidades = async (req, res) => {
        const historico = await this.servico
            .listarHistoricoResponsabilidades(req.params.equipeId);

        return res.status(200).json({
            dados: historico
        });
    };
}
```

### `src/controllers/EscalaController.js`

```
import EscalaService from '../services/EscalaService.js';

export default class EscalaController {
    constructor() {
        this.servico = new EscalaService();
    }

    cadastrar = async (req, res) => {
        const escala = await this.servico.cadastrar(req.body);

        return res.status(201).json({
            mensagem: 'Escala cadastrada com sucesso.',
            dados: escala
        });
    };

    listar = async (req, res) => {
        const escalas = await this.servico.listar(req.query);

        return res.status(200).json({
            dados: escalas
        });
    };

    buscar = async (req, res) => {
        const escala = await this.servico.buscar(req.params.id);

        return res.status(200).json({
            dados: escala
        });
    };

    atualizar = async (req, res) => {
        const escala = await this.servico.atualizar(
            req.params.id,
            req.body
        );

        return res.status(200).json({
            mensagem: 'Escala atualizada com sucesso.',
            dados: escala
        });
    };

    excluir = async (req, res) => {
        const escala = await this.servico.excluir(req.params.id);

        return res.status(200).json({
            mensagem: 'Escala excluída com sucesso.',
            dados: escala
        });
    };
}
```

### `src/routes/profissionalRoutes.js`

```
import { Router } from 'express';
import ProfissionalController from '../controllers/ProfissionalController.js';

const rotas = Router();
const controlador = new ProfissionalController();

rotas.post('/', controlador.cadastrar);
rotas.get('/', controlador.listar);
rotas.get('/:id', controlador.buscar);
rotas.put('/:id', controlador.atualizar);
rotas.patch('/:id/situacao', controlador.alterarSituacao);

export default rotas;
```

### `src/routes/equipeRoutes.js`

```
import { Router } from 'express';
import EquipeController from '../controllers/EquipeController.js';
import AlocacaoController from '../controllers/AlocacaoController.js';

const rotas = Router();

const controlador = new EquipeController();
const alocacaoControlador = new AlocacaoController();

// Gerenciamento das equipes.
rotas.post('/', controlador.cadastrar);
rotas.get('/', controlador.listar);
rotas.get('/:id', controlador.buscar);
rotas.put('/:id', controlador.atualizar);
rotas.patch('/:id/situacao', controlador.alterarSituacao);

// Consulta da composição atual e do histórico.
rotas.get('/:id/profissionais', controlador.listarProfissionais);
rotas.get('/:id/historico', controlador.consultarHistorico);

// Gerenciamento das associações.
rotas.post('/:equipeId/profissionais', (req, res, next) => {
    req.body.equipe_id = req.params.equipeId;
    next();
}, alocacaoControlador.associar);

rotas.get('/:equipeId/historico-responsaveis',
    alocacaoControlador.listarHistoricoResponsabilidades
);

// Definição do responsável pela equipe.
rotas.post('/:equipeId/responsavel', (req, res, next) => {
    req.body.equipe_id = req.params.equipeId;
    next();
}, alocacaoControlador.definirResponsavel);

export default rotas;
```

### `src/routes/alocacaoRoutes.js`

```
import { Router } from 'express';
import AlocacaoController from '../controllers/AlocacaoController.js';

const rotas = Router();
const controlador = new AlocacaoController();

// Encerramento de uma associação.
rotas.patch('/:id/encerrar', controlador.desassociar);

// Alteração das responsabilidades de uma associação ativa.
rotas.patch('/:id/responsabilidades',
    controlador.atualizarResponsabilidades
);

export default rotas;
```

### `src/routes/escalaRoutes.js`

```
import { Router } from 'express';
import EscalaController from '../controllers/EscalaController.js';

const rotas = Router();
const controlador = new EscalaController();

rotas.post('/', controlador.cadastrar);
rotas.get('/', controlador.listar);
rotas.get('/:id', controlador.buscar);
rotas.put('/:id', controlador.atualizar);
rotas.delete('/:id', controlador.excluir);

export default rotas;
```

### `src/middlewares/errorHandler.js`

```
import { ErroAplicacao } from '../utils/erros.js';

// Tratamento centralizado de erros da aplicação e do PostgreSQL.
export default function errorHandler(erro, req, res, next) {
    console.error({
        mensagem: erro.message,
        codigo: erro.code,
        rota: req.originalUrl,
        metodo: req.method
    });

    if (res.headersSent) {
        return next(erro);
    }

    if (erro instanceof ErroAplicacao) {
        return res.status(erro.statusCode).json({
            erro: erro.message
        });
    }

    // Violação de restrições de unicidade ou integridade.
    if (erro.code === '23505') {
        return res.status(409).json({
            erro: 'Registro duplicado. Verifique os dados informados.'
        });
    }

    if (erro.code === '23503') {
        return res.status(400).json({
            erro: 'Operação não permitida devido a um relacionamento existente.'
        });
    }

    if (erro.code === '23514' || erro.code === '22P02') {
        return res.status(400).json({
            erro: 'Os dados informados são inválidos.'
        });
    }

    if (erro.type === 'entity.too.large') {
        return res.status(413).json({
            erro: 'O conteúdo enviado excede o limite permitido.'
        });
    }

    if (erro instanceof SyntaxError && erro.status === 400) {
        return res.status(400).json({
            erro: 'Formato JSON inválido.'
        });
    }

    return res.status(500).json({
        erro: 'Erro interno do servidor.'
    });
}
```

### `src/middlewares/notFound.js`

```
export default function notFound(req, res) {
    return res.status(404).json({
        erro: 'Rota não encontrada.',
        rota: req.originalUrl,
        metodo: req.method
    });
}
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';

import profissionalRoutes from './routes/profissionalRoutes.js';
import equipeRoutes from './routes/equipeRoutes.js';
import alocacaoRoutes from './routes/alocacaoRoutes.js';
import escalaRoutes from './routes/escalaRoutes.js';

import notFound from './middlewares/notFound.js';
import errorHandler from './middlewares/errorHandler.js';

const app = express();

// Configurações gerais de segurança e comunicação.
app.disable('x-powered-by');

app.use(helmet());

app.use(cors({
    origin: process.env.CORS_ORIGIN || '*',
    methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

app.use(express.json({
    limit: '1mb'
}));

app.use(express.urlencoded({
    extended: false,
    limit: '1mb'
}));

// Identificação da API.
app.get('/api/saude', (req, res) => {
    return res.status(200).json({
        mensagem: 'API de gerenciamento da unidade de saúde.',
        status: 'operacional',
        versao: '1.0.0'
    });
});

// Rotas de gerenciamento de profissionais.
app.use('/api/profissionais', profissionalRoutes);

// Rotas de gerenciamento de equipes.
app.use('/api/equipes', equipeRoutes);

// Rotas de associação e responsabilidades.
app.use('/api/alocacoes', alocacaoRoutes);

// Rotas de escalas de trabalho.
app.use('/api/escalas', escalaRoutes);

// Tratamento de rotas inexistentes.
app.use(notFound);

// Tratamento centralizado de exceções.
app.use(errorHandler);

export default app;
```

### `src/server.js`

```
import dotenv from 'dotenv';
import app from './app.js';
import {
    banco,
    verificarConexao
} from './config/database.js';

dotenv.config();

const PORTA = Number(process.env.PORT || 3000);

let servidor;

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await verificarConexao();

        console.log('Conexão com PostgreSQL estabelecida.');

        servidor = app.listen(PORTA, () => {
            console.log(
                `Servidor iniciado na porta ${PORTA}.`
            );

            console.log(
                `Ambiente: ${process.env.NODE_ENV || 'development'}`
            );
        });
    } catch (erro) {
        console.error(
            'Não foi possível iniciar a aplicação:',
            erro.message
        );

        process.exitCode = 1;
        await banco.end();
    }
}

// Encerramento controlado para evitar conexões pendentes.
async function encerrarServidor(sinal) {
    console.log(`Recebido ${sinal}. Encerrando aplicação...`);

    if (servidor) {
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
                    'Erro ao encerrar conexão com PostgreSQL:',
                    erroBanco
                );

                process.exitCode = 1;
            }
        });
    } else {
        await banco.end();
    }
}

process.on('SIGINT', () => {
    encerrarServidor('SIGINT');
});

process.on('SIGTERM', () => {
    encerrarServidor('SIGTERM');
});

process.on('unhandledRejection', (motivo) => {
    console.error('Promise rejeitada sem tratamento:', motivo);
    process.exitCode = 1;

    encerrarServidor('unhandledRejection');
});

iniciarServidor();
```