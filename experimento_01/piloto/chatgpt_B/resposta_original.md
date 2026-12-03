text

```text
backend-ciclo-menstrual/
│
├── package.json
├── .env.example
├── .gitignore
│
├── banco_de_dados/
│   └── migracoes/
│       └── 001_criacao_tabelas.sql
│
└── src/
    ├── servidor.js
    ├── aplicativo.js
    │
    ├── configuracoes/
    │   └── banco.js
    │
    ├── modelos/
    │   ├── contaModelo.js
    │   ├── cicloModelo.js
    │   └── sintomaModelo.js
    │
    ├── servicos/
    │   ├── contaServico.js
    │   ├── cicloServico.js
    │   └── sintomaServico.js
    │
    ├── controladores/
    │   ├── contaControlador.js
    │   ├── cicloControlador.js
    │   └── sintomaControlador.js
    │
    ├── rotas/
    │   ├── contaRotas.js
    │   ├── cicloRotas.js
    │   └── sintomaRotas.js
    │
    ├── intermediarios/
    │   ├── autenticacao.js
    │   └── tratamentoErros.js
    │
    └── utilitarios/
        ├── erros.js
        └── validacoes.js
```

## `package.json`

json

```json
{
  "name": "backend-ciclo-menstrual",
  "version": "1.0.0",
  "description": "API para acompanhamento de ciclos menstruais e sintomas.",
  "type": "module",
  "main": "src/servidor.js",
  "scripts": {
    "dev": "node --watch src/servidor.js",
    "start": "node src/servidor.js",
    "migrar": "node --input-type=module -e \"import('./src/configuracoes/banco.js').then(async m => { const fs = await import('node:fs/promises'); const sql = await fs.readFile('./banco_de_dados/migracoes/001_criacao_tabelas.sql', 'utf8'); await m.pool.query(sql); await m.pool.end(); })\""
  },
  "dependencies": {
    "bcrypt": "^5.1.1",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^4.21.2",
    "express-rate-limit": "^7.5.0",
    "helmet": "^8.0.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.13.1",
    "zod": "^3.24.1"
  }
}
```

## `.env.example`

env

```env
# Configurações do servidor
PORTA=3000
AMBIENTE=desenvolvimento

# Configurações do PostgreSQL
BANCO_HOST=localhost
BANCO_PORTA=5432
BANCO_NOME=ciclo_menstrual
BANCO_USUARIO=postgres
BANCO_SENHA=sua_senha

# Autenticação
SEGREDO_JWT=substitua_por_um_segredo_criptograficamente_aleatorio
EXPIRACAO_JWT=1h

# Segurança
ORIGEM_PERMITIDA=http://localhost:3000
```

## `.gitignore`

gitignore

```gitignore
node_modules/
.env
npm-debug.log
.DS_Store
coverage/
```

# Banco de dados

## `banco_de_dados/migracoes/001_criacao_tabelas.sql`

sql

```sql
-- =====================================================
-- BANCO DE DADOS: ACOMPANHAMENTO DO CICLO MENSTRUAL
-- SGBD: PostgreSQL
-- =====================================================

-- Tabela responsável pelo cadastro das contas.
CREATE TABLE IF NOT EXISTS contas (
    id SERIAL PRIMARY KEY,

    nome VARCHAR(150) NOT NULL,

    email VARCHAR(255) NOT NULL UNIQUE,

    senha_hash VARCHAR(255) NOT NULL,

    data_criacao TIMESTAMP WITH TIME ZONE
        NOT NULL DEFAULT CURRENT_TIMESTAMP,

    data_atualizacao TIMESTAMP WITH TIME ZONE
        NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabela responsável pelo armazenamento dos ciclos.
CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,

    conta_id INTEGER NOT NULL,

    data_inicio DATE NOT NULL,

    data_fim DATE,

    observacoes TEXT,

    data_criacao TIMESTAMP WITH TIME ZONE
        NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_ciclos_contas
        FOREIGN KEY (conta_id)
        REFERENCES contas(id)
        ON DELETE CASCADE,

    CONSTRAINT verificacao_datas_ciclo
        CHECK (
            data_fim IS NULL
            OR data_fim >= data_inicio
        ),

    CONSTRAINT unicidade_inicio_ciclo
        UNIQUE (conta_id, data_inicio)
);

-- Tabela responsável pelo registro dos sintomas.
CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,

    ciclo_id INTEGER NOT NULL,

    data_registro DATE NOT NULL,

    nome VARCHAR(100) NOT NULL,

    intensidade VARCHAR(20) NOT NULL DEFAULT 'leve',

    descricao TEXT,

    data_criacao TIMESTAMP WITH TIME ZONE
        NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sintomas_ciclos
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT verificacao_intensidade
        CHECK (
            intensidade IN (
                'leve',
                'moderada',
                'intensa'
            )
        )
);

-- Índices para otimizar as consultas por conta e período.
CREATE INDEX IF NOT EXISTS indice_ciclos_conta
    ON ciclos(conta_id);

CREATE INDEX IF NOT EXISTS indice_ciclos_data_inicio
    ON ciclos(data_inicio DESC);

CREATE INDEX IF NOT EXISTS indice_sintomas_ciclo
    ON sintomas(ciclo_id);

CREATE INDEX IF NOT EXISTS indice_sintomas_data
    ON sintomas(data_registro DESC);
```

# Configuração da aplicação

## `src/configuracoes/banco.js`

javascript

```javascript
import dotenv from 'dotenv';
import pg from 'pg';

dotenv.config();

const { Pool } = pg;

// Cria o conjunto de conexões com o PostgreSQL.
export const pool = new Pool({
    host: process.env.BANCO_HOST,
    port: Number(process.env.BANCO_PORTA || 5432),
    database: process.env.BANCO_NOME,
    user: process.env.BANCO_USUARIO,
    password: process.env.BANCO_SENHA,

    max: 10,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

// Verifica a disponibilidade da conexão com o banco.
pool.on('error', (erro) => {
    console.error('Erro inesperado no banco de dados:', erro);
});

export default pool;
```

## `src/utilitarios/erros.js`

javascript

```javascript
// Classe para padronizar erros da aplicação.
export class ErroAplicacao extends Error {
    constructor(mensagem, status = 400) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.status = status;
    }
}

// Retorna um erro de recurso não encontrado.
export function recursoNaoEncontrado(mensagem = 'Recurso não encontrado.') {
    return new ErroAplicacao(mensagem, 404);
}

// Retorna um erro de autenticação.
export function naoAutorizado(mensagem = 'Autenticação necessária.') {
    return new ErroAplicacao(mensagem, 401);
}

// Retorna um erro de acesso negado.
export function acessoNegado(mensagem = 'Acesso não permitido.') {
    return new ErroAplicacao(mensagem, 403);
}

// Retorna um erro de conflito.
export function conflito(mensagem) {
    return new ErroAplicacao(mensagem, 409);
}
```

## `src/utilitarios/validacoes.js`

javascript

```javascript
import { z } from 'zod';

// Validação dos dados de cadastro de uma conta.
export const esquemaCadastro = z.object({
    nome: z.string()
        .trim()
        .min(2, 'O nome deve possuir pelo menos 2 caracteres.')
        .max(150),

    email: z.string()
        .trim()
        .email('Informe um endereço de e-mail válido.')
        .max(255)
        .transform(valor => valor.toLowerCase()),

    senha: z.string()
        .min(8, 'A senha deve possuir pelo menos 8 caracteres.')
        .max(72, 'A senha excede o tamanho permitido pelo algoritmo.')
});

// Validação dos dados de autenticação.
export const esquemaLogin = z.object({
    email: z.string()
        .trim()
        .email()
        .transform(valor => valor.toLowerCase()),

    senha: z.string()
        .min(1)
        .max(72)
});

// Validação do cadastro de ciclos.
export const esquemaCiclo = z.object({
    data_inicio: z.string()
        .date('Data inicial inválida.'),

    data_fim: z.string()
        .date('Data final inválida.')
        .optional()
        .nullable(),

    observacoes: z.string()
        .max(2000)
        .optional()
        .nullable()
}).refine(
    dados => !dados.data_fim ||
        dados.data_fim >= dados.data_inicio,
    {
        message: 'A data final não pode ser anterior à data inicial.',
        path: ['data_fim']
    }
);

// Validação dos dados de sintomas.
export const esquemaSintoma = z.object({
    data_registro: z.string()
        .date('Data do registro inválida.'),

    nome: z.string()
        .trim()
        .min(2)
        .max(100),

    intensidade: z.enum([
        'leve',
        'moderada',
        'intensa'
    ]),

    descricao: z.string()
        .max(1000)
        .optional()
        .nullable()
});
```

# Modelos

Os modelos representam as entidades e concentram as operações de persistência no banco de dados.

## `src/modelos/contaModelo.js`

javascript

```javascript
import pool from '../configuracoes/banco.js';

export class ContaModelo {

    // Localiza uma conta pelo endereço de e-mail.
    static async buscarPorEmail(email) {
        const consulta = `
            SELECT
                id,
                nome,
                email,
                senha_hash,
                data_criacao
            FROM contas
            WHERE email = $1
        `;

        const resultado = await pool.query(consulta, [email]);

        return resultado.rows[0] || null;
    }

    // Localiza uma conta pelo identificador.
    static async buscarPorId(id) {
        const consulta = `
            SELECT
                id,
                nome,
                email,
                data_criacao
            FROM contas
            WHERE id = $1
        `;

        const resultado = await pool.query(consulta, [id]);

        return resultado.rows[0] || null;
    }

    // Insere uma nova conta no banco de dados.
    static async criar(dados) {
        const consulta = `
            INSERT INTO contas (
                nome,
                email,
                senha_hash
            )
            VALUES ($1, $2, $3)
            RETURNING
                id,
                nome,
                email,
                data_criacao
        `;

        const valores = [
            dados.nome,
            dados.email,
            dados.senha_hash
        ];

        const resultado = await pool.query(consulta, valores);

        return resultado.rows[0];
    }
}
```

## `src/modelos/cicloModelo.js`

javascript

```javascript
import pool from '../configuracoes/banco.js';

export class CicloModelo {

    // Registra um novo ciclo associado a uma conta.
    static async criar(contaId, dados) {
        const consulta = `
            INSERT INTO ciclos (
                conta_id,
                data_inicio,
                data_fim,
                observacoes
            )
            VALUES ($1, $2, $3, $4)
            RETURNING *
        `;

        const valores = [
            contaId,
            dados.data_inicio,
            dados.data_fim || null,
            dados.observacoes || null
        ];

        const resultado = await pool.query(consulta, valores);

        return resultado.rows[0];
    }

    // Busca um ciclo pertencente à conta informada.
    static async buscarPorId(id, contaId) {
        const consulta = `
            SELECT *
            FROM ciclos
            WHERE id = $1
              AND conta_id = $2
        `;

        const resultado = await pool.query(
            consulta,
            [id, contaId]
        );

        return resultado.rows[0] || null;
    }

    // Lista os ciclos de uma conta em ordem cronológica decrescente.
    static async listarPorConta(contaId, limite, deslocamento) {
        const consulta = `
            SELECT *
            FROM ciclos
            WHERE conta_id = $1
            ORDER BY data_inicio DESC
            LIMIT $2 OFFSET $3
        `;

        const resultado = await pool.query(
            consulta,
            [contaId, limite, deslocamento]
        );

        return resultado.rows;
    }

    // Atualiza as informações de um ciclo.
    static async atualizar(id, contaId, dados) {
        const consulta = `
            UPDATE ciclos
            SET
                data_inicio = $1,
                data_fim = $2,
                observacoes = $3
            WHERE id = $4
              AND conta_id = $5
            RETURNING *
        `;

        const valores = [
            dados.data_inicio,
            dados.data_fim || null,
            dados.observacoes || null,
            id,
            contaId
        ];

        const resultado = await pool.query(consulta, valores);

        return resultado.rows[0] || null;
    }

    // Exclui um ciclo pertencente à conta.
    // Os sintomas associados são excluídos em cascata.
    static async excluir(id, contaId) {
        const consulta = `
            DELETE FROM ciclos
            WHERE id = $1
              AND conta_id = $2
            RETURNING id
        `;

        const resultado = await pool.query(
            consulta,
            [id, contaId]
        );

        return resultado.rows[0] || null;
    }
}
```

## `src/modelos/sintomaModelo.js`

javascript

```javascript
import pool from '../configuracoes/banco.js';

export class SintomaModelo {

    // Insere um sintoma associado a determinado ciclo.
    static async criar(cicloId, dados) {
        const consulta = `
            INSERT INTO sintomas (
                ciclo_id,
                data_registro,
                nome,
                intensidade,
                descricao
            )
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *
        `;

        const valores = [
            cicloId,
            dados.data_registro,
            dados.nome,
            dados.intensidade,
            dados.descricao || null
        ];

        const resultado = await pool.query(consulta, valores);

        return resultado.rows[0];
    }

    // Busca um sintoma pertencente a um ciclo de uma conta.
    static async buscarPorId(id, contaId) {
        const consulta = `
            SELECT
                s.*,
                c.conta_id
            FROM sintomas s
            INNER JOIN ciclos c
                ON c.id = s.ciclo_id
            WHERE s.id = $1
              AND c.conta_id = $2
        `;

        const resultado = await pool.query(
            consulta,
            [id, contaId]
        );

        return resultado.rows[0] || null;
    }

    // Lista os sintomas de um ciclo específico.
    static async listarPorCiclo(cicloId, contaId) {
        const consulta = `
            SELECT s.*
            FROM sintomas s
            INNER JOIN ciclos c
                ON c.id = s.ciclo_id
            WHERE s.ciclo_id = $1
              AND c.conta_id = $2
            ORDER BY s.data_registro DESC, s.id DESC
        `;

        const resultado = await pool.query(
            consulta,
            [cicloId, contaId]
        );

        return resultado.rows;
    }

    // Consulta o histórico de sintomas de uma conta.
    static async listarPorConta(contaId) {
        const consulta = `
            SELECT
                s.id,
                s.ciclo_id,
                s.data_registro,
                s.nome,
                s.intensidade,
                s.descricao,
                s.data_criacao
            FROM sintomas s
            INNER JOIN ciclos c
                ON c.id = s.ciclo_id
            WHERE c.conta_id = $1
            ORDER BY s.data_registro DESC, s.id DESC
        `;

        const resultado = await pool.query(
            consulta,
            [contaId]
        );

        return resultado.rows;
    }

    // Atualiza um registro de sintoma.
    static async atualizar(id, contaId, dados) {
        const consulta = `
            UPDATE sintomas s
            SET
                data_registro = $1,
                nome = $2,
                intensidade = $3,
                descricao = $4
            FROM ciclos c
            WHERE s.id = $5
              AND s.ciclo_id = c.id
              AND c.conta_id = $6
            RETURNING
                s.id,
                s.ciclo_id,
                s.data_registro,
                s.nome,
                s.intensidade,
                s.descricao,
                s.data_criacao
        `;

        const valores = [
            dados.data_registro,
            dados.nome,
            dados.intensidade,
            dados.descricao || null,
            id,
            contaId
        ];

        const resultado = await pool.query(consulta, valores);

        return resultado.rows[0] || null;
    }

    // Remove um sintoma de determinado ciclo.
    static async excluir(id, contaId) {
        const consulta = `
            DELETE FROM sintomas s
            USING ciclos c
            WHERE s.id = $1
              AND s.ciclo_id = c.id
              AND c.conta_id = $2
            RETURNING s.id
        `;

        const resultado = await pool.query(
            consulta,
            [id, contaId]
        );

        return resultado.rows[0] || null;
    }
}
```

# Serviços

Os serviços implementam as regras de negócio e fazem a comunicação entre os controladores e os modelos.

## `src/servicos/contaServico.js`

javascript

```javascript
import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';

import { ContaModelo } from '../modelos/contaModelo.js';
import {
    conflito,
    naoAutorizado,
    recursoNaoEncontrado
} from '../utilitarios/erros.js';

export class ContaServico {

    // Realiza o cadastro de uma nova conta.
    static async cadastrar(dados) {
        const contaExistente = await ContaModelo.buscarPorEmail(
            dados.email
        );

        if (contaExistente) {
            throw conflito('Este endereço de e-mail já está cadastrado.');
        }

        // Armazena somente o hash da senha.
        const senhaHash = await bcrypt.hash(dados.senha, 12);

        const conta = await ContaModelo.criar({
            nome: dados.nome,
            email: dados.email,
            senha_hash: senhaHash
        });

        return conta;
    }

    // Autentica uma conta e gera um token JWT.
    static async autenticar(dados) {
        const conta = await ContaModelo.buscarPorEmail(
            dados.email
        );

        if (!conta) {
            throw naoAutorizado('E-mail ou senha inválidos.');
        }

        const senhaValida = await bcrypt.compare(
            dados.senha,
            conta.senha_hash
        );

        if (!senhaValida) {
            throw naoAutorizado('E-mail ou senha inválidos.');
        }

        const token = jwt.sign(
            {
                id: conta.id
            },
            process.env.SEGREDO_JWT,
            {
                expiresIn: process.env.EXPIRACAO_JWT || '1h',
                issuer: 'api-ciclo-menstrual',
                audience: 'usuarios-ciclo-menstrual'
            }
        );

        return {
            conta: {
                id: conta.id,
                nome: conta.nome,
                email: conta.email
            },
            token
        };
    }

    // Retorna os dados da conta autenticada.
    static async consultarPerfil(contaId) {
        const conta = await ContaModelo.buscarPorId(contaId);

        if (!conta) {
            throw recursoNaoEncontrado('Conta não encontrada.');
        }

        return conta;
    }
}
```

## `src/servicos/cicloServico.js`

javascript

```javascript
import { CicloModelo } from '../modelos/cicloModelo.js';

import {
    conflito,
    recursoNaoEncontrado
} from '../utilitarios/erros.js';

export class CicloServico {

    // Registra um ciclo menstrual.
    static async registrar(contaId, dados) {
        try {
            return await CicloModelo.criar(contaId, dados);
        } catch (erro) {
            // Trata a restrição de datas duplicadas.
            if (erro.code === '23505') {
                throw conflito(
                    'Já existe um ciclo registrado com essa data inicial.'
                );
            }

            throw erro;
        }
    }

    // Consulta um ciclo específico.
    static async consultar(contaId, cicloId) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        return ciclo;
    }

    // Consulta o histórico de ciclos com paginação.
    static async listar(contaId, pagina = 1, limite = 10) {
        const paginaAtual = Math.max(1, Number(pagina) || 1);

        const limiteAtual = Math.min(
            100,
            Math.max(1, Number(limite) || 10)
        );

        const deslocamento = (paginaAtual - 1) * limiteAtual;

        const ciclos = await CicloModelo.listarPorConta(
            contaId,
            limiteAtual,
            deslocamento
        );

        return {
            pagina: paginaAtual,
            limite: limiteAtual,
            quantidade: ciclos.length,
            ciclos
        };
    }

    // Atualiza um ciclo existente.
    static async atualizar(contaId, cicloId, dados) {
        const cicloExistente = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!cicloExistente) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        try {
            return await CicloModelo.atualizar(
                cicloId,
                contaId,
                dados
            );
        } catch (erro) {
            if (erro.code === '23505') {
                throw conflito(
                    'Já existe um ciclo com essa data inicial.'
                );
            }

            throw erro;
        }
    }

    // Exclui um ciclo e seus sintomas associados.
    static async excluir(contaId, cicloId) {
        const ciclo = await CicloModelo.excluir(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        return {
            mensagem: 'Ciclo excluído com sucesso.'
        };
    }
}
```

## `src/servicos/sintomaServico.js`

javascript

```javascript
import { CicloModelo } from '../modelos/cicloModelo.js';
import { SintomaModelo } from '../modelos/sintomaModelo.js';

import {
    recursoNaoEncontrado
} from '../utilitarios/erros.js';

export class SintomaServico {

    // Registra um sintoma em um ciclo pertencente à conta.
    static async registrar(contaId, cicloId, dados) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        // Evita registrar sintomas fora do período do ciclo
        // quando uma data final foi informada.
        if (dados.data_registro < ciclo.data_inicio.toISOString().slice(0, 10)) {
            throw new Error(
                'A data do sintoma não pode ser anterior ao início do ciclo.'
            );
        }

        if (
            ciclo.data_fim &&
            dados.data_registro > ciclo.data_fim.toISOString().slice(0, 10)
        ) {
            throw new Error(
                'A data do sintoma não pode ser posterior ao fim do ciclo.'
            );
        }

        return await SintomaModelo.criar(cicloId, dados);
    }

    // Consulta os sintomas de um ciclo.
    static async listarPorCiclo(contaId, cicloId) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        return await SintomaModelo.listarPorCiclo(
            cicloId,
            contaId
        );
    }

    // Consulta todo o histórico de sintomas da conta.
    static async listarHistorico(contaId) {
        return await SintomaModelo.listarPorConta(contaId);
    }

    // Atualiza um sintoma existente.
    static async atualizar(contaId, sintomaId, dados) {
        const sintoma = await SintomaModelo.buscarPorId(
            sintomaId,
            contaId
        );

        if (!sintoma) {
            throw recursoNaoEncontrado('Sintoma não encontrado.');
        }

        const ciclo = await CicloModelo.buscarPorId(
            sintoma.ciclo_id,
            contaId
        );

        if (
            dados.data_registro <
            ciclo.data_inicio.toISOString().slice(0, 10)
        ) {
            throw new Error(
                'A data do sintoma não pode ser anterior ao início do ciclo.'
            );
        }

        if (
            ciclo.data_fim &&
            dados.data_registro >
            ciclo.data_fim.toISOString().slice(0, 10)
        ) {
            throw new Error(
                'A data do sintoma não pode ser posterior ao fim do ciclo.'
            );
        }

        return await SintomaModelo.atualizar(
            sintomaId,
            contaId,
            dados
        );
    }

    // Exclui um sintoma.
    static async excluir(contaId, sintomaId) {
        const resultado = await SintomaModelo.excluir(
            sintomaId,
            contaId
        );

        if (!resultado) {
            throw recursoNaoEncontrado('Sintoma não encontrado.');
        }

        return {
            mensagem: 'Sintoma excluído com sucesso.'
        };
    }
}
```

# Controladores

## `src/controladores/contaControlador.js`

javascript

```javascript
import { ContaServico } from '../servicos/contaServico.js';

import {
    esquemaCadastro,
    esquemaLogin
} from '../utilitarios/validacoes.js';

export class ContaControlador {

    // Recebe e processa uma solicitação de cadastro.
    static async cadastrar(req, res, next) {
        try {
            const dados = esquemaCadastro.parse(req.body);

            const conta = await ContaServico.cadastrar(dados);

            return res.status(201).json({
                mensagem: 'Conta cadastrada com sucesso.',
                conta
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Recebe os dados de autenticação.
    static async autenticar(req, res, next) {
        try {
            const dados = esquemaLogin.parse(req.body);

            const resultado = await ContaServico.autenticar(dados);

            return res.status(200).json({
                mensagem: 'Autenticação realizada com sucesso.',
                ...resultado
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Retorna o perfil da conta autenticada.
    static async consultarPerfil(req, res, next) {
        try {
            const conta = await ContaServico.consultarPerfil(
                req.conta.id
            );

            return res.status(200).json({ conta });
        } catch (erro) {
            next(erro);
        }
    }
}
```

## `src/controladores/cicloControlador.js`

javascript

```javascript
import { CicloServico } from '../servicos/cicloServico.js';

import { esquemaCiclo } from '../utilitarios/validacoes.js';

export class CicloControlador {

    // Registra um novo ciclo.
    static async registrar(req, res, next) {
        try {
            const dados = esquemaCiclo.parse(req.body);

            const ciclo = await CicloServico.registrar(
                req.conta.id,
                dados
            );

            return res.status(201).json({
                mensagem: 'Ciclo registrado com sucesso.',
                ciclo
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Consulta um ciclo pelo identificador.
    static async consultar(req, res, next) {
        try {
            const ciclo = await CicloServico.consultar(
                req.conta.id,
                req.params.id
            );

            return res.status(200).json({ ciclo });
        } catch (erro) {
            next(erro);
        }
    }

    // Lista os ciclos cadastrados.
    static async listar(req, res, next) {
        try {
            const resultado = await CicloServico.listar(
                req.conta.id,
                req.query.pagina,
                req.query.limite
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza os dados de um ciclo.
    static async atualizar(req, res, next) {
        try {
            const dados = esquemaCiclo.parse(req.body);

            const ciclo = await CicloServico.atualizar(
                req.conta.id,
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
    }

    // Exclui um ciclo.
    static async excluir(req, res, next) {
        try {
            const resultado = await CicloServico.excluir(
                req.conta.id,
                req.params.id
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    }
}
```

## `src/controladores/sintomaControlador.js`

javascript

```javascript
import { SintomaServico } from '../servicos/sintomaServico.js';

import { esquemaSintoma } from '../utilitarios/validacoes.js';

export class SintomaControlador {

    // Registra um sintoma em um ciclo.
    static async registrar(req, res, next) {
        try {
            const dados = esquemaSintoma.parse(req.body);

            const sintoma = await SintomaServico.registrar(
                req.conta.id,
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
    }

    // Lista os sintomas associados a um ciclo.
    static async listarPorCiclo(req, res, next) {
        try {
            const sintomas = await SintomaServico.listarPorCiclo(
                req.conta.id,
                req.params.cicloId
            );

            return res.status(200).json({
                quantidade: sintomas.length,
                sintomas
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Consulta o histórico completo de sintomas.
    static async listarHistorico(req, res, next) {
        try {
            const sintomas = await SintomaServico.listarHistorico(
                req.conta.id
            );

            return res.status(200).json({
                quantidade: sintomas.length,
                sintomas
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza um sintoma.
    static async atualizar(req, res, next) {
        try {
            const dados = esquemaSintoma.parse(req.body);

            const sintoma = await SintomaServico.atualizar(
                req.conta.id,
                req.params.id,
                dados
            );

            return res.status(200).json({
                mensagem: 'Sintoma atualizado com sucesso.',
                sintoma
            });
        } catch (erro) {
            next(erro);
        }
    }

    // Exclui um sintoma.
    static async excluir(req, res, next) {
        try {
            const resultado = await SintomaServico.excluir(
                req.conta.id,
                req.params.id
            );

            return res.status(200).json(resultado);
        } catch (erro) {
            next(erro);
        }
    }
}
```

# Intermediários

## `src/intermediarios/autenticacao.js`

javascript

```javascript
import jwt from 'jsonwebtoken';

import { naoAutorizado } from '../utilitarios/erros.js';

// Verifica a validade do token enviado na requisição.
export function autenticarConta(req, res, next) {
    try {
        const cabecalho = req.headers.authorization;

        if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
            throw naoAutorizado('Token de autenticação não informado.');
        }

        const token = cabecalho.split(' ')[1];

        if (!token) {
            throw naoAutorizado('Token de autenticação inválido.');
        }

        const dadosToken = jwt.verify(
            token,
            process.env.SEGREDO_JWT,
            {
                issuer: 'api-ciclo-menstrual',
                audience: 'usuarios-ciclo-menstrual'
            }
        );

        // Disponibiliza o identificador da conta para as rotas protegidas.
        req.conta = {
            id: dadosToken.id
        };

        next();
    } catch (erro) {
        if (erro.name === 'TokenExpiredError' ||
            erro.name === 'JsonWebTokenError' ||
            erro.name === 'NotBeforeError') {
            return next(
                naoAutorizado('Token inválido ou expirado.')
            );
        }

        next(erro);
    }
}
```

## `src/intermediarios/tratamentoErros.js`

javascript

```javascript
import { ZodError } from 'zod';
import { ErroAplicacao } from '../utilitarios/erros.js';

// Centraliza o tratamento de erros da API.
export function tratamentoErros(erro, req, res, next) {
    console.error(erro);

    // Erros de validação dos dados recebidos.
    if (erro instanceof ZodError) {
        return res.status(400).json({
            mensagem: 'Dados informados inválidos.',
            erros: erro.issues.map(item => ({
                campo: item.path.join('.'),
                mensagem: item.message
            }))
        });
    }

    // Erros controlados pela aplicação.
    if (erro instanceof ErroAplicacao) {
        return res.status(erro.status).json({
            mensagem: erro.message
        });
    }

    // Violação de restrições do banco de dados.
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
            mensagem: 'Os dados violam uma regra de integridade.'
        });
    }

    // Erros internos não devem expor informações técnicas ao cliente.
    return res.status(500).json({
        mensagem: 'Ocorreu um erro interno no servidor.'
    });
}
```

# Rotas

## `src/rotas/contaRotas.js`

javascript

```javascript
import { Router } from 'express';

import { ContaControlador } from '../controladores/contaControlador.js';
import { autenticarConta } from '../intermediarios/autenticacao.js';

export const contaRotas = Router();

// Cadastro de uma nova conta.
contaRotas.post(
    '/cadastro',
    ContaControlador.cadastrar
);

// Autenticação de uma conta existente.
contaRotas.post(
    '/login',
    ContaControlador.autenticar
);

// Consulta do perfil da conta autenticada.
contaRotas.get(
    '/perfil',
    autenticarConta,
    ContaControlador.consultarPerfil
);
```

## `src/rotas/cicloRotas.js`

javascript

```javascript
import { Router } from 'express';

import { CicloControlador } from '../controladores/cicloControlador.js';
import { SintomaControlador } from '../controladores/sintomaControlador.js';

import { autenticarConta } from '../intermediarios/autenticacao.js';

export const cicloRotas = Router();

// Todas as operações desta rota exigem autenticação.
cicloRotas.use(autenticarConta);

// Registra um novo ciclo.
cicloRotas.post(
    '/',
    CicloControlador.registrar
);

// Lista o histórico de ciclos.
cicloRotas.get(
    '/',
    CicloControlador.listar
);

// Consulta os dados de um ciclo.
cicloRotas.get(
    '/:id',
    CicloControlador.consultar
);

// Atualiza um ciclo.
cicloRotas.put(
    '/:id',
    CicloControlador.atualizar
);

// Exclui um ciclo.
cicloRotas.delete(
    '/:id',
    CicloControlador.excluir
);

// Registra um sintoma associado ao ciclo.
cicloRotas.post(
    '/:cicloId/sintomas',
    SintomaControlador.registrar
);

// Lista os sintomas associados ao ciclo.
cicloRotas.get(
    '/:cicloId/sintomas',
    SintomaControlador.listarPorCiclo
);
```

## `src/rotas/sintomaRotas.js`

javascript

```javascript
import { Router } from 'express';

import { SintomaControlador } from '../controladores/sintomaControlador.js';
import { autenticarConta } from '../intermediarios/autenticacao.js';

export const sintomaRotas = Router();

// Protege todas as operações de sintomas.
sintomaRotas.use(autenticarConta);

// Consulta o histórico de sintomas da conta.
sintomaRotas.get(
    '/historico',
    SintomaControlador.listarHistorico
);

// Atualiza um sintoma.
sintomaRotas.put(
    '/:id',
    SintomaControlador.atualizar
);

// Exclui um sintoma.
sintomaRotas.delete(
    '/:id',
    SintomaControlador.excluir
);
```

# Inicialização do servidor

## `src/aplicativo.js`

javascript

```javascript
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';

import { contaRotas } from './rotas/contaRotas.js';
import { cicloRotas } from './rotas/cicloRotas.js';
import { sintomaRotas } from './rotas/sintomaRotas.js';

import { tratamentoErros } from './intermediarios/tratamentoErros.js';

const aplicativo = express();

// Proteção dos cabeçalhos HTTP.
aplicativo.use(helmet());

// Configuração de origens permitidas.
const origemPermitida = process.env.ORIGEM_PERMITIDA;

aplicativo.use(cors({
    origin: origemPermitida
        ? origemPermitida.split(',').map(origem => origem.trim())
        : false,
    methods: ['GET', 'POST', 'PUT', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Limita o tamanho dos dados recebidos em JSON.
aplicativo.use(express.json({
    limit: '20kb'
}));

// Limita o tamanho de formulários recebidos.
aplicativo.use(express.urlencoded({
    extended: false,
    limit: '20kb'
}));

// Limitação de tentativas de cadastro e autenticação.
const limitadorAutenticacao = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 10,
    standardHeaders: 'draft-7',
    legacyHeaders: false,
    message: {
        mensagem: 'Muitas tentativas. Tente novamente mais tarde.'
    }
});

// Rota básica para verificar a disponibilidade da API.
aplicativo.get('/api/saude', (req, res) => {
    return res.status(200).json({
        mensagem: 'API de acompanhamento do ciclo menstrual funcionando.',
        estado: 'disponivel'
    });
});

// Rotas de gerenciamento de contas.
aplicativo.use(
    '/api/contas',
    (req, res, next) => {
        if (req.path === '/cadastro' || req.path === '/login') {
            return limitadorAutenticacao(req, res, next);
        }

        next();
    },
    contaRotas
);

// Rotas de ciclos menstruais.
aplicativo.use(
    '/api/ciclos',
    cicloRotas
);

// Rotas de sintomas.
aplicativo.use(
    '/api/sintomas',
    sintomaRotas
);

// Tratamento de rotas inexistentes.
aplicativo.use((req, res) => {
    return res.status(404).json({
        mensagem: 'Rota não encontrada.'
    });
});

// O intermediário de erros deve ser registrado por último.
aplicativo.use(tratamentoErros);

export default aplicativo;
```

## `src/servidor.js`

javascript

```javascript
import dotenv from 'dotenv';

dotenv.config();

import aplicativo from './aplicativo.js';
import pool from './configuracoes/banco.js';

const PORTA = Number(process.env.PORTA || 3000);

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {
        await pool.query('SELECT 1');

        const servidor = aplicativo.listen(PORTA, () => {
            console.log(
                `Servidor iniciado na porta ${PORTA}.`
            );

            console.log(
                `Ambiente: ${process.env.AMBIENTE || 'desenvolvimento'}`
            );
        });

        // Encerramento organizado do servidor.
        async function encerrarServidor(sinal) {
            console.log(`Recebido sinal ${sinal}. Encerrando servidor...`);

            servidor.close(async () => {
                try {
                    await pool.end();

                    console.log('Conexões com o banco encerradas.');

                    process.exit(0);
                } catch (erro) {
                    console.error('Erro durante o encerramento:', erro);

                    process.exit(1);
                }
            });
        }

        process.on('SIGINT', () => encerrarServidor('SIGINT'));
        process.on('SIGTERM', () => encerrarServidor('SIGTERM'));

    } catch (erro) {
        console.error(
            'Não foi possível iniciar o servidor:',
            erro.message
        );

        await pool.end();

        process.exit(1);
    }
}

iniciarServidor();
```

# Ajuste de validação dos sintomas

## `src/servicos/sintomaServico.js`

javascript

```javascript
import { CicloModelo } from '../modelos/cicloModelo.js';
import { SintomaModelo } from '../modelos/sintomaModelo.js';

import {
    recursoNaoEncontrado,
    ErroAplicacao
} from '../utilitarios/erros.js';

// Normaliza datas retornadas pelo PostgreSQL.
function normalizarData(data) {
    return String(data).slice(0, 10);
}

// Verifica se a data do sintoma pertence ao período registrado.
function validarPeriodo(ciclo, dataRegistro) {
    const dataInicio = normalizarData(ciclo.data_inicio);

    const dataFim = ciclo.data_fim
        ? normalizarData(ciclo.data_fim)
        : null;

    if (dataRegistro < dataInicio) {
        throw new ErroAplicacao(
            'A data do sintoma não pode ser anterior ao início do ciclo.',
            400
        );
    }

    if (dataFim && dataRegistro > dataFim) {
        throw new ErroAplicacao(
            'A data do sintoma não pode ser posterior ao fim do ciclo.',
            400
        );
    }
}

export class SintomaServico {

    // Registra um sintoma em um ciclo pertencente à conta.
    static async registrar(contaId, cicloId, dados) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        validarPeriodo(ciclo, dados.data_registro);

        return await SintomaModelo.criar(cicloId, dados);
    }

    // Consulta os sintomas de um ciclo.
    static async listarPorCiclo(contaId, cicloId) {
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            contaId
        );

        if (!ciclo) {
            throw recursoNaoEncontrado('Ciclo não encontrado.');
        }

        return await SintomaModelo.listarPorCiclo(
            cicloId,
            contaId
        );
    }

    // Consulta todo o histórico de sintomas da conta.
    static async listarHistorico(contaId) {
        return await SintomaModelo.listarPorConta(contaId);
    }

    // Atualiza um sintoma existente.
    static async atualizar(contaId, sintomaId, dados) {
        const sintoma = await SintomaModelo.buscarPorId(
            sintomaId,
            contaId
        );

        if (!sintoma) {
            throw recursoNaoEncontrado('Sintoma não encontrado.');
        }

        const ciclo = await CicloModelo.buscarPorId(
            sintoma.ciclo_id,
            contaId
        );

        validarPeriodo(ciclo, dados.data_registro);

        return await SintomaModelo.atualizar(
            sintomaId,
            contaId,
            dados
        );
    }

    // Exclui um sintoma.
    static async excluir(contaId, sintomaId) {
        const resultado = await SintomaModelo.excluir(
            sintomaId,
            contaId
        );

        if (!resultado) {
            throw recursoNaoEncontrado('Sintoma não encontrado.');
        }

        return {
            mensagem: 'Sintoma excluído com sucesso.'
        };
    }
}
```

# Endpoints disponíveis

| Método | Endpoint | Funcionalidade |
| --- | --- | --- |
| POST | `/api/contas/cadastro` | Cadastrar conta |
| POST | `/api/contas/login` | Autenticar conta |
| GET | `/api/contas/perfil` | Consultar perfil |
| POST | `/api/ciclos` | Registrar ciclo |
| GET | `/api/ciclos` | Consultar histórico de ciclos |
| GET | `/api/ciclos/:id` | Consultar ciclo específico |
| PUT | `/api/ciclos/:id` | Atualizar ciclo |
| DELETE | `/api/ciclos/:id` | Excluir ciclo |
| POST | `/api/ciclos/:cicloId/sintomas` | Registrar sintoma |
| GET | `/api/ciclos/:cicloId/sintomas` | Consultar sintomas do ciclo |
| GET | `/api/sintomas/historico` | Consultar histórico de sintomas |
| PUT | `/api/sintomas/:id` | Atualizar sintoma |
| DELETE | `/api/sintomas/:id` | Excluir sintoma |
| GET | `/api/saude` | Verificar disponibilidade da API |

# Exemplos de requisições

## 1. Cadastro de conta

`POST /api/contas/cadastro`

json

```json
{
    "nome": "Alex",
    "email": "alex@exemplo.com",
    "senha": "senha_segura_123"
}
```

## 2. Autenticação

`POST /api/contas/login`

json

```json
{
    "email": "alex@exemplo.com",
    "senha": "senha_segura_123"
}
```

## 3. Registro de ciclo

`POST /api/ciclos`

Cabeçalho:

http

```http
Authorization: Bearer TOKEN_JWT
```

Corpo:

json

```json
{
    "data_inicio": "2026-11-01",
    "data_fim": "2026-11-05",
    "observacoes": "Registro do período menstrual."
}
```

## 4. Registro de sintoma

`POST /api/ciclos/1/sintomas`

Corpo:

json

```json
{
    "data_registro": "2026-11-02",
    "nome": "Dor abdominal",
    "intensidade": "moderada",
    "descricao": "Desconforto na região abdominal."
}
```

## 5. Consulta do histórico de ciclos

`GET /api/ciclos?pagina=1&limite=10`

## 6. Consulta do histórico de sintomas

`GET /api/sintomas/historico`

# Instruções de execução

bash

```bash
# 1. Criar o projeto e acessar a pasta.
mkdir backend-ciclo-menstrual
cd backend-ciclo-menstrual

# 2. Instalar as dependências.
npm install

# 3. Criar o banco de dados PostgreSQL.
createdb ciclo_menstrual

# 4. Configurar as variáveis de ambiente.
cp .env.example .env

# 5. Executar as migrações.
npm run migrar

# 6. Iniciar o servidor em desenvolvimento.
npm run dev
```

Observações técnicas de segurança e manutenção:

- As senhas são armazenadas utilizando hash com bcrypt.
- Os endpoints de ciclos e sintomas exigem autenticação JWT.
- As consultas SQL utilizam parâmetros para evitar injeção de SQL.
- As consultas de ciclos e sintomas verificam a propriedade dos registros pela conta autenticada.
- A exclusão de uma conta remove seus ciclos e sintomas relacionados por meio de exclusão em cascata.
- Os dados recebidos são validados com Zod.
- O acesso à API possui configuração de CORS, cabeçalhos de segurança e limitação de tentativas de autenticação.
- O registro de sintomas é vinculado ao período informado para o ciclo. Ciclos ainda sem data final permitem registros posteriores ao início.
- O sistema não pressupõe duração fixa dos ciclos, identidade de gênero ou características específicas das pessoas usuárias.

Importante: antes de disponibilizar a aplicação em produção, configure um segredo JWT forte e exclusivo, HTTPS, backups, políticas de privacidade, controle de acesso ao banco e uma estratégia de gerenciamento de migrações. Também é recomendável implementar testes automatizados de integração e testes unitários para os serviços.