### `package.json`

json

```json
{
  "name": "backend-acompanhamento-menstrual",
  "version": "1.0.0",
  "description": "API para acompanhamento de ciclos menstruais e sintomas",
  "main": "src/servidor.js",
  "scripts": {
    "dev": "nodemon src/servidor.js",
    "start": "node src/servidor.js"
  },
  "dependencies": {
    "bcryptjs": "^2.4.3",
    "cors": "^2.8.5",
    "dotenv": "^16.4.7",
    "express": "^4.21.2",
    "express-validator": "^7.2.1",
    "helmet": "^8.0.0",
    "jsonwebtoken": "^9.0.2",
    "pg": "^8.13.1"
  },
  "devDependencies": {
    "nodemon": "^3.1.7"
  }
}
```

### `.env.example`

env

```env
# Configurações do servidor
PORTA=3000
AMBIENTE=desenvolvimento

# Configurações do banco de dados PostgreSQL
BANCO_HOST=localhost
BANCO_PORTA=5432
BANCO_NOME=acompanhamento_menstrual
BANCO_USUARIO=postgres
BANCO_SENHA=sua_senha

# Configuração de autenticação
JWT_SEGREDO=chave_secreta_longa_e_aleatoria
JWT_EXPIRACAO=8h
```

### `banco_de_dados/estrutura.sql`

sql

```sql
-- Criação do banco de dados
CREATE DATABASE acompanhamento_menstrual;

-- A execução das instruções seguintes deve ocorrer
-- conectado ao banco acompanhamento_menstrual.

-- Tabela de contas dos usuários
CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de ciclos menstruais
CREATE TABLE ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    observacoes TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_ciclo_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT chk_datas_ciclo
        CHECK (data_fim IS NULL OR data_fim >= data_inicio)
);

-- Tabela de sintomas associados aos ciclos
CREATE TABLE sintomas (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    ciclo_id INTEGER NOT NULL,
    nome VARCHAR(100) NOT NULL,
    intensidade VARCHAR(20) NOT NULL,
    descricao TEXT,
    data_registro DATE NOT NULL DEFAULT CURRENT_DATE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sintoma_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_sintoma_ciclo
        FOREIGN KEY (ciclo_id)
        REFERENCES ciclos(id)
        ON DELETE CASCADE,

    CONSTRAINT chk_intensidade_sintoma
        CHECK (
            intensidade IN ('leve', 'moderada', 'intensa')
        )
);

-- Índices para otimizar consultas
CREATE INDEX idx_ciclos_usuario
    ON ciclos(usuario_id);

CREATE INDEX idx_ciclos_data_inicio
    ON ciclos(data_inicio DESC);

CREATE INDEX idx_sintomas_usuario
    ON sintomas(usuario_id);

CREATE INDEX idx_sintomas_ciclo
    ON sintomas(ciclo_id);

CREATE INDEX idx_sintomas_data
    ON sintomas(data_registro DESC);
```

### Estrutura de diretórios

text

```text
backend-acompanhamento-menstrual/
│
├── banco_de_dados/
│   └── estrutura.sql
│
├── src/
│   │
│   ├── configuracoes/
│   │   └── banco.js
│   │
│   ├── modelos/
│   │   ├── usuarioModelo.js
│   │   ├── cicloModelo.js
│   │   └── sintomaModelo.js
│   │
│   ├── servicos/
│   │   ├── usuarioServico.js
│   │   ├── cicloServico.js
│   │   └── sintomaServico.js
│   │
│   ├── controladores/
│   │   ├── usuarioControlador.js
│   │   ├── cicloControlador.js
│   │   └── sintomaControlador.js
│   │
│   ├── rotas/
│   │   ├── usuarioRotas.js
│   │   ├── cicloRotas.js
│   │   └── sintomaRotas.js
│   │
│   ├── intermediarios/
│   │   ├── autenticacao.js
│   │   └── tratamentoErros.js
│   │
│   ├── utilitarios/
│   │   └── erros.js
│   │
│   ├── aplicativo.js
│   └── servidor.js
│
├── .env
├── .env.example
├── .gitignore
└── package.json
```

### `src/configuracoes/banco.js`

javascript

```javascript
const { Pool } = require('pg');
require('dotenv').config();

// Configuração da conexão com PostgreSQL.
const banco = new Pool({
    host: process.env.BANCO_HOST,
    port: Number(process.env.BANCO_PORTA),
    database: process.env.BANCO_NOME,
    user: process.env.BANCO_USUARIO,
    password: process.env.BANCO_SENHA,

    // Limite de conexões simultâneas.
    max: 10,

    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 5000
});

// Verifica a conexão com o banco de dados.
banco.on('error', (erro) => {
    console.error('Erro inesperado no banco de dados:', erro);
});

module.exports = banco;
```

### `src/utilitarios/erros.js`

javascript

```javascript
// Classe para padronizar erros da aplicação.
class ErroAplicacao extends Error {
    constructor(mensagem, status = 500) {
        super(mensagem);

        this.name = 'ErroAplicacao';
        this.status = status;
    }
}

module.exports = ErroAplicacao;
```

## 1. Modelos

### `src/modelos/usuarioModelo.js`

javascript

```javascript
const banco = require('../configuracoes/banco');

class UsuarioModelo {

    // Localiza um usuário pelo endereço de e-mail.
    static async buscarPorEmail(email) {
        const resultado = await banco.query(
            `SELECT id, nome, email, senha
             FROM usuarios
             WHERE email = $1`,
            [email]
        );

        return resultado.rows[0];
    }

    // Localiza um usuário pelo identificador.
    static async buscarPorId(id) {
        const resultado = await banco.query(
            `SELECT id, nome, email, criado_em
             FROM usuarios
             WHERE id = $1`,
            [id]
        );

        return resultado.rows[0];
    }

    // Cadastra um novo usuário.
    static async criar(nome, email, senha) {
        const resultado = await banco.query(
            `INSERT INTO usuarios (nome, email, senha)
             VALUES ($1, $2, $3)
             RETURNING id, nome, email, criado_em`,
            [nome, email, senha]
        );

        return resultado.rows[0];
    }
}

module.exports = UsuarioModelo;
```

### `src/modelos/cicloModelo.js`

javascript

```javascript
const banco = require('../configuracoes/banco');

class CicloModelo {

    // Registra um novo ciclo menstrual.
    static async criar(
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    ) {
        const resultado = await banco.query(
            `INSERT INTO ciclos
                (usuario_id, data_inicio, data_fim, observacoes)
             VALUES ($1, $2, $3, $4)
             RETURNING *`,
            [
                usuarioId,
                dataInicio,
                dataFim || null,
                observacoes || null
            ]
        );

        return resultado.rows[0];
    }

    // Consulta um ciclo pertencente ao usuário.
    static async buscarPorId(id, usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos
             WHERE id = $1
             AND usuario_id = $2`,
            [id, usuarioId]
        );

        return resultado.rows[0];
    }

    // Consulta todos os ciclos de um usuário.
    static async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM ciclos
             WHERE usuario_id = $1
             ORDER BY data_inicio DESC`,
            [usuarioId]
        );

        return resultado.rows;
    }

    // Atualiza as informações de um ciclo.
    static async atualizar(
        id,
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    ) {
        const resultado = await banco.query(
            `UPDATE ciclos
             SET data_inicio = $1,
                 data_fim = $2,
                 observacoes = $3
             WHERE id = $4
             AND usuario_id = $5
             RETURNING *`,
            [
                dataInicio,
                dataFim || null,
                observacoes || null,
                id,
                usuarioId
            ]
        );

        return resultado.rows[0];
    }

    // Exclui um ciclo pertencente ao usuário.
    static async excluir(id, usuarioId) {
        const resultado = await banco.query(
            `DELETE FROM ciclos
             WHERE id = $1
             AND usuario_id = $2
             RETURNING id`,
            [id, usuarioId]
        );

        return resultado.rows[0];
    }
}

module.exports = CicloModelo;
```

### `src/modelos/sintomaModelo.js`

javascript

```javascript
const banco = require('../configuracoes/banco');

class SintomaModelo {

    // Registra um sintoma associado a determinado ciclo.
    static async criar(
        usuarioId,
        cicloId,
        nome,
        intensidade,
        descricao,
        dataRegistro
    ) {
        const resultado = await banco.query(
            `INSERT INTO sintomas
                (
                    usuario_id,
                    ciclo_id,
                    nome,
                    intensidade,
                    descricao,
                    data_registro
                )
             VALUES ($1, $2, $3, $4, $5, $6)
             RETURNING *`,
            [
                usuarioId,
                cicloId,
                nome,
                intensidade,
                descricao || null,
                dataRegistro
            ]
        );

        return resultado.rows[0];
    }

    // Busca um sintoma específico pertencente ao usuário.
    static async buscarPorId(id, usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM sintomas
             WHERE id = $1
             AND usuario_id = $2`,
            [id, usuarioId]
        );

        return resultado.rows[0];
    }

    // Lista os sintomas de determinado ciclo.
    static async listarPorCiclo(cicloId, usuarioId) {
        const resultado = await banco.query(
            `SELECT *
             FROM sintomas
             WHERE ciclo_id = $1
             AND usuario_id = $2
             ORDER BY data_registro DESC`,
            [cicloId, usuarioId]
        );

        return resultado.rows;
    }

    // Lista todos os sintomas registrados pelo usuário.
    static async listarPorUsuario(usuarioId) {
        const resultado = await banco.query(
            `SELECT
                s.*,
                c.data_inicio AS inicio_ciclo,
                c.data_fim AS fim_ciclo
             FROM sintomas s
             INNER JOIN ciclos c
                ON c.id = s.ciclo_id
             WHERE s.usuario_id = $1
             ORDER BY s.data_registro DESC`,
            [usuarioId]
        );

        return resultado.rows;
    }

    // Atualiza um registro de sintoma.
    static async atualizar(
        id,
        usuarioId,
        nome,
        intensidade,
        descricao,
        dataRegistro
    ) {
        const resultado = await banco.query(
            `UPDATE sintomas
             SET nome = $1,
                 intensidade = $2,
                 descricao = $3,
                 data_registro = $4
             WHERE id = $5
             AND usuario_id = $6
             RETURNING *`,
            [
                nome,
                intensidade,
                descricao || null,
                dataRegistro,
                id,
                usuarioId
            ]
        );

        return resultado.rows[0];
    }

    // Exclui um sintoma.
    static async excluir(id, usuarioId) {
        const resultado = await banco.query(
            `DELETE FROM sintomas
             WHERE id = $1
             AND usuario_id = $2
             RETURNING id`,
            [id, usuarioId]
        );

        return resultado.rows[0];
    }
}

module.exports = SintomaModelo;
```

## 2. Serviços

### `src/servicos/usuarioServico.js`

javascript

```javascript
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');

const UsuarioModelo = require('../modelos/usuarioModelo');
const ErroAplicacao = require('../utilitarios/erros');

class UsuarioServico {

    // Realiza o cadastro de uma nova conta.
    static async cadastrar(nome, email, senha) {

        // Verifica se o e-mail já está cadastrado.
        const usuarioExistente =
            await UsuarioModelo.buscarPorEmail(email);

        if (usuarioExistente) {
            throw new ErroAplicacao(
                'Este e-mail já está cadastrado.',
                409
            );
        }

        // Criptografa a senha antes de armazená-la.
        const senhaCriptografada = await bcrypt.hash(senha, 12);

        const usuario = await UsuarioModelo.criar(
            nome,
            email,
            senhaCriptografada
        );

        return usuario;
    }

    // Realiza a autenticação de um usuário.
    static async entrar(email, senha) {

        const usuario = await UsuarioModelo.buscarPorEmail(email);

        if (!usuario) {
            throw new ErroAplicacao(
                'E-mail ou senha inválidos.',
                401
            );
        }

        // Compara a senha informada com o hash armazenado.
        const senhaValida = await bcrypt.compare(
            senha,
            usuario.senha
        );

        if (!senhaValida) {
            throw new ErroAplicacao(
                'E-mail ou senha inválidos.',
                401
            );
        }

        // Gera um token de autenticação.
        const token = jwt.sign(
            {
                id: usuario.id,
                email: usuario.email
            },
            process.env.JWT_SEGREDO,
            {
                expiresIn: process.env.JWT_EXPIRACAO || '8h'
            }
        );

        return {
            token,
            usuario: {
                id: usuario.id,
                nome: usuario.nome,
                email: usuario.email
            }
        };
    }

    // Consulta os dados da conta autenticada.
    static async consultarPerfil(usuarioId) {
        const usuario = await UsuarioModelo.buscarPorId(usuarioId);

        if (!usuario) {
            throw new ErroAplicacao(
                'Usuário não encontrado.',
                404
            );
        }

        return usuario;
    }
}

module.exports = UsuarioServico;
```

### `src/servicos/cicloServico.js`

javascript

```javascript
const CicloModelo = require('../modelos/cicloModelo');
const ErroAplicacao = require('../utilitarios/erros');

class CicloServico {

    // Registra um ciclo menstrual.
    static async registrar(
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    ) {

        // Verifica se a data final é posterior à inicial.
        if (dataFim && dataFim < dataInicio) {
            throw new ErroAplicacao(
                'A data final não pode ser anterior à data inicial.',
                400
            );
        }

        return await CicloModelo.criar(
            usuarioId,
            dataInicio,
            dataFim,
            observacoes
        );
    }

    // Consulta o histórico de ciclos menstruais.
    static async consultarHistorico(usuarioId) {
        return await CicloModelo.listarPorUsuario(usuarioId);
    }

    // Consulta os detalhes de um ciclo.
    static async consultarPorId(id, usuarioId) {
        const ciclo = await CicloModelo.buscarPorId(id, usuarioId);

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo menstrual não encontrado.',
                404
            );
        }

        return ciclo;
    }

    // Atualiza os dados de um ciclo.
    static async atualizar(
        id,
        usuarioId,
        dataInicio,
        dataFim,
        observacoes
    ) {

        await this.consultarPorId(id, usuarioId);

        if (dataFim && dataFim < dataInicio) {
            throw new ErroAplicacao(
                'A data final não pode ser anterior à data inicial.',
                400
            );
        }

        return await CicloModelo.atualizar(
            id,
            usuarioId,
            dataInicio,
            dataFim,
            observacoes
        );
    }

    // Remove um ciclo menstrual.
    static async excluir(id, usuarioId) {
        await this.consultarPorId(id, usuarioId);

        await CicloModelo.excluir(id, usuarioId);

        return {
            mensagem: 'Ciclo menstrual excluído com sucesso.'
        };
    }
}

module.exports = CicloServico;
```

### `src/servicos/sintomaServico.js`

javascript

```javascript
const SintomaModelo = require('../modelos/sintomaModelo');
const CicloModelo = require('../modelos/cicloModelo');
const ErroAplicacao = require('../utilitarios/erros');

class SintomaServico {

    // Verifica se a intensidade informada é válida.
    static validarIntensidade(intensidade) {
        const intensidadesPermitidas = [
            'leve',
            'moderada',
            'intensa'
        ];

        if (!intensidadesPermitidas.includes(intensidade)) {
            throw new ErroAplicacao(
                'Intensidade inválida. Utilize leve, moderada ou intensa.',
                400
            );
        }
    }

    // Registra um novo sintoma.
    static async registrar(
        usuarioId,
        cicloId,
        nome,
        intensidade,
        descricao,
        dataRegistro
    ) {

        this.validarIntensidade(intensidade);

        // Garante que o ciclo pertence ao usuário autenticado.
        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo menstrual não encontrado.',
                404
            );
        }

        // Verifica se a data do sintoma pertence ao período do ciclo.
        if (
            dataRegistro < ciclo.data_inicio.toISOString().slice(0, 10) ||
            (
                ciclo.data_fim &&
                dataRegistro > ciclo.data_fim.toISOString().slice(0, 10)
            )
        ) {
            throw new ErroAplicacao(
                'A data do sintoma deve estar dentro do período do ciclo.',
                400
            );
        }

        return await SintomaModelo.criar(
            usuarioId,
            cicloId,
            nome,
            intensidade,
            descricao,
            dataRegistro
        );
    }

    // Consulta todos os sintomas do usuário.
    static async consultarHistorico(usuarioId) {
        return await SintomaModelo.listarPorUsuario(usuarioId);
    }

    // Consulta os sintomas de determinado ciclo.
    static async consultarPorCiclo(cicloId, usuarioId) {

        const ciclo = await CicloModelo.buscarPorId(
            cicloId,
            usuarioId
        );

        if (!ciclo) {
            throw new ErroAplicacao(
                'Ciclo menstrual não encontrado.',
                404
            );
        }

        return await SintomaModelo.listarPorCiclo(
            cicloId,
            usuarioId
        );
    }

    // Atualiza as informações de um sintoma.
    static async atualizar(
        id,
        usuarioId,
        nome,
        intensidade,
        descricao,
        dataRegistro
    ) {

        this.validarIntensidade(intensidade);

        const sintoma = await SintomaModelo.buscarPorId(
            id,
            usuarioId
        );

        if (!sintoma) {
            throw new ErroAplicacao(
                'Sintoma não encontrado.',
                404
            );
        }

        const ciclo = await CicloModelo.buscarPorId(
            sintoma.ciclo_id,
            usuarioId
        );

        if (
            dataRegistro < ciclo.data_inicio.toISOString().slice(0, 10) ||
            (
                ciclo.data_fim &&
                dataRegistro > ciclo.data_fim.toISOString().slice(0, 10)
            )
        ) {
            throw new ErroAplicacao(
                'A data do sintoma deve estar dentro do período do ciclo.',
                400
            );
        }

        return await SintomaModelo.atualizar(
            id,
            usuarioId,
            nome,
            intensidade,
            descricao,
            dataRegistro
        );
    }

    // Exclui um registro de sintoma.
    static async excluir(id, usuarioId) {

        const sintoma = await SintomaModelo.buscarPorId(
            id,
            usuarioId
        );

        if (!sintoma) {
            throw new ErroAplicacao(
                'Sintoma não encontrado.',
                404
            );
        }

        await SintomaModelo.excluir(id, usuarioId);

        return {
            mensagem: 'Sintoma excluído com sucesso.'
        };
    }
}

module.exports = SintomaServico;
```

## 3. Controladores

### `src/controladores/usuarioControlador.js`

javascript

```javascript
const UsuarioServico = require('../servicos/usuarioServico');

class UsuarioControlador {

    // Endpoint de cadastro de contas.
    static async cadastrar(req, res, next) {
        try {
            const { nome, email, senha } = req.body;

            const usuario = await UsuarioServico.cadastrar(
                nome,
                email,
                senha
            );

            return res.status(201).json({
                mensagem: 'Conta cadastrada com sucesso.',
                usuario
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Endpoint de autenticação.
    static async entrar(req, res, next) {
        try {
            const { email, senha } = req.body;

            const resultado = await UsuarioServico.entrar(
                email,
                senha
            );

            return res.status(200).json({
                mensagem: 'Autenticação realizada com sucesso.',
                ...resultado
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Endpoint para consultar o perfil.
    static async consultarPerfil(req, res, next) {
        try {
            const usuario = await UsuarioServico.consultarPerfil(
                req.usuario.id
            );

            return res.status(200).json(usuario);

        } catch (erro) {
            next(erro);
        }
    }
}

module.exports = UsuarioControlador;
```

### `src/controladores/cicloControlador.js`

javascript

```javascript
const CicloServico = require('../servicos/cicloServico');

class CicloControlador {

    // Registra um novo ciclo menstrual.
    static async registrar(req, res, next) {
        try {
            const {
                data_inicio,
                data_fim,
                observacoes
            } = req.body;

            const ciclo = await CicloServico.registrar(
                req.usuario.id,
                data_inicio,
                data_fim,
                observacoes
            );

            return res.status(201).json({
                mensagem: 'Ciclo registrado com sucesso.',
                ciclo
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Consulta todos os ciclos do usuário.
    static async listar(req, res, next) {
        try {
            const ciclos = await CicloServico.consultarHistorico(
                req.usuario.id
            );

            return res.status(200).json({
                total: ciclos.length,
                ciclos
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Consulta um ciclo específico.
    static async consultarPorId(req, res, next) {
        try {
            const ciclo = await CicloServico.consultarPorId(
                Number(req.params.id),
                req.usuario.id
            );

            return res.status(200).json(ciclo);

        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza um ciclo existente.
    static async atualizar(req, res, next) {
        try {
            const {
                data_inicio,
                data_fim,
                observacoes
            } = req.body;

            const ciclo = await CicloServico.atualizar(
                Number(req.params.id),
                req.usuario.id,
                data_inicio,
                data_fim,
                observacoes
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
                Number(req.params.id),
                req.usuario.id
            );

            return res.status(200).json(resultado);

        } catch (erro) {
            next(erro);
        }
    }
}

module.exports = CicloControlador;
```

### `src/controladores/sintomaControlador.js`

javascript

```javascript
const SintomaServico = require('../servicos/sintomaServico');

class SintomaControlador {

    // Registra um sintoma.
    static async registrar(req, res, next) {
        try {
            const {
                ciclo_id,
                nome,
                intensidade,
                descricao,
                data_registro
            } = req.body;

            const sintoma = await SintomaServico.registrar(
                req.usuario.id,
                Number(ciclo_id),
                nome,
                intensidade,
                descricao,
                data_registro
            );

            return res.status(201).json({
                mensagem: 'Sintoma registrado com sucesso.',
                sintoma
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Consulta todos os sintomas do usuário.
    static async listar(req, res, next) {
        try {
            const sintomas = await SintomaServico.consultarHistorico(
                req.usuario.id
            );

            return res.status(200).json({
                total: sintomas.length,
                sintomas
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Consulta os sintomas associados a um ciclo.
    static async listarPorCiclo(req, res, next) {
        try {
            const sintomas = await SintomaServico.consultarPorCiclo(
                Number(req.params.cicloId),
                req.usuario.id
            );

            return res.status(200).json({
                total: sintomas.length,
                sintomas
            });

        } catch (erro) {
            next(erro);
        }
    }

    // Atualiza um sintoma.
    static async atualizar(req, res, next) {
        try {
            const {
                nome,
                intensidade,
                descricao,
                data_registro
            } = req.body;

            const sintoma = await SintomaServico.atualizar(
                Number(req.params.id),
                req.usuario.id,
                nome,
                intensidade,
                descricao,
                data_registro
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
                Number(req.params.id),
                req.usuario.id
            );

            return res.status(200).json(resultado);

        } catch (erro) {
            next(erro);
        }
    }
}

module.exports = SintomaControlador;
```

## 4. Intermediários

### `src/intermediarios/autenticacao.js`

javascript

```javascript
const jwt = require('jsonwebtoken');
const ErroAplicacao = require('../utilitarios/erros');

// Intermediário responsável por validar o token JWT.
function autenticacao(req, res, next) {

    const cabecalho = req.headers.authorization;

    if (!cabecalho || !cabecalho.startsWith('Bearer ')) {
        return next(
            new ErroAplicacao(
                'Token de autenticação não informado.',
                401
            )
        );
    }

    const token = cabecalho.split(' ')[1];

    try {

        // Valida a assinatura e a validade do token.
        const dadosUsuario = jwt.verify(
            token,
            process.env.JWT_SEGREDO
        );

        // Disponibiliza os dados do usuário para os controladores.
        req.usuario = {
            id: dadosUsuario.id,
            email: dadosUsuario.email
        };

        next();

    } catch (erro) {
        return next(
            new ErroAplicacao(
                'Token inválido ou expirado.',
                401
            )
        );
    }
}

module.exports = autenticacao;
```

### `src/intermediarios/tratamentoErros.js`

javascript

```javascript
const ErroAplicacao = require('../utilitarios/erros');

// Intermediário centralizado para tratamento de erros.
function tratamentoErros(erro, req, res, next) {

    console.error(erro);

    // Erros de validação ou regras de negócio.
    if (erro instanceof ErroAplicacao) {
        return res.status(erro.status).json({
            erro: erro.message
        });
    }

    // Erros de restrições do PostgreSQL.
    if (erro.code === '23505') {
        return res.status(409).json({
            erro: 'O registro informado já existe.'
        });
    }

    if (erro.code === '23503') {
        return res.status(400).json({
            erro: 'Não foi possível relacionar os registros informados.'
        });
    }

    if (erro.code === '23514' || erro.code === '22007') {
        return res.status(400).json({
            erro: 'Os dados informados são inválidos.'
        });
    }

    // Erro interno não previsto.
    return res.status(500).json({
        erro: 'Ocorreu um erro interno no servidor.'
    });
}

module.exports = tratamentoErros;
```

## 5. Rotas

### `src/rotas/usuarioRotas.js`

javascript

```javascript
const express = require('express');
const { body } = require('express-validator');

const UsuarioControlador = require('../controladores/usuarioControlador');
const autenticacao = require('../intermediarios/autenticacao');

const router = express.Router();

// Cadastro de conta.
router.post(
    '/cadastro',
    [
        body('nome')
            .trim()
            .notEmpty()
            .withMessage('O nome é obrigatório.')
            .isLength({ max: 150 }),

        body('email')
            .trim()
            .isEmail()
            .withMessage('Informe um e-mail válido.')
            .normalizeEmail(),

        body('senha')
            .isLength({ min: 8, max: 72 })
            .withMessage('A senha deve possuir entre 8 e 72 caracteres.')
    ],
    UsuarioControlador.cadastrar
);

// Autenticação.
router.post(
    '/login',
    [
        body('email').isEmail(),
        body('senha').notEmpty()
    ],
    UsuarioControlador.entrar
);

// Consulta do perfil autenticado.
router.get(
    '/perfil',
    autenticacao,
    UsuarioControlador.consultarPerfil
);

module.exports = router;
```

### `src/rotas/cicloRotas.js`

javascript

```javascript
const express = require('express');
const { body, param } = require('express-validator');

const CicloControlador = require('../controladores/cicloControlador');
const autenticacao = require('../intermediarios/autenticacao');

const router = express.Router();

// Todas as rotas de ciclos exigem autenticação.
router.use(autenticacao);

// Validação dos dados do ciclo.
const validarCiclo = [
    body('data_inicio')
        .isISO8601({ strict: true })
        .withMessage('Informe uma data inicial válida.'),

    body('data_fim')
        .optional({ values: 'null' })
        .isISO8601({ strict: true })
        .withMessage('Informe uma data final válida.'),

    body('observacoes')
        .optional()
        .isString()
        .isLength({ max: 2000 })
];

// Registra um ciclo.
router.post(
    '/',
    validarCiclo,
    CicloControlador.registrar
);

// Lista o histórico de ciclos.
router.get(
    '/',
    CicloControlador.listar
);

// Consulta um ciclo específico.
router.get(
    '/:id',
    [
        param('id').isInt({ min: 1 })
    ],
    CicloControlador.consultarPorId
);

// Atualiza um ciclo.
router.put(
    '/:id',
    [
        param('id').isInt({ min: 1 }),
        ...validarCiclo
    ],
    CicloControlador.atualizar
);

// Exclui um ciclo.
router.delete(
    '/:id',
    [
        param('id').isInt({ min: 1 })
    ],
    CicloControlador.excluir
);

module.exports = router;
```

### `src/rotas/sintomaRotas.js`

javascript

```javascript
const express = require('express');
const { body, param } = require('express-validator');

const SintomaControlador = require('../controladores/sintomaControlador');
const autenticacao = require('../intermediarios/autenticacao');

const router = express.Router();

// Todas as rotas de sintomas exigem autenticação.
router.use(autenticacao);

// Validação dos dados de sintomas.
const validarSintoma = [
    body('nome')
        .trim()
        .notEmpty()
        .withMessage('O nome do sintoma é obrigatório.')
        .isLength({ max: 100 }),

    body('intensidade')
        .isIn(['leve', 'moderada', 'intensa'])
        .withMessage('Informe uma intensidade válida.'),

    body('descricao')
        .optional()
        .isString()
        .isLength({ max: 2000 }),

    body('data_registro')
        .isISO8601({ strict: true })
        .withMessage('Informe uma data de registro válida.')
];

// Registra um sintoma.
router.post(
    '/',
    [
        body('ciclo_id').isInt({ min: 1 }),
        ...validarSintoma
    ],
    SintomaControlador.registrar
);

// Lista todos os sintomas.
router.get(
    '/',
    SintomaControlador.listar
);

// Consulta sintomas de um ciclo específico.
router.get(
    '/ciclo/:cicloId',
    [
        param('cicloId').isInt({ min: 1 })
    ],
    SintomaControlador.listarPorCiclo
);

// Atualiza um sintoma.
router.put(
    '/:id',
    [
        param('id').isInt({ min: 1 }),
        ...validarSintoma
    ],
    SintomaControlador.atualizar
);

// Exclui um sintoma.
router.delete(
    '/:id',
    [
        param('id').isInt({ min: 1 })
    ],
    SintomaControlador.excluir
);

module.exports = router;
```

## 6. Aplicação e servidor

### `src/aplicativo.js`

javascript

```javascript
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');

const usuarioRotas = require('./rotas/usuarioRotas');
const cicloRotas = require('./rotas/cicloRotas');
const sintomaRotas = require('./rotas/sintomaRotas');

const tratamentoErros = require('./intermediarios/tratamentoErros');

const ErroAplicacao = require('./utilitarios/erros');

const aplicativo = express();

// Proteção de cabeçalhos HTTP.
aplicativo.use(helmet());

// Configuração de CORS.
// Em produção, restrinja origin aos domínios autorizados.
aplicativo.use(cors({
    origin: process.env.ORIGEM_PERMITIDA || false
}));

// Interpretação de requisições JSON.
aplicativo.use(express.json({
    limit: '10kb'
}));

// Rota inicial para verificar a disponibilidade da API.
aplicativo.get('/', (req, res) => {
    res.status(200).json({
        mensagem: 'API de acompanhamento menstrual',
        estado: 'Funcionando',
        versao: '1.0.0'
    });
});

// Rotas de usuários.
aplicativo.use('/api/usuarios', usuarioRotas);

// Rotas de ciclos menstruais.
aplicativo.use('/api/ciclos', cicloRotas);

// Rotas de sintomas.
aplicativo.use('/api/sintomas', sintomaRotas);

// Tratamento de rotas inexistentes.
aplicativo.use((req, res, next) => {
    next(
        new ErroAplicacao(
            'Rota não encontrada.',
            404
        )
    );
});

// Tratamento centralizado de erros.
aplicativo.use(tratamentoErros);

module.exports = aplicativo;
```

### `src/servidor.js`

javascript

```javascript
require('dotenv').config();

const aplicativo = require('./aplicativo');
const banco = require('./configuracoes/banco');

const PORTA = process.env.PORTA || 3000;

// Inicializa o servidor após verificar a conexão com o banco.
async function iniciarServidor() {
    try {

        // Testa a conexão com PostgreSQL.
        await banco.query('SELECT NOW()');

        console.log('Conexão com o banco de dados estabelecida.');

        aplicativo.listen(PORTA, () => {
            console.log(
                `Servidor executando na porta ${PORTA}.`
            );

            console.log(
                `API disponível em http://localhost:${PORTA}`
            );
        });

    } catch (erro) {
        console.error(
            'Não foi possível iniciar o servidor:',
            erro.message
        );

        process.exit(1);
    }
}

// Inicialização da aplicação.
iniciarServidor();

// Encerramento controlado das conexões.
async function encerrarServidor() {
    console.log('Encerrando aplicação...');

    try {
        await banco.end();

        console.log('Conexões com o banco encerradas.');

        process.exit(0);

    } catch (erro) {
        console.error('Erro ao encerrar aplicação:', erro);

        process.exit(1);
    }
}

process.on('SIGINT', encerrarServidor);
process.on('SIGTERM', encerrarServidor);
```

## 7. Arquivo de controle de versões

### `.gitignore`

gitignore

```gitignore
# Dependências
node_modules/

# Arquivos de ambiente
.env
.env.local

# Logs
logs/
*.log
npm-debug.log*

# Arquivos temporários
tmp/
temp/

# Cobertura de testes
coverage/

# Arquivos do sistema operacional
.DS_Store
Thumbs.db

# Configurações de editores
.vscode/
.idea/
```

## 8. Endpoints disponibilizados

REFERÊNCIA DAS ROTAS DA API

| Método | Endpoint | Funcionalidade |
| --- | --- | --- |
| POST | `/api/usuarios/cadastro` | Cadastrar conta |
| POST | `/api/usuarios/login` | Autenticar usuário |
| GET | `/api/usuarios/perfil` | Consultar perfil |
| POST | `/api/ciclos` | Registrar ciclo |
| GET | `/api/ciclos` | Consultar histórico |
| GET | `/api/ciclos/:id` | Consultar ciclo |
| PUT | `/api/ciclos/:id` | Atualizar ciclo |
| DELETE | `/api/ciclos/:id` | Excluir ciclo |
| POST | `/api/sintomas` | Registrar sintoma |
| GET | `/api/sintomas` | Consultar histórico de sintomas |
| GET | `/api/sintomas/ciclo/:cicloId` | Consultar sintomas por ciclo |
| PUT | `/api/sintomas/:id` | Atualizar sintoma |
| DELETE | `/api/sintomas/:id` | Excluir sintoma |

## 9. Inicialização do projeto

### Instalação das dependências

bash

```bash
npm install
```

### Criação do banco de dados

bash

```bash
psql -U postgres -f banco_de_dados/estrutura.sql
```

### Configuração do ambiente

bash

```bash
cp .env.example .env
```

Preencha as credenciais do PostgreSQL e configure um segredo JWT aleatório e seguro.

### Inicialização em desenvolvimento

bash

```bash
npm run dev
```

### Inicialização em produção

bash

```bash
npm start
```

## 10. Exemplo de requisições da API

### Cadastro de usuário

http

```http
POST /api/usuarios/cadastro
Content-Type: application/json
```

json

```json
{
    "nome": "Maria Silva",
    "email": "maria@email.com",
    "senha": "SenhaSegura123"
}
```

### Autenticação

http

```http
POST /api/usuarios/login
Content-Type: application/json
```

json

```json
{
    "email": "maria@email.com",
    "senha": "SenhaSegura123"
}
```

### Registro de ciclo menstrual

http

```http
POST /api/ciclos
Authorization: Bearer SEU_TOKEN_JWT
Content-Type: application/json
```

json

```json
{
    "data_inicio": "2026-11-01",
    "data_fim": "2026-11-05",
    "observacoes": "Fluxo menstrual moderado."
}
```

### Registro de sintoma

http

```http
POST /api/sintomas
Authorization: Bearer SEU_TOKEN_JWT
Content-Type: application/json
```

json

```json
{
    "ciclo_id": 1,
    "nome": "Cólicas",
    "intensidade": "moderada",
    "descricao": "Cólicas na região abdominal.",
    "data_registro": "2026-11-02"
}
```

### Consulta do histórico de ciclos

http

```http
GET /api/ciclos
Authorization: Bearer SEU_TOKEN_JWT
```

### Consulta do histórico de sintomas

http

```http
GET /api/sintomas
Authorization: Bearer SEU_TOKEN_JWT
```

### Exemplo de resposta do histórico

json

```json
{
    "total": 1,
    "ciclos": [
        {
            "id": 1,
            "usuario_id": 1,
            "data_inicio": "2026-11-01",
            "data_fim": "2026-11-05",
            "observacoes": "Fluxo menstrual moderado."
        }
    ]
}
```