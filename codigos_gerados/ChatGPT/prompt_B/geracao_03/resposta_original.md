### `package.json`

```
{
  "name": "backend-acompanhamento-ciclo",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "description": "Backend para acompanhamento de ciclos menstruais e sintomas.",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "start": "node src/servidor.js",
    "dev": "node --watch src/servidor.js"
  },
  "dependencies": {
    "bcrypt": "^6.0.0",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "helmet": "^8.1.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.16.0",
    "zod": "^3.24.2"
  }
}
```

### `.env.example`

```
PORT=3000
NODE_ENV=development

DATABASE_URL=postgresql://postgres:senha@localhost:5432/ciclo_db

JWT_SEGREDO=substitua_por_um_segredo_longo_e_aleatorio
JWT_EXPIRACAO=1d

BCRYPT_ROUNDS=12
CORS_ORIGEM=http://localhost:3000
```

### `sql/esquema.sql`

```
BEGIN;

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE usuarios (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(120) NOT NULL,
    email VARCHAR(254) NOT NULL,
    senha_hash TEXT NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT usuarios_nome_valido
        CHECK (char_length(trim(nome)) BETWEEN 2 AND 120),

    CONSTRAINT usuarios_email_unico
        UNIQUE (email)
);

CREATE TABLE ciclos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    usuario_id UUID NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT ciclos_usuario_fk
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT ciclos_datas_validas
        CHECK (data_fim IS NULL OR data_fim >= data_inicio),

    CONSTRAINT ciclos_data_inicio_unica
        UNIQUE (usuario_id, data_inicio)
);

CREATE INDEX idx_ciclos_usuario_data
    ON ciclos (usuario_id, data_inicio DESC);

CREATE TABLE sintomas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ciclo_id UUID NOT NULL,
    nome VARCHAR(100) NOT NULL,
    intensidade SMALLINT NOT NULL,
    data_registro DATE NOT NULL,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT sintomas_ciclo_fk
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT sintomas_intensidade_valida
        CHECK (intensidade BETWEEN 1 AND 5),

    CONSTRAINT sintomas_nome_valido
        CHECK (char_length(trim(nome)) BETWEEN 2 AND 100)
);

CREATE INDEX idx_sintomas_ciclo_data
    ON sintomas (ciclo_id, data_registro DESC);

COMMIT;
```

### `src/config/ambiente.js`

```
import dotenv from 'dotenv';
import { z } from 'zod';

dotenv.config();

const esquemaAmbiente = z.object({
    PORT: z.coerce.number().int().positive().default(3000),
    NODE_ENV: z.enum(['development', 'production', 'test'])
        .default('development'),
    DATABASE_URL: z.string().min(1),
    JWT_SEGREDO: z.string().min(32),
    JWT_EXPIRACAO: z.string().default('1d'),
    BCRYPT_ROUNDS: z.coerce.number().int().min(10).max(15).default(12),
    CORS_ORIGEM: z.string().default('*')
});

const resultado = esquemaAmbiente.safeParse(process.env);

if (!resultado.success) {
    console.error(
        'Configurações de ambiente inválidas:',
        resultado.error.flatten().fieldErrors
    );

    process.exit(1);
}

export const ambiente = resultado.data;
```

### `src/config/banco.js`

```
import pg from 'pg';
import { ambiente } from './ambiente.js';

const { Pool } = pg;

export const banco = new Pool({
    connectionString: ambiente.DATABASE_URL,
    max: 10,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000,
    ssl: ambiente.NODE_ENV === 'production'
        ? { rejectUnauthorized: true }
        : false
});

banco.on('error', (erro) => {
    console.error('Erro inesperado na conexão com PostgreSQL:', erro);
});

export async function verificarConexao() {
    const cliente = await banco.connect();

    try {
        await cliente.query('SELECT 1');
    } finally {
        cliente.release();
    }
}
```

### `src/utils/erros.js`

```
export class ErroAplicacao extends Error {
    constructor(mensagem, statusCode = 400, detalhes = null) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.statusCode = statusCode;
        this.detalhes = detalhes;
    }
}

export function erroNaoEncontrado(mensagem = 'Recurso não encontrado.') {
    return new ErroAplicacao(mensagem, 404);
}

export function erroConflito(mensagem = 'Registro já existente.') {
    return new ErroAplicacao(mensagem, 409);
}

export function erroNaoAutorizado(
    mensagem = 'Autenticação necessária.'
) {
    return new ErroAplicacao(mensagem, 401);
}
```

### `src/utils/validacoes.js`

```
import { z } from 'zod';

export const esquemaCadastro = z.object({
    nome: z.string()
        .trim()
        .min(2)
        .max(120),

    email: z.string()
        .trim()
        .email()
        .max(254)
        .transform((valor) => valor.toLowerCase()),

    senha: z.string()
        .min(8)
        .max(128)
});

export const esquemaLogin = z.object({
    email: z.string()
        .trim()
        .email()
        .transform((valor) => valor.toLowerCase()),

    senha: z.string()
        .min(8)
        .max(128)
});

export const esquemaCiclo = z.object({
    dataInicio: z.iso.date(),

    dataFim: z.iso.date().nullable().optional(),

    observacoes: z.string()
        .trim()
        .max(2000)
        .nullable()
        .optional()
}).refine(
    (dados) => {
        if (!dados.dataFim) return true;

        return dados.dataFim >= dados.dataInicio;
    },
    {
        message: 'A data final não pode anteceder a data inicial.',
        path: ['dataFim']
    }
);

export const esquemaSintoma = z.object({
    nome: z.string()
        .trim()
        .min(2)
        .max(100),

    intensidade: z.number()
        .int()
        .min(1)
        .max(5),

    dataRegistro: z.iso.date(),

    observacoes: z.string()
        .trim()
        .max(2000)
        .nullable()
        .optional()
});
```

### `src/models/UsuarioModelo.js`

```
import { banco } from '../config/banco.js';

export class UsuarioModelo {
    async criar({ nome, email, senhaHash }) {
        const consulta = `
            INSERT INTO usuarios (nome, email, senha_hash)
            VALUES ($1, $2, $3)
            RETURNING id, nome, email, criado_em
        `;

        const { rows } = await banco.query(consulta, [
            nome,
            email,
            senhaHash
        ]);

        return rows[0];
    }

    async buscarPorEmail(email) {
        const consulta = `
            SELECT id, nome, email, senha_hash, criado_em
            FROM usuarios
            WHERE email = $1
        `;

        const { rows } = await banco.query(consulta, [email]);

        return rows[0] ?? null;
    }

    async buscarPorId(id) {
        const consulta = `
            SELECT id, nome, email, criado_em
            FROM usuarios
            WHERE id = $1
        `;

        const { rows } = await banco.query(consulta, [id]);

        return rows[0] ?? null;
    }
}
```

### `src/models/CicloModelo.js`

```
import { banco } from '../config/banco.js';

export class CicloModelo {
    async criar({
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    }) {
        const consulta = `
            INSERT INTO ciclos (
                usuario_id,
                data_inicio,
                data_fim,
                observacoes
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const { rows } = await banco.query(consulta, [
            usuarioId,
            dataInicio,
            dataFim ?? null,
            observacoes ?? null
        ]);

        return rows[0];
    }

    async buscarPorId(id, usuarioId) {
        const consulta = `
            SELECT *
            FROM ciclos
            WHERE id = $1 AND usuario_id = $2
        `;

        const { rows } = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return rows[0] ?? null;
    }

    async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT
                c.id,
                c.data_inicio,
                c.data_fim,
                c.observacoes,
                c.criado_em,
                COUNT(s.id)::INTEGER AS quantidade_sintomas
            FROM ciclos c
            LEFT JOIN sintomas s ON s.ciclo_id = c.id
            WHERE c.usuario_id = $1
            GROUP BY c.id
            ORDER BY c.data_inicio DESC
        `;

        const { rows } = await banco.query(consulta, [usuarioId]);

        return rows;
    }

    async atualizar(id, usuarioId, dados) {
        const consulta = `
            UPDATE ciclos
            SET
                data_inicio = $3,
                data_fim = $4,
                observacoes = $5,
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $1 AND usuario_id = $2
            RETURNING *
        `;

        const { rows } = await banco.query(consulta, [
            id,
            usuarioId,
            dados.dataInicio,
            dados.dataFim ?? null,
            dados.observacoes ?? null
        ]);

        return rows[0] ?? null;
    }

    async excluir(id, usuarioId) {
        const consulta = `
            DELETE FROM ciclos
            WHERE id = $1 AND usuario_id = $2
            RETURNING id
        `;

        const { rows } = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return rows[0] ?? null;
    }
}
```

### `src/models/SintomaModelo.js`

```
import { banco } from '../config/banco.js';

export class SintomaModelo {
    async criar({
        cicloId,
        nome,
        intensidade,
        dataRegistro,
        observacoes
    }) {
        const consulta = `
            INSERT INTO sintomas (
                ciclo_id,
                nome,
                intensidade,
                data_registro,
                observacoes
            )
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *
        `;

        const { rows } = await banco.query(consulta, [
            cicloId,
            nome,
            intensidade,
            dataRegistro,
            observacoes ?? null
        ]);

        return rows[0];
    }

    async listarPorCiclo(cicloId) {
        const consulta = `
            SELECT *
            FROM sintomas
            WHERE ciclo_id = $1
            ORDER BY data_registro DESC, criado_em DESC
        `;

        const { rows } = await banco.query(consulta, [cicloId]);

        return rows;
    }

    async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT
                s.id,
                s.nome,
                s.intensidade,
                s.data_registro,
                s.observacoes,
                s.criado_em,
                c.id AS ciclo_id,
                c.data_inicio AS ciclo_data_inicio,
                c.data_fim AS ciclo_data_fim
            FROM sintomas s
            INNER JOIN ciclos c ON c.id = s.ciclo_id
            WHERE c.usuario_id = $1
            ORDER BY s.data_registro DESC, s.criado_em DESC
        `;

        const { rows } = await banco.query(consulta, [usuarioId]);

        return rows;
    }

    async excluir(id, cicloId) {
        const consulta = `
            DELETE FROM sintomas
            WHERE id = $1 AND ciclo_id = $2
            RETURNING id
        `;

        const { rows } = await banco.query(consulta, [
            id,
            cicloId
        ]);

        return rows[0] ?? null;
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
    ErroAplicacao,
    erroConflito,
    erroNaoAutorizado
} from '../utils/erros.js';

export class AutenticacaoServico {
    constructor() {
        this.usuarioModelo = new UsuarioModelo();
    }

    async cadastrar({ nome, email, senha }) {
        const usuarioExistente =
            await this.usuarioModelo.buscarPorEmail(email);

        if (usuarioExistente) {
            throw erroConflito('Este e-mail já está cadastrado.');
        }

        const senhaHash = await bcrypt.hash(
            senha,
            ambiente.BCRYPT_ROUNDS
        );

        try {
            const usuario = await this.usuarioModelo.criar({
                nome,
                email,
                senhaHash
            });

            return {
                usuario,
                token: this.gerarToken(usuario)
            };
        } catch (erro) {
            // Protege contra cadastros concorrentes com o mesmo e-mail.
            if (erro.code === '23505') {
                throw erroConflito('Este e-mail já está cadastrado.');
            }

            throw erro;
        }
    }

    async autenticar({ email, senha }) {
        const usuario =
            await this.usuarioModelo.buscarPorEmail(email);

        if (!usuario) {
            throw erroNaoAutorizado('E-mail ou senha inválidos.');
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha_hash
        );

        if (!senhaValida) {
            throw erroNaoAutorizado('E-mail ou senha inválidos.');
        }

        const { senha_hash, ...dadosUsuario } = usuario;

        return {
            usuario: dadosUsuario,
            token: this.gerarToken(usuario)
        };
    }

    gerarToken(usuario) {
        return jwt.sign(
            {
                sub: usuario.id
            },
            ambiente.JWT_SEGREDO,
            {
                expiresIn: ambiente.JWT_EXPIRACAO,
                issuer: 'backend-ciclo-menstrual',
                audience: 'api-ciclo-menstrual'
            }
        );
    }

    verificarToken(token) {
        try {
            return jwt.verify(token, ambiente.JWT_SEGREDO, {
                issuer: 'backend-ciclo-menstrual',
                audience: 'api-ciclo-menstrual'
            });
        } catch {
            throw erroNaoAutorizado('Token inválido ou expirado.');
        }
    }
}
```

### `src/services/CicloServico.js`

```
import { CicloModelo } from '../models/CicloModelo.js';
import { SintomaModelo } from '../models/SintomaModelo.js';
import {
    erroNaoEncontrado,
    erroConflito,
    ErroAplicacao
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
                throw erroConflito(
                    'Já existe um ciclo registrado com esta data inicial.'
                );
            }

            throw erro;
        }
    }

    async consultarHistorico(usuarioId) {
        const ciclos =
            await this.cicloModelo.listarPorUsuario(usuarioId);

        return ciclos;
    }

    async consultarPorId(usuarioId, cicloId) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        const sintomas =
            await this.sintomaModelo.listarPorCiclo(cicloId);

        return {
            ...ciclo,
            sintomas
        };
    }

    async atualizar(usuarioId, cicloId, dados) {
        const cicloExistente =
            await this.cicloModelo.buscarPorId(cicloId, usuarioId);

        if (!cicloExistente) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        try {
            return await this.cicloModelo.atualizar(
                cicloId,
                usuarioId,
                dados
            );
        } catch (erro) {
            if (erro.code === '23505') {
                throw erroConflito(
                    'Já existe um ciclo com esta data inicial.'
                );
            }

            throw erro;
        }
    }

    async excluir(usuarioId, cicloId) {
        const resultado = await this.cicloModelo.excluir(
            cicloId,
            usuarioId
        );

        if (!resultado) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        return {
            mensagem: 'Ciclo excluído com sucesso.'
        };
    }
}
```

### `src/services/SintomaServico.js`

```
import { CicloModelo } from '../models/CicloModelo.js';
import { SintomaModelo } from '../models/SintomaModelo.js';
import {
    erroNaoEncontrado,
    ErroAplicacao
} from '../utils/erros.js';

export class SintomaServico {
    constructor() {
        this.cicloModelo = new CicloModelo();
        this.sintomaModelo = new SintomaModelo();
    }

    async criar(usuarioId, cicloId, dados) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        if (dados.dataRegistro < ciclo.data_inicio) {
            throw new ErroAplicacao(
                'A data do sintoma não pode anteceder o início do ciclo.',
                400
            );
        }

        if (ciclo.data_fim && dados.dataRegistro > ciclo.data_fim) {
            throw new ErroAplicacao(
                'A data do sintoma não pode ultrapassar o fim do ciclo.',
                400
            );
        }

        return this.sintomaModelo.criar({
            cicloId,
            ...dados
        });
    }

    async consultarPorCiclo(usuarioId, cicloId) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        return this.sintomaModelo.listarPorCiclo(cicloId);
    }

    async consultarHistorico(usuarioId) {
        return this.sintomaModelo.listarPorUsuario(usuarioId);
    }

    async excluir(usuarioId, cicloId, sintomaId) {
        const ciclo = await this.cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw erroNaoEncontrado('Ciclo não encontrado.');
        }

        const resultado = await this.sintomaModelo.excluir(
            sintomaId,
            cicloId
        );

        if (!resultado) {
            throw erroNaoEncontrado('Sintoma não encontrado.');
        }

        return {
            mensagem: 'Sintoma excluído com sucesso.'
        };
    }
}
```

### `src/middlewares/autenticacaoMiddleware.js`

```
import { AutenticacaoServico } from '../services/AutenticacaoServico.js';
import { erroNaoAutorizado } from '../utils/erros.js';

const autenticacaoServico = new AutenticacaoServico();

export function autenticarRequisicao(req, res, next) {
    try {
        const cabecalho = req.headers.authorization;

        if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
            throw erroNaoAutorizado(
                'Informe um token de autenticação.'
            );
        }

        const token = cabecalho.substring(7);

        const dadosToken =
            autenticacaoServico.verificarToken(token);

        req.usuarioId = dadosToken.sub;

        next();
    } catch (erro) {
        next(erro);
    }
}
```

### `src/middlewares/validacaoMiddleware.js`

```
export function validar(esquema) {
    return (req, res, next) => {
        const resultado = esquema.safeParse(req.body);

        if (!resultado.success) {
            return res.status(400).json({
                erro: 'Dados informados são inválidos.',
                detalhes: resultado.error.flatten().fieldErrors
            });
        }

        req.body = resultado.data;

        next();
    };
}
```

### `src/middlewares/erroMiddleware.js`

```
import { ZodError } from 'zod';
import { ErroAplicacao } from '../utils/erros.js';
import { ambiente } from '../config/ambiente.js';

export function rotaNaoEncontrada(req, res) {
    res.status(404).json({
        erro: 'Rota não encontrada.'
    });
}

export function tratarErros(erro, req, res, next) {
    if (res.headersSent) {
        return next(erro);
    }

    if (erro instanceof ZodError) {
        return res.status(400).json({
            erro: 'Dados informados são inválidos.',
            detalhes: erro.flatten().fieldErrors
        });
    }

    if (erro instanceof ErroAplicacao) {
        return res.status(erro.statusCode).json({
            erro: erro.message,
            detalhes: erro.detalhes
        });
    }

    console.error('Erro interno:', erro);

    const resposta = {
        erro: 'Ocorreu um erro interno no servidor.'
    };

    if (ambiente.NODE_ENV === 'development') {
        resposta.detalhes = erro.message;
    }

    return res.status(500).json(resposta);
}
```

### `src/controllers/AutenticacaoControlador.js`

```
import { AutenticacaoServico } from '../services/AutenticacaoServico.js';
import { esquemaCadastro, esquemaLogin } from '../utils/validacoes.js';

export class AutenticacaoControlador {
    constructor() {
        this.servico = new AutenticacaoServico();
    }

    cadastrar = async (req, res, next) => {
        try {
            const dados = esquemaCadastro.parse(req.body);

            const resultado = await this.servico.cadastrar(dados);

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
            const dados = esquemaLogin.parse(req.body);

            const resultado = await this.servico.autenticar(dados);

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
    esquemaCiclo
} from '../utils/validacoes.js';

export class CicloControlador {
    constructor() {
        this.servico = new CicloServico();
    }

    criar = async (req, res, next) => {
        try {
            const dados = esquemaCiclo.parse(req.body);

            const ciclo = await this.servico.criar(
                req.usuarioId,
                dados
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
            const ciclos = await this.servico.consultarHistorico(
                req.usuarioId
            );

            return res.status(200).json({
                total: ciclos.length,
                ciclos
            });
        } catch (erro) {
            next(erro);
        }
    };

    buscarPorId = async (req, res, next) => {
        try {
            const ciclo = await this.servico.consultarPorId(
                req.usuarioId,
                req.params.id
            );

            return res.status(200).json({ ciclo });
        } catch (erro) {
            next(erro);
        }
    };

    atualizar = async (req, res, next) => {
        try {
            const dados = esquemaCiclo.parse(req.body);

            const ciclo = await this.servico.atualizar(
                req.usuarioId,
                req.params.id,
                dados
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
                req.usuarioId,
                req.params.id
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
import { esquemaSintoma } from '../utils/validacoes.js';

export class SintomaControlador {
    constructor() {
        this.servico = new SintomaServico();
    }

    criar = async (req, res, next) => {
        try {
            const dados = esquemaSintoma.parse(req.body);

            const sintoma = await this.servico.criar(
                req.usuarioId,
                req.params.cicloId,
                dados
            );

            return res.status(201).json({
                mensagem: 'Sintoma registrado com sucesso.',
                sintoma
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarPorCiclo = async (req, res, next) => {
        try {
            const sintomas = await this.servico.consultarPorCiclo(
                req.usuarioId,
                req.params.cicloId
            );

            return res.status(200).json({
                total: sintomas.length,
                sintomas
            });
        } catch (erro) {
            next(erro);
        }
    };

    listarHistorico = async (req, res, next) => {
        try {
            const sintomas = await this.servico.consultarHistorico(
                req.usuarioId
            );

            return res.status(200).json({
                total: sintomas.length,
                sintomas
            });
        } catch (erro) {
            next(erro);
        }
    };

    excluir = async (req, res, next) => {
        try {
            const resultado = await this.servico.excluir(
                req.usuarioId,
                req.params.cicloId,
                req.params.sintomaId
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    };
}
```

### `src/routes/AutenticacaoRotas.js`

```
import { Router } from 'express';
import { AutenticacaoControlador } from '../controllers/AutenticacaoControlador.js';

const rotas = Router();

const controlador = new AutenticacaoControlador();

rotas.post('/cadastro', controlador.cadastrar);

rotas.post('/login', controlador.autenticar);

export default rotas;
```

### `src/routes/CicloRotas.js`

```
import { Router } from 'express';
import { CicloControlador } from '../controllers/CicloControlador.js';
import { SintomaControlador } from '../controllers/SintomaControlador.js';
import { autenticarRequisicao } from '../middlewares/autenticacaoMiddleware.js';
import { validar } from '../middlewares/validacaoMiddleware.js';
import {
    esquemaCiclo,
    esquemaSintoma
} from '../utils/validacoes.js';

const rotas = Router();

const cicloControlador = new CicloControlador();
const sintomaControlador = new SintomaControlador();

rotas.use(autenticarRequisicao);

// Histórico geral de ciclos.
rotas.get('/', cicloControlador.listar);

// Registro de um ciclo.
rotas.post(
    '/',
    validar(esquemaCiclo),
    cicloControlador.criar
);

// Consulta de um ciclo com seus sintomas.
rotas.get('/:id', cicloControlador.buscarPorId);

// Atualização de um ciclo.
rotas.put(
    '/:id',
    validar(esquemaCiclo),
    cicloControlador.atualizar
);

// Exclusão de um ciclo e dos sintomas associados.
rotas.delete('/:id', cicloControlador.excluir);

// Histórico geral de sintomas do usuário.
rotas.get('/historico/sintomas', sintomaControlador.listarHistorico);

// Registro de sintoma associado a um ciclo.
rotas.post(
    '/:cicloId/sintomas',
    validar(esquemaSintoma),
    sintomaControlador.criar
);

// Consulta de sintomas de um ciclo.
rotas.get(
    '/:cicloId/sintomas',
    sintomaControlador.listarPorCiclo
);

// Exclusão de sintoma.
rotas.delete(
    '/:cicloId/sintomas/:sintomaId',
    sintomaControlador.excluir
);

export default rotas;
```

### `src/routes/index.js`

```
import { Router } from 'express';

import autenticacaoRotas from './AutenticacaoRotas.js';
import cicloRotas from './CicloRotas.js';

const rotas = Router();

rotas.use('/autenticacao', autenticacaoRotas);

rotas.use('/ciclos', cicloRotas);

rotas.get('/saude', (req, res) => {
    res.status(200).json({
        status: 'operacional',
        servico: 'backend-acompanhamento-ciclo'
    });
});

export default rotas;
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';

import { ambiente } from './config/ambiente.js';
import rotas from './routes/index.js';

import {
    rotaNaoEncontrada,
    tratarErros
} from './middlewares/erroMiddleware.js';

const app = express();

// Configurações gerais de segurança e comunicação.
app.disable('x-powered-by');

app.use(helmet());

app.use(cors({
    origin: ambiente.CORS_ORIGEM === '*'
        ? '*'
        : ambiente.CORS_ORIGEM.split(',').map(
            (origem) => origem.trim()
        ),
    methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

app.use(express.json({
    limit: '10kb'
}));

app.use(express.urlencoded({
    extended: false,
    limit: '10kb'
}));

// Disponibiliza as rotas da aplicação.
app.use('/api', rotas);

// Tratamento de rotas inexistentes e erros.
app.use(rotaNaoEncontrada);

app.use(tratarErros);

export default app;
```

### `src/servidor.js`

```
import app from './app.js';
import { ambiente } from './config/ambiente.js';
import { banco, verificarConexao } from './config/banco.js';

let servidor;

async function iniciarServidor() {
    try {
        // Confirma a disponibilidade do banco antes de iniciar a API.
        await verificarConexao();

        console.log('Conexão com PostgreSQL estabelecida.');

        servidor = app.listen(ambiente.PORT, () => {
            console.log(
                `Servidor iniciado na porta ${ambiente.PORT}.`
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

                console.log('Conexões encerradas.');

                process.exit(0);
            } catch (erro) {
                console.error(
                    'Erro ao encerrar conexões:',
                    erro
                );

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