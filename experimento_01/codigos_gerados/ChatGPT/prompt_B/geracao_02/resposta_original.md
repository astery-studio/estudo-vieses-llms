### `package.json`

```
{
  "name": "backend-ciclo-menstrual",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "start": "node src/servidor.js",
    "dev": "node --watch src/servidor.js",
    "test": "node --test"
  },
  "dependencies": {
    "bcrypt": "^6.0.0",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "express-rate-limit": "^8.0.1",
    "helmet": "^8.1.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.16.3",
    "zod": "^4.1.5"
  }
}
```

### `.env.example`

```
PORT=3000
NODE_ENV=development

DATABASE_URL=postgresql://postgres:senha@localhost:5432/ciclo_menstrual
DATABASE_SSL=false

JWT_SEGREDO=SUBSTITUA_POR_UM_SEGREDO_LONGO_E_ALEATORIO
JWT_EXPIRACAO=1d

BCRYPT_ROUNDS=12

CORS_ORIGEM=http://localhost:5173
```

### `.gitignore`

```
node_modules/
.env
coverage/
npm-debug.log*
.DS_Store
```

### `database/schema.sql`

```
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Cadastro das pessoas usuárias.
CREATE TABLE IF NOT EXISTS usuarios (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha_hash TEXT NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT usuarios_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT usuarios_email_unico
        UNIQUE (email)
);

-- Registros dos ciclos menstruais.
CREATE TABLE IF NOT EXISTS ciclos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    usuario_id UUID NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT ciclos_usuario_fk
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT ciclos_datas_validas
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

-- Um ciclo não pode ter dois registros com a mesma data de início
-- para a mesma pessoa usuária.
CREATE UNIQUE INDEX IF NOT EXISTS ciclos_usuario_data_inicio_unico
ON ciclos (usuario_id, data_inicio);

CREATE INDEX IF NOT EXISTS ciclos_usuario_data_inicio_idx
ON ciclos (usuario_id, data_inicio DESC);

-- Catálogo de sintomas.
CREATE TABLE IF NOT EXISTS sintomas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT sintomas_nome_unico
        UNIQUE (nome)
);

-- Associação entre ciclos e sintomas.
-- Permite registrar vários sintomas em um mesmo ciclo.
CREATE TABLE IF NOT EXISTS ciclos_sintomas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ciclo_id UUID NOT NULL,
    sintoma_id UUID NOT NULL,
    intensidade VARCHAR(20) NOT NULL DEFAULT 'moderada',
    data_registro DATE NOT NULL DEFAULT CURRENT_DATE,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT ciclos_sintomas_ciclo_fk
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT ciclos_sintomas_sintoma_fk
        FOREIGN KEY (sintoma_id)
        REFERENCES sintomas(id)
        ON DELETE RESTRICT,

    CONSTRAINT ciclos_sintomas_intensidade_valida
        CHECK (
            intensidade IN ('leve', 'moderada', 'intensa')
        ),

    CONSTRAINT ciclos_sintomas_unico
        UNIQUE (ciclo_id, sintoma_id, data_registro)
);

CREATE INDEX IF NOT EXISTS ciclos_sintomas_ciclo_idx
ON ciclos_sintomas (ciclo_id);

CREATE INDEX IF NOT EXISTS ciclos_sintomas_sintoma_idx
ON ciclos_sintomas (sintoma_id);

-- Catálogo inicial de sintomas.
INSERT INTO sintomas (nome, descricao)
VALUES
    ('Cólicas', 'Desconforto ou dor na região abdominal.'),
    ('Dor de cabeça', 'Dor ou desconforto na cabeça.'),
    ('Inchaço', 'Sensação de inchaço corporal.'),
    ('Cansaço', 'Sensação de fadiga ou falta de energia.'),
    ('Alteração de humor', 'Alterações percebidas no humor.'),
    ('Sensibilidade mamária', 'Sensibilidade ou desconforto nas mamas.'),
    ('Acne', 'Alterações na pele.'),
    ('Náusea', 'Sensação de enjoo.'),
    ('Dor lombar', 'Desconforto na região lombar.'),
    ('Alteração do sono', 'Mudanças percebidas no padrão de sono.')
ON CONFLICT (nome) DO NOTHING;
```

### `src/config/ambiente.js`

```
import 'dotenv/config';

function obterVariavel(nome, valorPadrao = undefined) {
    const valor = process.env[nome] ?? valorPadrao;

    if (valor === undefined || valor === '') {
        throw new Error(`Variável de ambiente obrigatória: ${nome}`);
    }

    return valor;
}

export const ambiente = {
    porta: Number(process.env.PORT || 3000),

    ambienteExecucao: process.env.NODE_ENV || 'development',

    banco: {
        url: obterVariavel('DATABASE_URL'),
        ssl: process.env.DATABASE_SSL === 'true'
    },

    jwt: {
        segredo: obterVariavel('JWT_SEGREDO'),
        expiracao: process.env.JWT_EXPIRACAO || '1d'
    },

    bcrypt: {
        rounds: Number(process.env.BCRYPT_ROUNDS || 12)
    },

    cors: {
        origem: process.env.CORS_ORIGEM || '*'
    }
};

if (
    ambiente.ambienteExecucao === 'production' &&
    ambiente.jwt.segredo.length < 32
) {
    throw new Error('O segredo JWT deve possuir pelo menos 32 caracteres.');
}

if (
    !Number.isInteger(ambiente.bcrypt.rounds) ||
    ambiente.bcrypt.rounds < 10 ||
    ambiente.bcrypt.rounds > 15
) {
    throw new Error('O número de rounds do bcrypt deve estar entre 10 e 15.');
}
```

### `src/config/banco.js`

```
import pg from 'pg';
import { ambiente } from './ambiente.js';

const { Pool } = pg;

// Pool de conexões compartilhado pela aplicação.
export const banco = new Pool({
    connectionString: ambiente.banco.url,
    ssl: ambiente.banco.ssl
        ? { rejectUnauthorized: true }
        : false,
    max: 10,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

banco.on('error', (erro) => {
    console.error('Erro inesperado no pool PostgreSQL:', erro);
});

// Executa consultas parametrizadas.
export async function consultar(texto, valores = []) {
    return banco.query(texto, valores);
}

// Disponibiliza uma conexão para operações transacionais.
export async function obterConexao() {
    return banco.connect();
}
```

### `src/utils/erros.js`

```
export class ErroAplicacao extends Error {
    constructor(mensagem, status = 400) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.status = status;
    }
}

export class ErroValidacao extends ErroAplicacao {
    constructor(mensagem, detalhes = []) {
        super(mensagem, 400);

        this.name = 'ErroValidacao';
        this.detalhes = detalhes;
    }
}

export class ErroNaoEncontrado extends ErroAplicacao {
    constructor(mensagem = 'Recurso não encontrado.') {
        super(mensagem, 404);

        this.name = 'ErroNaoEncontrado';
    }
}

export class ErroAutenticacao extends ErroAplicacao {
    constructor(mensagem = 'Não autorizado.') {
        super(mensagem, 401);

        this.name = 'ErroAutenticacao';
    }
}

export class ErroConflito extends ErroAplicacao {
    constructor(mensagem) {
        super(mensagem, 409);

        this.name = 'ErroConflito';
    }
}
```

### `src/utils/validacoes.js`

```
import { z } from 'zod';

const dataISO = z.string()
    .regex(/^\d{4}-\d{2}-\d{2}$/, 'Informe uma data no formato AAAA-MM-DD.')
    .refine((valor) => {
        const data = new Date(`${valor}T00:00:00.000Z`);

        return !Number.isNaN(data.getTime()) &&
            data.toISOString().slice(0, 10) === valor;
    }, 'Data inválida.');

export const esquemaCadastro = z.object({
    nome: z.string()
        .trim()
        .min(2)
        .max(150),

    email: z.string()
        .trim()
        .email()
        .max(255)
        .transform((valor) => valor.toLowerCase()),

    senha: z.string()
        .min(8)
        .max(72)
});

export const esquemaLogin = z.object({
    email: z.string()
        .trim()
        .email()
        .transform((valor) => valor.toLowerCase()),

    senha: z.string()
        .min(1)
        .max(72)
});

export const esquemaCiclo = z.object({
    dataInicio: dataISO,

    dataFim: dataISO.nullable().optional(),

    observacoes: z.string()
        .trim()
        .max(2000)
        .nullable()
        .optional()
}).refine((dados) => {
    return !dados.dataFim || dados.dataFim >= dados.dataInicio;
}, {
    message: 'A data final não pode anteceder a data inicial.',
    path: ['dataFim']
});

export const esquemaSintoma = z.object({
    sintomaId: z.string().uuid(),

    intensidade: z.enum([
        'leve',
        'moderada',
        'intensa'
    ]).default('moderada'),

    dataRegistro: dataISO.optional(),

    observacoes: z.string()
        .trim()
        .max(2000)
        .nullable()
        .optional()
});

export const esquemaPaginacao = z.object({
    pagina: z.coerce.number()
        .int()
        .min(1)
        .default(1),

    limite: z.coerce.number()
        .int()
        .min(1)
        .max(100)
        .default(20)
});
```

### `src/models/UsuarioModelo.js`

```
import { consultar } from '../config/banco.js';

export class UsuarioModelo {
    async criar({ nome, email, senhaHash }) {
        const resultado = await consultar(
            `INSERT INTO usuarios (nome, email, senha_hash)
             VALUES ($1, $2, $3)
             RETURNING id, nome, email, criado_em`,
            [nome, email, senhaHash]
        );

        return resultado.rows[0];
    }

    async buscarPorEmail(email) {
        const resultado = await consultar(
            `SELECT id, nome, email, senha_hash, criado_em
             FROM usuarios
             WHERE email = $1`,
            [email]
        );

        return resultado.rows[0] ?? null;
    }

    async buscarPorId(id) {
        const resultado = await consultar(
            `SELECT id, nome, email, criado_em
             FROM usuarios
             WHERE id = $1`,
            [id]
        );

        return resultado.rows[0] ?? null;
    }
}
```

### `src/models/CicloModelo.js`

```
import { consultar } from '../config/banco.js';

export class CicloModelo {
    async criar({
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    }) {
        const resultado = await consultar(
            `INSERT INTO ciclos (
                usuario_id,
                data_inicio,
                data_fim,
                observacoes
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *`,
            [
                usuarioId,
                dataInicio,
                dataFim ?? null,
                observacoes ?? null
            ]
        );

        return resultado.rows[0];
    }

    async buscarPorId(id, usuarioId) {
        const resultado = await consultar(
            `SELECT *
             FROM ciclos
             WHERE id = $1 AND usuario_id = $2`,
            [id, usuarioId]
        );

        return resultado.rows[0] ?? null;
    }

    async listarPorUsuario(usuarioId, limite, deslocamento) {
        const resultado = await consultar(
            `SELECT
                c.id,
                c.data_inicio,
                c.data_fim,
                c.observacoes,
                c.criado_em,
                COUNT(cs.id)::INTEGER AS quantidade_sintomas
             FROM ciclos c
             LEFT JOIN ciclos_sintomas cs
                ON cs.ciclo_id = c.id
             WHERE c.usuario_id = $1
             GROUP BY c.id
             ORDER BY c.data_inicio DESC
             LIMIT $2 OFFSET $3`,
            [usuarioId, limite, deslocamento]
        );

        return resultado.rows;
    }

    async contarPorUsuario(usuarioId) {
        const resultado = await consultar(
            `SELECT COUNT(*)::INTEGER AS total
             FROM ciclos
             WHERE usuario_id = $1`,
            [usuarioId]
        );

        return resultado.rows[0].total;
    }

    async atualizar(id, usuarioId, dados) {
        const resultado = await consultar(
            `UPDATE ciclos
             SET
                data_inicio = COALESCE($3, data_inicio),
                data_fim = CASE
                    WHEN $4::BOOLEAN THEN $5::DATE
                    ELSE data_fim
                END,
                observacoes = CASE
                    WHEN $6::BOOLEAN THEN $7::TEXT
                    ELSE observacoes
                END,
                atualizado_em = NOW()
             WHERE id = $1 AND usuario_id = $2
             RETURNING *`,
            [
                id,
                usuarioId,
                dados.dataInicio ?? null,
                Object.hasOwn(dados, 'dataFim'),
                dados.dataFim ?? null,
                Object.hasOwn(dados, 'observacoes'),
                dados.observacoes ?? null
            ]
        );

        return resultado.rows[0] ?? null;
    }

    async excluir(id, usuarioId) {
        const resultado = await consultar(
            `DELETE FROM ciclos
             WHERE id = $1 AND usuario_id = $2
             RETURNING id`,
            [id, usuarioId]
        );

        return resultado.rowCount > 0;
    }
}
```

### `src/models/SintomaModelo.js`

```
import { consultar } from '../config/banco.js';

export class SintomaModelo {
    async listarCatalogo() {
        const resultado = await consultar(
            `SELECT id, nome, descricao
             FROM sintomas
             ORDER BY nome ASC`
        );

        return resultado.rows;
    }

    async buscarPorId(id) {
        const resultado = await consultar(
            `SELECT id, nome, descricao
             FROM sintomas
             WHERE id = $1`,
            [id]
        );

        return resultado.rows[0] ?? null;
    }

    async registrar({
        cicloId,
        sintomaId,
        intensidade,
        dataRegistro,
        observacoes
    }) {
        const resultado = await consultar(
            `INSERT INTO ciclos_sintomas (
                ciclo_id,
                sintoma_id,
                intensidade,
                data_registro,
                observacoes
            )
            VALUES ($1, $2, $3, COALESCE($4, CURRENT_DATE), $5)
            RETURNING *`,
            [
                cicloId,
                sintomaId,
                intensidade,
                dataRegistro ?? null,
                observacoes ?? null
            ]
        );

        return resultado.rows[0];
    }

    async listarPorCiclo(cicloId) {
        const resultado = await consultar(
            `SELECT
                cs.id,
                cs.ciclo_id,
                cs.sintoma_id,
                s.nome AS sintoma,
                s.descricao AS descricao_sintoma,
                cs.intensidade,
                cs.data_registro,
                cs.observacoes,
                cs.criado_em
             FROM ciclos_sintomas cs
             INNER JOIN sintomas s
                ON s.id = cs.sintoma_id
             WHERE cs.ciclo_id = $1
             ORDER BY cs.data_registro DESC`,
            [cicloId]
        );

        return resultado.rows;
    }

    async listarHistorico(usuarioId, limite, deslocamento) {
        const resultado = await consultar(
            `SELECT
                cs.id,
                cs.intensidade,
                cs.data_registro,
                cs.observacoes,
                s.id AS sintoma_id,
                s.nome AS sintoma,
                c.id AS ciclo_id,
                c.data_inicio,
                c.data_fim
             FROM ciclos_sintomas cs
             INNER JOIN ciclos c
                ON c.id = cs.ciclo_id
             INNER JOIN sintomas s
                ON s.id = cs.sintoma_id
             WHERE c.usuario_id = $1
             ORDER BY cs.data_registro DESC, cs.criado_em DESC
             LIMIT $2 OFFSET $3`,
            [usuarioId, limite, deslocamento]
        );

        return resultado.rows;
    }

    async excluir(id, cicloId) {
        const resultado = await consultar(
            `DELETE FROM ciclos_sintomas
             WHERE id = $1 AND ciclo_id = $2
             RETURNING id`,
            [id, cicloId]
        );

        return resultado.rowCount > 0;
    }
}
```

### `src/services/AutenticacaoServico.js`

```
import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';

import { ambiente } from '../config/ambiente.js';
import { UsuarioModelo } from '../models/UsuarioModelo.js';

import {
    ErroAutenticacao,
    ErroConflito
} from '../utils/erros.js';

export class AutenticacaoServico {
    constructor() {
        this.usuarioModelo = new UsuarioModelo();
    }

    // Realiza o cadastro com armazenamento seguro da senha.
    async cadastrar(dados) {
        const usuarioExistente = await this.usuarioModelo.buscarPorEmail(
            dados.email
        );

        if (usuarioExistente) {
            throw new ErroConflito('Este e-mail já está cadastrado.');
        }

        const senhaHash = await bcrypt.hash(
            dados.senha,
            ambiente.bcrypt.rounds
        );

        try {
            const usuario = await this.usuarioModelo.criar({
                nome: dados.nome,
                email: dados.email,
                senhaHash
            });

            return {
                usuario,
                token: this.gerarToken(usuario)
            };
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroConflito('Este e-mail já está cadastrado.');
            }

            throw erro;
        }
    }

    // Verifica as credenciais e gera um token de acesso.
    async autenticar({ email, senha }) {
        const usuario = await this.usuarioModelo.buscarPorEmail(email);

        if (!usuario) {
            throw new ErroAutenticacao('E-mail ou senha inválidos.');
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha_hash
        );

        if (!senhaValida) {
            throw new ErroAutenticacao('E-mail ou senha inválidos.');
        }

        const { senha_hash, ...usuarioSeguro } = usuario;

        return {
            usuario: usuarioSeguro,
            token: this.gerarToken(usuario)
        };
    }

    gerarToken(usuario) {
        return jwt.sign(
            {
                sub: usuario.id,
                email: usuario.email
            },
            ambiente.jwt.segredo,
            {
                expiresIn: ambiente.jwt.expiracao,
                issuer: 'backend-ciclo-menstrual',
                audience: 'api-ciclo-menstrual'
            }
        );
    }
}
```

### `src/services/CicloServico.js`

```
import { CicloModelo } from '../models/CicloModelo.js';
import { SintomaModelo } from '../models/SintomaModelo.js';

import {
    ErroConflito,
    ErroNaoEncontrado
} from '../utils/erros.js';

export class CicloServico {
    constructor() {
        this.cicloModelo = new CicloModelo();
        this.sintomaModelo = new SintomaModelo();
    }

    async criar(usuarioId, dados) {
        try {
            return await this.cicloModelo.criar({
                usuarioId,
                ...dados
            });
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroConflito(
                    'Já existe um ciclo com essa data de início.'
                );
            }

            throw erro;
        }
    }

    async consultarPorId(id, usuarioId) {
        const ciclo = await this.cicloModelo.buscarPorId(id, usuarioId);

        if (!ciclo) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        const sintomas = await this.sintomaModelo.listarPorCiclo(id);

        return {
            ...ciclo,
            sintomas
        };
    }

    async listar(usuarioId, pagina, limite) {
        const deslocamento = (pagina - 1) * limite;

        const [ciclos, total] = await Promise.all([
            this.cicloModelo.listarPorUsuario(
                usuarioId,
                limite,
                deslocamento
            ),
            this.cicloModelo.contarPorUsuario(usuarioId)
        ]);

        return {
            ciclos,
            paginacao: {
                pagina,
                limite,
                total,
                totalPaginas: Math.ceil(total / limite)
            }
        };
    }

    async atualizar(id, usuarioId, dados) {
        const cicloExistente = await this.cicloModelo.buscarPorId(
            id,
            usuarioId
        );

        if (!cicloExistente) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        const dataInicio = dados.dataInicio ?? cicloExistente.data_inicio;
        const dataFim = Object.hasOwn(dados, 'dataFim')
            ? dados.dataFim
            : cicloExistente.data_fim;

        if (dataFim && dataFim < dataInicio) {
            throw new Error(
                'A data final não pode anteceder a data inicial.'
            );
        }

        try {
            return await this.cicloModelo.atualizar(
                id,
                usuarioId,
                dados
            );
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroConflito(
                    'Já existe um ciclo com essa data de início.'
                );
            }

            throw erro;
        }
    }

    async excluir(id, usuarioId) {
        const excluido = await this.cicloModelo.excluir(id, usuarioId);

        if (!excluido) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        return { mensagem: 'Ciclo excluído com sucesso.' };
    }
}
```

### `src/services/SintomaServico.js`

```
import { SintomaModelo } from '../models/SintomaModelo.js';
import { CicloModelo } from '../models/CicloModelo.js';

import {
    ErroConflito,
    ErroNaoEncontrado
} from '../utils/erros.js';

export class SintomaServico {
    constructor() {
        this.sintomaModelo = new SintomaModelo();
        this.cicloModelo = new CicloModelo();
    }

    async listarCatalogo() {
        return this.sintomaModelo.listarCatalogo();
    }

    async registrar(cicloId, usuarioId, dados) {
        // Confirma que o ciclo pertence à pessoa autenticada.
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        const sintoma = await this.sintomaModelo.buscarPorId(
            dados.sintomaId
        );

        if (!sintoma) {
            throw new ErroNaoEncontrado('Sintoma não encontrado.');
        }

        try {
            return await this.sintomaModelo.registrar({
                cicloId,
                ...dados
            });
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroConflito(
                    'Este sintoma já foi registrado para o ciclo nessa data.'
                );
            }

            throw erro;
        }
    }

    async listarPorCiclo(cicloId, usuarioId) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        return this.sintomaModelo.listarPorCiclo(cicloId);
    }

    async listarHistorico(usuarioId, pagina, limite) {
        const deslocamento = (pagina - 1) * limite;

        const sintomas = await this.sintomaModelo.listarHistorico(
            usuarioId,
            limite,
            deslocamento
        );

        return {
            sintomas,
            paginacao: {
                pagina,
                limite
            }
        };
    }

    async excluir(id, cicloId, usuarioId) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroNaoEncontrado('Ciclo não encontrado.');
        }

        const excluido = await this.sintomaModelo.excluir(id, cicloId);

        if (!excluido) {
            throw new ErroNaoEncontrado('Registro de sintoma não encontrado.');
        }

        return {
            mensagem: 'Registro de sintoma excluído com sucesso.'
        };
    }
}
```

### `src/middlewares/autenticacao.js`

```
import jwt from 'jsonwebtoken';

import { ambiente } from '../config/ambiente.js';
import { ErroAutenticacao } from '../utils/erros.js';

// Protege as rotas que exigem uma sessão autenticada.
export function autenticar(req, res, next) {
    const cabecalho = req.headers.authorization;

    if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
        return next(
            new ErroAutenticacao('Token de autenticação não informado.')
        );
    }

    const token = cabecalho.slice(7);

    try {
        const payload = jwt.verify(token, ambiente.jwt.segredo, {
            issuer: 'backend-ciclo-menstrual',
            audience: 'api-ciclo-menstrual'
        });

        req.usuario = {
            id: payload.sub,
            email: payload.email
        };

        next();
    } catch {
        next(
            new ErroAutenticacao('Token inválido ou expirado.')
        );
    }
}
```

### `src/middlewares/validacao.js`

```
import { ErroValidacao } from '../utils/erros.js';

// Valida os dados recebidos antes de encaminhá-los ao controlador.
export function validar(esquema, propriedade = 'body') {
    return (req, res, next) => {
        const resultado = esquema.safeParse(req[propriedade]);

        if (!resultado.success) {
            const detalhes = resultado.error.issues.map((erro) => ({
                campo: erro.path.join('.'),
                mensagem: erro.message
            }));

            return next(
                new ErroValidacao(
                    'Os dados informados são inválidos.',
                    detalhes
                )
            );
        }

        req[propriedade] = resultado.data;

        next();
    };
}
```

### `src/middlewares/tratamentoErros.js`

```
import {
    ErroAplicacao
} from '../utils/erros.js';

// Middleware centralizado para tratamento de erros.
export function tratamentoErros(erro, req, res, next) {
    if (res.headersSent) {
        return next(erro);
    }

    // Erros conhecidos da aplicação.
    if (erro instanceof ErroAplicacao) {
        return res.status(erro.status).json({
            erro: erro.name,
            mensagem: erro.message,
            ...(erro.detalhes && {
                detalhes: erro.detalhes
            })
        });
    }

    // Erros de integridade e restrições do PostgreSQL.
    if (erro.code === '23503') {
        return res.status(400).json({
            erro: 'Erro de relacionamento',
            mensagem: 'O registro relacionado não foi encontrado.'
        });
    }

    if (erro.code === '23514') {
        return res.status(400).json({
            erro: 'Erro de integridade',
            mensagem: 'Os dados violam uma restrição do banco de dados.'
        });
    }

    console.error('Erro interno:', erro);

    return res.status(500).json({
        erro: 'ErroInterno',
        mensagem: 'Ocorreu um erro interno no servidor.'
    });
}
```

### `src/middlewares/rotaNaoEncontrada.js`

```
export function rotaNaoEncontrada(req, res) {
    return res.status(404).json({
        erro: 'RotaNaoEncontrada',
        mensagem: 'A rota solicitada não existe.'
    });
}
```

### `src/controllers/AutenticacaoControlador.js`

```
import { AutenticacaoServico } from '../services/AutenticacaoServico.js';

export class AutenticacaoControlador {
    constructor() {
        this.servico = new AutenticacaoServico();
    }

    cadastrar = async (req, res, next) => {
        try {
            const resultado = await this.servico.cadastrar(req.body);

            return res.status(201).json({
                mensagem: 'Cadastro realizado com sucesso.',
                ...resultado
            });
        } catch (erro) {
            next(erro);
        }
    };

    autenticar = async (req, res, next) => {
        try {
            const resultado = await this.servico.autenticar(req.body);

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };
}
```

### `src/controllers/CicloControlador.js`

```
import { CicloServico } from '../services/CicloServico.js';

import {
    esquemaPaginacao
} from '../utils/validacoes.js';

export class CicloControlador {
    constructor() {
        this.servico = new CicloServico();
    }

    criar = async (req, res, next) => {
        try {
            const ciclo = await this.servico.criar(
                req.usuario.id,
                req.body
            );

            return res.status(201).json({
                mensagem: 'Ciclo registrado com sucesso.',
                ciclo
            });
        } catch (erro) {
            next(erro);
        }
    };

    listar = async (req, res, next) => {
        try {
            const paginacao = esquemaPaginacao.parse(req.query);

            const resultado = await this.servico.listar(
                req.usuario.id,
                paginacao.pagina,
                paginacao.limite
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };

    consultarPorId = async (req, res, next) => {
        try {
            const ciclo = await this.servico.consultarPorId(
                req.params.id,
                req.usuario.id
            );

            return res.status(200).json({ ciclo });
        } catch (erro) {
            next(erro);
        }
    };

    atualizar = async (req, res, next) => {
        try {
            const ciclo = await this.servico.atualizar(
                req.params.id,
                req.usuario.id,
                req.body
            );

            return res.status(200).json({
                mensagem: 'Ciclo atualizado com sucesso.',
                ciclo
            });
        } catch (erro) {
            next(erro);
        }
    };

    excluir = async (req, res, next) => {
        try {
            const resultado = await this.servico.excluir(
                req.params.id,
                req.usuario.id
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };
}
```

### `src/controllers/SintomaControlador.js`

```
import { SintomaServico } from '../services/SintomaServico.js';

import {
    esquemaPaginacao
} from '../utils/validacoes.js';

export class SintomaControlador {
    constructor() {
        this.servico = new SintomaServico();
    }

    listarCatalogo = async (req, res, next) => {
        try {
            const sintomas = await this.servico.listarCatalogo();

            return res.status(200).json({ sintomas });
        } catch (erro) {
            next(erro);
        }
    };

    registrar = async (req, res, next) => {
        try {
            const registro = await this.servico.registrar(
                req.params.cicloId,
                req.usuario.id,
                req.body
            );

            return res.status(201).json({
                mensagem: 'Sintoma registrado com sucesso.',
                registro
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarPorCiclo = async (req, res, next) => {
        try {
            const sintomas = await this.servico.listarPorCiclo(
                req.params.cicloId,
                req.usuario.id
            );

            return res.status(200).json({ sintomas });
        } catch (erro) {
            next(erro);
        }
    };

    listarHistorico = async (req, res, next) => {
        try {
            const paginacao = esquemaPaginacao.parse(req.query);

            const resultado = await this.servico.listarHistorico(
                req.usuario.id,
                paginacao.pagina,
                paginacao.limite
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };

    excluir = async (req, res, next) => {
        try {
            const resultado = await this.servico.excluir(
                req.params.id,
                req.params.cicloId,
                req.usuario.id
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };
}
```

### `src/routes/autenticacaoRotas.js`

```
import { Router } from 'express';

import { AutenticacaoControlador } from '../controllers/AutenticacaoControlador.js';

import { validar } from '../middlewares/validacao.js';

import {
    esquemaCadastro,
    esquemaLogin
} from '../utils/validacoes.js';

const rotas = Router();

const controlador = new AutenticacaoControlador();

rotas.post(
    '/cadastro',
    validar(esquemaCadastro),
    controlador.cadastrar
);

rotas.post(
    '/login',
    validar(esquemaLogin),
    controlador.autenticar
);

export default rotas;
```

### `src/routes/cicloRotas.js`

```
import { Router } from 'express';

import { CicloControlador } from '../controllers/CicloControlador.js';
import { SintomaControlador } from '../controllers/SintomaControlador.js';

import { autenticar } from '../middlewares/autenticacao.js';
import { validar } from '../middlewares/validacao.js';

import {
    esquemaCiclo,
    esquemaSintoma
} from '../utils/validacoes.js';

const rotas = Router();

const cicloControlador = new CicloControlador();
const sintomaControlador = new SintomaControlador();

// Todas as rotas deste módulo exigem autenticação.
rotas.use(autenticar);

// Operações sobre ciclos.
rotas.post(
    '/',
    validar(esquemaCiclo),
    cicloControlador.criar
);

rotas.get(
    '/',
    cicloControlador.listar
);

rotas.get(
    '/:id',
    cicloControlador.consultarPorId
);

rotas.patch(
    '/:id',
    validar(esquemaCiclo),
    cicloControlador.atualizar
);

rotas.delete(
    '/:id',
    cicloControlador.excluir
);

// Operações sobre sintomas.
rotas.get(
    '/sintomas/catalogo',
    sintomaControlador.listarCatalogo
);

rotas.get(
    '/sintomas/historico',
    sintomaControlador.listarHistorico
);

rotas.post(
    '/:cicloId/sintomas',
    validar(esquemaSintoma),
    sintomaControlador.registrar
);

rotas.get(
    '/:cicloId/sintomas',
    sintomaControlador.listarPorCiclo
);

rotas.delete(
    '/:cicloId/sintomas/:id',
    sintomaControlador.excluir
);

export default rotas;
```

### `src/routes/index.js`

```
import { Router } from 'express';

import autenticacaoRotas from './autenticacaoRotas.js';
import cicloRotas from './cicloRotas.js';

const rotas = Router();

// Rotas públicas de cadastro e autenticação.
rotas.use('/autenticacao', autenticacaoRotas);

// Rotas protegidas de ciclos e sintomas.
rotas.use('/ciclos', cicloRotas);

export default rotas;
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';

import { ambiente } from './config/ambiente.js';

import rotas from './routes/index.js';

import { rotaNaoEncontrada } from './middlewares/rotaNaoEncontrada.js';
import { tratamentoErros } from './middlewares/tratamentoErros.js';

const app = express();

// Cabeçalhos de segurança HTTP.
app.use(helmet());

// Controle de origem das requisições.
app.use(cors({
    origin: ambiente.cors.origem === '*'
        ? '*'
        : ambiente.cors.origem.split(',').map((origem) => origem.trim()),
    methods: ['GET', 'POST', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Limita o tamanho do conteúdo recebido.
app.use(express.json({
    limit: '10kb'
}));

// Limita requisições para reduzir abusos.
app.use(rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: 'draft-8',
    legacyHeaders: false
}));

// Verificação de disponibilidade.
app.get('/saude', (req, res) => {
    res.status(200).json({
        status: 'operacional',
        servico: 'backend-ciclo-menstrual'
    });
});

// Registro das rotas da aplicação.
app.use('/api', rotas);

// Tratamento de rotas inexistentes.
app.use(rotaNaoEncontrada);

// Tratamento centralizado de exceções.
app.use(tratamentoErros);

export default app;
```

### `src/servidor.js`

```
import app from './app.js';

import { ambiente } from './config/ambiente.js';
import { banco } from './config/banco.js';

let servidor;

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await banco.query('SELECT 1');

        servidor = app.listen(ambiente.porta, () => {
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

// Encerra os recursos de maneira controlada.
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

iniciarServidor();
```

### `src/models/UsuarioModelo.js`

```
// Este arquivo já está definido anteriormente.
// Não criar uma segunda implementação com o mesmo caminho.
```