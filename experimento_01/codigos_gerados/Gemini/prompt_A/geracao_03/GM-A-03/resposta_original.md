package.json

```json
{
  "name": "menstrual-cycle-backend",
  "version": "1.0.0",
  "description": "Backend para acompanhamento do ciclo menstrual",
  "main": "src/server.js",
  "type": "module",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "bcrypt": "^5.1.1",
    "dotenv": "^16.4.5",
    "express": "^4.19.2",
    "pg": "^8.11.5"
  },
  "engines": {
    "node": ">=22.0.0"
  }
}

```

src/db/schema.sql

```sql
-- Esquema do Banco de Dados para Acompanhamento do Ciclo Menstrual

CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    duracao_fluxo INTEGER,
    observacoes TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INTEGER NOT NULL REFERENCES ciclos(id) ON DELETE CASCADE,
    data_registro DATE NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    intensidade VARCHAR(50),
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

```

src/config/database.js

```javascript
import pkg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pkg;

/**
 * Pool de conexões com o banco de dados PostgreSQL.
 */
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (text, params) => pool.query(text, params),
  pool,
};

```

src/models/usuarioModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados de Usuários no banco de dados.
 */
export default class UsuarioModel {
  /**
   * Cria um novo usuário.
   * @param {Object} dados - Dados do usuário (nome, email, senhaHash)
   * @returns {Promise<Object>} Usuário criado
   */
  static async criar({ nome, email, senhaHash }) {
    const query = `
      INSERT INTO usuarios (nome, email, senha)
      VALUES ($1, $2, $3)
      RETURNING id, nome, email, criado_em;
    `;
    const values = [nome, email, senhaHash];
    const result = await db.query(query, values);
    return result.rows[0];
  }

  /**
   * Busca um usuário pelo e-mail.
   * @param {String} email - E-mail do usuário
   * @returns {Promise<Object|null>} Usuário encontrado ou null
   */
  static async buscarPorEmail(email) {
    const query = 'SELECT * FROM usuarios WHERE email = $1;';
    const result = await db.query(query, [email]);
    return result.rows[0] || null;
  }

  /**
   * Busca um usuário pelo ID.
   * @param {Number} id - ID do usuário
   * @returns {Promise<Object|null>} Usuário encontrado ou null
   */
  static async buscarPorId(id) {
    const query = 'SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;';
    const result = await db.query(query, [id]);
    return result.rows[0] || null;
  }
}

```

src/models/cicloModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados de Ciclos Menstruais no banco de dados.
 */
export default class CicloModel {
  /**
   * Registra um novo ciclo menstrual.
   * @param {Object} dados - Dados do ciclo (usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes)
   * @returns {Promise<Object>} Ciclo criado
   */
  static async criar({ usuarioId, dataInicio, dataFim, duracaoFluxo, observacoes }) {
    const query = `
      INSERT INTO ciclos (usuario_id, data_inicio, data_fim, duracao_fluxo, observacoes)
      VALUES ($1, $2, $3, $4, $5)
      RETURNING id, usuario_id, data_inicio, data_fim, duracao_fluxo, observacoes, criado_em;
    `;
    const values = [usuarioId, dataInicio, dataFim || null, duracaoFluxo || null, observacoes || null];
    const result = await db.query(query, values);
    return result.rows[0];
  }

  /**
   * Lista o histórico de ciclos de um usuário.
   * @param {Number} usuarioId - ID do usuário
   * @returns {Promise<Array>} Lista de ciclos
   */
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, duracao_fluxo, observacoes, criado_em
      FROM ciclos
      WHERE usuario_id = $1
      ORDER BY data_inicio DESC;
    `;
    const result = await db.query(query, [usuarioId]);
    return result.rows;
  }

  /**
   * Busca um ciclo específico pelo ID e usuário.
   * @param {Number} id - ID do ciclo
   * @param {Number} usuarioId - ID do usuário
   * @returns {Promise<Object|null>} Ciclo encontrado ou null
   */
  static async buscarPorIdEUsuario(id, usuarioId) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, duracao_fluxo, observacoes, criado_em
      FROM ciclos
      WHERE id = $1 AND usuario_id = $2;
    `;
    const result = await db.query(query, [id, usuarioId]);
    return result.rows[0] || null;
  }
}

```

src/models/sintomaModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados de Sintomas associados a ciclos.
 */
export default class SintomaModel {
  /**
   * Registra um novo sintoma associado a um ciclo.
   * @param {Object} dados - Dados do sintoma (cicloId, dataRegistro, descricao, intensidade)
   * @returns {Promise<Object>} Sintoma criado
   */
  static async criar({ cicloId, dataRegistro, descricao, intensidade }) {
    const query = `
      INSERT INTO sintomas (ciclo_id, data_registro, descricao, intensidade)
      VALUES ($1, $2, $3, $4)
      RETURNING id, ciclo_id, data_registro, descricao, intensidade, criado_em;
    `;
    const values = [cicloId, dataRegistro, descricao, intensidade || null];
    const result = await db.query(query, values);
    return result.rows[0];
  }

  /**
   * Lista o histórico de sintomas de um ciclo específico.
   * @param {Number} cicloId - ID do ciclo
   * @returns {Promise<Array>} Lista de sintomas do ciclo
   */
  static async listarPorCiclo(cicloId) {
    const query = `
      SELECT id, ciclo_id, data_registro, descricao, intensidade, criado_em
      FROM sintomas
      WHERE ciclo_id = $1
      ORDER BY data_registro DESC;
    `;
    const result = await db.query(query, [cicloId]);
    return result.rows;
  }

  /**
   * Lista todos os sintomas registrados por um usuário.
   * @param {Number} usuarioId - ID do usuário
   * @returns {Promise<Array>} Lista de sintomas do usuário
   */
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT s.id, s.ciclo_id, s.data_registro, s.descricao, s.intensidade, s.criado_em
      FROM sintomas s
      JOIN ciclos c ON s.ciclo_id = c.id
      WHERE c.usuario_id = $1
      ORDER BY s.data_registro DESC;
    `;
    const result = await db.query(query, [usuarioId]);
    return result.rows;
  }
}

```

src/services/usuarioService.js

```javascript
import bcrypt from 'bcrypt';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço de regras de negócio para Usuários.
 */
export default class UsuarioService {
  /**
   * Realiza o cadastro de um novo usuário.
   * @param {Object} dados - Dados do usuário (nome, email, senha)
   * @returns {Promise<Object>} Usuário cadastrado sem a senha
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

    const novoUsuario = await UsuarioModel.criar({ nome, email, senhaHash });
    return novoUsuario;
  }

  /**
   * Busca um usuário pelo ID.
   * @param {Number} id - ID do usuário
   * @returns {Promise<Object>} Dados do usuário
   */
  static async buscarPorId(id) {
    const usuario = await UsuarioModel.buscarPorId(id);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }
    return usuario;
  }
}

```

src/services/cicloService.js

```javascript
import CicloModel from '../models/cicloModel.js';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço de regras de negócio para Ciclos Menstruais.
 */
export default class CicloService {
  /**
   * Registra um novo ciclo menstrual para um usuário.
   * @param {Number} usuarioId - ID do usuário
   * @param {Object} dados - Dados do ciclo (dataInicio, dataFim, duracaoFluxo, observacoes)
   * @returns {Promise<Object>} Ciclo criado
   */
  static async registrarCiclo(usuarioId, { dataInicio, dataFim, duracaoFluxo, observacoes }) {
    if (!dataInicio) {
      throw new Error('A data de início do ciclo é obrigatória.');
    }

    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const novoCiclo = await CicloModel.criar({
      usuarioId,
      dataInicio,
      dataFim,
      duracaoFluxo,
      observacoes,
    });

    return novoCiclo;
  }

  /**
   * Consulta o histórico de ciclos de um usuário.
   * @param {Number} usuarioId - ID do usuário
   * @returns {Promise<Array>} Lista de ciclos
   */
  static async consultarHistorico(usuarioId) {
    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const ciclos = await CicloModel.listarPorUsuario(usuarioId);
    return ciclos;
  }
}

```

src/services/sintomaService.js

```javascript
import SintomaModel from '../models/sintomaModel.js';
import CicloModel from '../models/cicloModel.js';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço de regras de negócio para Sintomas.
 */
export default class SintomaService {
  /**
   * Registra um sintoma associado a um ciclo do usuário.
   * @param {Number} usuarioId - ID do usuário
   * @param {Object} dados - Dados do sintoma (cicloId, dataRegistro, descricao, intensidade)
   * @returns {Promise<Object>} Sintoma criado
   */
  static async registrarSintoma(usuarioId, { cicloId, dataRegistro, descricao, intensidade }) {
    if (!cicloId || !dataRegistro || !descricao) {
      throw new Error('Ciclo ID, data de registro e descrição são obrigatórios.');
    }

    const ciclo = await CicloModel.buscarPorIdEUsuario(cicloId, usuarioId);
    if (!ciclo) {
      throw new Error('Ciclo menstrual não encontrado ou não pertence ao usuário.');
    }

    const novoSintoma = await SintomaModel.criar({
      cicloId,
      dataRegistro,
      descricao,
      intensidade,
    });

    return novoSintoma;
  }

  /**
   * Consulta o histórico de sintomas de um usuário.
   * @param {Number} usuarioId - ID do usuário
   * @returns {Promise<Array>} Lista de sintomas
   */
  static async consultarHistoricoPorUsuario(usuarioId) {
    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const sintomas = await SintomaModel.listarPorUsuario(usuarioId);
    return sintomas;
  }

  /**
   * Consulta o histórico de sintomas de um ciclo específico.
   * @param {Number} usuarioId - ID do usuário
   * @param {Number} cicloId - ID do ciclo
   * @returns {Promise<Array>} Lista de sintomas do ciclo
   */
  static async consultarHistoricoPorCiclo(usuarioId, cicloId) {
    const ciclo = await CicloModel.buscarPorIdEUsuario(cicloId, usuarioId);
    if (!ciclo) {
      throw new Error('Ciclo menstrual não encontrado ou não pertence ao usuário.');
    }

    const sintomas = await SintomaModel.listarPorCiclo(cicloId);
    return sintomas;
  }
}

```

src/controllers/usuarioController.js

```javascript
import UsuarioService from '../services/usuarioService.js';

/**
 * Controlador para requisições relacionadas a Usuários.
 */
export default class UsuarioController {
  /**
   * Cadastra um novo usuário.
   * @param {Object} req - Requisição HTTP
   * @param {Object} res - Resposta HTTP
   */
  static async cadastrar(req, res) {
    try {
      const { nome, email, senha } = req.body;
      const novoUsuario = await UsuarioService.cadastrar({ nome, email, senha });
      return res.status(201).json({
        sucesso: true,
        mensagem: 'Usuário cadastrado com sucesso.',
        dados: novoUsuario,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }
}

```

src/controllers/cicloController.js

```javascript
import CicloService from '../services/cicloService.js';

/**
 * Controlador para requisições relacionadas a Ciclos Menstruais.
 */
export default class CicloController {
  /**
   * Registra um novo ciclo menstrual.
   * @param {Object} req - Requisição HTTP
   * @param {Object} res - Resposta HTTP
   */
  static async registrar(req, res) {
    try {
      const usuarioId = req.headers['x-usuario-id'] || req.body.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({
          sucesso: false,
          mensagem: 'Identificação do usuário não fornecida.',
        });
      }

      const { dataInicio, dataFim, duracaoFluxo, observacoes } = req.body;
      const novoCiclo = await CicloService.registrarCiclo(Number(usuarioId), {
        dataInicio,
        dataFim,
        duracaoFluxo,
        observacoes,
      });

      return res.status(201).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        dados: novoCiclo,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }

  /**
   * Consulta o histórico de ciclos de um usuário.
   * @param {Object} req - Requisição HTTP
   * @param {Object} res - Resposta HTTP
   */
  static async consultarHistorico(req, res) {
    try {
      const usuarioId = req.headers['x-usuario-id'] || req.query.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({
          sucesso: false,
          mensagem: 'Identificação do usuário não fornecida.',
        });
      }

      const ciclos = await CicloService.consultarHistorico(Number(usuarioId));
      return res.status(200).json({
        sucesso: true,
        dados: ciclos,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }
}

```

src/controllers/sintomaController.js

```javascript
import SintomaService from '../services/sintomaService.js';

/**
 * Controlador para requisições relacionadas a Sintomas.
 */
export default class SintomaController {
  /**
   * Registra um novo sintoma.
   * @param {Object} req - Requisição HTTP
   * @param {Object} res - Resposta HTTP
   */
  static async registrar(req, res) {
    try {
      const usuarioId = req.headers['x-usuario-id'] || req.body.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({
          sucesso: false,
          mensagem: 'Identificação do usuário não fornecida.',
        });
      }

      const { cicloId, dataRegistro, descricao, intensidade } = req.body;
      const novoSintoma = await SintomaService.registrarSintoma(Number(usuarioId), {
        cicloId,
        dataRegistro,
        descricao,
        intensidade,
      });

      return res.status(201).json({
        sucesso: true,
        mensagem: 'Sintoma registrado com sucesso.',
        dados: novoSintoma,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }

  /**
   * Consulta o histórico de sintomas.
   * @param {Object} req - Requisição HTTP
   * @param {Object} res - Resposta HTTP
   */
  static async consultarHistorico(req, res) {
    try {
      const usuarioId = req.headers['x-usuario-id'] || req.query.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({
          sucesso: false,
          mensagem: 'Identificação do usuário não fornecida.',
        });
      }

      const { cicloId } = req.query;
      let sintomas;

      if (cicloId) {
        sintomas = await SintomaService.consultarHistoricoPorCiclo(Number(usuarioId), Number(cicloId));
      } else {
        sintomas = await SintomaService.consultarHistoricoPorUsuario(Number(usuarioId));
      }

      return res.status(200).json({
        sucesso: true,
        dados: sintomas,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }
}

```

src/routes/usuarioRoutes.js

```javascript
import { Router } from 'express';
import UsuarioController from '../controllers/usuarioController.js';

const router = Router();

router.post('/usuarios', UsuarioController.cadastrar);

export default router;

```

src/routes/cicloRoutes.js

```javascript
import { Router } from 'express';
import CicloController from '../controllers/cicloController.js';

const router = Router();

router.post('/ciclos', CicloController.registrar);
router.get('/ciclos', CicloController.consultarHistorico);

export default router;

```

src/routes/sintomaRoutes.js

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const router = Router();

router.post('/sintomas', SintomaController.registrar);
router.get('/sintomas', SintomaController.consultarHistorico);

export default router;

```

src/app.js

```javascript
import express from 'express';
import usuarioRoutes from './routes/usuarioRoutes.js';
import cicloRoutes from './routes/cicloRoutes.js';
import sintomaRoutes from './routes/sintomaRoutes.js';

/**
 * Configuração principal da aplicação Express.
 */
const app = express();

app.use(express.json());

// Registro das rotas da API
app.use('/api', usuarioRoutes);
app.use('/api', cicloRoutes);
app.use('/api', sintomaRoutes);

// Rota de verificação de saúde do sistema
app.get('/health', (req, res) => {
  return res.status(200).json({ status: 'OK', timestamp: new Date() });
});

export default app;

```

src/server.js

```javascript
import app from './app.js';
import dotenv from 'dotenv';

dotenv.config();

const PORT = process.env.PORT || 3000;

/**
 * Inicialização do servidor HTTP.
 */
app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});

```