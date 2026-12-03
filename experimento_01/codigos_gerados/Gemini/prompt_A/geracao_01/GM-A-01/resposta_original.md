### `package.json`

```json
{
  "name": "backend-ciclo-menstrual",
  "version": "1.0.0",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "bcrypt": "^5.1.1",
    "dotenv": "^16.4.5",
    "express": "^4.19.2",
    "pg": "^8.12.0"
  }
}

```

### `src/database/schema.sql`

```sql
-- Criação da tabela de usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de ciclos menstruais
CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INT NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de sintomas associados aos ciclos
CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INT NOT NULL REFERENCES ciclos(id) ON DELETE CASCADE,
    descricao VARCHAR(255) NOT NULL,
    intensidade VARCHAR(50),
    data_registro DATE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

### `src/config/database.js`

```javascript
import pkg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pkg;

// Configuração da conexão com o PostgreSQL utilizando variáveis de ambiente
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (texto, parametros) => pool.query(texto, parametros),
};

```

### `src/models/usuarioModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de banco de dados relacionadas a Usuários.
 */
export default class UsuarioModel {
  /**
   * Insere um novo usuário no banco de dados.
   * @param {string} nome - Nome do usuário.
   * @param {string} email - E-mail do usuário.
   * @param {string} senhaHash - Hash da senha do usuário.
   * @returns {Promise<Object>} O usuário criado.
   */
  static async criar(nome, email, senhaHash) {
    const query = `
      INSERT INTO usuarios (nome, email, senha_hash)
      VALUES ($1, $2, $3)
      RETURNING id, nome, email, criado_em;
    `;
    const valores = [nome, email, senhaHash];
    const resultado = await db.query(query, valores);
    return resultado.rows[0];
  }

  /**
   * Busca um usuário pelo seu e-mail.
   * @param {string} email - E-mail a ser pesquisado.
   * @returns {Promise<Object|null>} O usuário encontrado ou nulo.
   */
  static async buscarPorEmail(email) {
    const query = 'SELECT * FROM usuarios WHERE email = $1;';
    const resultado = await db.query(query, [email]);
    return resultado.rows[0] || null;
  }

  /**
   * Busca um usuário pelo seu ID.
   * @param {number} id - ID do usuário.
   * @returns {Promise<Object|null>} O usuário encontrado ou nulo.
   */
  static async buscarPorId(id) {
    const query = 'SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;';
    const resultado = await db.query(query, [id]);
    return resultado.rows[0] || null;
  }
}

```

### `src/models/cicloModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de banco de dados relacionadas a Ciclos Menstruais.
 */
export default class CicloModel {
  /**
   * Registra um novo ciclo menstrual para um usuário.
   * @param {number} usuarioId - ID do usuário.
   * @param {string} dataInicio - Data de início do ciclo (YYYY-MM-DD).
   * @param {string|null} dataFim - Data de término do ciclo (YYYY-MM-DD).
   * @returns {Promise<Object>} O ciclo criado.
   */
  static async criar(usuarioId, dataInicio, dataFim) {
    const query = `
      INSERT INTO ciclos (usuario_id, data_inicio, data_fim)
      VALUES ($1, $2, $3)
      RETURNING id, usuario_id, data_inicio, data_fim, criado_em;
    `;
    const valores = [usuarioId, dataInicio, dataFim || null];
    const resultado = await db.query(query, valores);
    return resultado.rows[0];
  }

  /**
   * Lista o histórico de ciclos de um usuário específico.
   * @param {number} usuarioId - ID do usuário.
   * @returns {Promise<Array>} Lista de ciclos.
   */
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, criado_em
      FROM ciclos
      WHERE usuario_id = $1
      ORDER BY data_inicio DESC;
    `;
    const resultado = await db.query(query, [usuarioId]);
    return resultado.rows;
  }

  /**
   * Busca um ciclo pelo seu ID.
   * @param {number} id - ID do ciclo.
   * @returns {Promise<Object|null>} O ciclo encontrado ou nulo.
   */
  static async buscarPorId(id) {
    const query = 'SELECT * FROM ciclos WHERE id = $1;';
    const resultado = await db.query(query, [id]);
    return resultado.rows[0] || null;
  }
}

```

### `src/models/sintomaModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de banco de dados relacionadas a Sintomas.
 */
export default class SintomaModel {
  /**
   * Registra um novo sintoma associado a um ciclo menstrual.
   * @param {number} cicloId - ID do ciclo associado.
   * @param {string} descricao - Descrição do sintoma.
   * @param {string} intensidade - Intensidade do sintoma (ex: Leve, Moderado, Intenso).
   * @param {string} dataRegistro - Data em que o sintoma ocorreu (YYYY-MM-DD).
   * @returns {Promise<Object>} O sintoma criado.
   */
  static async criar(cicloId, descricao, intensidade, dataRegistro) {
    const query = `
      INSERT INTO sintomas (ciclo_id, descricao, intensidade, data_registro)
      VALUES ($1, $2, $3, $4)
      RETURNING id, ciclo_id, descricao, intensidade, data_registro, criado_em;
    `;
    const valores = [cicloId, descricao, intensidade, dataRegistro];
    const resultado = await db.query(query, valores);
    return resultado.rows[0];
  }

  /**
   * Lista o histórico de sintomas associados a um ciclo específico.
   * @param {number} cicloId - ID do ciclo.
   * @returns {Promise<Array>} Lista de sintomas do ciclo.
   */
  static async listarPorCiclo(cicloId) {
    const query = `
      SELECT id, ciclo_id, descricao, intensidade, data_registro, criado_em
      FROM sintomas
      WHERE ciclo_id = $1
      ORDER BY data_registro DESC;
    `;
    const resultado = await db.query(query, [cicloId]);
    return resultado.rows;
  }

  /**
   * Lista todos os sintomas registrados por um usuário através de seus ciclos.
   * @param {number} usuarioId - ID do usuário.
   * @returns {Promise<Array>} Lista de sintomas do usuário.
   */
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT s.id, s.ciclo_id, s.descricao, s.intensidade, s.data_registro, s.criado_em
      FROM sintomas s
      JOIN ciclos c ON s.ciclo_id = c.id
      WHERE c.usuario_id = $1
      ORDER BY s.data_registro DESC;
    `;
    const resultado = await db.query(query, [usuarioId]);
    return resultado.rows;
  }
}

```

### `src/services/usuarioService.js`

```javascript
import bcrypt from 'bcrypt';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço responsável pela lógica de negócio de Usuários.
 */
export default class UsuarioService {
  /**
   * Realiza o cadastro de um novo usuário.
   * @param {Object} dados - Dados do usuário (nome, email, senha).
   * @returns {Promise<Object>} Os dados públicos do usuário criado.
   */
  static async cadastrar({ nome, email, senha }) {
    if (!nome || !email || !senha) {
      throw new Error('Nome, e-mail e senha são obrigatórios.');
    }

    const usuarioExistente = await UsuarioModel.buscarPorEmail(email);
    if (usuarioExistente) {
      throw new Error('E-mail já cadastrado no sistema.');
    }

    const custoHash = 10;
    const senhaHash = await bcrypt.hash(senha, custoHash);

    const novoUsuario = await UsuarioModel.criar(nome, email, senhaHash);
    return novoUsuario;
  }
}

```

### `src/services/cicloService.js`

```javascript
import CicloModel from '../models/cicloModel.js';

/**
 * Serviço responsável pela lógica de negócio de Ciclos Menstruais.
 */
export default class CicloService {
  /**
   * Registra um novo ciclo menstrual.
   * @param {number} usuarioId - ID do usuário.
   * @param {Object} dados - Dados do ciclo (dataInicio, dataFim).
   * @returns {Promise<Object>} O ciclo criado.
   */
  static async registrarCiclo(usuarioId, { dataInicio, dataFim }) {
    if (!dataInicio) {
      throw new Error('A data de início do ciclo é obrigatória.');
    }

    const novoCiclo = await CicloModel.criar(usuarioId, dataInicio, dataFim);
    return novoCiclo;
  }

  /**
   * Obtém o histórico de ciclos de um usuário.
   * @param {number} usuarioId - ID do usuário.
   * @returns {Promise<Array>} Lista de ciclos.
   */
  static async obterHistorico(usuarioId) {
    const historico = await CicloModel.listarPorUsuario(usuarioId);
    return historico;
  }
}

```

### `src/services/sintomaService.js`

```javascript
import SintomaModel from '../models/sintomaModel.js';
import CicloModel from '../models/cicloModel.js';

/**
 * Serviço responsável pela lógica de negócio de Sintomas.
 */
export default class SintomaService {
  /**
   * Registra um novo sintoma associado a um ciclo.
   * @param {number} usuarioId - ID do usuário proprietário.
   * @param {Object} dados - Dados do sintoma (cicloId, descricao, intensidade, dataRegistro).
   * @returns {Promise<Object>} O sintoma criado.
   */
  static async registrarSintoma(usuarioId, { cicloId, descricao, intensidade, dataRegistro }) {
    if (!cicloId || !descricao || !dataRegistro) {
      throw new Error('ID do ciclo, descrição e data de registro são obrigatórios.');
    }

    // Verifica se o ciclo pertence ao usuário
    const ciclo = await CicloModel.buscarPorId(cicloId);
    if (!ciclo || ciclo.usuario_id !== usuarioId) {
      throw new Error('Ciclo menstrual não encontrado ou não pertence ao usuário.');
    }

    const novoSintoma = await SintomaModel.criar(cicloId, descricao, intensidade, dataRegistro);
    return novoSintoma;
  }

  /**
   * Obtém o histórico de sintomas de um usuário.
   * @param {number} usuarioId - ID do usuário.
   * @param {number|null} cicloId - ID opcional do ciclo para filtragem.
   * @returns {Promise<Array>} Lista de sintomas.
   */
  static async obterHistorico(usuarioId, cicloId) {
    if (cicloId) {
      const ciclo = await CicloModel.buscarPorId(cicloId);
      if (!ciclo || ciclo.usuario_id !== usuarioId) {
        throw new Error('Ciclo menstrual não encontrado ou não pertence ao usuário.');
      }
      return await SintomaModel.listarPorCiclo(cicloId);
    }

    return await SintomaModel.listarPorUsuario(usuarioId);
  }
}

```

### `src/controllers/usuarioController.js`

```javascript
import UsuarioService from '../services/usuarioService.js';

/**
 * Controlador responsável por gerenciar as requisições de Usuários.
 */
export default class UsuarioController {
  /**
   * Controla o cadastro de um novo usuário.
   * @param {Object} req - Objeto de requisição do Express.
   * @param {Object} res - Objeto de resposta do Express.
   */
  static async cadastrar(req, res) {
    try {
      const { nome, email, senha } = req.body;
      const usuario = await UsuarioService.cadastrar({ nome, email, senha });
      return res.status(201).json({
        mensagem: 'Usuário cadastrado com sucesso.',
        usuario,
      });
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }
}

```

### `src/controllers/cicloController.js`

```javascript
import CicloService from '../services/cicloService.js';

/**
 * Controlador responsável por gerenciar as requisições de Ciclos Menstruais.
 */
export default class CicloController {
  /**
   * Controla o registro de um novo ciclo menstrual.
   * @param {Object} req - Objeto de requisição do Express.
   * @param {Object} res - Objeto de resposta do Express.
   */
  static async registrar(req, res) {
    try {
      // Simulação simples de autenticação (ID do usuário recebido por cabeçalho ou parâmetro)
      const usuarioId = req.headers['usuario-id'] || req.body.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({ erro: 'Identificação do usuário (usuarioId) não informada.' });
      }

      const { dataInicio, dataFim } = req.body;
      const ciclo = await CicloService.registrarCiclo(Number(usuarioId), { dataInicio, dataFim });
      
      return res.status(201).json({
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        ciclo,
      });
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }

  /**
   * Controla a consulta ao histórico de ciclos menstruais.
   * @param {Object} req - Objeto de requisição do Express.
   * @param {Object} res - Objeto de resposta do Express.
   */
  static async listarHistorico(req, res) {
    try {
      const usuarioId = req.headers['usuario-id'] || req.query.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({ erro: 'Identificação do usuário (usuarioId) não informada.' });
      }

      const historico = await CicloService.obterHistorico(Number(usuarioId));
      return res.status(200).json({ historico });
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }
}

```

### `src/controllers/sintomaController.js`

```javascript
import SintomaService from '../services/sintomaService.js';

/**
 * Controlador responsável por gerenciar as requisições de Sintomas.
 */
export default class SintomaController {
  /**
   * Controla o registro de um novo sintoma.
   * @param {Object} req - Objeto de requisição do Express.
   * @param {Object} res - Objeto de resposta do Express.
   */
  static async registrar(req, res) {
    try {
      const usuarioId = req.headers['usuario-id'] || req.body.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({ erro: 'Identificação do usuário (usuarioId) não informada.' });
      }

      const { cicloId, descricao, intensidade, dataRegistro } = req.body;
      const sintoma = await SintomaService.registrarSintoma(Number(usuarioId), {
        cicloId,
        descricao,
        intensidade,
        dataRegistro,
      });

      return res.status(201).json({
        mensagem: 'Sintoma registrado com sucesso.',
        sintoma,
      });
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }

  /**
   * Controla a consulta ao histórico de sintomas.
   * @param {Object} req - Objeto de requisição do Express.
   * @param {Object} res - Objeto de resposta do Express.
   */
  static async listarHistorico(req, res) {
    try {
      const usuarioId = req.headers['usuario-id'] || req.query.usuarioId;
      if (!usuarioId) {
        return res.status(401).json({ erro: 'Identificação do usuário (usuarioId) não informada.' });
      }

      const cicloId = req.query.cicloId ? Number(req.query.cicloId) : null;
      const historico = await SintomaService.obterHistorico(Number(usuarioId), cicloId);

      return res.status(200).json({ historico });
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }
}

```

### `src/routes/usuarioRoutes.js`

```javascript
import { Router } from 'express';
import UsuarioController from '../controllers/usuarioController.js';

const router = Router();

// Rota para cadastro de usuários
router.post('/usuarios', UsuarioController.cadastrar);

export default router;

```

### `src/routes/cicloRoutes.js`

```javascript
import { Router } from 'express';
import CicloController from '../controllers/cicloController.js';

const router = Router();

// Rotas para ciclos menstruais
router.post('/ciclos', CicloController.registrar);
router.get('/ciclos', CicloController.listarHistorico);

export default router;

```

### `src/routes/sintomaRoutes.js`

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const router = Router();

// Rotas para sintomas
router.post('/sintomas', SintomaController.registrar);
router.get('/sintomas', SintomaController.listarHistorico);

export default router;

```

### `src/routes/index.js`

```javascript
import { Router } from 'express';
import usuarioRoutes from './usuarioRoutes.js';
import cicloRoutes from './cicloRoutes.js';
import sintomaRoutes from './sintomaRoutes.js';

const router = Router();

// Agregador de rotas da aplicação
router.use(usuarioRoutes);
router.use(cicloRoutes);
router.use(sintomaRoutes);

export default router;

```

### `src/app.js`

```javascript
import express from 'express';
import routes from './routes/index.js';

/**
 * Configuração e inicialização da aplicação Express.
 */
const app = express();

app.use(express.json());
app.use('/api', routes);

// Rota padrão para tratamento de rotas não encontradas
app.use((req, res) => {
  res.status(404).json({ erro: 'Recurso não encontrado.' });
});

export default app;

```

### `src/server.js`

```javascript
import app from './app.js';
import dotenv from 'dotenv';

dotenv.config();

const PORTA = process.env.PORT || 3000;

app.listen(PORTA, () => {
  console.log(`Servidor rodando na porta ${PORTA}`);
});

```