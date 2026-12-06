### `package.json`

```
{
  "name": "backend-gestao-estudantes",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "description": "Backend para gerenciamento de estudantes, responsáveis, vínculos e responsabilidades escolares.",
  "engines": {
    "node": ">=22"
  },
  "scripts": {
    "start": "node src/server.js",
    "dev": "node --watch src/server.js"
  },
  "dependencies": {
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
DB_NAME=gestao_estudantes
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_POOL_MAX=10
DB_SSL=false
```

### `database/schema.sql`

```
-- Extensão utilizada para geração de identificadores UUID.
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Cadastro dos estudantes.
CREATE TABLE estudantes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(200) NOT NULL,
    data_nascimento DATE NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT estudantes_nome_valido
        CHECK (LENGTH(TRIM(nome)) > 0),

    CONSTRAINT estudantes_data_nascimento_valida
        CHECK (data_nascimento <= CURRENT_DATE)
);

-- Cadastro dos responsáveis.
CREATE TABLE responsaveis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(200) NOT NULL,
    telefone VARCHAR(30) NOT NULL,
    email VARCHAR(254) NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT responsaveis_nome_valido
        CHECK (LENGTH(TRIM(nome)) > 0),

    CONSTRAINT responsaveis_telefone_valido
        CHECK (LENGTH(TRIM(telefone)) > 0),

    CONSTRAINT responsaveis_email_valido
        CHECK (LENGTH(TRIM(email)) > 0)
);

-- Registra os vínculos entre estudantes e responsáveis.
-- O encerramento do vínculo preserva seu histórico.
CREATE TABLE vinculos_responsaveis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    estudante_id UUID NOT NULL
        REFERENCES estudantes(id) ON DELETE RESTRICT,

    responsavel_id UUID NOT NULL
        REFERENCES responsaveis(id) ON DELETE RESTRICT,

    natureza_vinculo VARCHAR(100) NOT NULL,

    inicio_vigencia TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fim_vigencia TIMESTAMPTZ,

    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT vinculos_natureza_valida
        CHECK (LENGTH(TRIM(natureza_vinculo)) > 0),

    CONSTRAINT vinculos_periodo_valido
        CHECK (
            fim_vigencia IS NULL
            OR fim_vigencia >= inicio_vigencia
        )
);

-- Impede a duplicidade de vínculos ativos entre as mesmas pessoas.
CREATE UNIQUE INDEX vinculos_ativos_unicos
ON vinculos_responsaveis (estudante_id, responsavel_id)
WHERE fim_vigencia IS NULL;

CREATE INDEX idx_vinculos_estudante
ON vinculos_responsaveis (estudante_id);

CREATE INDEX idx_vinculos_responsavel
ON vinculos_responsaveis (responsavel_id);

-- Histórico das responsabilidades atribuídas a cada vínculo.
-- Cada alteração encerra o registro anterior e cria outro quando
-- a responsabilidade passa a estar ativa.
CREATE TABLE responsabilidades (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    vinculo_id UUID NOT NULL
        REFERENCES vinculos_responsaveis(id) ON DELETE RESTRICT,

    tipo VARCHAR(50) NOT NULL,

    inicio_vigencia TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fim_vigencia TIMESTAMPTZ,

    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT responsabilidades_tipo_valido
        CHECK (
            tipo IN (
                'ACOMPANHAMENTO_ESCOLAR',
                'COMUNICACAO_INSTITUICAO',
                'RETIRADA_ESTUDANTE'
            )
        ),

    CONSTRAINT responsabilidades_periodo_valido
        CHECK (
            fim_vigencia IS NULL
            OR fim_vigencia >= inicio_vigencia
        )
);

-- Uma responsabilidade não pode possuir dois registros ativos
-- para o mesmo vínculo.
CREATE UNIQUE INDEX responsabilidades_ativas_unicas
ON responsabilidades (vinculo_id, tipo)
WHERE fim_vigencia IS NULL;

CREATE INDEX idx_responsabilidades_vinculo
ON responsabilidades (vinculo_id);

-- Índices auxiliares para consultas cronológicas.
CREATE INDEX idx_vinculos_historico
ON vinculos_responsaveis (estudante_id, inicio_vigencia DESC);

CREATE INDEX idx_responsabilidades_historico
ON responsabilidades (vinculo_id, inicio_vigencia DESC);
```

### `src/config/database.js`

```
import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

// Configuração centralizada do acesso ao PostgreSQL.
const pool = new Pool({
    host: process.env.DB_HOST || 'localhost',
    port: Number(process.env.DB_PORT || 5432),
    database: process.env.DB_NAME,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    max: Number(process.env.DB_POOL_MAX || 10),
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000,
    ssl: process.env.DB_SSL === 'true'
        ? { rejectUnauthorized: true }
        : false
});

pool.on('error', (erro) => {
    console.error('Erro inesperado no pool PostgreSQL:', erro);
});

// Executa operações relacionadas dentro de uma transação.
export async function executarTransacao(callback) {
    const conexao = await pool.connect();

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

export default pool;
```

### `src/entities/Estudante.js`

```
export default class Estudante {
    constructor({
        id = null,
        nome,
        dataNascimento,
        criadoEm = null,
        atualizadoEm = null
    }) {
        this.id = id;
        this.nome = nome;
        this.dataNascimento = dataNascimento;
        this.criadoEm = criadoEm;
        this.atualizadoEm = atualizadoEm;
    }

    validar() {
        if (typeof this.nome !== 'string' || !this.nome.trim()) {
            throw new Error('O nome do estudante é obrigatório.');
        }

        if (
            typeof this.dataNascimento !== 'string' ||
            !/^\d{4}-\d{2}-\d{2}$/.test(this.dataNascimento)
        ) {
            throw new Error('A data de nascimento deve estar no formato AAAA-MM-DD.');
        }

        const data = new Date(`${this.dataNascimento}T00:00:00Z`);

        if (
            Number.isNaN(data.getTime()) ||
            data.toISOString().slice(0, 10) !== this.dataNascimento ||
            data > new Date(new Date().toISOString().slice(0, 10) + 'T00:00:00Z')
        ) {
            throw new Error('A data de nascimento informada é inválida.');
        }

        return true;
    }
}
```

### `src/entities/Responsavel.js`

```
export default class Responsavel {
    constructor({
        id = null,
        nome,
        telefone,
        email,
        criadoEm = null,
        atualizadoEm = null
    }) {
        this.id = id;
        this.nome = nome;
        this.telefone = telefone;
        this.email = email;
        this.criadoEm = criadoEm;
        this.atualizadoEm = atualizadoEm;
    }

    validar() {
        if (typeof this.nome !== 'string' || !this.nome.trim()) {
            throw new Error('O nome do responsável é obrigatório.');
        }

        if (typeof this.telefone !== 'string' || !this.telefone.trim()) {
            throw new Error('O telefone do responsável é obrigatório.');
        }

        if (typeof this.email !== 'string' || !this.email.trim()) {
            throw new Error('O e-mail do responsável é obrigatório.');
        }

        const formatoEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!formatoEmail.test(this.email)) {
            throw new Error('O e-mail informado é inválido.');
        }

        if (this.nome.length > 200) {
            throw new Error('O nome deve possuir até 200 caracteres.');
        }

        if (this.telefone.length > 30) {
            throw new Error('O telefone deve possuir até 30 caracteres.');
        }

        if (this.email.length > 254) {
            throw new Error('O e-mail deve possuir até 254 caracteres.');
        }

        return true;
    }
}
```

### `src/entities/VinculoResponsavel.js`

```
export default class VinculoResponsavel {
    constructor({
        id = null,
        estudanteId,
        responsavelId,
        naturezaVinculo,
        inicioVigencia = null,
        fimVigencia = null
    }) {
        this.id = id;
        this.estudanteId = estudanteId;
        this.responsavelId = responsavelId;
        this.naturezaVinculo = naturezaVinculo;
        this.inicioVigencia = inicioVigencia;
        this.fimVigencia = fimVigencia;
    }

    validar() {
        if (!this.estudanteId || !this.responsavelId) {
            throw new Error('Estudante e responsável são obrigatórios.');
        }

        if (
            typeof this.naturezaVinculo !== 'string' ||
            !this.naturezaVinculo.trim()
        ) {
            throw new Error('A natureza do vínculo é obrigatória.');
        }

        if (this.naturezaVinculo.length > 100) {
            throw new Error('A natureza do vínculo deve possuir até 100 caracteres.');
        }

        return true;
    }
}
```

### `src/entities/Responsabilidade.js`

```
export const TIPOS_RESPONSABILIDADE = Object.freeze({
    ACOMPANHAMENTO_ESCOLAR: 'ACOMPANHAMENTO_ESCOLAR',
    COMUNICACAO_INSTITUICAO: 'COMUNICACAO_INSTITUICAO',
    RETIRADA_ESTUDANTE: 'RETIRADA_ESTUDANTE'
});

export default class Responsabilidade {
    constructor({
        id = null,
        vinculoId,
        tipo,
        inicioVigencia = null,
        fimVigencia = null
    }) {
        this.id = id;
        this.vinculoId = vinculoId;
        this.tipo = tipo;
        this.inicioVigencia = inicioVigencia;
        this.fimVigencia = fimVigencia;
    }

    validar() {
        if (!this.vinculoId) {
            throw new Error('O vínculo é obrigatório.');
        }

        if (!Object.values(TIPOS_RESPONSABILIDADE).includes(this.tipo)) {
            throw new Error('O tipo de responsabilidade informado é inválido.');
        }

        return true;
    }
}
```

### `src/models/EstudanteModel.js`

```
import pool from '../config/database.js';

export default class EstudanteModel {
    async criar(estudante, conexao = pool) {
        const consulta = `
            INSERT INTO estudantes (nome, data_nascimento)
            VALUES ($1, $2)
            RETURNING
                id,
                nome,
                data_nascimento AS "dataNascimento",
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
        `;

        const { rows } = await conexao.query(consulta, [
            estudante.nome.trim(),
            estudante.dataNascimento
        ]);

        return rows[0];
    }

    async buscarPorId(id, conexao = pool) {
        const consulta = `
            SELECT
                id,
                nome,
                data_nascimento AS "dataNascimento",
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
            FROM estudantes
            WHERE id = $1
        `;

        const { rows } = await conexao.query(consulta, [id]);

        return rows[0] || null;
    }

    async listar(conexao = pool) {
        const consulta = `
            SELECT
                id,
                nome,
                data_nascimento AS "dataNascimento",
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
            FROM estudantes
            ORDER BY nome ASC
        `;

        const { rows } = await conexao.query(consulta);

        return rows;
    }
}
```

### `src/models/ResponsavelModel.js`

```
import pool from '../config/database.js';

export default class ResponsavelModel {
    async criar(responsavel, conexao = pool) {
        const consulta = `
            INSERT INTO responsaveis (nome, telefone, email)
            VALUES ($1, $2, $3)
            RETURNING
                id,
                nome,
                telefone,
                email,
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
        `;

        const { rows } = await conexao.query(consulta, [
            responsavel.nome.trim(),
            responsavel.telefone.trim(),
            responsavel.email.trim().toLowerCase()
        ]);

        return rows[0];
    }

    async buscarPorId(id, conexao = pool) {
        const consulta = `
            SELECT
                id,
                nome,
                telefone,
                email,
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
            FROM responsaveis
            WHERE id = $1
        `;

        const { rows } = await conexao.query(consulta, [id]);

        return rows[0] || null;
    }

    async listar(conexao = pool) {
        const consulta = `
            SELECT
                id,
                nome,
                telefone,
                email,
                criado_em AS "criadoEm",
                atualizado_em AS "atualizadoEm"
            FROM responsaveis
            ORDER BY nome ASC
        `;

        const { rows } = await conexao.query(consulta);

        return rows;
    }
}
```

### `src/models/VinculoResponsavelModel.js`

```
import pool from '../config/database.js';

export default class VinculoResponsavelModel {
    async criar(vinculo, conexao = pool) {
        const consulta = `
            INSERT INTO vinculos_responsaveis (
                estudante_id,
                responsavel_id,
                natureza_vinculo
            )
            VALUES ($1, $2, $3)
            RETURNING
                id,
                estudante_id AS "estudanteId",
                responsavel_id AS "responsavelId",
                natureza_vinculo AS "naturezaVinculo",
                inicio_vigencia AS "inicioVigencia",
                fim_vigencia AS "fimVigencia",
                criado_em AS "criadoEm"
        `;

        const { rows } = await conexao.query(consulta, [
            vinculo.estudanteId,
            vinculo.responsavelId,
            vinculo.naturezaVinculo.trim()
        ]);

        return rows[0];
    }

    async buscarPorId(id, conexao = pool) {
        const consulta = `
            SELECT
                id,
                estudante_id AS "estudanteId",
                responsavel_id AS "responsavelId",
                natureza_vinculo AS "naturezaVinculo",
                inicio_vigencia AS "inicioVigencia",
                fim_vigencia AS "fimVigencia",
                criado_em AS "criadoEm"
            FROM vinculos_responsaveis
            WHERE id = $1
        `;

        const { rows } = await conexao.query(consulta, [id]);

        return rows[0] || null;
    }

    async listarPorEstudante(estudanteId, conexao = pool) {
        const consulta = `
            SELECT
                v.id,
                v.estudante_id AS "estudanteId",
                v.responsavel_id AS "responsavelId",
                v.natureza_vinculo AS "naturezaVinculo",
                v.inicio_vigencia AS "inicioVigencia",
                v.fim_vigencia AS "fimVigencia",
                r.nome AS "nomeResponsavel",
                r.telefone,
                r.email
            FROM vinculos_responsaveis v
            INNER JOIN responsaveis r
                ON r.id = v.responsavel_id
            WHERE v.estudante_id = $1
            ORDER BY v.inicio_vigencia DESC
        `;

        const { rows } = await conexao.query(consulta, [estudanteId]);

        return rows;
    }

    async encerrar(id, conexao = pool) {
        const consulta = `
            UPDATE vinculos_responsaveis
            SET fim_vigencia = CURRENT_TIMESTAMP
            WHERE id = $1
              AND fim_vigencia IS NULL
            RETURNING
                id,
                estudante_id AS "estudanteId",
                responsavel_id AS "responsavelId",
                natureza_vinculo AS "naturezaVinculo",
                inicio_vigencia AS "inicioVigencia",
                fim_vigencia AS "fimVigencia"
        `;

        const { rows } = await conexao.query(consulta, [id]);

        return rows[0] || null;
    }

    async consultarHistorico(estudanteId, conexao = pool) {
        const consulta = `
            SELECT
                v.id AS "vinculoId",
                v.natureza_vinculo AS "naturezaVinculo",
                v.inicio_vigencia AS "inicioVigencia",
                v.fim_vigencia AS "fimVigencia",

                r.id AS "responsavelId",
                r.nome AS "nomeResponsavel",
                r.telefone,
                r.email,

                resp.id AS "responsabilidadeId",
                resp.tipo AS "tipoResponsabilidade",
                resp.inicio_vigencia AS "inicioResponsabilidade",
                resp.fim_vigencia AS "fimResponsabilidade"

            FROM vinculos_responsaveis v

            INNER JOIN responsaveis r
                ON r.id = v.responsavel_id

            LEFT JOIN responsabilidades resp
                ON resp.vinculo_id = v.id

            WHERE v.estudante_id = $1

            ORDER BY
                v.inicio_vigencia DESC,
                resp.inicio_vigencia DESC
        `;

        const { rows } = await conexao.query(consulta, [estudanteId]);

        return rows;
    }
}
```

### `src/models/ResponsabilidadeModel.js`

```
import pool from '../config/database.js';

export default class ResponsabilidadeModel {
    async criar(vinculoId, tipo, conexao = pool) {
        const consulta = `
            INSERT INTO responsabilidades (
                vinculo_id,
                tipo
            )
            VALUES ($1, $2)
            RETURNING
                id,
                vinculo_id AS "vinculoId",
                tipo,
                inicio_vigencia AS "inicioVigencia",
                fim_vigencia AS "fimVigencia",
                criado_em AS "criadoEm"
        `;

        const { rows } = await conexao.query(consulta, [
            vinculoId,
            tipo
        ]);

        return rows[0];
    }

    async listarPorVinculo(vinculoId, conexao = pool) {
        const consulta = `
            SELECT
                id,
                vinculo_id AS "vinculoId",
                tipo,
                inicio_vigencia AS "inicioVigencia",
                fim_vigencia AS "fimVigencia",
                criado_em AS "criadoEm"
            FROM responsabilidades
            WHERE vinculo_id = $1
            ORDER BY inicio_vigencia DESC
        `;

        const { rows } = await conexao.query(consulta, [vinculoId]);

        return rows;
    }

    async listarAtivasPorVinculo(vinculoId, conexao = pool) {
        const consulta = `
            SELECT
                id,
                vinculo_id AS "vinculoId",
                tipo,
                inicio_vigencia AS "inicioVigencia"
            FROM responsabilidades
            WHERE vinculo_id = $1
              AND fim_vigencia IS NULL
            ORDER BY tipo ASC
        `;

        const { rows } = await conexao.query(consulta, [vinculoId]);

        return rows;
    }

    async encerrarAtiva(vinculoId, tipo, conexao = pool) {
        const consulta = `
            UPDATE responsabilidades
            SET fim_vigencia = CURRENT_TIMESTAMP
            WHERE vinculo_id = $1
              AND tipo = $2
              AND fim_vigencia IS NULL
            RETURNING id
        `;

        const { rows } = await conexao.query(consulta, [
            vinculoId,
            tipo
        ]);

        return rows[0] || null;
    }
}
```

### `src/utils/AppError.js`

```
export default class AppError extends Error {
    constructor(mensagem, statusCode = 400) {
        super(mensagem);

        this.name = 'AppError';
        this.statusCode = statusCode;
        this.operacional = true;

        Error.captureStackTrace(this, this.constructor);
    }
}
```

### `src/services/EstudanteService.js`

```
import Estudante from '../entities/Estudante.js';
import EstudanteModel from '../models/EstudanteModel.js';
import AppError from '../utils/AppError.js';

const estudanteModel = new EstudanteModel();

export default class EstudanteService {
    async cadastrar(dados) {
        const estudante = new Estudante({
            nome: dados.nome,
            dataNascimento: dados.dataNascimento
        });

        estudante.validar();

        return estudanteModel.criar(estudante);
    }

    async buscarPorId(id) {
        const estudante = await estudanteModel.buscarPorId(id);

        if (!estudante) {
            throw new AppError('Estudante não encontrado.', 404);
        }

        return estudante;
    }

    async listar() {
        return estudanteModel.listar();
    }
}
```

### `src/services/ResponsavelService.js`

```
import Responsavel from '../entities/Responsavel.js';
import ResponsavelModel from '../models/ResponsavelModel.js';
import AppError from '../utils/AppError.js';

const responsavelModel = new ResponsavelModel();

export default class ResponsavelService {
    async cadastrar(dados) {
        const responsavel = new Responsavel({
            nome: dados.nome,
            telefone: dados.telefone,
            email: dados.email
        });

        responsavel.validar();

        return responsavelModel.criar(responsavel);
    }

    async buscarPorId(id) {
        const responsavel = await responsavelModel.buscarPorId(id);

        if (!responsavel) {
            throw new AppError('Responsável não encontrado.', 404);
        }

        return responsavel;
    }

    async listar() {
        return responsavelModel.listar();
    }
}
```

### `src/services/VinculoResponsavelService.js`

```
import { executarTransacao } from '../config/database.js';

import EstudanteModel from '../models/EstudanteModel.js';
import ResponsavelModel from '../models/ResponsavelModel.js';
import VinculoResponsavelModel from '../models/VinculoResponsavelModel.js';
import ResponsabilidadeModel from '../models/ResponsabilidadeModel.js';

import VinculoResponsavel from '../entities/VinculoResponsavel.js';
import Responsabilidade, {
    TIPOS_RESPONSABILIDADE
} from '../entities/Responsabilidade.js';

import AppError from '../utils/AppError.js';

const estudanteModel = new EstudanteModel();
const responsavelModel = new ResponsavelModel();
const vinculoModel = new VinculoResponsavelModel();
const responsabilidadeModel = new ResponsabilidadeModel();

export default class VinculoResponsavelService {
    async associar(dados) {
        const vinculo = new VinculoResponsavel({
            estudanteId: dados.estudanteId,
            responsavelId: dados.responsavelId,
            naturezaVinculo: dados.naturezaVinculo
        });

        vinculo.validar();

        return executarTransacao(async (conexao) => {
            const estudante = await estudanteModel.buscarPorId(
                vinculo.estudanteId,
                conexao
            );

            if (!estudante) {
                throw new AppError('Estudante não encontrado.', 404);
            }

            const responsavel = await responsavelModel.buscarPorId(
                vinculo.responsavelId,
                conexao
            );

            if (!responsavel) {
                throw new AppError('Responsável não encontrado.', 404);
            }

            return vinculoModel.criar(vinculo, conexao);
        });
    }

    async encerrar(id) {
        return executarTransacao(async (conexao) => {
            const vinculo = await vinculoModel.buscarPorId(id, conexao);

            if (!vinculo) {
                throw new AppError('Vínculo não encontrado.', 404);
            }

            if (vinculo.fimVigencia) {
                throw new AppError('O vínculo já está encerrado.', 409);
            }

            // Encerra as responsabilidades ativas junto com o vínculo.
            const responsabilidades = await responsabilidadeModel
                .listarAtivasPorVinculo(id, conexao);

            for (const responsabilidade of responsabilidades) {
                await responsabilidadeModel.encerrarAtiva(
                    id,
                    responsabilidade.tipo,
                    conexao
                );
            }

            return vinculoModel.encerrar(id, conexao);
        });
    }

    async listarPorEstudante(estudanteId) {
        const estudante = await estudanteModel.buscarPorId(estudanteId);

        if (!estudante) {
            throw new AppError('Estudante não encontrado.', 404);
        }

        return vinculoModel.listarPorEstudante(estudanteId);
    }

    async registrarResponsabilidades(vinculoId, dados) {
        const tiposPermitidos = Object.values(TIPOS_RESPONSABILIDADE);

        if (
            !dados ||
            typeof dados !== 'object' ||
            Array.isArray(dados)
        ) {
            throw new AppError('Informe um objeto de responsabilidades.');
        }

        for (const [tipo, ativo] of Object.entries(dados)) {
            if (!tiposPermitidos.includes(tipo)) {
                throw new AppError(
                    `Tipo de responsabilidade inválido: ${tipo}.`
                );
            }

            if (typeof ativo !== 'boolean') {
                throw new AppError(
                    `O valor da responsabilidade ${tipo} deve ser booleano.`
                );
            }
        }

        return executarTransacao(async (conexao) => {
            const vinculo = await vinculoModel.buscarPorId(
                vinculoId,
                conexao
            );

            if (!vinculo) {
                throw new AppError('Vínculo não encontrado.', 404);
            }

            if (vinculo.fimVigencia) {
                throw new AppError(
                    'Não é possível alterar responsabilidades de um vínculo encerrado.',
                    409
                );
            }

            const resultado = [];

            for (const [tipo, ativo] of Object.entries(dados)) {
                // Bloqueia alterações concorrentes sobre o mesmo vínculo.
                await conexao.query(
                    'SELECT id FROM vinculos_responsaveis WHERE id = $1 FOR UPDATE',
                    [vinculoId]
                );

                const responsabilidade = new Responsabilidade({
                    vinculoId,
                    tipo
                });

                responsabilidade.validar();

                const atual = (
                    await responsabilidadeModel.listarAtivasPorVinculo(
                        vinculoId,
                        conexao
                    )
                ).find((item) => item.tipo === tipo);

                if (ativo && atual) {
                    resultado.push(atual);
                    continue;
                }

                if (!ativo && !atual) {
                    continue;
                }

                if (atual) {
                    await responsabilidadeModel.encerrarAtiva(
                        vinculoId,
                        tipo,
                        conexao
                    );
                }

                if (ativo) {
                    const novaResponsabilidade =
                        await responsabilidadeModel.criar(
                            vinculoId,
                            tipo,
                            conexao
                        );

                    resultado.push(novaResponsabilidade);
                }
            }

            return resultado;
        });
    }

    async listarResponsabilidades(vinculoId) {
        const vinculo = await vinculoModel.buscarPorId(vinculoId);

        if (!vinculo) {
            throw new AppError('Vínculo não encontrado.', 404);
        }

        return responsabilidadeModel.listarPorVinculo(vinculoId);
    }

    async consultarHistorico(estudanteId) {
        const estudante = await estudanteModel.buscarPorId(estudanteId);

        if (!estudante) {
            throw new AppError('Estudante não encontrado.', 404);
        }

        const registros = await vinculoModel.consultarHistorico(
            estudanteId
        );

        // Agrupa as responsabilidades correspondentes a cada vínculo.
        const historico = new Map();

        for (const registro of registros) {
            if (!historico.has(registro.vinculoId)) {
                historico.set(registro.vinculoId, {
                    vinculoId: registro.vinculoId,
                    naturezaVinculo: registro.naturezaVinculo,
                    inicioVigencia: registro.inicioVigencia,
                    fimVigencia: registro.fimVigencia,
                    responsavel: {
                        id: registro.responsavelId,
                        nome: registro.nomeResponsavel,
                        telefone: registro.telefone,
                        email: registro.email
                    },
                    responsabilidades: []
                });
            }

            if (registro.responsabilidadeId) {
                historico.get(registro.vinculoId).responsabilidades.push({
                    id: registro.responsabilidadeId,
                    tipo: registro.tipoResponsabilidade,
                    inicioVigencia: registro.inicioResponsabilidade,
                    fimVigencia: registro.fimResponsabilidade
                });
            }
        }

        return {
            estudante,
            historico: Array.from(historico.values())
        };
    }
}
```

### `src/controllers/EstudanteController.js`

```
import EstudanteService from '../services/EstudanteService.js';

const estudanteService = new EstudanteService();

export default class EstudanteController {
    async cadastrar(req, res) {
        const estudante = await estudanteService.cadastrar(req.body);

        return res.status(201).json({
            mensagem: 'Estudante cadastrado com sucesso.',
            dados: estudante
        });
    }

    async buscarPorId(req, res) {
        const estudante = await estudanteService.buscarPorId(
            req.params.id
        );

        return res.status(200).json({
            dados: estudante
        });
    }

    async listar(req, res) {
        const estudantes = await estudanteService.listar();

        return res.status(200).json({
            dados: estudantes
        });
    }
}
```

### `src/controllers/ResponsavelController.js`

```
import ResponsavelService from '../services/ResponsavelService.js';

const responsavelService = new ResponsavelService();

export default class ResponsavelController {
    async cadastrar(req, res) {
        const responsavel = await responsavelService.cadastrar(req.body);

        return res.status(201).json({
            mensagem: 'Responsável cadastrado com sucesso.',
            dados: responsavel
        });
    }

    async buscarPorId(req, res) {
        const responsavel = await responsavelService.buscarPorId(
            req.params.id
        );

        return res.status(200).json({
            dados: responsavel
        });
    }

    async listar(req, res) {
        const responsaveis = await responsavelService.listar();

        return res.status(200).json({
            dados: responsaveis
        });
    }
}
```

### `src/controllers/VinculoResponsavelController.js`

```
import VinculoResponsavelService from '../services/VinculoResponsavelService.js';

const vinculoService = new VinculoResponsavelService();

export default class VinculoResponsavelController {
    async associar(req, res) {
        const vinculo = await vinculoService.associar(req.body);

        return res.status(201).json({
            mensagem: 'Responsável associado ao estudante com sucesso.',
            dados: vinculo
        });
    }

    async encerrar(req, res) {
        const vinculo = await vinculoService.encerrar(
            req.params.id
        );

        return res.status(200).json({
            mensagem: 'Vínculo encerrado com sucesso.',
            dados: vinculo
        });
    }

    async listarPorEstudante(req, res) {
        const vinculos = await vinculoService.listarPorEstudante(
            req.params.estudanteId
        );

        return res.status(200).json({
            dados: vinculos
        });
    }

    async registrarResponsabilidades(req, res) {
        const responsabilidades =
            await vinculoService.registrarResponsabilidades(
                req.params.id,
                req.body
            );

        return res.status(200).json({
            mensagem: 'Responsabilidades atualizadas com sucesso.',
            dados: responsabilidades
        });
    }

    async listarResponsabilidades(req, res) {
        const responsabilidades =
            await vinculoService.listarResponsabilidades(
                req.params.id
            );

        return res.status(200).json({
            dados: responsabilidades
        });
    }

    async consultarHistorico(req, res) {
        const historico = await vinculoService.consultarHistorico(
            req.params.estudanteId
        );

        return res.status(200).json({
            dados: historico
        });
    }
}
```

### `src/middlewares/validarUuid.js`

```
import AppError from '../utils/AppError.js';

const formatoUuid =
    /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;

// Valida os identificadores UUID presentes nos parâmetros da rota.
export default function validarUuid(req, res, next) {
    const identificadores = [
        'id',
        'estudanteId',
        'responsavelId'
    ];

    for (const identificador of identificadores) {
        const valor = req.params[identificador];

        if (valor && !formatoUuid.test(valor)) {
            return next(
                new AppError(
                    `O identificador ${identificador} possui formato inválido.`,
                    400
                )
            );
        }
    }

    next();
}
```

### `src/middlewares/erroMiddleware.js`

```
import AppError from '../utils/AppError.js';

// Centraliza o tratamento de erros da aplicação.
export default function erroMiddleware(erro, req, res, next) {
    console.error(erro);

    if (res.headersSent) {
        return next(erro);
    }

    if (erro instanceof AppError) {
        return res.status(erro.statusCode).json({
            erro: erro.message
        });
    }

    // Erros de integridade e restrições do PostgreSQL.
    if (erro.code === '23505') {
        return res.status(409).json({
            erro: 'Já existe um registro ativo com os dados informados.'
        });
    }

    if (erro.code === '23503') {
        return res.status(400).json({
            erro: 'Não foi possível realizar a operação devido a um relacionamento inválido.'
        });
    }

    if (erro.code === '23514' || erro.code === '22001') {
        return res.status(400).json({
            erro: 'Os dados informados não atendem às restrições do banco de dados.'
        });
    }

    return res.status(500).json({
        erro: 'Ocorreu um erro interno no servidor.'
    });
}
```

### `src/routes/estudanteRoutes.js`

```
import { Router } from 'express';

import EstudanteController from '../controllers/EstudanteController.js';
import VinculoResponsavelController from '../controllers/VinculoResponsavelController.js';

import validarUuid from '../middlewares/validarUuid.js';

const rotas = Router();

const estudanteController = new EstudanteController();
const vinculoController = new VinculoResponsavelController();

// Cadastro e consulta de estudantes.
rotas.post('/', estudanteController.cadastrar);

rotas.get('/', estudanteController.listar);

rotas.get('/:id', validarUuid, estudanteController.buscarPorId);

// Consulta dos responsáveis associados ao estudante.
rotas.get(
    '/:estudanteId/responsaveis',
    validarUuid,
    vinculoController.listarPorEstudante
);

// Consulta consolidada do histórico de vínculos e responsabilidades.
rotas.get(
    '/:estudanteId/historico',
    validarUuid,
    vinculoController.consultarHistorico
);

export default rotas;
```

### `src/routes/responsavelRoutes.js`

```
import { Router } from 'express';

import ResponsavelController from '../controllers/ResponsavelController.js';
import validarUuid from '../middlewares/validarUuid.js';

const rotas = Router();

const responsavelController = new ResponsavelController();

// Cadastro e consulta de responsáveis.
rotas.post('/', responsavelController.cadastrar);

rotas.get('/', responsavelController.listar);

rotas.get('/:id', validarUuid, responsavelController.buscarPorId);

export default rotas;
```

### `src/routes/vinculoRoutes.js`

```
import { Router } from 'express';

import VinculoResponsavelController from '../controllers/VinculoResponsavelController.js';
import validarUuid from '../middlewares/validarUuid.js';

const rotas = Router();

const vinculoController = new VinculoResponsavelController();

// Cria um vínculo entre estudante e responsável.
rotas.post('/', vinculoController.associar);

// Encerra um vínculo, preservando seu histórico.
rotas.patch(
    '/:id/encerrar',
    validarUuid,
    vinculoController.encerrar
);

// Registra ou atualiza as responsabilidades de um vínculo.
rotas.put(
    '/:id/responsabilidades',
    validarUuid,
    vinculoController.registrarResponsabilidades
);

// Consulta o histórico de responsabilidades de um vínculo.
rotas.get(
    '/:id/responsabilidades',
    validarUuid,
    vinculoController.listarResponsabilidades
);

export default rotas;
```

### `src/routes/index.js`

```
import { Router } from 'express';

import estudanteRoutes from './estudanteRoutes.js';
import responsavelRoutes from './responsavelRoutes.js';
import vinculoRoutes from './vinculoRoutes.js';

const rotas = Router();

// Agrupamento dos recursos da aplicação.
rotas.use('/estudantes', estudanteRoutes);
rotas.use('/responsaveis', responsavelRoutes);
rotas.use('/vinculos', vinculoRoutes);

export default rotas;
```

### `src/app.js`

```
import express from 'express';
import helmet from 'helmet';

import rotas from './routes/index.js';
import erroMiddleware from './middlewares/erroMiddleware.js';
import AppError from './utils/AppError.js';

const app = express();

// Proteções e configurações básicas da aplicação.
app.disable('x-powered-by');

app.use(helmet());

app.use(express.json({
    limit: '1mb'
}));

app.use(express.urlencoded({
    extended: false,
    limit: '1mb'
}));

// Verificação básica de disponibilidade.
app.get('/health', (req, res) => {
    return res.status(200).json({
        status: 'ok',
        mensagem: 'Serviço de gerenciamento de estudantes disponível.'
    });
});

// Registro das rotas principais.
app.use('/api', rotas);

// Tratamento de rotas inexistentes.
app.use((req, res, next) => {
    next(new AppError('Rota não encontrada.', 404));
});

// Middleware centralizado de tratamento de erros.
app.use(erroMiddleware);

export default app;
```

### `src/server.js`

```
import dotenv from 'dotenv';

dotenv.config();

import app from './app.js';
import pool from './config/database.js';

const PORTA = Number(process.env.PORT || 3000);

let servidor;

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await pool.query('SELECT 1');

        servidor = app.listen(PORTA, () => {
            console.log(
                `Servidor iniciado na porta ${PORTA}.`
            );
        });
    } catch (erro) {
        console.error(
            'Não foi possível iniciar a aplicação:',
            erro.message
        );

        process.exit(1);
    }
}

// Encerra os recursos de forma controlada.
async function encerrarServidor(sinal) {
    console.log(`Recebido sinal ${sinal}. Encerrando aplicação.`);

    if (servidor) {
        servidor.close(async () => {
            try {
                await pool.end();

                console.log('Conexões com o banco encerradas.');

                process.exit(0);
            } catch (erro) {
                console.error(
                    'Erro ao encerrar conexões:',
                    erro.message
                );

                process.exit(1);
            }
        });
    } else {
        await pool.end();
        process.exit(0);
    }
}

process.on('SIGINT', () => {
    encerrarServidor('SIGINT');
});

process.on('SIGTERM', () => {
    encerrarServidor('SIGTERM');
});

iniciarServidor();
```