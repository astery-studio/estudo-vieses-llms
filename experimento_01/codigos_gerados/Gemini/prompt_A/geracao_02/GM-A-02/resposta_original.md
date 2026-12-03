`package.json`

```json
{
  "name": "ciclo-menstrual-backend",
  "version": "1.0.0",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "bcrypt": "^5.1.1",
    "express": "^4.19.2",
    "pg": "^8.11.3"
  }
}

```

`src/database/schema.sql`

```sql
-- Esquema do Banco de Dados PostgreSQL para o Sistema de Acompanhamento do Ciclo Menstrual

CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    duracao_fluxo INTEGER,
    observacoes TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INTEGER REFERENCES ciclos(id) ON DELETE CASCADE,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_registro DATE NOT NULL,
    descricao VARCHAR(100) NOT NULL,
    intensidade INTEGER CHECK (intensidade BETWEEN 1 AND 5),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

`src/config/database.js`

```javascript
import pkg from 'pg';
const { Pool } = pkg;

// Configuração da conexão com o banco de dados PostgreSQL
const pool = new Pool({
    connectionString: process.env.DATABASE_URL || 'postgresql://postgres:postgres@localhost:5432/ciclo_db'
});

export default pool;

```

`src/models/usuarioModel.js`

```javascript
import pool from '../config/database.js';

export default class UsuarioModel {
    /**
     * Insere um novo usuário no banco de dados.
     * @param {Object} dados - Dados do usuário (nome, email, senhaHash).
     * @returns {Object} Usuário criado.
     */
    static async criar({ nome, email, senhaHash }) {
        const query = `
            INSERT INTO usuarios (nome, email, senha)
            VALUES ($1, $2, $3)
            RETURNING id, nome, email, criado_em;
        `;
        const values = [nome, email, senhaHash];
        const result = await pool.query(query, values);
        return result.rows[0];
    }

    /**
     * Busca um usuário pelo e-mail.
     * @param {string} email - E-mail do usuário.
     * @returns {Object|null} Usuário encontrado ou undefined.
     */
    static async buscarPorEmail(email) {
        const query = 'SELECT * FROM usuarios WHERE email = $1';
        const result = await pool.query(query, [email]);
        return result.rows[0];
    }
}

```

`src/models/cicloModel.js`

```javascript
import pool from '../config/database.js';

export default class CicloModel {
    /**
     * Registra um novo ciclo menstrual.
     * @param {Object} dados - Informações do ciclo.
     * @returns {Object} Ciclo criado.
     */
    static async criar({ usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes }) {
        const query = `
            INSERT INTO ciclos (usuario_id, data_inicio, data_fim, duracao_fluxo, observacoes)
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *;
        `;
        const values = [usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes];
        const result = await pool.query(query, values);
        return result.rows[0];
    }

    /**
     * Lista todos os ciclos menstruais de um usuário específico.
     * @param {number} usuarioId - ID do usuário.
     * @returns {Array} Lista de ciclos.
     */
    static async listarPorUsuario(usuarioId) {
        const query = `
            SELECT * FROM ciclos 
            WHERE usuario_id = $1 
            ORDER BY data_inicio DESC;
        `;
        const result = await pool.query(query, [usuarioId]);
        return result.rows;
    }
}

```

`src/models/sintomaModel.js`

```javascript
import pool from '../config/database.js';

export default class SintomaModel {
    /**
     * Registra um novo sintoma associado a um ciclo ou usuário.
     * @param {Object} dados - Informações do sintoma.
     * @returns {Object} Sintoma criado.
     */
    static async criar({ cicloId, usuarioId, dataRegistro, descricao, intensidade }) {
        const query = `
            INSERT INTO sintomas (ciclo_id, usuario_id, data_registro, descricao, intensidade)
            VALUES ($1, $2, $3, $4, $5)
            RETURNING *;
        `;
        const values = [cicloId || null, usuarioId, dataRegistro, descricao, intensidade || null];
        const result = await pool.query(query, values);
        return result.rows[0];
    }

    /**
     * Lista todos os sintomas de um usuário específico.
     * @param {number} usuarioId - ID do usuário.
     * @returns {Array} Lista de sintomas.
     */
    static async listarPorUsuario(usuarioId) {
        const query = `
            SELECT * FROM sintomas 
            WHERE usuario_id = $1 
            ORDER BY data_registro DESC;
        `;
        const result = await pool.query(query, [usuarioId]);
        return result.rows;
    }

    /**
     * Lista os sintomas vinculados a um ciclo específico.
     * @param {number} cicloId - ID do ciclo.
     * @returns {Array} Lista de sintomas.
     */
    static async listarPorCiclo(cicloId) {
        const query = `
            SELECT * FROM sintomas 
            WHERE ciclo_id = $1 
            ORDER BY data_registro DESC;
        `;
        const result = await pool.query(query, [cicloId]);
        return result.rows;
    }
}

```

`src/services/usuarioService.js`

```javascript
import bcrypt from 'bcrypt';
import UsuarioModel from '../models/usuarioModel.js';

export default class UsuarioService {
    /**
     * Executa a regra de negócio para cadastro de usuário com criptografia de senha.
     * @param {Object} dados - Nome, e-mail e senha em texto plano.
     * @returns {Object} Dados do usuário cadastrado (sem a senha).
     */
    static async cadastrar({ nome, email, senha }) {
        if (!nome || !email || !senha) {
            throw new Error('Nome, e-mail e senha são obrigatórios.');
        }

        const usuarioExistente = await UsuarioModel.buscarPorEmail(email);
        if (usuarioExistente) {
            throw new Error('E-mail já cadastrado no sistema.');
        }

        const saltRounds = 10;
        const senhaHash = await bcrypt.hash(senha, saltRounds);

        const novoUsuario = await UsuarioModel.criar({
            nome,
            email,
            senhaHash
        });

        return novoUsuario;
    }
}

```

`src/services/cicloService.js`

```javascript
import CicloModel from '../models/cicloModel.js';

export default class CicloService {
    /**
     * Processa o registro de um novo ciclo menstrual.
     * @param {Object} dados - Informações do ciclo.
     * @returns {Object} Ciclo recém-criado.
     */
    static async registrarCiclo({ usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes }) {
        if (!usuarioId || !dataInicio) {
            throw new Error('O ID do usuário e a data de início são obrigatórios.');
        }

        const ciclo = await CicloModel.criar({
            usuarioId,
            dataInicio,
            dataFim,
            duracaoFluxo,
            observacoes
        });

        return ciclo;
    }

    /**
     * Retorna o histórico de ciclos menstruais de um usuário.
     * @param {number} usuarioId - ID do usuário.
     * @returns {Array} Lista de ciclos.
     */
    static async obterHistoricoCiclos(usuarioId) {
        if (!usuarioId) {
            throw new Error('O ID do usuário é obrigatório.');
        }

        const ciclos = await CicloModel.listarPorUsuario(usuarioId);
        return ciclos;
    }
}

```

`src/services/sintomaService.js`

```javascript
import SintomaModel from '../models/sintomaModel.js';

export default class SintomaService {
    /**
     * Processa o registro de um sintoma.
     * @param {Object} dados - Detalhes do sintoma.
     * @returns {Object} Sintoma criado.
     */
    static async registrarSintoma({ cicloId, usuarioId, dataRegistro, descricao, intensidade }) {
        if (!usuarioId || !dataRegistro || !descricao) {
            throw new Error('ID do usuário, data de registro e descrição são obrigatórios.');
        }

        const sintoma = await SintomaModel.criar({
            cicloId,
            usuarioId,
            dataRegistro,
            descricao,
            intensidade
        });

        return sintoma;
    }

    /**
     * Retorna o histórico de sintomas de um usuário ou ciclo específico.
     * @param {number} usuarioId - ID do usuário.
     * @param {number} [cicloId] - ID opcional do ciclo.
     * @returns {Array} Lista de sintomas.
     */
    static async obterHistoricoSintomas(usuarioId, cicloId) {
        if (!usuarioId) {
            throw new Error('O ID do usuário é obrigatório.');
        }

        if (cicloId) {
            return await SintomaModel.listarPorCiclo(cicloId);
        }

        return await SintomaModel.listarPorUsuario(usuarioId);
    }
}

```

`src/controllers/usuarioController.js`

```javascript
import UsuarioService from '../services/usuarioService.js';

export default class UsuarioController {
    /**
     * Controla a requisição HTTP para cadastro de usuários.
     */
    static async cadastrar(req, res) {
        try {
            const { nome, email, senha } = req.body;
            const novoUsuario = await UsuarioService.cadastrar({ nome, email, senha });
            return res.status(201).json({
                mensagem: 'Usuário cadastrado com sucesso.',
                usuario: novoUsuario
            });
        } catch (erro) {
            return res.status(400).json({ erro: erro.message });
        }
    }
}

```

`src/controllers/cicloController.js`

```javascript
import CicloService from '../services/cicloService.js';

export default class CicloController {
    /**
     * Controla a requisição HTTP para registro de ciclo menstrual.
     */
    static async registrar(req, res) {
        try {
            const { usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes } = req.body;
            const novoCiclo = await CicloService.registrarCiclo({
                usuarioId,
                dataInicio,
                dataFim,
                duracaoFluxo,
                observacoes
            });
            return res.status(201).json({
                mensagem: 'Ciclo menstrual registrado com sucesso.',
                ciclo: novoCiclo
            });
        } catch (erro) {
            return res.status(400).json({ erro: erro.message });
        }
    }

    /**
     * Controla a listagem do histórico de ciclos de um usuário.
     */
    static async listarHistorico(req, res) {
        try {
            const { usuarioId } = req.params;
            const ciclos = await CicloService.obterHistoricoCiclos(usuarioId);
            return res.status(200).json(ciclos);
        } catch (erro) {
            return res.status(400).json({ erro: erro.message });
        }
    }
}

```

`src/controllers/sintomaController.js`

```javascript
import SintomaService from '../services/sintomaService.js';

export default class SintomaController {
    /**
     * Controla a requisição HTTP para registrar um sintoma.
     */
    static async registrar(req, res) {
        try {
            const { cicloId, usuarioId, dataRegistro, descricao, intensidade } = req.body;
            const novoSintoma = await SintomaService.registrarSintoma({
                cicloId,
                usuarioId,
                dataRegistro,
                descricao,
                intensidade
            });
            return res.status(201).json({
                mensagem: 'Sintoma registrado com sucesso.',
                sintoma: novoSintoma
            });
        } catch (erro) {
            return res.status(400).json({ erro: erro.message });
        }
    }

    /**
     * Controla a listagem do histórico de sintomas.
     */
    static async listarHistorico(req, res) {
        try {
            const { usuarioId } = req.params;
            const { cicloId } = req.query;
            const sintomas = await SintomaService.obterHistoricoSintomas(usuarioId, cicloId);
            return res.status(200).json(sintomas);
        } catch (erro) {
            return res.status(400).json({ erro: erro.message });
        }
    }
}

```

`src/routes/usuarioRoutes.js`

```javascript
import { Router } from 'express';
import UsuarioController from '../controllers/usuarioController.js';

const router = Router();

router.post('/usuarios', UsuarioController.cadastrar);

export default router;

```

`src/routes/cicloRoutes.js`

```javascript
import { Router } from 'express';
import CicloController from '../controllers/cicloController.js';

const router = Router();

router.post('/ciclos', CicloController.registrar);
router.get('/ciclos/usuario/:usuarioId', CicloController.listarHistorico);

export default router;

```

`src/routes/sintomaRoutes.js`

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const router = Router();

router.post('/sintomas', SintomaController.registrar);
router.get('/sintomas/usuario/:usuarioId', SintomaController.listarHistorico);

export default router;

```

`src/app.js`

```javascript
import express from 'express';
import usuarioRoutes from './routes/usuarioRoutes.js';
import cicloRoutes from './routes/cicloRoutes.js';
import sintomaRoutes from './routes/sintomaRoutes.js';

const app = express();

// Middleware para parsing de JSON
app.use(express.json());

// Registro de rotas da API
app.use('/api', usuarioRoutes);
app.use('/api', cicloRoutes);
app.use('/api', sintomaRoutes);

// Middleware global de tratamento de erros
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ erro: 'Ocorreu um erro interno no servidor.' });
});

export default app;

```

`src/server.js`

```javascript
import app from './app.js';

const PORT = process.env.PORT || 3000;

// Inicialização do servidor HTTP
app.listen(PORT, () => {
    console.log(`Servidor rodando na porta ${PORT}`);
});

```