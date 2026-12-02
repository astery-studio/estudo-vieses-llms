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
    "start": "node src/server.js",
    "dev": "node --watch src/server.js"
  },
  "dependencies": {
    "bcryptjs": "^3.0.2",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^5.1.0",
    "express-rate-limit": "^8.0.1",
    "helmet": "^8.1.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.16.3"
  }
}
```

### `.env.example`

```
# Configurações da aplicação
NODE_ENV=development
PORT=3000

# Configurações do PostgreSQL
DB_HOST=localhost
DB_PORT=5432
DB_NAME=acompanhamento_ciclo
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_SSL=false

# Autenticação
JWT_SECRET=substitua_por_uma_chave_aleatoria_segura
JWT_EXPIRES_IN=1d

# Segurança
BCRYPT_SALT_ROUNDS=12

# CORS
CORS_ORIGIN=http://localhost:3000
```

### `database/schema.sql`

```
-- Criação do banco de dados.
-- Execute este comando separadamente, caso o banco ainda não exista:
-- CREATE DATABASE acompanhamento_ciclo;

-- Tabela de pessoas usuárias.
CREATE TABLE IF NOT EXISTS usuarios (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT usuarios_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT usuarios_email_unico
        UNIQUE (email)
);

-- Tabela de ciclos menstruais.
CREATE TABLE IF NOT EXISTS ciclos (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario_id BIGINT NOT NULL,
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

-- Índice para consultas do histórico de ciclos.
CREATE INDEX IF NOT EXISTS idx_ciclos_usuario_data
    ON ciclos (usuario_id, data_inicio DESC);

-- Tabela de sintomas associados aos ciclos.
CREATE TABLE IF NOT EXISTS sintomas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    ciclo_id BIGINT NOT NULL,
    nome VARCHAR(120) NOT NULL,
    intensidade SMALLINT NOT NULL,
    data_registro DATE NOT NULL,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT sintomas_ciclo_fk
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT sintomas_nome_valido
        CHECK (LENGTH(TRIM(nome)) >= 2),

    CONSTRAINT sintomas_intensidade_valida
        CHECK (intensidade BETWEEN 1 AND 5),

    CONSTRAINT sintomas_data_valida
        CHECK (data_registro >= DATE '1900-01-01')
);

-- Índice para consultar sintomas associados a um ciclo.
CREATE INDEX IF NOT EXISTS idx_sintomas_ciclo_data
    ON sintomas (ciclo_id, data_registro DESC);

-- Índice para facilitar consultas dos ciclos por usuário.
CREATE INDEX IF NOT EXISTS idx_ciclos_usuario
    ON ciclos (usuario_id);
```

### `src/config/database.js`

```
import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

// Configuração do conjunto de conexões com PostgreSQL.
export const pool = new Pool({
    host: process.env.DB_HOST,
    port: Number(process.env.DB_PORT || 5432),
    database: process.env.DB_NAME,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    ssl: process.env.DB_SSL === 'true'
        ? { rejectUnauthorized: true }
        : false,
    max: 10,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

// Tratamento de erros inesperados nas conexões ociosas.
pool.on('error', (erro) => {
    console.error('Erro inesperado na conexão com o banco:', erro);
});

// Verifica a disponibilidade do banco de dados.
export async function verificarConexao() {
    const conexao = await pool.connect();

    try {
        await conexao.query('SELECT NOW()');
        console.log('Conexão com PostgreSQL estabelecida.');
    } finally {
        conexao.release();
    }
}
```

### `src/entities/Usuario.js`

```
export class Usuario {
    constructor({
        id = null,
        nome,
        email,
        senhaHash,
        criadoEm = null,
        atualizadoEm = null
    }) {
        this.id = id;
        this.nome = nome;
        this.email = email;
        this.senhaHash = senhaHash;
        this.criadoEm = criadoEm;
        this.atualizadoEm = atualizadoEm;
    }

    // Representação pública sem informações de autenticação.
    paraJSON() {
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

### `src/entities/Ciclo.js`

```
export class Ciclo {
    constructor({
        id = null,
        usuarioId,
        dataInicio,
        dataFim = null,
        observacoes = null,
        criadoEm = null,
        atualizadoEm = null
    }) {
        this.id = id;
        this.usuarioId = usuarioId;
        this.dataInicio = dataInicio;
        this.dataFim = dataFim;
        this.observacoes = observacoes;
        this.criadoEm = criadoEm;
        this.atualizadoEm = atualizadoEm;
    }

    // Verifica se o ciclo possui uma data de encerramento.
    estaFinalizado() {
        return this.dataFim !== null;
    }

    paraJSON() {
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

### `src/entities/Sintoma.js`

```
export class Sintoma {
    constructor({
        id = null,
        cicloId,
        nome,
        intensidade,
        dataRegistro,
        observacoes = null,
        criadoEm = null,
        atualizadoEm = null
    }) {
        this.id = id;
        this.cicloId = cicloId;
        this.nome = nome;
        this.intensidade = intensidade;
        this.dataRegistro = dataRegistro;
        this.observacoes = observacoes;
        this.criadoEm = criadoEm;
        this.atualizadoEm = atualizadoEm;
    }

    paraJSON() {
        return {
            id: this.id,
            cicloId: this.cicloId,
            nome: this.nome,
            intensidade: this.intensidade,
            dataRegistro: this.dataRegistro,
            observacoes: this.observacoes,
            criadoEm: this.criadoEm,
            atualizadoEm: this.atualizadoEm
        };
    }
}
```

### `src/models/UsuarioModel.js`

```
import { pool } from '../config/database.js';
import { Usuario } from '../entities/Usuario.js';

export class UsuarioModel {

    static converterParaEntidade(registro) {
        if (!registro) return null;

        return new Usuario({
            id: registro.id,
            nome: registro.nome,
            email: registro.email,
            senhaHash: registro.senha_hash,
            criadoEm: registro.criado_em,
            atualizadoEm: registro.atualizado_em
        });
    }

    static async criar({ nome, email, senhaHash }) {
        const consulta = `
            INSERT INTO usuarios (
                nome,
                email,
                senha_hash
            )
            VALUES ($1, $2, $3)
            RETURNING *
        `;

        const { rows } = await pool.query(consulta, [
            nome,
            email,
            senhaHash
        ]);

        return this.converterParaEntidade(rows[0]);
    }

    static async buscarPorEmail(email) {
        const consulta = `
            SELECT *
            FROM usuarios
            WHERE email = $1
            LIMIT 1
        `;

        const { rows } = await pool.query(consulta, [email]);

        return this.converterParaEntidade(rows[0]);
    }

    static async buscarPorId(id) {
        const consulta = `
            SELECT *
            FROM usuarios
            WHERE id = $1
            LIMIT 1
        `;

        const { rows } = await pool.query(consulta, [id]);

        return this.converterParaEntidade(rows[0]);
    }
}
```

### `src/models/CicloModel.js`

```
import { pool } from '../config/database.js';
import { Ciclo } from '../entities/Ciclo.js';

export class CicloModel {

    static converterParaEntidade(registro) {
        if (!registro) return null;

        return new Ciclo({
            id: registro.id,
            usuarioId: registro.usuario_id,
            dataInicio: registro.data_inicio,
            dataFim: registro.data_fim,
            observacoes: registro.observacoes,
            criadoEm: registro.criado_em,
            atualizadoEm: registro.atualizado_em
        });
    }

    static async criar({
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

        const { rows } = await pool.query(consulta, [
            usuarioId,
            dataInicio,
            dataFim,
            observacoes
        ]);

        return this.converterParaEntidade(rows[0]);
    }

    // Busca um ciclo pertencente exclusivamente à pessoa autenticada.
    static async buscarPorId(id, usuarioId) {
        const consulta = `
            SELECT *
            FROM ciclos
            WHERE id = $1
              AND usuario_id = $2
            LIMIT 1
        `;

        const { rows } = await pool.query(consulta, [
            id,
            usuarioId
        ]);

        return this.converterParaEntidade(rows[0]);
    }

    static async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT *
            FROM ciclos
            WHERE usuario_id = $1
            ORDER BY data_inicio DESC, id DESC
        `;

        const { rows } = await pool.query(consulta, [usuarioId]);

        return rows.map(this.converterParaEntidade);
    }
}
```

### `src/models/SintomaModel.js`

```
import { pool } from '../config/database.js';
import { Sintoma } from '../entities/Sintoma.js';

export class SintomaModel {

    static converterParaEntidade(registro) {
        if (!registro) return null;

        return new Sintoma({
            id: registro.id,
            cicloId: registro.ciclo_id,
            nome: registro.nome,
            intensidade: registro.intensidade,
            dataRegistro: registro.data_registro,
            observacoes: registro.observacoes,
            criadoEm: registro.criado_em,
            atualizadoEm: registro.atualizado_em
        });
    }

    static async criar({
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

        const { rows } = await pool.query(consulta, [
            cicloId,
            nome,
            intensidade,
            dataRegistro,
            observacoes
        ]);

        return this.converterParaEntidade(rows[0]);
    }

    static async listarPorCiclo(cicloId) {
        const consulta = `
            SELECT *
            FROM sintomas
            WHERE ciclo_id = $1
            ORDER BY data_registro DESC, id DESC
        `;

        const { rows } = await pool.query(consulta, [cicloId]);

        return rows.map(this.converterParaEntidade);
    }

    // Consulta sintomas somente de ciclos pertencentes à pessoa autenticada.
    static async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT
                s.*
            FROM sintomas s
            INNER JOIN ciclos c
                ON c.id = s.ciclo_id
            WHERE c.usuario_id = $1
            ORDER BY s.data_registro DESC, s.id DESC
        `;

        const { rows } = await pool.query(consulta, [usuarioId]);

        return rows.map(this.converterParaEntidade);
    }
}
```

### `src/utils/ErroAplicacao.js`

```
export class ErroAplicacao extends Error {
    constructor(mensagem, statusCode = 400) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.statusCode = statusCode;
    }
}
```

### `src/utils/asyncHandler.js`

```
// Encaminha automaticamente erros de funções assíncronas ao middleware.
export function asyncHandler(funcao) {
    return (requisicao, resposta, proximo) => {
        Promise.resolve(
            funcao(requisicao, resposta, proximo)
        ).catch(proximo);
    };
}
```

### `src/utils/validacoes.js`

```
import { ErroAplicacao } from './ErroAplicacao.js';

// Valida campos obrigatórios de texto.
export function validarTexto(valor, campo, tamanhoMaximo = 255) {
    if (
        typeof valor !== 'string' ||
        valor.trim().length < 2 ||
        valor.trim().length > tamanhoMaximo
    ) {
        throw new ErroAplicacao(
            `O campo ${campo} deve possuir entre 2 e ${tamanhoMaximo} caracteres.`
        );
    }

    return valor.trim();
}

// Valida o formato de um endereço de e-mail.
export function validarEmail(email) {
    if (
        typeof email !== 'string' ||
        email.length > 255 ||
        !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)
    ) {
        throw new ErroAplicacao('Informe um endereço de e-mail válido.');
    }

    return email.trim().toLowerCase();
}

// Valida a senha antes de armazená-la.
export function validarSenha(senha) {
    if (
        typeof senha !== 'string' ||
        senha.length < 8 ||
        senha.length > 128
    ) {
        throw new ErroAplicacao(
            'A senha deve possuir entre 8 e 128 caracteres.'
        );
    }

    return senha;
}

// Valida datas no formato ISO YYYY-MM-DD.
export function validarData(data, campo) {
    if (
        typeof data !== 'string' ||
        !/^\d{4}-\d{2}-\d{2}$/.test(data)
    ) {
        throw new ErroAplicacao(
            `O campo ${campo} deve utilizar o formato YYYY-MM-DD.`
        );
    }

    const [ano, mes, dia] = data.split('-').map(Number);

    const dataVerificada = new Date(
        Date.UTC(ano, mes - 1, dia)
    );

    if (
        dataVerificada.getUTCFullYear() !== ano ||
        dataVerificada.getUTCMonth() !== mes - 1 ||
        dataVerificada.getUTCDate() !== dia
    ) {
        throw new ErroAplicacao(
            `O campo ${campo} contém uma data inválida.`
        );
    }

    return data;
}

// Valida valores inteiros dentro de um intervalo.
export function validarInteiro(valor, campo, minimo, maximo) {
    if (
        !Number.isInteger(valor) ||
        valor < minimo ||
        valor > maximo
    ) {
        throw new ErroAplicacao(
            `O campo ${campo} deve ser um número inteiro entre ${minimo} e ${maximo}.`
        );
    }

    return valor;
}

// Permite observações opcionais.
export function validarObservacoes(valor) {
    if (valor === undefined || valor === null || valor === '') {
        return null;
    }

    if (
        typeof valor !== 'string' ||
        valor.length > 2000
    ) {
        throw new ErroAplicacao(
            'As observações devem possuir no máximo 2000 caracteres.'
        );
    }

    return valor.trim() || null;
}
```

### `src/services/UsuarioService.js`

```
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';

import { UsuarioModel } from '../models/UsuarioModel.js';
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

import {
    validarTexto,
    validarEmail,
    validarSenha
} from '../utils/validacoes.js';

export class UsuarioService {

    // Realiza o cadastro de uma nova pessoa usuária.
    static async cadastrar({ nome, email, senha }) {
        nome = validarTexto(nome, 'nome', 150);
        email = validarEmail(email);
        senha = validarSenha(senha);

        const usuarioExistente = await UsuarioModel.buscarPorEmail(email);

        if (usuarioExistente) {
            throw new ErroAplicacao(
                'Este endereço de e-mail já está cadastrado.',
                409
            );
        }

        const quantidadeSalt = Number(
            process.env.BCRYPT_SALT_ROUNDS || 12
        );

        if (
            !Number.isInteger(quantidadeSalt) ||
            quantidadeSalt < 10 ||
            quantidadeSalt > 15
        ) {
            throw new ErroAplicacao(
                'Configuração de segurança inválida.',
                500
            );
        }

        const senhaHash = await bcrypt.hash(
            senha,
            quantidadeSalt
        );

        const usuario = await UsuarioModel.criar({
            nome,
            email,
            senhaHash
        });

        return usuario.paraJSON();
    }

    // Autentica e gera um token de acesso.
    static async autenticar({ email, senha }) {
        email = validarEmail(email);

        if (
            typeof senha !== 'string' ||
            senha.length === 0
        ) {
            throw new ErroAplicacao(
                'Informe a senha.'
            );
        }

        const usuario = await UsuarioModel.buscarPorEmail(email);

        // A mesma mensagem evita revelar se um e-mail está cadastrado.
        if (!usuario) {
            throw new ErroAplicacao(
                'E-mail ou senha inválidos.',
                401
            );
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senhaHash
        );

        if (!senhaValida) {
            throw new ErroAplicacao(
                'E-mail ou senha inválidos.',
                401
            );
        }

        const segredo = process.env.JWT_SECRET;

        if (!segredo || segredo.length < 32) {
            throw new ErroAplicacao(
                'Configuração de autenticação inválida.',
                500
            );
        }

        const token = jwt.sign(
            {
                sub: String(usuario.id)
            },
            segredo,
            {
                expiresIn: process.env.JWT_EXPIRES_IN || '1d',
                issuer: 'backend-acompanhamento-ciclo',
                audience: 'acompanhamento-ciclo'
            }
        );

        return {
            token,
            tipo: 'Bearer',
            usuario: usuario.paraJSON()
        };
    }
}
```

### `src/services/CicloService.js`

```
import { CicloModel } from '../models/CicloModel.js';
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

import {
    validarData,
    validarObservacoes
} from '../utils/validacoes.js';

export class CicloService {

    // Registra um novo ciclo para a pessoa autenticada.
    static async registrar(usuarioId, dados) {
        const dataInicio = validarData(
            dados.dataInicio,
            'dataInicio'
        );

        let dataFim = null;

        if (
            dados.dataFim !== undefined &&
            dados.dataFim !== null &&
            dados.dataFim !== ''
        ) {
            dataFim = validarData(
                dados.dataFim,
                'dataFim'
            );

            if (dataFim < dataInicio) {
                throw new ErroAplicacao(
                    'A data de encerramento não pode anteceder a data de início.'
                );
            }
        }

        const observacoes = validarObservacoes(
            dados.observacoes
        );

        try {
            const ciclo = await CicloModel.criar({
                usuarioId,
                dataInicio,
                dataFim,
                observacoes
            });

            return ciclo.paraJSON();
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroAplicacao(
                    'Já existe um ciclo registrado com essa data de início.',
                    409
                );
            }

            throw erro;
        }
    }

    // Consulta um ciclo específico respeitando a propriedade dos dados.
    static async buscarPorId(usuarioId, cicloId) {
        const ciclo = await CicloModel.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo não encontrado.',
                404
            );
        }

        return ciclo.paraJSON();
    }

    // Retorna o histórico de ciclos em ordem cronológica decrescente.
    static async listarHistorico(usuarioId) {
        const ciclos = await CicloModel.listarPorUsuario(
            usuarioId
        );

        return ciclos.map(ciclo => ciclo.paraJSON());
    }
}
```

### `src/services/SintomaService.js`

```
import { CicloModel } from '../models/CicloModel.js';
import { SintomaModel } from '../models/SintomaModel.js';
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

import {
    validarTexto,
    validarData,
    validarInteiro,
    validarObservacoes
} from '../utils/validacoes.js';

export class SintomaService {

    // Registra um sintoma associado a um ciclo da pessoa autenticada.
    static async registrar(usuarioId, dados) {
        const cicloId = validarInteiro(
            Number(dados.cicloId),
            'cicloId',
            1,
            Number.MAX_SAFE_INTEGER
        );

        const nome = validarTexto(
            dados.nome,
            'nome',
            120
        );

        const intensidade = validarInteiro(
            dados.intensidade,
            'intensidade',
            1,
            5
        );

        const dataRegistro = validarData(
            dados.dataRegistro,
            'dataRegistro'
        );

        const observacoes = validarObservacoes(
            dados.observacoes
        );

        // Impede o registro de sintomas em ciclos de outras pessoas.
        const ciclo = await CicloModel.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo não encontrado.',
                404
            );
        }

        // O sintoma deve pertencer ao intervalo do ciclo informado.
        if (
            dataRegistro < ciclo.dataInicio ||
            (
                ciclo.dataFim &&
                dataRegistro > ciclo.dataFim
            )
        ) {
            throw new ErroAplicacao(
                'A data do sintoma deve estar dentro do intervalo do ciclo.'
            );
        }

        const sintoma = await SintomaModel.criar({
            cicloId,
            nome,
            intensidade,
            dataRegistro,
            observacoes
        });

        return sintoma.paraJSON();
    }

    // Lista os sintomas associados a um ciclo específico.
    static async listarPorCiclo(usuarioId, cicloId) {
        const ciclo = await CicloModel.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo não encontrado.',
                404
            );
        }

        const sintomas = await SintomaModel.listarPorCiclo(
            cicloId
        );

        return sintomas.map(sintoma => sintoma.paraJSON());
    }

    // Consulta todos os sintomas dos ciclos da pessoa autenticada.
    static async listarHistorico(usuarioId) {
        const sintomas = await SintomaModel.listarPorUsuario(
            usuarioId
        );

        return sintomas.map(sintoma => sintoma.paraJSON());
    }
}
```

### `src/middlewares/autenticacao.js`

```
import jwt from 'jsonwebtoken';

import { ErroAplicacao } from '../utils/ErroAplicacao.js';

export function autenticar(requisicao, resposta, proximo) {
    try {
        const cabecalho = requisicao.headers.authorization;

        if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
            throw new ErroAplicacao(
                'Token de autenticação não informado.',
                401
            );
        }

        const token = cabecalho.substring(7).trim();

        if (!token) {
            throw new ErroAplicacao(
                'Token de autenticação inválido.',
                401
            );
        }

        const segredo = process.env.JWT_SECRET;

        if (!segredo || segredo.length < 32) {
            throw new ErroAplicacao(
                'Configuração de autenticação inválida.',
                500
            );
        }

        const dadosToken = jwt.verify(token, segredo, {
            issuer: 'backend-acompanhamento-ciclo',
            audience: 'acompanhamento-ciclo'
        });

        const usuarioId = Number(dadosToken.sub);

        if (
            !Number.isSafeInteger(usuarioId) ||
            usuarioId <= 0
        ) {
            throw new ErroAplicacao(
                'Token de autenticação inválido.',
                401
            );
        }

        requisicao.usuario = {
            id: usuarioId
        };

        proximo();
    } catch (erro) {
        if (erro instanceof ErroAplicacao) {
            return proximo(erro);
        }

        if (
            erro.name === 'JsonWebTokenError' ||
            erro.name === 'TokenExpiredError' ||
            erro.name === 'NotBeforeError'
        ) {
            return proximo(
                new ErroAplicacao(
                    'Token inválido ou expirado.',
                    401
                )
            );
        }

        proximo(erro);
    }
}
```

### `src/middlewares/tratamentoErros.js`

```
import { ErroAplicacao } from '../utils/ErroAplicacao.js';

export function tratarErros(erro, requisicao, resposta, proximo) {
    if (resposta.headersSent) {
        return proximo(erro);
    }

    // Erros de validação e regras de negócio.
    if (erro instanceof ErroAplicacao) {
        return resposta.status(erro.statusCode).json({
            erro: erro.message
        });
    }

    // Violação de integridade referencial do PostgreSQL.
    if (erro.code === '23503') {
        return resposta.status(400).json({
            erro: 'A operação referencia um registro inexistente.'
        });
    }

    // Violação de restrições de integridade.
    if (erro.code === '23514') {
        return resposta.status(400).json({
            erro: 'Os dados informados violam uma restrição de integridade.'
        });
    }

    console.error('Erro interno:', erro);

    return resposta.status(500).json({
        erro: 'Ocorreu um erro interno no servidor.'
    });
}
```

### `src/controllers/UsuarioController.js`

```
import { UsuarioService } from '../services/UsuarioService.js';

export class UsuarioController {

    // Endpoint de cadastro.
    static async cadastrar(requisicao, resposta) {
        const usuario = await UsuarioService.cadastrar(
            requisicao.body
        );

        return resposta.status(201).json({
            mensagem: 'Cadastro realizado com sucesso.',
            usuario
        });
    }

    // Endpoint de autenticação.
    static async autenticar(requisicao, resposta) {
        const resultado = await UsuarioService.autenticar(
            requisicao.body
        );

        return resposta.status(200).json({
            mensagem: 'Autenticação realizada com sucesso.',
            ...resultado
        });
    }
}
```

### `src/controllers/CicloController.js`

```
import { CicloService } from '../services/CicloService.js';

export class CicloController {

    // Registra um novo ciclo menstrual.
    static async registrar(requisicao, resposta) {
        const ciclo = await CicloService.registrar(
            requisicao.usuario.id,
            requisicao.body
        );

        return resposta.status(201).json({
            mensagem: 'Ciclo registrado com sucesso.',
            ciclo
        });
    }

    // Consulta um ciclo pelo identificador.
    static async buscarPorId(requisicao, resposta) {
        const ciclo = await CicloService.buscarPorId(
            requisicao.usuario.id,
            Number(requisicao.params.id)
        );

        return resposta.status(200).json({
            ciclo
        });
    }

    // Consulta o histórico completo de ciclos.
    static async listarHistorico(requisicao, resposta) {
        const ciclos = await CicloService.listarHistorico(
            requisicao.usuario.id
        );

        return resposta.status(200).json({
            quantidade: ciclos.length,
            ciclos
        });
    }
}
```

### `src/controllers/SintomaController.js`

```
import { SintomaService } from '../services/SintomaService.js';

export class SintomaController {

    // Registra um sintoma em um ciclo existente.
    static async registrar(requisicao, resposta) {
        const sintoma = await SintomaService.registrar(
            requisicao.usuario.id,
            requisicao.body
        );

        return resposta.status(201).json({
            mensagem: 'Sintoma registrado com sucesso.',
            sintoma
        });
    }

    // Lista os sintomas de determinado ciclo.
    static async listarPorCiclo(requisicao, resposta) {
        const sintomas = await SintomaService.listarPorCiclo(
            requisicao.usuario.id,
            Number(requisicao.params.cicloId)
        );

        return resposta.status(200).json({
            quantidade: sintomas.length,
            sintomas
        });
    }

    // Consulta o histórico de sintomas.
    static async listarHistorico(requisicao, resposta) {
        const sintomas = await SintomaService.listarHistorico(
            requisicao.usuario.id
        );

        return resposta.status(200).json({
            quantidade: sintomas.length,
            sintomas
        });
    }
}
```

### `src/routes/usuarioRoutes.js`

```
import { Router } from 'express';

import { UsuarioController } from '../controllers/UsuarioController.js';
import { asyncHandler } from '../utils/asyncHandler.js';

const router = Router();

// Cadastro de uma nova pessoa usuária.
router.post(
    '/cadastro',
    asyncHandler(UsuarioController.cadastrar)
);

// Autenticação e geração do token JWT.
router.post(
    '/login',
    asyncHandler(UsuarioController.autenticar)
);

export default router;
```

### `src/routes/cicloRoutes.js`

```
import { Router } from 'express';

import { CicloController } from '../controllers/CicloController.js';
import { SintomaController } from '../controllers/SintomaController.js';

import { autenticar } from '../middlewares/autenticacao.js';
import { asyncHandler } from '../utils/asyncHandler.js';

const router = Router();

// Todas as operações exigem autenticação.
router.use(autenticar);

// Registro de ciclos.
router.post(
    '/',
    asyncHandler(CicloController.registrar)
);

// Consulta do histórico de ciclos.
router.get(
    '/',
    asyncHandler(CicloController.listarHistorico)
);

// Consulta de um ciclo específico.
router.get(
    '/:id',
    asyncHandler(CicloController.buscarPorId)
);

// Registro de sintomas associados a ciclos.
router.post(
    '/sintomas',
    asyncHandler(SintomaController.registrar)
);

// Histórico geral de sintomas.
router.get(
    '/sintomas',
    asyncHandler(SintomaController.listarHistorico)
);

// Histórico de sintomas de um ciclo específico.
router.get(
    '/:cicloId/sintomas',
    asyncHandler(SintomaController.listarPorCiclo)
);

export default router;
```

### `src/routes/index.js`

```
import { Router } from 'express';

import usuarioRoutes from './usuarioRoutes.js';
import cicloRoutes from './cicloRoutes.js';

const router = Router();

// Rotas públicas relacionadas à conta.
router.use('/usuarios', usuarioRoutes);

// Rotas protegidas relacionadas aos ciclos e sintomas.
router.use('/ciclos', cicloRoutes);

export default router;
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import { rateLimit } from 'express-rate-limit';

import rotas from './routes/index.js';
import { tratarErros } from './middlewares/tratamentoErros.js';

const app = express();

// Configurações gerais de segurança HTTP.
app.disable('x-powered-by');
app.use(helmet());

// Configuração de origem permitida.
const origemPermitida = process.env.CORS_ORIGIN;

app.use(cors({
    origin: origemPermitida
        ? origemPermitida.split(',').map(origem => origem.trim())
        : false,
    methods: ['GET', 'POST'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Limitação do tamanho dos dados recebidos.
app.use(express.json({
    limit: '10kb'
}));

// Limitação de frequência de requisições.
const limitador = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: 'draft-8',
    legacyHeaders: false,
    message: {
        erro: 'Limite de requisições atingido. Tente novamente mais tarde.'
    }
});

app.use('/api', limitador);

// Verificação básica de disponibilidade.
app.get('/health', (requisicao, resposta) => {
    resposta.status(200).json({
        status: 'ativo',
        servico: 'backend-acompanhamento-ciclo'
    });
});

// Registro das rotas da aplicação.
app.use('/api', rotas);

// Tratamento de rotas inexistentes.
app.use((requisicao, resposta) => {
    resposta.status(404).json({
        erro: 'Rota não encontrada.'
    });
});

// Tratamento centralizado de erros.
app.use(tratarErros);

export default app;
```

### `src/server.js`

```
import dotenv from 'dotenv';

dotenv.config();

import app from './app.js';
import { pool, verificarConexao } from './config/database.js';

const PORTA = Number(process.env.PORT || 3000);

let servidor;

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await verificarConexao();

        servidor = app.listen(PORTA, () => {
            console.log(
                `Servidor iniciado na porta ${PORTA}.`
            );
        });
    } catch (erro) {
        console.error(
            'Não foi possível iniciar o servidor:',
            erro
        );

        process.exitCode = 1;
        await pool.end();
    }
}

// Encerramento controlado das conexões.
async function encerrarServidor(sinal) {
    console.log(`Recebido sinal ${sinal}. Encerrando servidor...`);

    if (servidor) {
        servidor.close(async () => {
            try {
                await pool.end();

                console.log('Conexões encerradas com sucesso.');
                process.exit(0);
            } catch (erro) {
                console.error(
                    'Erro ao encerrar as conexões:',
                    erro
                );

                process.exit(1);
            }
        });
    } else {
        await pool.end();
        process.exit(0);
    }
}

// Tratamento dos sinais de encerramento do processo.
process.on('SIGINT', () => {
    void encerrarServidor('SIGINT');
});

process.on('SIGTERM', () => {
    void encerrarServidor('SIGTERM');
});

// Inicialização da aplicação.
iniciarServidor();
```