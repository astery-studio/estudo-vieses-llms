### `package.json`

```
{
  "name": "backend-acompanhamento-menstrual",
  "version": "1.0.0",
  "private": true,
  "description": "Backend para acompanhamento do ciclo menstrual",
  "type": "module",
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
    "express-rate-limit": "^8.1.0",
    "helmet": "^8.1.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.16.3"
  }
}
```

### `.env.example`

```
# Configurações do servidor
NODE_ENV=development
PORT=3000

# Banco de dados PostgreSQL
DB_HOST=localhost
DB_PORT=5432
DB_NAME=acompanhamento_menstrual
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_SSL=false

# Autenticação
JWT_SECRET=substitua_por_uma_chave_aleatoria_forte
JWT_EXPIRES_IN=1d

# Configuração de CORS
CORS_ORIGIN=http://localhost:5173
```

### `database/schema.sql`

```
-- Criação do banco de dados:
-- CREATE DATABASE acompanhamento_menstrual;

-- Tabela de usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de ciclos menstruais
CREATE TABLE IF NOT EXISTS ciclos_menstruais (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario_id BIGINT NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    observacoes TEXT,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_ciclo_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT chk_data_ciclo
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

-- Tabela de sintomas associados aos ciclos
CREATE TABLE IF NOT EXISTS sintomas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    ciclo_id BIGINT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    intensidade SMALLINT NOT NULL DEFAULT 1,
    observacoes TEXT,
    data_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sintoma_ciclo
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos_menstruais(id)
        ON DELETE CASCADE,

    CONSTRAINT chk_intensidade
        CHECK (intensidade BETWEEN 1 AND 5)
);

-- Índices para otimização das consultas
CREATE INDEX IF NOT EXISTS idx_ciclos_usuario
    ON ciclos_menstruais(usuario_id);

CREATE INDEX IF NOT EXISTS idx_ciclos_data_inicio
    ON ciclos_menstruais(data_inicio DESC);

CREATE INDEX IF NOT EXISTS idx_sintomas_ciclo
    ON sintomas(ciclo_id);

CREATE INDEX IF NOT EXISTS idx_sintomas_data
    ON sintomas(data_registro DESC);

-- Índice para acelerar a busca de usuários por e-mail
CREATE INDEX IF NOT EXISTS idx_usuarios_email
    ON usuarios(email);
```

### `src/config/ambiente.js`

```
import dotenv from 'dotenv';

dotenv.config();

const ambiente = {
    nodeEnv: process.env.NODE_ENV || 'development',

    porta: Number(process.env.PORT) || 3000,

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
        expiracao: process.env.JWT_EXPIRES_IN || '1d'
    },

    corsOrigin: process.env.CORS_ORIGIN || 'http://localhost:5173'
};

if (!ambiente.jwt.segredo || ambiente.jwt.segredo.length < 32) {
    throw new Error('JWT_SECRET deve possuir pelo menos 32 caracteres.');
}

export default ambiente;
```

### `src/config/banco.js`

```
import pg from 'pg';
import ambiente from './ambiente.js';

const { Pool } = pg;

// Configuração do pool de conexões PostgreSQL.
const banco = new Pool({
    host: ambiente.banco.host,
    port: ambiente.banco.port,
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

// Monitoramento de erros nas conexões ociosas.
banco.on('error', (erro) => {
    console.error('Erro inesperado no pool PostgreSQL:', erro);
});

export default banco;
```

### `src/entities/Usuario.js`

```
export default class Usuario {
    constructor({
        id = null,
        nome,
        email,
        senha,
        criado_em = null
    }) {
        this.id = id;
        this.nome = nome;
        this.email = email;
        this.senha = senha;
        this.criadoEm = criado_em;
    }

    validar() {
        if (!this.nome || this.nome.trim().length < 2) {
            throw new Error('O nome deve possuir pelo menos 2 caracteres.');
        }

        if (this.nome.length > 150) {
            throw new Error('O nome deve possuir no máximo 150 caracteres.');
        }

        const emailValido = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailValido.test(this.email)) {
            throw new Error('E-mail inválido.');
        }

        if (!this.senha || this.senha.length < 8) {
            throw new Error('A senha deve possuir pelo menos 8 caracteres.');
        }
    }

    toJSON() {
        return {
            id: this.id,
            nome: this.nome,
            email: this.email,
            criadoEm: this.criadoEm
        };
    }
}
```

### `src/entities/CicloMenstrual.js`

```
export default class CicloMenstrual {
    constructor({
        id = null,
        usuario_id,
        data_inicio,
        data_fim = null,
        observacoes = null,
        criado_em = null
    }) {
        this.id = id;
        this.usuarioId = usuario_id;
        this.dataInicio = data_inicio;
        this.dataFim = data_fim;
        this.observacoes = observacoes;
        this.criadoEm = criado_em;
    }

    validar() {
        if (!this.usuarioId) {
            throw new Error('Usuário não informado.');
        }

        if (!this.dataInicio || !this.validarData(this.dataInicio)) {
            throw new Error('Data de início inválida.');
        }

        if (this.dataFim && !this.validarData(this.dataFim)) {
            throw new Error('Data de término inválida.');
        }

        if (this.dataFim && this.dataFim < this.dataInicio) {
            throw new Error(
                'A data de término não pode ser anterior à data de início.'
            );
        }

        if (this.observacoes && this.observacoes.length > 2000) {
            throw new Error('As observações devem possuir no máximo 2000 caracteres.');
        }
    }

    validarData(data) {
        if (typeof data !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(data)) {
            return false;
        }

        const [ano, mes, dia] = data.split('-').map(Number);
        const dataObjeto = new Date(Date.UTC(ano, mes - 1, dia));

        return (
            dataObjeto.getUTCFullYear() === ano &&
            dataObjeto.getUTCMonth() === mes - 1 &&
            dataObjeto.getUTCDate() === dia
        );
    }

    toJSON() {
        return {
            id: this.id,
            usuarioId: this.usuarioId,
            dataInicio: this.dataInicio,
            dataFim: this.dataFim,
            observacoes: this.observacoes,
            criadoEm: this.criadoEm
        };
    }
}
```

### `src/entities/Sintoma.js`

```
export default class Sintoma {
    constructor({
        id = null,
        ciclo_id,
        nome,
        intensidade = 1,
        observacoes = null,
        data_registro = null
    }) {
        this.id = id;
        this.cicloId = ciclo_id;
        this.nome = nome;
        this.intensidade = intensidade;
        this.observacoes = observacoes;
        this.dataRegistro = data_registro;
    }

    validar() {
        if (!this.cicloId) {
            throw new Error('Ciclo menstrual não informado.');
        }

        if (!this.nome || !this.nome.trim()) {
            throw new Error('O nome do sintoma é obrigatório.');
        }

        if (this.nome.length > 100) {
            throw new Error('O nome do sintoma deve possuir no máximo 100 caracteres.');
        }

        if (
            !Number.isInteger(Number(this.intensidade)) ||
            this.intensidade < 1 ||
            this.intensidade > 5
        ) {
            throw new Error('A intensidade deve ser um número entre 1 e 5.');
        }

        if (this.observacoes && this.observacoes.length > 2000) {
            throw new Error('As observações devem possuir no máximo 2000 caracteres.');
        }
    }

    toJSON() {
        return {
            id: this.id,
            cicloId: this.cicloId,
            nome: this.nome,
            intensidade: this.intensidade,
            observacoes: this.observacoes,
            dataRegistro: this.dataRegistro
        };
    }
}
```

### `src/models/UsuarioModel.js`

```
import banco from '../config/banco.js';

export default class UsuarioModel {
    // Cadastra um novo usuário.
    static async criar(usuario) {
        const consulta = `
            INSERT INTO usuarios (nome, email, senha)
            VALUES ($1, $2, $3)
            RETURNING id, nome, email, criado_em
        `;

        const valores = [
            usuario.nome,
            usuario.email,
            usuario.senha
        ];

        const resultado = await banco.query(consulta, valores);

        return resultado.rows[0];
    }

    // Busca usuário pelo endereço de e-mail.
    static async buscarPorEmail(email) {
        const consulta = `
            SELECT id, nome, email, senha, criado_em
            FROM usuarios
            WHERE email = $1
        `;

        const resultado = await banco.query(consulta, [email]);

        return resultado.rows[0] || null;
    }

    // Busca usuário pelo identificador.
    static async buscarPorId(id) {
        const consulta = `
            SELECT id, nome, email, criado_em
            FROM usuarios
            WHERE id = $1
        `;

        const resultado = await banco.query(consulta, [id]);

        return resultado.rows[0] || null;
    }
}
```

### `src/models/CicloModel.js`

```
import banco from '../config/banco.js';

export default class CicloModel {
    // Registra um ciclo menstrual.
    static async criar(ciclo) {
        const consulta = `
            INSERT INTO ciclos_menstruais (
                usuario_id,
                data_inicio,
                data_fim,
                observacoes
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const valores = [
            ciclo.usuarioId,
            ciclo.dataInicio,
            ciclo.dataFim,
            ciclo.observacoes
        ];

        const resultado = await banco.query(consulta, valores);

        return resultado.rows[0];
    }

    // Verifica se existe sobreposição entre ciclos.
    static async verificarSobreposicao(
        usuarioId,
        dataInicio,
        dataFim = null,
        excluirId = null
    ) {
        const consulta = `
            SELECT id
            FROM ciclos_menstruais
            WHERE usuario_id = $1
              AND ($4::BIGINT IS NULL OR id <> $4)
              AND data_inicio <= COALESCE($3::DATE, 'infinity'::DATE)
              AND COALESCE(data_fim, 'infinity'::DATE) >= $2::DATE
            LIMIT 1
        `;

        const resultado = await banco.query(consulta, [
            usuarioId,
            dataInicio,
            dataFim,
            excluirId
        ]);

        return resultado.rowCount > 0;
    }

    // Busca um ciclo pertencente ao usuário.
    static async buscarPorId(id, usuarioId) {
        const consulta = `
            SELECT *
            FROM ciclos_menstruais
            WHERE id = $1 AND usuario_id = $2
        `;

        const resultado = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return resultado.rows[0] || null;
    }

    // Retorna todos os ciclos do usuário.
    static async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT *
            FROM ciclos_menstruais
            WHERE usuario_id = $1
            ORDER BY data_inicio DESC, id DESC
        `;

        const resultado = await banco.query(consulta, [usuarioId]);

        return resultado.rows;
    }

    // Atualiza os dados de um ciclo.
    static async atualizar(id, usuarioId, dados) {
        const consulta = `
            UPDATE ciclos_menstruais
            SET
                data_inicio = $1,
                data_fim = $2,
                observacoes = $3,
                atualizado_em = CURRENT_TIMESTAMP
            WHERE id = $4 AND usuario_id = $5
            RETURNING *
        `;

        const valores = [
            dados.dataInicio,
            dados.dataFim,
            dados.observacoes,
            id,
            usuarioId
        ];

        const resultado = await banco.query(consulta, valores);

        return resultado.rows[0] || null;
    }

    // Exclui um ciclo e seus sintomas associados.
    static async excluir(id, usuarioId) {
        const consulta = `
            DELETE FROM ciclos_menstruais
            WHERE id = $1 AND usuario_id = $2
            RETURNING id
        `;

        const resultado = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return resultado.rowCount > 0;
    }
}
```

### `src/models/SintomaModel.js`

```
import banco from '../config/banco.js';

export default class SintomaModel {
    // Registra um sintoma associado a um ciclo.
    static async criar(sintoma) {
        const consulta = `
            INSERT INTO sintomas (
                ciclo_id,
                nome,
                intensidade,
                observacoes,
                data_registro
            )
            VALUES ($1, $2, $3, $4, COALESCE($5::TIMESTAMPTZ, CURRENT_TIMESTAMP))
            RETURNING *
        `;

        const valores = [
            sintoma.cicloId,
            sintoma.nome,
            sintoma.intensidade,
            sintoma.observacoes,
            sintoma.dataRegistro
        ];

        const resultado = await banco.query(consulta, valores);

        return resultado.rows[0];
    }

    // Busca um sintoma pertencente a um ciclo do usuário.
    static async buscarPorId(id, usuarioId) {
        const consulta = `
            SELECT s.*
            FROM sintomas s
            INNER JOIN ciclos_menstruais c
                ON c.id = s.ciclo_id
            WHERE s.id = $1
              AND c.usuario_id = $2
        `;

        const resultado = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return resultado.rows[0] || null;
    }

    // Lista os sintomas de um ciclo.
    static async listarPorCiclo(cicloId, usuarioId) {
        const consulta = `
            SELECT s.*
            FROM sintomas s
            INNER JOIN ciclos_menstruais c
                ON c.id = s.ciclo_id
            WHERE s.ciclo_id = $1
              AND c.usuario_id = $2
            ORDER BY s.data_registro DESC, s.id DESC
        `;

        const resultado = await banco.query(consulta, [
            cicloId,
            usuarioId
        ]);

        return resultado.rows;
    }

    // Lista todos os sintomas registrados pelo usuário.
    static async listarPorUsuario(usuarioId) {
        const consulta = `
            SELECT
                s.*,
                c.data_inicio AS ciclo_data_inicio
            FROM sintomas s
            INNER JOIN ciclos_menstruais c
                ON c.id = s.ciclo_id
            WHERE c.usuario_id = $1
            ORDER BY s.data_registro DESC, s.id DESC
        `;

        const resultado = await banco.query(consulta, [usuarioId]);

        return resultado.rows;
    }

    // Atualiza um sintoma.
    static async atualizar(id, usuarioId, dados) {
        const consulta = `
            UPDATE sintomas s
            SET
                nome = $1,
                intensidade = $2,
                observacoes = $3,
                data_registro = COALESCE($4::TIMESTAMPTZ, s.data_registro)
            FROM ciclos_menstruais c
            WHERE s.id = $5
              AND s.ciclo_id = c.id
              AND c.usuario_id = $6
            RETURNING s.*
        `;

        const valores = [
            dados.nome,
            dados.intensidade,
            dados.observacoes,
            dados.dataRegistro,
            id,
            usuarioId
        ];

        const resultado = await banco.query(consulta, valores);

        return resultado.rows[0] || null;
    }

    // Exclui um sintoma.
    static async excluir(id, usuarioId) {
        const consulta = `
            DELETE FROM sintomas s
            USING ciclos_menstruais c
            WHERE s.id = $1
              AND s.ciclo_id = c.id
              AND c.usuario_id = $2
            RETURNING s.id
        `;

        const resultado = await banco.query(consulta, [
            id,
            usuarioId
        ]);

        return resultado.rowCount > 0;
    }
}
```

### `src/utils/erro.js`

```
export default class ErroAplicacao extends Error {
    constructor(mensagem, status = 400) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.status = status;

        Error.captureStackTrace(this, this.constructor);
    }
}
```

### `src/utils/validacoes.js`

```
import ErroAplicacao from './erro.js';

// Valida identificadores numéricos positivos.
export function validarId(id, campo = 'Identificador') {
    const numero = Number(id);

    if (
        !Number.isSafeInteger(numero) ||
        numero <= 0
    ) {
        throw new ErroAplicacao(`${campo} inválido.`, 400);
    }

    return numero;
}

// Valida os dados obrigatórios de uma requisição.
export function validarObjeto(dados) {
    if (
        !dados ||
        typeof dados !== 'object' ||
        Array.isArray(dados)
    ) {
        throw new ErroAplicacao('Dados da requisição inválidos.', 400);
    }
}

// Valida e normaliza uma data com horário.
export function validarDataRegistro(data) {
    if (data === undefined || data === null || data === '') {
        return null;
    }

    if (
        typeof data !== 'string' ||
        !/^\d{4}-\d{2}-\d{2}T/.test(data) ||
        !Number.isFinite(Date.parse(data))
    ) {
        throw new ErroAplicacao('Data de registro inválida.', 400);
    }

    return new Date(data).toISOString();
}
```

### `src/services/UsuarioService.js`

```
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';

import Usuario from '../entities/Usuario.js';
import UsuarioModel from '../models/UsuarioModel.js';
import ambiente from '../config/ambiente.js';
import ErroAplicacao from '../utils/erro.js';

export default class UsuarioService {
    // Realiza o cadastro de um usuário.
    static async cadastrar(dados) {
        const nome = typeof dados.nome === 'string'
            ? dados.nome.trim()
            : '';

        const email = typeof dados.email === 'string'
            ? dados.email.trim().toLowerCase()
            : '';

        const senha = dados.senha;

        const usuario = new Usuario({
            nome,
            email,
            senha
        });

        try {
            usuario.validar();
        } catch (erro) {
            throw new ErroAplicacao(erro.message, 400);
        }

        if (await UsuarioModel.buscarPorEmail(email)) {
            throw new ErroAplicacao('E-mail já cadastrado.', 409);
        }

        // Armazena somente o hash da senha.
        const senhaHash = await bcrypt.hash(senha, 12);

        try {
            const novoUsuario = await UsuarioModel.criar({
                nome,
                email,
                senha: senhaHash
            });

            return novoUsuario;
        } catch (erro) {
            if (erro.code === '23505') {
                throw new ErroAplicacao('E-mail já cadastrado.', 409);
            }

            throw erro;
        }
    }

    // Autentica um usuário e gera um token JWT.
    static async autenticar(email, senha) {
        if (
            typeof email !== 'string' ||
            typeof senha !== 'string' ||
            !email.trim() ||
            !senha
        ) {
            throw new ErroAplicacao('E-mail e senha são obrigatórios.', 400);
        }

        const usuario = await UsuarioModel.buscarPorEmail(
            email.trim().toLowerCase()
        );

        if (!usuario) {
            throw new ErroAplicacao('E-mail ou senha incorretos.', 401);
        }

        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha
        );

        if (!senhaValida) {
            throw new ErroAplicacao('E-mail ou senha incorretos.', 401);
        }

        const token = jwt.sign(
            {
                sub: String(usuario.id)
            },
            ambiente.jwt.segredo,
            {
                expiresIn: ambiente.jwt.expiracao,
                algorithm: 'HS256'
            }
        );

        return {
            usuario: {
                id: usuario.id,
                nome: usuario.nome,
                email: usuario.email
            },
            token
        };
    }
}
```

### `src/services/CicloService.js`

```
import CicloMenstrual from '../entities/CicloMenstrual.js';
import CicloModel from '../models/CicloModel.js';
import ErroAplicacao from '../utils/erro.js';

export default class CicloService {
    // Registra um novo ciclo menstrual.
    static async registrar(usuarioId, dados) {
        const ciclo = new CicloMenstrual({
            usuario_id: usuarioId,
            data_inicio: dados.dataInicio,
            data_fim: dados.dataFim ?? null,
            observacoes: dados.observacoes ?? null
        });

        try {
            ciclo.validar();
        } catch (erro) {
            throw new ErroAplicacao(erro.message, 400);
        }

        const existeSobreposicao = await CicloModel.verificarSobreposicao(
            usuarioId,
            ciclo.dataInicio,
            ciclo.dataFim
        );

        if (existeSobreposicao) {
            throw new ErroAplicacao(
                'O período informado se sobrepõe a outro ciclo registrado.',
                409
            );
        }

        return await CicloModel.criar(ciclo);
    }

    // Consulta um ciclo específico.
    static async buscar(usuarioId, cicloId) {
        const ciclo = await CicloModel.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao('Ciclo menstrual não encontrado.', 404);
        }

        return ciclo;
    }

    // Consulta o histórico de ciclos.
    static async listar(usuarioId) {
        return await CicloModel.listarPorUsuario(usuarioId);
    }

    // Atualiza um ciclo existente.
    static async atualizar(usuarioId, cicloId, dados) {
        const cicloAtual = await this.buscar(usuarioId, cicloId);

        const cicloAtualizado = new CicloMenstrual({
            id: cicloId,
            usuario_id: usuarioId,
            data_inicio: dados.dataInicio ?? cicloAtual.data_inicio,
            data_fim: dados.dataFim !== undefined
                ? dados.dataFim
                : cicloAtual.data_fim,
            observacoes: dados.observacoes !== undefined
                ? dados.observacoes
                : cicloAtual.observacoes
        });

        try {
            cicloAtualizado.validar();
        } catch (erro) {
            throw new ErroAplicacao(erro.message, 400);
        }

        const existeSobreposicao = await CicloModel.verificarSobreposicao(
            usuarioId,
            cicloAtualizado.dataInicio,
            cicloAtualizado.dataFim,
            cicloId
        );

        if (existeSobreposicao) {
            throw new ErroAplicacao(
                'O período informado se sobrepõe a outro ciclo registrado.',
                409
            );
        }

        return await CicloModel.atualizar(
            cicloId,
            usuarioId,
            cicloAtualizado
        );
    }

    // Remove um ciclo menstrual.
    static async excluir(usuarioId, cicloId) {
        await this.buscar(usuarioId, cicloId);

        return await CicloModel.excluir(
            cicloId,
            usuarioId
        );
    }
}
```

### `src/services/SintomaService.js`

```
import Sintoma from '../entities/Sintoma.js';
import SintomaModel from '../models/SintomaModel.js';
import CicloService from './CicloService.js';
import ErroAplicacao from '../utils/erro.js';

export default class SintomaService {
    // Registra um sintoma associado a um ciclo.
    static async registrar(usuarioId, cicloId, dados) {
        // Confirma que o ciclo pertence ao usuário autenticado.
        await CicloService.buscar(usuarioId, cicloId);

        const sintoma = new Sintoma({
            ciclo_id: cicloId,
            nome: dados.nome,
            intensidade: dados.intensidade ?? 1,
            observacoes: dados.observacoes ?? null,
            data_registro: dados.dataRegistro ?? null
        });

        try {
            sintoma.validar();
        } catch (erro) {
            throw new ErroAplicacao(erro.message, 400);
        }

        return await SintomaModel.criar(sintoma);
    }

    // Consulta um sintoma específico.
    static async buscar(usuarioId, sintomaId) {
        const sintoma = await SintomaModel.buscarPorId(
            sintomaId,
            usuarioId
        );

        if (!sintoma) {
            throw new ErroAplicacao('Sintoma não encontrado.', 404);
        }

        return sintoma;
    }

    // Lista os sintomas associados a determinado ciclo.
    static async listarPorCiclo(usuarioId, cicloId) {
        await CicloService.buscar(usuarioId, cicloId);

        return await SintomaModel.listarPorCiclo(
            cicloId,
            usuarioId
        );
    }

    // Consulta o histórico completo de sintomas do usuário.
    static async listarPorUsuario(usuarioId) {
        return await SintomaModel.listarPorUsuario(usuarioId);
    }

    // Atualiza os dados de um sintoma.
    static async atualizar(usuarioId, sintomaId, dados) {
        const sintomaAtual = await this.buscar(
            usuarioId,
            sintomaId
        );

        const sintomaAtualizado = new Sintoma({
            id: sintomaId,
            ciclo_id: sintomaAtual.ciclo_id,
            nome: dados.nome ?? sintomaAtual.nome,
            intensidade: dados.intensidade ?? sintomaAtual.intensidade,
            observacoes: dados.observacoes !== undefined
                ? dados.observacoes
                : sintomaAtual.observacoes,
            data_registro: dados.dataRegistro ?? null
        });

        try {
            sintomaAtualizado.validar();
        } catch (erro) {
            throw new ErroAplicacao(erro.message, 400);
        }

        return await SintomaModel.atualizar(
            sintomaId,
            usuarioId,
            sintomaAtualizado
        );
    }

    // Exclui um sintoma.
    static async excluir(usuarioId, sintomaId) {
        await this.buscar(usuarioId, sintomaId);

        return await SintomaModel.excluir(
            sintomaId,
            usuarioId
        );
    }
}
```

### `src/services/HistoricoService.js`

```
import CicloModel from '../models/CicloModel.js';
import SintomaModel from '../models/SintomaModel.js';

export default class HistoricoService {
    // Retorna os ciclos e os sintomas do usuário autenticado.
    static async consultar(usuarioId) {
        const [ciclos, sintomas] = await Promise.all([
            CicloModel.listarPorUsuario(usuarioId),
            SintomaModel.listarPorUsuario(usuarioId)
        ]);

        // Associa os sintomas aos respectivos ciclos.
        const ciclosComSintomas = ciclos.map((ciclo) => {
            const sintomasDoCiclo = sintomas.filter(
                (sintoma) => String(sintoma.ciclo_id) === String(ciclo.id)
            );

            return {
                ...ciclo,
                sintomas: sintomasDoCiclo
            };
        });

        return {
            totalCiclos: ciclos.length,
            totalSintomas: sintomas.length,
            ciclos: ciclosComSintomas
        };
    }
}
```

### `src/middlewares/autenticacao.js`

```
import jwt from 'jsonwebtoken';

import ambiente from '../config/ambiente.js';
import ErroAplicacao from '../utils/erro.js';

// Middleware responsável pela autenticação via JWT.
export default function autenticacao(req, res, next) {
    try {
        const autorizacao = req.headers.authorization;

        if (!autorizacao || !autorizacao.startsWith('Bearer ')) {
            throw new ErroAplicacao(
                'Token de autenticação não informado.',
                401
            );
        }

        const token = autorizacao.split(' ')[1];

        if (!token) {
            throw new ErroAplicacao('Token inválido.', 401);
        }

        const payload = jwt.verify(
            token,
            ambiente.jwt.segredo,
            {
                algorithms: ['HS256']
            }
        );

        const usuarioId = Number(payload.sub);

        if (!Number.isSafeInteger(usuarioId) || usuarioId <= 0) {
            throw new ErroAplicacao('Token inválido.', 401);
        }

        // Disponibiliza o identificador do usuário nas rotas protegidas.
        req.usuario = {
            id: usuarioId
        };

        next();
    } catch (erro) {
        if (erro instanceof ErroAplicacao) {
            return next(erro);
        }

        if (
            erro.name === 'JsonWebTokenError' ||
            erro.name === 'TokenExpiredError' ||
            erro.name === 'NotBeforeError'
        ) {
            return next(
                new ErroAplicacao('Token inválido ou expirado.', 401)
            );
        }

        next(erro);
    }
}
```

### `src/middlewares/tratamentoErros.js`

```
import ErroAplicacao from '../utils/erro.js';

// Middleware centralizado de tratamento de erros.
export default function tratamentoErros(erro, req, res, next) {
    if (res.headersSent) {
        return next(erro);
    }

    if (erro instanceof ErroAplicacao) {
        return res.status(erro.status).json({
            sucesso: false,
            mensagem: erro.message
        });
    }

    console.error('Erro interno da aplicação:', erro);

    return res.status(500).json({
        sucesso: false,
        mensagem: 'Erro interno do servidor.'
    });
}
```

### `src/controllers/UsuarioController.js`

```
import UsuarioService from '../services/UsuarioService.js';
import ErroAplicacao from '../utils/erro.js';
import { validarObjeto } from '../utils/validacoes.js';

export default class UsuarioController {
    // Endpoint de cadastro.
    static async cadastrar(req, res, next) {
        try {
            validarObjeto(req.body);

            const { nome, email, senha } = req.body;

            if (
                typeof nome !== 'string' ||
                typeof email !== 'string' ||
                typeof senha !== 'string'
            ) {
                throw new ErroAplicacao(
                    'Nome, e-mail e senha devem ser informados como texto.',
                    400
                );
            }

            const usuario = await UsuarioService.cadastrar({
                nome,
                email,
                senha
            });

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Usuário cadastrado com sucesso.',
                dados: usuario
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Endpoint de autenticação.
    static async autenticar(req, res, next) {
        try {
            validarObjeto(req.body);

            const { email, senha } = req.body;

            const resultado = await UsuarioService.autenticar(
                email,
                senha
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Autenticação realizada com sucesso.',
                dados: resultado
            });
        } catch (erro) {
            next(erro);
        }
    }
}
```

### `src/controllers/CicloController.js`

```
import CicloService from '../services/CicloService.js';
import ErroAplicacao from '../utils/erro.js';
import {
    validarId,
    validarObjeto
} from '../utils/validacoes.js';

export default class CicloController {
    // Registra um novo ciclo menstrual.
    static async registrar(req, res, next) {
        try {
            validarObjeto(req.body);

            const ciclo = await CicloService.registrar(
                req.usuario.id,
                req.body
            );

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Ciclo menstrual registrado com sucesso.',
                dados: ciclo
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Consulta um ciclo específico.
    static async buscar(req, res, next) {
        try {
            const cicloId = validarId(req.params.id, 'Ciclo');

            const ciclo = await CicloService.buscar(
                req.usuario.id,
                cicloId
            );

            return res.status(200).json({
                sucesso: true,
                dados: ciclo
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Lista o histórico de ciclos menstruais.
    static async listar(req, res, next) {
        try {
            const ciclos = await CicloService.listar(
                req.usuario.id
            );

            return res.status(200).json({
                sucesso: true,
                total: ciclos.length,
                dados: ciclos
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza um ciclo menstrual.
    static async atualizar(req, res, next) {
        try {
            const cicloId = validarId(req.params.id, 'Ciclo');

            validarObjeto(req.body);

            const camposPermitidos = [
                'dataInicio',
                'dataFim',
                'observacoes'
            ];

            const camposRecebidos = Object.keys(req.body);

            if (
                camposRecebidos.length === 0 ||
                camposRecebidos.some(
                    (campo) => !camposPermitidos.includes(campo)
                )
            ) {
                throw new ErroAplicacao(
                    'Informe campos válidos para atualização.',
                    400
                );
            }

            const ciclo = await CicloService.atualizar(
                req.usuario.id,
                cicloId,
                req.body
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Ciclo atualizado com sucesso.',
                dados: ciclo
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Exclui um ciclo menstrual.
    static async excluir(req, res, next) {
        try {
            const cicloId = validarId(req.params.id, 'Ciclo');

            await CicloService.excluir(
                req.usuario.id,
                cicloId
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Ciclo excluído com sucesso.'
            });
        } catch (erro) {
            next(erro);
        }
    }
}
```

### `src/controllers/SintomaController.js`

```
import SintomaService from '../services/SintomaService.js';
import ErroAplicacao from '../utils/erro.js';
import {
    validarId,
    validarObjeto
} from '../utils/validacoes.js';

export default class SintomaController {
    // Registra um sintoma em um ciclo menstrual.
    static async registrar(req, res, next) {
        try {
            const cicloId = validarId(req.params.cicloId, 'Ciclo');

            validarObjeto(req.body);

            const sintoma = await SintomaService.registrar(
                req.usuario.id,
                cicloId,
                req.body
            );

            return res.status(201).json({
                sucesso: true,
                mensagem: 'Sintoma registrado com sucesso.',
                dados: sintoma
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Consulta um sintoma específico.
    static async buscar(req, res, next) {
        try {
            const sintomaId = validarId(req.params.id, 'Sintoma');

            const sintoma = await SintomaService.buscar(
                req.usuario.id,
                sintomaId
            );

            return res.status(200).json({
                sucesso: true,
                dados: sintoma
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Lista os sintomas de determinado ciclo.
    static async listarPorCiclo(req, res, next) {
        try {
            const cicloId = validarId(req.params.cicloId, 'Ciclo');

            const sintomas = await SintomaService.listarPorCiclo(
                req.usuario.id,
                cicloId
            );

            return res.status(200).json({
                sucesso: true,
                total: sintomas.length,
                dados: sintomas
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Lista todos os sintomas do usuário.
    static async listar(req, res, next) {
        try {
            const sintomas = await SintomaService.listarPorUsuario(
                req.usuario.id
            );

            return res.status(200).json({
                sucesso: true,
                total: sintomas.length,
                dados: sintomas
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza um sintoma.
    static async atualizar(req, res, next) {
        try {
            const sintomaId = validarId(req.params.id, 'Sintoma');

            validarObjeto(req.body);

            const camposPermitidos = [
                'nome',
                'intensidade',
                'observacoes',
                'dataRegistro'
            ];

            const camposRecebidos = Object.keys(req.body);

            if (
                camposRecebidos.length === 0 ||
                camposRecebidos.some(
                    (campo) => !camposPermitidos.includes(campo)
                )
            ) {
                throw new ErroAplicacao(
                    'Informe campos válidos para atualização.',
                    400
                );
            }

            const sintoma = await SintomaService.atualizar(
                req.usuario.id,
                sintomaId,
                req.body
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Sintoma atualizado com sucesso.',
                dados: sintoma
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Exclui um sintoma.
    static async excluir(req, res, next) {
        try {
            const sintomaId = validarId(req.params.id, 'Sintoma');

            await SintomaService.excluir(
                req.usuario.id,
                sintomaId
            );

            return res.status(200).json({
                sucesso: true,
                mensagem: 'Sintoma excluído com sucesso.'
            });
        } catch (erro) {
            next(erro);
        }
    }
}
```

### `src/controllers/HistoricoController.js`

```
import HistoricoService from '../services/HistoricoService.js';

export default class HistoricoController {
    // Retorna o histórico completo de ciclos e sintomas.
    static async consultar(req, res, next) {
        try {
            const historico = await HistoricoService.consultar(
                req.usuario.id
            );

            return res.status(200).json({
                sucesso: true,
                dados: historico
            });
        } catch (erro) {
            next(erro);
        }
    }
}
```

### `src/routes/UsuarioRoutes.js`

```
import { Router } from 'express';
import UsuarioController from '../controllers/UsuarioController.js';

const router = Router();

// Cadastro de usuários.
router.post('/cadastro', UsuarioController.cadastrar);

// Autenticação de usuários.
router.post('/login', UsuarioController.autenticar);

export default router;
```

### `src/routes/CicloRoutes.js`

```
import { Router } from 'express';

import CicloController from '../controllers/CicloController.js';
import SintomaController from '../controllers/SintomaController.js';
import autenticacao from '../middlewares/autenticacao.js';

const router = Router();

// Todas as rotas de ciclos exigem autenticação.
router.use(autenticacao);

// Operações com ciclos menstruais.
router.post('/', CicloController.registrar);
router.get('/', CicloController.listar);
router.get('/:id', CicloController.buscar);
router.put('/:id', CicloController.atualizar);
router.delete('/:id', CicloController.excluir);

// Operações com sintomas associados aos ciclos.
router.post('/:cicloId/sintomas', SintomaController.registrar);
router.get('/:cicloId/sintomas', SintomaController.listarPorCiclo);

export default router;
```

### `src/routes/SintomaRoutes.js`

```
import { Router } from 'express';

import SintomaController from '../controllers/SintomaController.js';
import autenticacao from '../middlewares/autenticacao.js';

const router = Router();

// Todas as rotas de sintomas exigem autenticação.
router.use(autenticacao);

// Consulta e gerenciamento dos sintomas.
router.get('/', SintomaController.listar);
router.get('/:id', SintomaController.buscar);
router.put('/:id', SintomaController.atualizar);
router.delete('/:id', SintomaController.excluir);

export default router;
```

### `src/routes/HistoricoRoutes.js`

```
import { Router } from 'express';

import HistoricoController from '../controllers/HistoricoController.js';
import autenticacao from '../middlewares/autenticacao.js';

const router = Router();

// Consulta do histórico mediante autenticação.
router.use(autenticacao);

router.get('/', HistoricoController.consultar);

export default router;
```

### `src/app.js`

```
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';

import ambiente from './config/ambiente.js';

import UsuarioRoutes from './routes/UsuarioRoutes.js';
import CicloRoutes from './routes/CicloRoutes.js';
import SintomaRoutes from './routes/SintomaRoutes.js';
import HistoricoRoutes from './routes/HistoricoRoutes.js';

import tratamentoErros from './middlewares/tratamentoErros.js';

const app = express();

// Configurações gerais de segurança.
app.disable('x-powered-by');
app.use(helmet());

app.use(cors({
    origin: ambiente.corsOrigin,
    methods: ['GET', 'POST', 'PUT', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Limita o tamanho das requisições JSON.
app.use(express.json({
    limit: '20kb'
}));

// Limita o tamanho dos dados enviados por formulários.
app.use(express.urlencoded({
    extended: false,
    limit: '20kb'
}));

// Limitação de requisições para proteção contra abusos.
const limitadorGeral = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 200,
    standardHeaders: 'draft-8',
    legacyHeaders: false,
    message: {
        sucesso: false,
        mensagem: 'Limite de requisições excedido. Tente novamente mais tarde.'
    }
});

const limitadorAutenticacao = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 10,
    standardHeaders: 'draft-8',
    legacyHeaders: false,
    message: {
        sucesso: false,
        mensagem: 'Muitas tentativas de autenticação. Tente novamente mais tarde.'
    }
});

app.use(limitadorGeral);

// Rota principal da API.
app.get('/api', (req, res) => {
    return res.status(200).json({
        sucesso: true,
        mensagem: 'API de acompanhamento do ciclo menstrual.'
    });
});

// Rotas públicas de cadastro e autenticação.
app.use('/api/usuarios', limitadorAutenticacao, UsuarioRoutes);

// Rotas protegidas de ciclos menstruais.
app.use('/api/ciclos', CicloRoutes);

// Rotas protegidas de sintomas.
app.use('/api/sintomas', SintomaRoutes);

// Consulta do histórico completo.
app.use('/api/historico', HistoricoRoutes);

// Tratamento de rotas inexistentes.
app.use((req, res) => {
    return res.status(404).json({
        sucesso: false,
        mensagem: 'Rota não encontrada.'
    });
});

// Tratamento centralizado de exceções.
app.use(tratamentoErros);

export default app;
```

### `src/server.js`

```
import app from './app.js';
import banco from './config/banco.js';
import ambiente from './config/ambiente.js';

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await banco.query('SELECT 1');

        const servidor = app.listen(ambiente.porta, () => {
            console.log(
                `Servidor iniciado na porta ${ambiente.porta}.`
            );
        });

        // Encerramento controlado do servidor.
        async function encerrarServidor(sinal) {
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
                        'Erro ao encerrar conexões:',
                        erroBanco
                    );

                    process.exitCode = 1;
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

        await banco.end().catch(() => {});

        process.exitCode = 1;
    }
}

iniciarServidor();
```