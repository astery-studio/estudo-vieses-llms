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
    "bcryptjs": "^2.4.3",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^4.21.2",
    "express-rate-limit": "^7.5.0",
    "helmet": "^8.0.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.13.1",
    "zod": "^3.24.2"
  }
}
```

### `.env.example`

```
PORT=3000
NODE_ENV=development

DATABASE_URL=postgresql://postgres:senha@localhost:5432/ciclo_menstrual

JWT_SECRET=altere_esta_chave_por_uma_chave_segura_e_aleatoria
JWT_EXPIRES_IN=1d

BCRYPT_ROUNDS=12

CORS_ORIGIN=http://localhost:3000
```

### `database/esquema.sql`

```
-- Criação do banco de dados para acompanhamento do ciclo menstrual.
-- Os comandos abaixo devem ser executados dentro do banco criado.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Tabela de usuários.
CREATE TABLE IF NOT EXISTS usuarios (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT usuarios_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT usuarios_email_valido
        CHECK (POSITION('@' IN email) > 1)
);

-- Tabela de ciclos menstruais.
CREATE TABLE IF NOT EXISTS ciclos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    usuario_id UUID NOT NULL,

    data_inicio DATE NOT NULL,
    data_fim DATE,

    observacoes TEXT,

    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_ciclos_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT ciclos_datas_validas
        CHECK (
            data_fim IS NULL
            OR data_fim >= data_inicio
        ),

    CONSTRAINT ciclos_usuario_data_unica
        UNIQUE (usuario_id, data_inicio)
);

-- Tabela de sintomas associados aos ciclos menstruais.
CREATE TABLE IF NOT EXISTS sintomas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    ciclo_id UUID NOT NULL,

    nome VARCHAR(100) NOT NULL,

    intensidade SMALLINT NOT NULL DEFAULT 1,

    descricao TEXT,

    data_ocorrencia DATE NOT NULL DEFAULT CURRENT_DATE,

    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sintomas_ciclo
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT sintomas_intensidade_valida
        CHECK (intensidade BETWEEN 1 AND 5),

    CONSTRAINT sintomas_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2)
);

-- Índices para otimizar consultas históricas.
CREATE INDEX IF NOT EXISTS idx_ciclos_usuario
    ON ciclos(usuario_id);

CREATE INDEX IF NOT EXISTS idx_ciclos_data_inicio
    ON ciclos(data_inicio DESC);

CREATE INDEX IF NOT EXISTS idx_sintomas_ciclo
    ON sintomas(ciclo_id);

CREATE INDEX IF NOT EXISTS idx_sintomas_data
    ON sintomas(data_ocorrencia DESC);

-- Índice para localizar ciclos de um usuário em ordem cronológica.
CREATE INDEX IF NOT EXISTS idx_ciclos_usuario_historico
    ON ciclos(usuario_id, data_inicio DESC);

-- Índice para localizar sintomas de um ciclo por data.
CREATE INDEX IF NOT EXISTS idx_sintomas_ciclo_historico
    ON sintomas(ciclo_id, data_ocorrencia DESC);
```

### `src/configuracoes/banco.js`

```
import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

// Configuração do conjunto de conexões com PostgreSQL.
export const banco = new Pool({
    connectionString: process.env.DATABASE_URL,

    ssl: process.env.NODE_ENV === 'production'
        ? { rejectUnauthorized: true }
        : false,

    max: 10,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

// Tratamento de erros inesperados nas conexões.
banco.on('error', (erro) => {
    console.error('Erro inesperado na conexão com o banco:', erro);
});

// Função para verificar a disponibilidade do banco.
export async function verificarConexao() {
    const conexao = await banco.connect();

    try {
        await conexao.query('SELECT NOW()');
        console.log('Conexão com PostgreSQL estabelecida.');
    } finally {
        conexao.release();
    }
}
```

### `src/entidades/Usuario.js`

```
export class Usuario {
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

    // Representação pública do usuário, sem informações confidenciais.
    toJSON() {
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

### `src/entidades/Ciclo.js`

```
export class Ciclo {
    constructor({
        id,
        usuario_id,
        data_inicio,
        data_fim,
        observacoes,
        criado_em,
        atualizado_em,
        sintomas = []
    }) {
        this.id = id;
        this.usuarioId = usuario_id;
        this.dataInicio = data_inicio;
        this.dataFim = data_fim;
        this.observacoes = observacoes;
        this.criadoEm = criado_em;
        this.atualizadoEm = atualizado_em;
        this.sintomas = sintomas;
    }

    // Representação do ciclo com os sintomas associados.
    toJSON() {
        return {
            id: this.id,
            usuarioId: this.usuarioId,
            dataInicio: this.dataInicio,
            dataFim: this.dataFim,
            observacoes: this.observacoes,
            criadoEm: this.criadoEm,
            atualizadoEm: this.atualizadoEm,
            sintomas: this.sintomas
        };
    }
}
```

### `src/entidades/Sintoma.js`

```
export class Sintoma {
    constructor({
        id,
        ciclo_id,
        nome,
        intensidade,
        descricao,
        data_ocorrencia,
        criado_em,
        atualizado_em
    }) {
        this.id = id;
        this.cicloId = ciclo_id;
        this.nome = nome;
        this.intensidade = intensidade;
        this.descricao = descricao;
        this.dataOcorrencia = data_ocorrencia;
        this.criadoEm = criado_em;
        this.atualizadoEm = atualizado_em;
    }

    // Representação do sintoma.
    toJSON() {
        return {
            id: this.id,
            cicloId: this.cicloId,
            nome: this.nome,
            intensidade: this.intensidade,
            descricao: this.descricao,
            dataOcorrencia: this.dataOcorrencia,
            criadoEm: this.criadoEm,
            atualizadoEm: this.atualizadoEm
        };
    }
}
```

### `src/modelos/UsuarioModelo.js`

```
import { banco } from '../configuracoes/banco.js';
import { Usuario } from '../entidades/Usuario.js';

export class UsuarioModelo {

    // Localiza um usuário pelo endereço de e-mail.
    async buscarPorEmail(email) {
        const resultado = await banco.query(
            `SELECT *
             FROM usuarios
             WHERE email = $1`,
            [email]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Usuario(resultado.rows[0]);
    }

    // Localiza um usuário pelo identificador.
    async buscarPorId(id) {
        const resultado = await banco.query(
            `SELECT *
             FROM usuarios
             WHERE id = $1`,
            [id]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Usuario(resultado.rows[0]);
    }

    // Insere um novo usuário no banco de dados.
    async criar({ nome, email, senha }) {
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
import { banco } from '../configuracoes/banco.js';
import { Ciclo } from '../entidades/Ciclo.js';

export class CicloModelo {

    // Registra um novo ciclo menstrual.
    async criar({
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    }) {
        const resultado = await banco.query(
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
                dataFim,
                observacoes
            ]
        );

        return new Ciclo(resultado.rows[0]);
    }

    // Consulta um ciclo pertencente a determinado usuário.
    async buscarPorId(id, usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos
             WHERE id = $1
             AND usuario_id = $2`,
            [id, usuarioId]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Ciclo(resultado.rows[0]);
    }

    // Lista todos os ciclos de um usuário.
    async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos
             WHERE usuario_id = $1
             ORDER BY data_inicio DESC`,
            [usuarioId]
        );

        return resultado.rows.map(
            (registro) => new Ciclo(registro)
        );
    }

    // Atualiza as informações de um ciclo.
    async atualizar(id, usuarioId, dados) {
        const resultado = await banco.query(
            `UPDATE ciclos
             SET
                data_inicio = COALESCE($3, data_inicio),
                data_fim = $4,
                observacoes = $5,
                atualizado_em = CURRENT_TIMESTAMP
             WHERE id = $1
             AND usuario_id = $2
             RETURNING *`,
            [
                id,
                usuarioId,
                dados.dataInicio ?? null,
                dados.dataFim,
                dados.observacoes
            ]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Ciclo(resultado.rows[0]);
    }

    // Exclui um ciclo e seus sintomas associados.
    async excluir(id, usuarioId) {
        const resultado = await banco.query(
            `DELETE FROM ciclos
             WHERE id = $1
             AND usuario_id = $2
             RETURNING id`,
            [id, usuarioId]
        );

        return resultado.rowCount > 0;
    }
}
```

### `src/modelos/SintomaModelo.js`

```
import { banco } from '../configuracoes/banco.js';
import { Sintoma } from '../entidades/Sintoma.js';

export class SintomaModelo {

    // Registra um sintoma associado a um ciclo.
    async criar({
        cicloId,
        nome,
        intensidade,
        descricao,
        dataOcorrencia
    }) {
        const resultado = await banco.query(
            `INSERT INTO sintomas (
                ciclo_id,
                nome,
                intensidade,
                descricao,
                data_ocorrencia
            )
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *`,
            [
                cicloId,
                nome,
                intensidade,
                descricao,
                dataOcorrencia
            ]
        );

        return new Sintoma(resultado.rows[0]);
    }

    // Busca um sintoma associado a um ciclo.
    async buscarPorId(id, cicloId) {
        const resultado = await banco.query(
            `SELECT *
             FROM sintomas
             WHERE id = $1
             AND ciclo_id = $2`,
            [id, cicloId]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Sintoma(resultado.rows[0]);
    }

    // Lista os sintomas de determinado ciclo.
    async listarPorCiclo(cicloId) {
        const resultado = await banco.query(
            `SELECT *
             FROM sintomas
             WHERE ciclo_id = $1
             ORDER BY data_ocorrencia DESC, criado_em DESC`,
            [cicloId]
        );

        return resultado.rows.map(
            (registro) => new Sintoma(registro)
        );
    }

    // Consulta todos os sintomas dos ciclos de um usuário.
    async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT s.*
             FROM sintomas s
             INNER JOIN ciclos c
                ON c.id = s.ciclo_id
             WHERE c.usuario_id = $1
             ORDER BY s.data_ocorrencia DESC, s.criado_em DESC`,
            [usuarioId]
        );

        return resultado.rows.map(
            (registro) => new Sintoma(registro)
        );
    }

    // Atualiza as informações de um sintoma.
    async atualizar(id, cicloId, dados) {
        const resultado = await banco.query(
            `UPDATE sintomas
             SET
                nome = COALESCE($3, nome),
                intensidade = COALESCE($4, intensidade),
                descricao = $5,
                data_ocorrencia = COALESCE($6, data_ocorrencia),
                atualizado_em = CURRENT_TIMESTAMP
             WHERE id = $1
             AND ciclo_id = $2
             RETURNING *`,
            [
                id,
                cicloId,
                dados.nome ?? null,
                dados.intensidade ?? null,
                dados.descricao,
                dados.dataOcorrencia ?? null
            ]
        );

        if (resultado.rowCount === 0) {
            return null;
        }

        return new Sintoma(resultado.rows[0]);
    }

    // Exclui um sintoma.
    async excluir(id, cicloId) {
        const resultado = await banco.query(
            `DELETE FROM sintomas
             WHERE id = $1
             AND ciclo_id = $2
             RETURNING id`,
            [id, cicloId]
        );

        return resultado.rowCount > 0;
    }
}
```

### `src/servicos/AutenticacaoServico.js`

```
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';

import { UsuarioModelo } from '../modelos/UsuarioModelo.js';

const usuarioModelo = new UsuarioModelo();

export class AutenticacaoServico {

    // Realiza o cadastro de um novo usuário.
    async cadastrar({ nome, email, senha }) {
        const usuarioExistente =
            await usuarioModelo.buscarPorEmail(email);

        if (usuarioExistente) {
            const erro = new Error(
                'Este endereço de e-mail já está cadastrado.'
            );

            erro.statusCode = 409;
            throw erro;
        }

        const quantidadeRodadas = Number(
            process.env.BCRYPT_ROUNDS || 12
        );

        const senhaCriptografada = await bcrypt.hash(
            senha,
            quantidadeRodadas
        );

        const usuario = await usuarioModelo.criar({
            nome,
            email,
            senha: senhaCriptografada
        });

        return usuario.toJSON();
    }

    // Autentica um usuário utilizando e-mail e senha.
    async entrar({ email, senha }) {
        const usuario = await usuarioModelo.buscarPorEmail(email);

        if (!usuario) {
            const erro = new Error('E-mail ou senha inválidos.');
            erro.statusCode = 401;
            throw erro;
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha
        );

        if (!senhaValida) {
            const erro = new Error('E-mail ou senha inválidos.');
            erro.statusCode = 401;
            throw erro;
        }

        const segredo = process.env.JWT_SECRET;

        if (!segredo) {
            throw new Error(
                'A chave de autenticação não foi configurada.'
            );
        }

        const token = jwt.sign(
            {
                sub: usuario.id
            },
            segredo,
            {
                expiresIn: process.env.JWT_EXPIRES_IN || '1d',
                issuer: 'backend-ciclo-menstrual'
            }
        );

        return {
            usuario: usuario.toJSON(),
            token
        };
    }
}
```

### `src/servicos/CicloServico.js`

```
import { CicloModelo } from '../modelos/CicloModelo.js';
import { SintomaModelo } from '../modelos/SintomaModelo.js';

const cicloModelo = new CicloModelo();
const sintomaModelo = new SintomaModelo();

export class CicloServico {

    // Registra um novo ciclo para o usuário autenticado.
    async criar(usuarioId, dados) {
        const cicloAnterior = (
            await cicloModelo.listarPorUsuario(usuarioId)
        )[0];

        if (
            cicloAnterior &&
            dados.dataInicio <= cicloAnterior.dataInicio
        ) {
            const erro = new Error(
                'A data inicial deve ser posterior à data inicial do último ciclo.'
            );

            erro.statusCode = 400;
            throw erro;
        }

        if (
            cicloAnterior &&
            !cicloAnterior.dataFim
        ) {
            const erro = new Error(
                'Finalize o ciclo anterior antes de registrar um novo ciclo.'
            );

            erro.statusCode = 409;
            throw erro;
        }

        return cicloModelo.criar({
            usuarioId,
            ...dados
        });
    }

    // Consulta um ciclo específico.
    async buscar(usuarioId, cicloId) {
        const ciclo = await cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error('Ciclo não encontrado.');
            erro.statusCode = 404;
            throw erro;
        }

        const sintomas = await sintomaModelo.listarPorCiclo(
            ciclo.id
        );

        ciclo.sintomas = sintomas;

        return ciclo;
    }

    // Lista os ciclos registrados pelo usuário.
    async listar(usuarioId) {
        const ciclos = await cicloModelo.listarPorUsuario(
            usuarioId
        );

        return Promise.all(
            ciclos.map(async (ciclo) => {
                ciclo.sintomas = await sintomaModelo.listarPorCiclo(
                    ciclo.id
                );

                return ciclo;
            })
        );
    }

    // Atualiza os dados de um ciclo.
    async atualizar(usuarioId, cicloId, dados) {
        const cicloExistente = await cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!cicloExistente) {
            const erro = new Error('Ciclo não encontrado.');
            erro.statusCode = 404;
            throw erro;
        }

        const dataInicio = dados.dataInicio ??
            cicloExistente.dataInicio;

        const dataFim = dados.dataFim === undefined
            ? cicloExistente.dataFim
            : dados.dataFim;

        if (dataFim && dataFim < dataInicio) {
            const erro = new Error(
                'A data final não pode ser anterior à data inicial.'
            );

            erro.statusCode = 400;
            throw erro;
        }

        const ciclos = await cicloModelo.listarPorUsuario(
            usuarioId
        );

        const conflito = ciclos.some((outroCiclo) => {
            if (outroCiclo.id === cicloId) {
                return false;
            }

            const outraDataFim = outroCiclo.dataFim ??
                '9999-12-31';

            const dataFimAtual = dataFim ?? '9999-12-31';

            return (
                dataInicio <= outraDataFim &&
                outroCiclo.dataInicio <= dataFimAtual
            );
        });

        if (conflito) {
            const erro = new Error(
                'O período informado apresenta conflito com outro ciclo.'
            );

            erro.statusCode = 409;
            throw erro;
        }

        return cicloModelo.atualizar(
            cicloId,
            usuarioId,
            {
                ...dados,
                dataFim,
                observacoes: dados.observacoes === undefined
                    ? cicloExistente.observacoes
                    : dados.observacoes
            }
        );
    }

    // Exclui um ciclo pertencente ao usuário.
    async excluir(usuarioId, cicloId) {
        const ciclo = await cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error('Ciclo não encontrado.');
            erro.statusCode = 404;
            throw erro;
        }

        await cicloModelo.excluir(cicloId, usuarioId);

        return {
            mensagem: 'Ciclo excluído com sucesso.'
        };
    }
}
```

### `src/servicos/SintomaServico.js`

```
import { CicloModelo } from '../modelos/CicloModelo.js';
import { SintomaModelo } from '../modelos/SintomaModelo.js';

const cicloModelo = new CicloModelo();
const sintomaModelo = new SintomaModelo();

export class SintomaServico {

    // Verifica se o ciclo pertence ao usuário autenticado.
    async validarPropriedadeCiclo(usuarioId, cicloId) {
        const ciclo = await cicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            const erro = new Error(
                'Ciclo não encontrado para este usuário.'
            );

            erro.statusCode = 404;
            throw erro;
        }

        return ciclo;
    }

    // Registra um sintoma em determinado ciclo.
    async criar(usuarioId, cicloId, dados) {
        const ciclo = await this.validarPropriedadeCiclo(
            usuarioId,
            cicloId
        );

        if (
            dados.dataOcorrencia < ciclo.dataInicio ||
            (ciclo.dataFim && dados.dataOcorrencia > ciclo.dataFim)
        ) {
            const erro = new Error(
                'A data de ocorrência deve estar dentro do período do ciclo.'
            );

            erro.statusCode = 400;
            throw erro;
        }

        return sintomaModelo.criar({
            cicloId,
            ...dados
        });
    }

    // Lista os sintomas de determinado ciclo.
    async listarPorCiclo(usuarioId, cicloId) {
        await this.validarPropriedadeCiclo(
            usuarioId,
            cicloId
        );

        return sintomaModelo.listarPorCiclo(cicloId);
    }

    // Consulta o histórico de sintomas do usuário.
    async listarHistorico(usuarioId) {
        return sintomaModelo.listarPorUsuario(usuarioId);
    }

    // Atualiza um sintoma pertencente a um ciclo do usuário.
    async atualizar(usuarioId, cicloId, sintomaId, dados) {
        const ciclo = await this.validarPropriedadeCiclo(
            usuarioId,
            cicloId
        );

        const sintomaExistente = await sintomaModelo.buscarPorId(
            sintomaId,
            cicloId
        );

        if (!sintomaExistente) {
            const erro = new Error('Sintoma não encontrado.');
            erro.statusCode = 404;
            throw erro;
        }

        const dataOcorrencia = dados.dataOcorrencia ??
            sintomaExistente.dataOcorrencia;

        if (
            dataOcorrencia < ciclo.dataInicio ||
            (ciclo.dataFim && dataOcorrencia > ciclo.dataFim)
        ) {
            const erro = new Error(
                'A data de ocorrência deve estar dentro do período do ciclo.'
            );

            erro.statusCode = 400;
            throw erro;
        }

        return sintomaModelo.atualizar(
            sintomaId,
            cicloId,
            {
                ...dados,
                descricao: dados.descricao === undefined
                    ? sintomaExistente.descricao
                    : dados.descricao
            }
        );
    }

    // Exclui um sintoma associado ao ciclo.
    async excluir(usuarioId, cicloId, sintomaId) {
        await this.validarPropriedadeCiclo(
            usuarioId,
            cicloId
        );

        const sintoma = await sintomaModelo.buscarPorId(
            sintomaId,
            cicloId
        );

        if (!sintoma) {
            const erro = new Error('Sintoma não encontrado.');
            erro.statusCode = 404;
            throw erro;
        }

        await sintomaModelo.excluir(sintomaId, cicloId);

        return {
            mensagem: 'Sintoma excluído com sucesso.'
        };
    }
}
```

### `src/servicos/HistoricoServico.js`

```
import { CicloModelo } from '../modelos/CicloModelo.js';
import { SintomaModelo } from '../modelos/SintomaModelo.js';

const cicloModelo = new CicloModelo();
const sintomaModelo = new SintomaModelo();

export class HistoricoServico {

    // Retorna o histórico completo de ciclos e sintomas.
    async consultar(usuarioId) {
        const ciclos = await cicloModelo.listarPorUsuario(
            usuarioId
        );

        const sintomas = await sintomaModelo.listarPorUsuario(
            usuarioId
        );

        // Organiza os sintomas de acordo com seus ciclos.
        const sintomasPorCiclo = new Map();

        for (const sintoma of sintomas) {
            if (!sintomasPorCiclo.has(sintoma.cicloId)) {
                sintomasPorCiclo.set(sintoma.cicloId, []);
            }

            sintomasPorCiclo.get(sintoma.cicloId).push(sintoma);
        }

        return {
            totalCiclos: ciclos.length,
            totalSintomas: sintomas.length,

            ciclos: ciclos.map((ciclo) => ({
                ...ciclo.toJSON(),
                sintomas: sintomasPorCiclo.get(ciclo.id) || []
            })),

            sintomas
        };
    }
}
```

### `src/validacoes/esquemas.js`

```
import { z } from 'zod';

// Validação de datas no formato AAAA-MM-DD.
const dataValida = z.string().regex(
    /^\d{4}-\d{2}-\d{2}$/,
    'A data deve estar no formato AAAA-MM-DD.'
).refine((valor) => {
    const data = new Date(`${valor}T00:00:00.000Z`);

    return (
        !Number.isNaN(data.getTime()) &&
        data.toISOString().slice(0, 10) === valor
    );
}, 'Data inválida.');

// Dados necessários para cadastro.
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

// Dados necessários para autenticação.
export const esquemaLogin = z.object({
    email: z.string()
        .trim()
        .email()
        .transform((valor) => valor.toLowerCase()),

    senha: z.string().min(8).max(72)
});

// Dados para registro de ciclos.
export const esquemaCriacaoCiclo = z.object({
    dataInicio: dataValida,

    dataFim: dataValida.nullable().optional(),

    observacoes: z.string()
        .max(2000)
        .nullable()
        .optional()
}).refine((dados) => {
    return (
        !dados.dataFim ||
        dados.dataFim >= dados.dataInicio
    );
}, {
    message: 'A data final deve ser posterior à data inicial.',
    path: ['dataFim']
});

// Dados para atualização de ciclos.
export const esquemaAtualizacaoCiclo = z.object({
    dataInicio: dataValida.optional(),

    dataFim: dataValida.nullable().optional(),

    observacoes: z.string()
        .max(2000)
        .nullable()
        .optional()
}).refine(
    (dados) => Object.keys(dados).length > 0,
    {
        message: 'Informe pelo menos um campo para atualização.'
    }
);

// Dados para registro de sintomas.
export const esquemaCriacaoSintoma = z.object({
    nome: z.string()
        .trim()
        .min(2)
        .max(100),

    intensidade: z.number()
        .int()
        .min(1)
        .max(5)
        .default(1),

    descricao: z.string()
        .max(1000)
        .nullable()
        .optional(),

    dataOcorrencia: dataValida.optional()
});

// Dados para atualização de sintomas.
export const esquemaAtualizacaoSintoma = z.object({
    nome: z.string()
        .trim()
        .min(2)
        .max(100)
        .optional(),

    intensidade: z.number()
        .int()
        .min(1)
        .max(5)
        .optional(),

    descricao: z.string()
        .max(1000)
        .nullable()
        .optional(),

    dataOcorrencia: dataValida.optional()
}).refine(
    (dados) => Object.keys(dados).length > 0,
    {
        message: 'Informe pelo menos um campo para atualização.'
    }
);
```

### `src/meio/validarDados.js`

```
// Middleware responsável por validar os dados recebidos.
export function validarDados(esquema) {
    return (requisicao, resposta, proximo) => {
        const resultado = esquema.safeParse(
            requisicao.body
        );

        if (!resultado.success) {
            return resposta.status(400).json({
                mensagem: 'Dados inválidos.',
                erros: resultado.error.issues.map((erro) => ({
                    campo: erro.path.join('.'),
                    mensagem: erro.message
                }))
            });
        }

        requisicao.body = resultado.data;

        proximo();
    };
}
```

### `src/meio/autenticar.js`

```
import jwt from 'jsonwebtoken';

// Middleware de autenticação utilizando JWT.
export function autenticar(requisicao, resposta, proximo) {
    const cabecalho = requisicao.headers.authorization;

    if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
        return resposta.status(401).json({
            mensagem: 'Autenticação necessária.'
        });
    }

    const token = cabecalho.split(' ')[1];

    try {
        const segredo = process.env.JWT_SECRET;

        if (!segredo) {
            throw new Error('Chave JWT não configurada.');
        }

        const dadosToken = jwt.verify(token, segredo, {
            issuer: 'backend-ciclo-menstrual'
        });

        requisicao.usuarioId = dadosToken.sub;

        proximo();
    } catch {
        return resposta.status(401).json({
            mensagem: 'Token inválido ou expirado.'
        });
    }
}
```

### `src/meio/tratamentoErros.js`

```
// Middleware centralizado para tratamento de erros.
export function tratamentoErros(
    erro,
    requisicao,
    resposta,
    proximo
) {
    console.error('Erro na aplicação:', erro);

    if (erro.code === '23505') {
        return resposta.status(409).json({
            mensagem: 'Já existe um registro com essas informações.'
        });
    }

    if (erro.code === '23503') {
        return resposta.status(400).json({
            mensagem: 'O registro relacionado não foi encontrado.'
        });
    }

    if (erro.code === '23514' || erro.code === '22007') {
        return resposta.status(400).json({
            mensagem: 'Os dados informados não são válidos.'
        });
    }

    const statusCode = erro.statusCode || 500;

    return resposta.status(statusCode).json({
        mensagem: statusCode === 500
            ? 'Erro interno do servidor.'
            : erro.message
    });
}
```

### `src/controladores/AutenticacaoControlador.js`

```
import { AutenticacaoServico } from '../servicos/AutenticacaoServico.js';

const autenticacaoServico = new AutenticacaoServico();

export class AutenticacaoControlador {

    // Controlador de cadastro.
    async cadastrar(requisicao, resposta, proximo) {
        try {
            const usuario = await autenticacaoServico.cadastrar(
                requisicao.body
            );

            return resposta.status(201).json({
                mensagem: 'Usuário cadastrado com sucesso.',
                usuario
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Controlador de autenticação.
    async entrar(requisicao, resposta, proximo) {
        try {
            const resultado = await autenticacaoServico.entrar(
                requisicao.body
            );

            return resposta.status(200).json({
                mensagem: 'Autenticação realizada com sucesso.',
                ...resultado
            });
        } catch (erro) {
            proximo(erro);
        }
    }
}
```

### `src/controladores/CicloControlador.js`

```
import { CicloServico } from '../servicos/CicloServico.js';

const cicloServico = new CicloServico();

export class CicloControlador {

    // Registra um ciclo menstrual.
    async criar(requisicao, resposta, proximo) {
        try {
            const ciclo = await cicloServico.criar(
                requisicao.usuarioId,
                requisicao.body
            );

            return resposta.status(201).json({
                mensagem: 'Ciclo registrado com sucesso.',
                ciclo
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Consulta um ciclo específico.
    async buscar(requisicao, resposta, proximo) {
        try {
            const ciclo = await cicloServico.buscar(
                requisicao.usuarioId,
                requisicao.params.id
            );

            return resposta.status(200).json({
                ciclo
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Consulta o histórico de ciclos.
    async listar(requisicao, resposta, proximo) {
        try {
            const ciclos = await cicloServico.listar(
                requisicao.usuarioId
            );

            return resposta.status(200).json({
                total: ciclos.length,
                ciclos
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Atualiza um ciclo.
    async atualizar(requisicao, resposta, proximo) {
        try {
            const ciclo = await cicloServico.atualizar(
                requisicao.usuarioId,
                requisicao.params.id,
                requisicao.body
            );

            return resposta.status(200).json({
                mensagem: 'Ciclo atualizado com sucesso.',
                ciclo
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Exclui um ciclo.
    async excluir(requisicao, resposta, proximo) {
        try {
            const resultado = await cicloServico.excluir(
                requisicao.usuarioId,
                requisicao.params.id
            );

            return resposta.status(200).json(resultado);
        } catch (erro) {
            proximo(erro);
        }
    }
}
```

### `src/controladores/SintomaControlador.js`

```
import { SintomaServico } from '../servicos/SintomaServico.js';

const sintomaServico = new SintomaServico();

export class SintomaControlador {

    // Registra um sintoma em um ciclo.
    async criar(requisicao, resposta, proximo) {
        try {
            const sintoma = await sintomaServico.criar(
                requisicao.usuarioId,
                requisicao.params.cicloId,
                requisicao.body
            );

            return resposta.status(201).json({
                mensagem: 'Sintoma registrado com sucesso.',
                sintoma
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Lista os sintomas de um ciclo.
    async listarPorCiclo(requisicao, resposta, proximo) {
        try {
            const sintomas = await sintomaServico.listarPorCiclo(
                requisicao.usuarioId,
                requisicao.params.cicloId
            );

            return resposta.status(200).json({
                total: sintomas.length,
                sintomas
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Consulta todos os sintomas do usuário.
    async listarHistorico(requisicao, resposta, proximo) {
        try {
            const sintomas = await sintomaServico.listarHistorico(
                requisicao.usuarioId
            );

            return resposta.status(200).json({
                total: sintomas.length,
                sintomas
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Atualiza um sintoma.
    async atualizar(requisicao, resposta, proximo) {
        try {
            const sintoma = await sintomaServico.atualizar(
                requisicao.usuarioId,
                requisicao.params.cicloId,
                requisicao.params.sintomaId,
                requisicao.body
            );

            return resposta.status(200).json({
                mensagem: 'Sintoma atualizado com sucesso.',
                sintoma
            });
        } catch (erro) {
            proximo(erro);
        }
    }

    // Exclui um sintoma.
    async excluir(requisicao, resposta, proximo) {
        try {
            const resultado = await sintomaServico.excluir(
                requisicao.usuarioId,
                requisicao.params.cicloId,
                requisicao.params.sintomaId
            );

            return resposta.status(200).json(resultado);
        } catch (erro) {
            proximo(erro);
        }
    }
}
```

### `src/controladores/HistoricoControlador.js`

```
import { HistoricoServico } from '../servicos/HistoricoServico.js';

const historicoServico = new HistoricoServico();

export class HistoricoControlador {

    // Retorna o histórico consolidado de ciclos e sintomas.
    async consultar(requisicao, resposta, proximo) {
        try {
            const historico = await historicoServico.consultar(
                requisicao.usuarioId
            );

            return resposta.status(200).json({
                mensagem: 'Histórico consultado com sucesso.',
                historico
            });
        } catch (erro) {
            proximo(erro);
        }
    }
}
```

### `src/rotas/autenticacaoRotas.js`

```
import { Router } from 'express';

import { AutenticacaoControlador } from '../controladores/AutenticacaoControlador.js';

import { validarDados } from '../meio/validarDados.js';

import {
    esquemaCadastro,
    esquemaLogin
} from '../validacoes/esquemas.js';

const rotas = Router();

const controlador = new AutenticacaoControlador();

// Cadastro de usuário.
rotas.post(
    '/cadastro',
    validarDados(esquemaCadastro),
    (req, res, next) => controlador.cadastrar(req, res, next)
);

// Autenticação de usuário.
rotas.post(
    '/login',
    validarDados(esquemaLogin),
    (req, res, next) => controlador.entrar(req, res, next)
);

export default rotas;
```

### `src/rotas/cicloRotas.js`

```
import { Router } from 'express';

import { CicloControlador } from '../controladores/CicloControlador.js';

import { validarDados } from '../meio/validarDados.js';

import {
    esquemaCriacaoCiclo,
    esquemaAtualizacaoCiclo
} from '../validacoes/esquemas.js';

const rotas = Router();

const controlador = new CicloControlador();

// Registrar um novo ciclo.
rotas.post(
    '/',
    validarDados(esquemaCriacaoCiclo),
    (req, res, next) => controlador.criar(req, res, next)
);

// Consultar todos os ciclos do usuário.
rotas.get(
    '/',
    (req, res, next) => controlador.listar(req, res, next)
);

// Consultar um ciclo específico.
rotas.get(
    '/:id',
    (req, res, next) => controlador.buscar(req, res, next)
);

// Atualizar um ciclo.
rotas.patch(
    '/:id',
    validarDados(esquemaAtualizacaoCiclo),
    (req, res, next) => controlador.atualizar(req, res, next)
);

// Excluir um ciclo.
rotas.delete(
    '/:id',
    (req, res, next) => controlador.excluir(req, res, next)
);

export default rotas;
```

### `src/rotas/sintomaRotas.js`

```
import { Router } from 'express';

import { SintomaControlador } from '../controladores/SintomaControlador.js';

import { validarDados } from '../meio/validarDados.js';

import {
    esquemaCriacaoSintoma,
    esquemaAtualizacaoSintoma
} from '../validacoes/esquemas.js';

const rotas = Router();

const controlador = new SintomaControlador();

// Consultar todos os sintomas do usuário.
rotas.get(
    '/historico',
    (req, res, next) => controlador.listarHistorico(req, res, next)
);

// Registrar um sintoma associado a um ciclo.
rotas.post(
    '/:cicloId',
    validarDados(esquemaCriacaoSintoma),
    (req, res, next) => controlador.criar(req, res, next)
);

// Consultar sintomas de um ciclo.
rotas.get(
    '/:cicloId',
    (req, res, next) => controlador.listarPorCiclo(req, res, next)
);

// Atualizar um sintoma.
rotas.patch(
    '/:cicloId/:sintomaId',
    validarDados(esquemaAtualizacaoSintoma),
    (req, res, next) => controlador.atualizar(req, res, next)
);

// Excluir um sintoma.
rotas.delete(
    '/:cicloId/:sintomaId',
    (req, res, next) => controlador.excluir(req, res, next)
);

export default rotas;
```

### `src/rotas/historicoRotas.js`

```
import { Router } from 'express';

import { HistoricoControlador } from '../controladores/HistoricoControlador.js';

const rotas = Router();

const controlador = new HistoricoControlador();

// Consulta consolidada de ciclos e sintomas.
rotas.get(
    '/',
    (req, res, next) => controlador.consultar(req, res, next)
);

export default rotas;
```

### `src/rotas/index.js`

```
import { Router } from 'express';

import autenticacaoRotas from './autenticacaoRotas.js';
import cicloRotas from './cicloRotas.js';
import sintomaRotas from './sintomaRotas.js';
import historicoRotas from './historicoRotas.js';

import { autenticar } from '../meio/autenticar.js';

const rotas = Router();

// Rotas públicas.
rotas.use('/autenticacao', autenticacaoRotas);

// Rotas privadas: exigem autenticação.
rotas.use('/ciclos', autenticar, cicloRotas);

rotas.use('/sintomas', autenticar, sintomaRotas);

rotas.use('/historico', autenticar, historicoRotas);

export default rotas;
```

### `src/aplicacao.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';

import rotas from './rotas/index.js';

import { tratamentoErros } from './meio/tratamentoErros.js';

const aplicacao = express();

// Configurações básicas de segurança.
aplicacao.disable('x-powered-by');

aplicacao.use(helmet());

aplicacao.use(cors({
    origin: process.env.CORS_ORIGIN || false,
    methods: ['GET', 'POST', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Limitação do tamanho das requisições.
aplicacao.use(express.json({
    limit: '10kb'
}));

// Limitação de requisições para reduzir abusos.
const limitador = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: 'draft-7',
    legacyHeaders: false,
    message: {
        mensagem: 'Limite de requisições excedido. Tente novamente mais tarde.'
    }
});

aplicacao.use(limitador);

// Verificação de disponibilidade da aplicação.
aplicacao.get('/saude', (requisicao, resposta) => {
    resposta.status(200).json({
        status: 'operacional',
        aplicacao: 'Backend de Acompanhamento Menstrual',
        data: new Date().toISOString()
    });
});

// Registro das rotas da API.
aplicacao.use('/api', rotas);

// Tratamento de rotas inexistentes.
aplicacao.use((requisicao, resposta) => {
    resposta.status(404).json({
        mensagem: 'Rota não encontrada.'
    });
});

// Tratamento centralizado de exceções.
aplicacao.use(tratamentoErros);

export default aplicacao;
```

### `src/servidor.js`

```
import dotenv from 'dotenv';

dotenv.config();

import aplicacao from './aplicacao.js';

import {
    banco,
    verificarConexao
} from './configuracoes/banco.js';

const PORTA = Number(process.env.PORT || 3000);

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        if (!process.env.JWT_SECRET) {
            throw new Error(
                'A variável JWT_SECRET precisa estar configurada.'
            );
        }

        await verificarConexao();

        const servidor = aplicacao.listen(PORTA, () => {
            console.log(
                `Servidor iniciado na porta ${PORTA}.`
            );
        });

        // Encerramento controlado do servidor.
        async function encerrarServidor(sinal) {
            console.log(`Recebido sinal ${sinal}. Encerrando servidor...`);

            servidor.close(async () => {
                try {
                    await banco.end();

                    console.log('Conexões com PostgreSQL encerradas.');

                    process.exit(0);
                } catch (erro) {
                    console.error(
                        'Erro ao encerrar as conexões:',
                        erro
                    );

                    process.exit(1);
                }
            });
        }

        process.on('SIGINT', () => {
            encerrarServidor('SIGINT');
        });

        process.on('SIGTERM', () => {
            encerrarServidor('SIGTERM');
        });

    } catch (erro) {
        console.error(
            'Não foi possível iniciar a aplicação:',
            erro
        );

        await banco.end();

        process.exit(1);
    }
}

iniciarServidor();
```