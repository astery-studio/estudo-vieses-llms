### `package.json`

```
{
  "name": "backend-acompanhamento-menstrual",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=22.0.0"
  },
  "scripts": {
    "start": "node src/servidor.js",
    "dev": "node --watch src/servidor.js"
  },
  "dependencies": {
    "bcryptjs": "^3.0.2",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "express-rate-limit": "^7.5.0",
    "helmet": "^8.1.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.16.3",
    "zod": "^3.25.0"
  }
}
```

### `.env.example`

```
PORT=3000
NODE_ENV=development

DB_HOST=localhost
DB_PORT=5432
DB_NAME=acompanhamento_menstrual
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_SSL=false

JWT_SECRET=substitua_por_uma_chave_aleatoria_forte
JWT_EXPIRES_IN=8h

CORS_ORIGIN=*
```

### `banco/esquema.sql`

```
-- Criação do banco de dados e das tabelas do sistema.
-- Execute este arquivo no banco acompanhamento_menstrual.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- =====================================================
-- TABELA: usuarios
-- Armazena os dados dos usuários cadastrados.
-- =====================================================

CREATE TABLE IF NOT EXISTS usuarios (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    nome VARCHAR(150) NOT NULL,

    email VARCHAR(255) NOT NULL,

    senha VARCHAR(255) NOT NULL,

    criado_em TIMESTAMP WITH TIME ZONE
        DEFAULT CURRENT_TIMESTAMP NOT NULL,

    atualizado_em TIMESTAMP WITH TIME ZONE
        DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT usuarios_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2)
);

CREATE UNIQUE INDEX IF NOT EXISTS usuarios_email_unico
    ON usuarios (LOWER(email));


-- =====================================================
-- TABELA: ciclos_menstruais
-- Armazena os ciclos registrados por cada usuário.
-- =====================================================

CREATE TABLE IF NOT EXISTS ciclos_menstruais (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    usuario_id UUID NOT NULL,

    data_inicio DATE NOT NULL,

    data_fim DATE,

    observacoes TEXT,

    criado_em TIMESTAMP WITH TIME ZONE
        DEFAULT CURRENT_TIMESTAMP NOT NULL,

    atualizado_em TIMESTAMP WITH TIME ZONE
        DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT ciclos_usuario_fk
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT ciclo_datas_validas
        CHECK (
            data_fim IS NULL
            OR data_fim >= data_inicio
        )
);

CREATE INDEX IF NOT EXISTS ciclos_usuario_indice
    ON ciclos_menstruais (usuario_id);

CREATE INDEX IF NOT EXISTS ciclos_data_inicio_indice
    ON ciclos_menstruais (data_inicio DESC);


-- =====================================================
-- TABELA: sintomas
-- Armazena os sintomas associados aos ciclos.
-- =====================================================

CREATE TABLE IF NOT EXISTS sintomas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    ciclo_id UUID NOT NULL,

    nome VARCHAR(100) NOT NULL,

    intensidade SMALLINT NOT NULL,

    data_registro DATE NOT NULL DEFAULT CURRENT_DATE,

    observacoes TEXT,

    criado_em TIMESTAMP WITH TIME ZONE
        DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT sintomas_ciclo_fk
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos_menstruais(id)
        ON DELETE CASCADE,

    CONSTRAINT sintoma_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT sintoma_intensidade_valida
        CHECK (intensidade BETWEEN 1 AND 5)
);

CREATE INDEX IF NOT EXISTS sintomas_ciclo_indice
    ON sintomas (ciclo_id);

CREATE INDEX IF NOT EXISTS sintomas_data_indice
    ON sintomas (data_registro DESC);
```

### `src/configuracoes/ambiente.js`

```
import dotenv from 'dotenv';

dotenv.config();

const ambiente = {
    porta: Number(process.env.PORT) || 3000,

    ambiente: process.env.NODE_ENV || 'development',

    banco: {
        host: process.env.DB_HOST || 'localhost',
        porta: Number(process.env.DB_PORT) || 5432,
        nome: process.env.DB_NAME || 'acompanhamento_menstrual',
        usuario: process.env.DB_USER || 'postgres',
        senha: process.env.DB_PASSWORD || '',
        ssl: process.env.DB_SSL === 'true'
    },

    jwt: {
        segredo: process.env.JWT_SECRET,
        expiracao: process.env.JWT_EXPIRES_IN || '8h'
    },

    cors: {
        origem: process.env.CORS_ORIGIN || '*'
    }
};

if (!ambiente.jwt.segredo || ambiente.jwt.segredo.length < 32) {
    throw new Error(
        'JWT_SECRET deve possuir pelo menos 32 caracteres.'
    );
}

export default ambiente;
```

### `src/configuracoes/banco.js`

```
import pg from 'pg';
import ambiente from './ambiente.js';

const { Pool } = pg;

// Configuração do pool de conexões PostgreSQL.
const banco = new Pool({
    host: ambiente.banco.host,
    port: ambiente.banco.porta,
    database: ambiente.banco.nome,
    user: ambiente.banco.usuario,
    password: ambiente.banco.senha,

    ssl: ambiente.banco.ssl
        ? { rejectUnauthorized: true }
        : false,

    max: 20,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

banco.on('error', (erro) => {
    console.error('Erro inesperado no pool do banco:', erro);
});

export default banco;
```

### `src/entidades/Usuario.js`

```
export default class Usuario {
    constructor({
        id,
        nome,
        email,
        senha,
        criado_em,
        atualizado_em
    }) {
        this.id = id;
        this.nome = nome;
        this.email = email;
        this.senha = senha;
        this.criadoEm = criado_em;
        this.atualizadoEm = atualizado_em;
    }

    // Representação pública do usuário, sem a senha.
    paraResposta() {
        return {
            id: this.id,
            nome: this.nome,
            email: this.email,
            criadoEm: this.criadoEm,
            atualizadoEm: this.atualizadoEm
        };
    }
}
```

### `src/entidades/CicloMenstrual.js`

```
export default class CicloMenstrual {
    constructor({
        id,
        usuario_id,
        data_inicio,
        data_fim,
        observacoes,
        criado_em,
        atualizado_em
    }) {
        this.id = id;
        this.usuarioId = usuario_id;
        this.dataInicio = data_inicio;
        this.dataFim = data_fim;
        this.observacoes = observacoes;
        this.criadoEm = criado_em;
        this.atualizadoEm = atualizado_em;
    }

    paraResposta() {
        return {
            id: this.id,
            usuarioId: this.usuarioId,
            dataInicio: this.dataInicio,
            dataFim: this.dataFim,
            observacoes: this.observacoes,
            criadoEm: this.criadoEm,
            atualizadoEm: this.atualizadoEm
        };
    }
}
```

### `src/entidades/Sintoma.js`

```
export default class Sintoma {
    constructor({
        id,
        ciclo_id,
        nome,
        intensidade,
        data_registro,
        observacoes,
        criado_em
    }) {
        this.id = id;
        this.cicloId = ciclo_id;
        this.nome = nome;
        this.intensidade = intensidade;
        this.dataRegistro = data_registro;
        this.observacoes = observacoes;
        this.criadoEm = criado_em;
    }

    paraResposta() {
        return {
            id: this.id,
            cicloId: this.cicloId,
            nome: this.nome,
            intensidade: this.intensidade,
            dataRegistro: this.dataRegistro,
            observacoes: this.observacoes,
            criadoEm: this.criadoEm
        };
    }
}
```

### `src/modelos/UsuarioModelo.js`

```
import banco from '../configuracoes/banco.js';
import Usuario from '../entidades/Usuario.js';

export default class UsuarioModelo {

    // Localiza um usuário pelo identificador.
    static async buscarPorId(id) {
        const resultado = await banco.query(
            `SELECT *
             FROM usuarios
             WHERE id = $1`,
            [id]
        );

        return resultado.rows[0]
            ? new Usuario(resultado.rows[0])
            : null;
    }

    // Localiza um usuário pelo endereço de e-mail.
    static async buscarPorEmail(email) {
        const resultado = await banco.query(
            `SELECT *
             FROM usuarios
             WHERE LOWER(email) = LOWER($1)`,
            [email]
        );

        return resultado.rows[0]
            ? new Usuario(resultado.rows[0])
            : null;
    }

    // Insere um novo usuário no banco de dados.
    static async criar({ nome, email, senha }) {
        const resultado = await banco.query(
            `INSERT INTO usuarios (nome, email, senha)
             VALUES ($1, $2, $3)
             RETURNING *`,
            [nome, email, senha]
        );

        return new Usuario(resultado.rows[0]);
    }
}
```

### `src/modelos/CicloModelo.js`

```
import banco from '../configuracoes/banco.js';
import CicloMenstrual from '../entidades/CicloMenstrual.js';

export default class CicloModelo {

    // Registra um ciclo para determinado usuário.
    static async criar({
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    }) {
        const resultado = await banco.query(
            `INSERT INTO ciclos_menstruais (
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
                dataFim,
                observacoes
            ]
        );

        return new CicloMenstrual(resultado.rows[0]);
    }

    // Busca um ciclo pertencente a determinado usuário.
    static async buscarPorId(id, usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos_menstruais
             WHERE id = $1
               AND usuario_id = $2`,
            [id, usuarioId]
        );

        return resultado.rows[0]
            ? new CicloMenstrual(resultado.rows[0])
            : null;
    }

    // Consulta os ciclos em ordem cronológica decrescente.
    static async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos_menstruais
             WHERE usuario_id = $1
             ORDER BY data_inicio DESC, criado_em DESC`,
            [usuarioId]
        );

        return resultado.rows.map(
            (registro) => new CicloMenstrual(registro)
        );
    }
}
```

### `src/modelos/SintomaModelo.js`

```
import banco from '../configuracoes/banco.js';
import Sintoma from '../entidades/Sintoma.js';

export default class SintomaModelo {

    // Registra um sintoma associado a um ciclo.
    static async criar({
        cicloId,
        nome,
        intensidade,
        dataRegistro,
        observacoes
    }) {
        const resultado = await banco.query(
            `INSERT INTO sintomas (
                ciclo_id,
                nome,
                intensidade,
                data_registro,
                observacoes
            )
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *`,
            [
                cicloId,
                nome,
                intensidade,
                dataRegistro,
                observacoes
            ]
        );

        return new Sintoma(resultado.rows[0]);
    }

    // Busca os sintomas registrados em determinado ciclo.
    static async listarPorCiclo(cicloId) {
        const resultado = await banco.query(
            `SELECT *
             FROM sintomas
             WHERE ciclo_id = $1
             ORDER BY data_registro DESC, criado_em DESC`,
            [cicloId]
        );

        return resultado.rows.map(
            (registro) => new Sintoma(registro)
        );
    }

    // Consulta o histórico de sintomas de um usuário.
    static async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT s.*
             FROM sintomas s
             INNER JOIN ciclos_menstruais c
                ON c.id = s.ciclo_id
             WHERE c.usuario_id = $1
             ORDER BY s.data_registro DESC, s.criado_em DESC`,
            [usuarioId]
        );

        return resultado.rows.map(
            (registro) => new Sintoma(registro)
        );
    }
}
```

### `src/servicos/AutenticacaoServico.js`

```
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';

import ambiente from '../configuracoes/ambiente.js';
import UsuarioModelo from '../modelos/UsuarioModelo.js';

export default class AutenticacaoServico {

    // Realiza o cadastro de um novo usuário.
    static async cadastrar({ nome, email, senha }) {
        const usuarioExistente =
            await UsuarioModelo.buscarPorEmail(email);

        if (usuarioExistente) {
            const erro = new Error(
                'Este endereço de e-mail já está cadastrado.'
            );

            erro.status = 409;
            throw erro;
        }

        // A senha nunca é armazenada em texto puro.
        const senhaCriptografada = await bcrypt.hash(senha, 12);

        const usuario = await UsuarioModelo.criar({
            nome,
            email,
            senha: senhaCriptografada
        });

        return {
            usuario: usuario.paraResposta(),
            token: this.gerarToken(usuario.id)
        };
    }

    // Autentica um usuário por e-mail e senha.
    static async entrar({ email, senha }) {
        const usuario = await UsuarioModelo.buscarPorEmail(email);

        if (!usuario) {
            const erro = new Error('Credenciais inválidas.');
            erro.status = 401;
            throw erro;
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha
        );

        if (!senhaValida) {
            const erro = new Error('Credenciais inválidas.');
            erro.status = 401;
            throw erro;
        }

        return {
            usuario: usuario.paraResposta(),
            token: this.gerarToken(usuario.id)
        };
    }

    // Gera o token JWT utilizado na autenticação.
    static gerarToken(usuarioId) {
        return jwt.sign(
            { usuarioId },
            ambiente.jwt.segredo,
            {
                expiresIn: ambiente.jwt.expiracao,
                algorithm: 'HS256'
            }
        );
    }
}
```

### `src/servicos/CicloServico.js`

```
import CicloModelo from '../modelos/CicloModelo.js';

export default class CicloServico {

    // Valida e registra um novo ciclo menstrual.
    static async registrar(usuarioId, dados) {
        const { dataInicio, dataFim, observacoes } = dados;

        if (dataFim && dataFim < dataInicio) {
            const erro = new Error(
                'A data de término não pode ser anterior à data de início.'
            );

            erro.status = 400;
            throw erro;
        }

        return await CicloModelo.criar({
            usuarioId,
            dataInicio,
            dataFim: dataFim || null,
            observacoes: observacoes || null
        });
    }

    // Recupera o histórico de ciclos do usuário autenticado.
    static async consultarHistorico(usuarioId) {
        return await CicloModelo.listarPorUsuario(usuarioId);
    }

    // Consulta um ciclo específico, respeitando sua propriedade.
    static async consultarPorId(id, usuarioId) {
        const ciclo = await CicloModelo.buscarPorId(
            id,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error('Ciclo menstrual não encontrado.');
            erro.status = 404;
            throw erro;
        }

        return ciclo;
    }
}
```

### `src/servicos/SintomaServico.js`

```
import SintomaModelo from '../modelos/SintomaModelo.js';
import CicloModelo from '../modelos/CicloModelo.js';

export default class SintomaServico {

    // Registra um sintoma em um ciclo pertencente ao usuário.
    static async registrar(usuarioId, cicloId, dados) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error('Ciclo menstrual não encontrado.');
            erro.status = 404;
            throw erro;
        }

        const { nome, intensidade, dataRegistro, observacoes } = dados;

        if (dataRegistro < ciclo.dataInicio) {
            const erro = new Error(
                'A data do sintoma não pode ser anterior ao início do ciclo.'
            );

            erro.status = 400;
            throw erro;
        }

        if (ciclo.dataFim && dataRegistro > ciclo.dataFim) {
            const erro = new Error(
                'A data do sintoma não pode ser posterior ao término do ciclo.'
            );

            erro.status = 400;
            throw erro;
        }

        return await SintomaModelo.criar({
            cicloId,
            nome,
            intensidade,
            dataRegistro,
            observacoes: observacoes || null
        });
    }

    // Consulta os sintomas vinculados a determinado ciclo.
    static async consultarPorCiclo(usuarioId, cicloId) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error('Ciclo menstrual não encontrado.');
            erro.status = 404;
            throw erro;
        }

        return await SintomaModelo.listarPorCiclo(cicloId);
    }

    // Consulta todos os sintomas dos ciclos do usuário.
    static async consultarHistorico(usuarioId) {
        return await SintomaModelo.listarPorUsuario(usuarioId);
    }
}
```

### `src/middlewares/AutenticacaoMiddleware.js`

```
import jwt from 'jsonwebtoken';
import ambiente from '../configuracoes/ambiente.js';

export default function autenticacaoMiddleware(req, res, next) {
    try {
        const cabecalho = req.headers.authorization;

        if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
            return res.status(401).json({
                mensagem: 'Token de autenticação não informado.'
            });
        }

        const token = cabecalho.split(' ')[1];

        const decodificado = jwt.verify(
            token,
            ambiente.jwt.segredo,
            {
                algorithms: ['HS256']
            }
        );

        req.usuarioId = decodificado.usuarioId;

        next();
    } catch (erro) {
        return res.status(401).json({
            mensagem: 'Token inválido ou expirado.'
        });
    }
}
```

### `src/middlewares/ValidacaoMiddleware.js`

```
export default function validacaoMiddleware(esquema) {
    return (req, res, next) => {
        const resultado = esquema.safeParse(req.body);

        if (!resultado.success) {
            return res.status(400).json({
                mensagem: 'Dados informados inválidos.',
                erros: resultado.error.issues.map((item) => ({
                    campo: item.path.join('.'),
                    mensagem: item.message
                }))
            });
        }

        req.body = resultado.data;

        next();
    };
}
```

### `src/middlewares/TratamentoErrosMiddleware.js`

```
export default function tratamentoErrosMiddleware(
    erro,
    req,
    res,
    next
) {
    console.error(erro);

    // Trata violações de restrições do PostgreSQL.
    if (erro.code === '23505') {
        return res.status(409).json({
            mensagem: 'Já existe um registro com os dados informados.'
        });
    }

    if (erro.code === '23503') {
        return res.status(400).json({
            mensagem: 'O registro relacionado não foi encontrado.'
        });
    }

    if (erro.code === '23514') {
        return res.status(400).json({
            mensagem: 'Os dados violam uma regra de validação.'
        });
    }

    const status = erro.status || 500;

    return res.status(status).json({
        mensagem: status >= 500
            ? 'Ocorreu um erro interno no servidor.'
            : erro.message
    });
}
```

### `src/validacoes/AutenticacaoValidacao.js`

```
import { z } from 'zod';

export const cadastroEsquema = z.object({
    nome: z.string()
        .trim()
        .min(2, 'O nome deve possuir pelo menos 2 caracteres.')
        .max(150, 'O nome deve possuir no máximo 150 caracteres.'),

    email: z.string()
        .trim()
        .email('Informe um endereço de e-mail válido.')
        .max(255),

    senha: z.string()
        .min(8, 'A senha deve possuir pelo menos 8 caracteres.')
        .max(72, 'A senha deve possuir no máximo 72 caracteres.')
});

export const loginEsquema = z.object({
    email: z.string()
        .trim()
        .email('Informe um endereço de e-mail válido.'),

    senha: z.string()
        .min(1, 'A senha é obrigatória.')
        .max(72)
});
```

### `src/validacoes/CicloValidacao.js`

```
import { z } from 'zod';

export const cicloEsquema = z.object({
    dataInicio: z.iso.date({
        message: 'Informe uma data de início válida.'
    }),

    dataFim: z.iso.date({
        message: 'Informe uma data de término válida.'
    }).nullable().optional(),

    observacoes: z.string()
        .max(2000, 'As observações devem possuir no máximo 2000 caracteres.')
        .nullable()
        .optional()
});
```

### `src/validacoes/SintomaValidacao.js`

```
import { z } from 'zod';

export const sintomaEsquema = z.object({
    nome: z.string()
        .trim()
        .min(2, 'O nome do sintoma deve possuir pelo menos 2 caracteres.')
        .max(100),

    intensidade: z.number()
        .int('A intensidade deve ser um número inteiro.')
        .min(1, 'A intensidade mínima é 1.')
        .max(5, 'A intensidade máxima é 5.'),

    dataRegistro: z.iso.date({
        message: 'Informe uma data de registro válida.'
    }),

    observacoes: z.string()
        .max(2000)
        .nullable()
        .optional()
});
```

### `src/controladores/AutenticacaoControlador.js`

```
import AutenticacaoServico from '../servicos/AutenticacaoServico.js';

export default class AutenticacaoControlador {

    // Controla o cadastro de usuários.
    static async cadastrar(req, res) {
        const resultado = await AutenticacaoServico.cadastrar(
            req.body
        );

        return res.status(201).json({
            mensagem: 'Usuário cadastrado com sucesso.',
            dados: resultado
        });
    }

    // Controla a autenticação de usuários.
    static async entrar(req, res) {
        const resultado = await AutenticacaoServico.entrar(
            req.body
        );

        return res.status(200).json({
            mensagem: 'Autenticação realizada com sucesso.',
            dados: resultado
        });
    }
}
```

### `src/controladores/CicloControlador.js`

```
import CicloServico from '../servicos/CicloServico.js';

export default class CicloControlador {

    // Registra um ciclo menstrual.
    static async registrar(req, res) {
        const ciclo = await CicloServico.registrar(
            req.usuarioId,
            req.body
        );

        return res.status(201).json({
            mensagem: 'Ciclo menstrual registrado com sucesso.',
            dados: ciclo.paraResposta()
        });
    }

    // Retorna o histórico de ciclos do usuário.
    static async listar(req, res) {
        const ciclos = await CicloServico.consultarHistorico(
            req.usuarioId
        );

        return res.status(200).json({
            quantidade: ciclos.length,
            dados: ciclos.map((ciclo) => ciclo.paraResposta())
        });
    }

    // Retorna os detalhes de um ciclo específico.
    static async buscarPorId(req, res) {
        const ciclo = await CicloServico.consultarPorId(
            req.params.id,
            req.usuarioId
        );

        return res.status(200).json({
            dados: ciclo.paraResposta()
        });
    }
}
```

### `src/controladores/SintomaControlador.js`

```
import SintomaServico from '../servicos/SintomaServico.js';

export default class SintomaControlador {

    // Registra um sintoma associado a um ciclo.
    static async registrar(req, res) {
        const sintoma = await SintomaServico.registrar(
            req.usuarioId,
            req.params.cicloId,
            req.body
        );

        return res.status(201).json({
            mensagem: 'Sintoma registrado com sucesso.',
            dados: sintoma.paraResposta()
        });
    }

    // Consulta os sintomas associados a um ciclo.
    static async listarPorCiclo(req, res) {
        const sintomas = await SintomaServico.consultarPorCiclo(
            req.usuarioId,
            req.params.cicloId
        );

        return res.status(200).json({
            quantidade: sintomas.length,
            dados: sintomas.map(
                (sintoma) => sintoma.paraResposta()
            )
        });
    }

    // Consulta o histórico completo de sintomas do usuário.
    static async listarHistorico(req, res) {
        const sintomas = await SintomaServico.consultarHistorico(
            req.usuarioId
        );

        return res.status(200).json({
            quantidade: sintomas.length,
            dados: sintomas.map(
                (sintoma) => sintoma.paraResposta()
            )
        });
    }
}
```

### `src/rotas/AutenticacaoRotas.js`

```
import { Router } from 'express';

import AutenticacaoControlador from '../controladores/AutenticacaoControlador.js';

import validacaoMiddleware from '../middlewares/ValidacaoMiddleware.js';

import {
    cadastroEsquema,
    loginEsquema
} from '../validacoes/AutenticacaoValidacao.js';

const rotas = Router();

// Cadastro de usuário.
rotas.post(
    '/cadastro',
    validacaoMiddleware(cadastroEsquema),
    AutenticacaoControlador.cadastrar
);

// Autenticação e geração de token JWT.
rotas.post(
    '/login',
    validacaoMiddleware(loginEsquema),
    AutenticacaoControlador.entrar
);

export default rotas;
```

### `src/rotas/CicloRotas.js`

```
import { Router } from 'express';

import CicloControlador from '../controladores/CicloControlador.js';

import SintomaControlador from '../controladores/SintomaControlador.js';

import autenticacaoMiddleware from '../middlewares/AutenticacaoMiddleware.js';

import validacaoMiddleware from '../middlewares/ValidacaoMiddleware.js';

import { cicloEsquema } from '../validacoes/CicloValidacao.js';

import { sintomaEsquema } from '../validacoes/SintomaValidacao.js';

const rotas = Router();

// Todas as rotas exigem autenticação.
rotas.use(autenticacaoMiddleware);

// Registro de ciclos menstruais.
rotas.post(
    '/',
    validacaoMiddleware(cicloEsquema),
    CicloControlador.registrar
);

// Histórico de ciclos menstruais.
rotas.get(
    '/',
    CicloControlador.listar
);

// Consulta de um ciclo específico.
rotas.get(
    '/:id',
    CicloControlador.buscarPorId
);

// Registro de sintomas vinculados a um ciclo.
rotas.post(
    '/:cicloId/sintomas',
    validacaoMiddleware(sintomaEsquema),
    SintomaControlador.registrar
);

// Histórico de sintomas de um ciclo específico.
rotas.get(
    '/:cicloId/sintomas',
    SintomaControlador.listarPorCiclo
);

export default rotas;
```

### `src/rotas/SintomaRotas.js`

```
import { Router } from 'express';

import SintomaControlador from '../controladores/SintomaControlador.js';

import autenticacaoMiddleware from '../middlewares/AutenticacaoMiddleware.js';

const rotas = Router();

// Todas as rotas exigem autenticação.
rotas.use(autenticacaoMiddleware);

// Histórico completo de sintomas do usuário autenticado.
rotas.get(
    '/',
    SintomaControlador.listarHistorico
);

export default rotas;
```

### `src/rotas/index.js`

```
import { Router } from 'express';

import autenticacaoRotas from './AutenticacaoRotas.js';
import cicloRotas from './CicloRotas.js';
import sintomaRotas from './SintomaRotas.js';

const rotas = Router();

// Agrupamento das rotas da aplicação.
rotas.use('/autenticacao', autenticacaoRotas);

rotas.use('/ciclos', cicloRotas);

rotas.use('/sintomas', sintomaRotas);

export default rotas;
```

### `src/aplicacao.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import { rateLimit } from 'express-rate-limit';

import ambiente from './configuracoes/ambiente.js';

import rotas from './rotas/index.js';

import tratamentoErrosMiddleware from './middlewares/TratamentoErrosMiddleware.js';

const aplicacao = express();

// Proteção dos cabeçalhos HTTP.
aplicacao.use(helmet());

// Configuração de acesso entre origens.
aplicacao.use(cors({
    origin: ambiente.cors.origem === '*'
        ? '*'
        : ambiente.cors.origem.split(',').map(
            (origem) => origem.trim()
        )
}));

// Limitação do tamanho das requisições JSON.
aplicacao.use(express.json({
    limit: '10kb'
}));

// Limitação de tentativas de requisição.
aplicacao.use(rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: 'draft-7',
    legacyHeaders: false,
    message: {
        mensagem: 'Limite de requisições excedido. Tente novamente mais tarde.'
    }
}));

// Verificação de disponibilidade da aplicação.
aplicacao.get('/saude', (req, res) => {
    res.status(200).json({
        status: 'OK',
        mensagem: 'API de acompanhamento menstrual funcionando.'
    });
});

// Registro das rotas da API.
aplicacao.use('/api', rotas);

// Tratamento de rotas inexistentes.
aplicacao.use((req, res) => {
    res.status(404).json({
        mensagem: 'Rota não encontrada.'
    });
});

// Middleware global de tratamento de erros.
aplicacao.use(tratamentoErrosMiddleware);

export default aplicacao;
```

### `src/servidor.js`

```
import aplicacao from './aplicacao.js';

import banco from './configuracoes/banco.js';

import ambiente from './configuracoes/ambiente.js';

let servidor;

// Inicializa a aplicação e verifica a conexão com o PostgreSQL.
async function iniciarServidor() {
    try {
        await banco.query('SELECT 1');

        console.log('Conexão com PostgreSQL estabelecida.');

        servidor = aplicacao.listen(
            ambiente.porta,
            () => {
                console.log(
                    `Servidor iniciado na porta ${ambiente.porta}.`
                );
            }
        );
    } catch (erro) {
        console.error(
            'Não foi possível iniciar a aplicação:',
            erro
        );

        process.exit(1);
    }
}

// Encerramento controlado do servidor.
async function encerrarServidor(sinal) {
    console.log(`Recebido sinal ${sinal}. Encerrando aplicação...`);

    if (servidor) {
        servidor.close(async () => {
            try {
                await banco.end();

                console.log('Conexões com o banco encerradas.');

                process.exit(0);
            } catch (erro) {
                console.error('Erro ao encerrar o banco:', erro);

                process.exit(1);
            }
        });
    } else {
        await banco.end();
        process.exit(0);
    }
}

// Tratamento de sinais do sistema operacional.
process.on('SIGINT', () => encerrarServidor('SIGINT'));

process.on('SIGTERM', () => encerrarServidor('SIGTERM'));

// Inicialização do servidor.
iniciarServidor();
```