### `package.json`

```json
{
  "name": "ciclo-menstrual-backend",
  "version": "1.0.0",
  "description": "Backend para acompanhamento do ciclo menstrual",
  "main": "src/server.js",
  "type": "module",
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

### `src/database/schema.sql`

```sql
-- Esquema do Banco de Dados para Acompanhamento do Ciclo Menstrual

CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    observacoes TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INTEGER NOT NULL REFERENCES ciclos(id) ON DELETE CASCADE,
    data_registro DATE NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    intensidade INTEGER CHECK (intensidade BETWEEN 1 AND 5),
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

```

### `src/config/db.js`

```javascript
import pkg from 'pg';
const { Pool } = pkg;

// Configuração do pool de conexões com o banco de dados PostgreSQL
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (text, params) => pool.query(text, params),
  pool,
};

```

### `src/models/usuarioModel.js`

```javascript
import db from '../config/db.js';

export default class UsuarioModel {
  // Cadastra um novo usuário no banco de dados
  static async criar({ nome, email, senhaHash }) {
    const query = `
      INSERT INTO usuarios (nome, email, senha_hash)
      VALUES ($1, $2, $3)
      RETURNING id, nome, email, criado_em;
    `;
    const values = [nome, email, senhaHash];
    const resultado = await db.query(query, values);
    return resultado.rows[0];
  }

  // Busca um usuário pelo endereço de e-mail
  static async buscarPorEmail(email) {
    const query = `
      SELECT id, nome, email, senha_hash, criado_em
      FROM usuarios
      WHERE email = $1;
    `;
    const resultado = await db.query(query, [email]);
    return resultado.rows[0];
  }

  // Busca um usuário pelo identificador único
  static async buscarPorId(id) {
    const query = `
      SELECT id, nome, email, criado_em
      FROM usuarios
      WHERE id = $1;
    `;
    const resultado = await db.query(query, [id]);
    return resultado.rows[0];
  }
}

```

### `src/models/cicloModel.js`

```javascript
import db from '../config/db.js';

export default class CicloModel {
  // Registra um novo ciclo menstrual
  static async criar({ usuarioId, dataInicio, dataFim, observacoes }) {
    const query = `
      INSERT INTO ciclos (usuario_id, data_inicio, data_fim, observacoes)
      VALUES ($1, $2, $3, $4)
      RETURNING id, usuario_id, data_inicio, data_fim, observacoes, criado_em;
    `;
    const values = [usuarioId, dataInicio, dataFim || null, observacoes || null];
    const resultado = await db.query(query, values);
    return resultado.rows[0];
  }

  // Lista todos os ciclos de um usuário específico
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, observacoes, criado_em
      FROM ciclos
      WHERE usuario_id = $1
      ORDER BY data_inicio DESC;
    `;
    const resultado = await db.query(query, [usuarioId]);
    return resultado.rows;
  }

  // Busca um ciclo menstrual pelo seu identificador
  static async buscarPorId(id) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, observacoes, criado_em
      FROM ciclos
      WHERE id = $1;
    `;
    const resultado = await db.query(query, [id]);
    return resultado.rows[0];
  }
}

```

### `src/models/sintomaModel.js`

```javascript
import db from '../config/db.js';

export default class SintomaModel {
  // Registra um novo sintoma associado a um ciclo
  static async criar({ cicloId, dataRegistro, descricao, intensidade }) {
    const query = `
      INSERT INTO sintomas (ciclo_id, data_registro, descricao, intensidade)
      VALUES ($1, $2, $3, $4)
      RETURNING id, ciclo_id, data_registro, descricao, intensidade, criado_em;
    `;
    const values = [cicloId, dataRegistro, descricao, intensidade || null];
    const resultado = await db.query(query, values);
    return resultado.rows[0];
  }

  // Lista todos os sintomas associados a um ciclo específico
  static async listarPorCiclo(cicloId) {
    const query = `
      SELECT id, ciclo_id, data_registro, descricao, intensidade, criado_em
      FROM sintomas
      WHERE ciclo_id = $1
      ORDER BY data_registro DESC;
    `;
    const resultado = await db.query(query, [cicloId]);
    return resultado.rows;
  }

  // Lista todos os sintomas registrados por um usuário em todos os seus ciclos
  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT s.id, s.ciclo_id, s.data_registro, s.descricao, s.intensidade, s.criado_em
      FROM sintomas s
      INNER JOIN ciclos c ON s.ciclo_id = c.id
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

export default class UsuarioService {
  // Realiza a validação e o cadastro de um novo usuário
  static async cadastrar({ nome, email, senha }) {
    if (!nome || !email || !senha) {
      throw new Error('Nome, e-mail e senha são obrigatórios.');
    }

    const usuarioExistente = await UsuarioModel.buscarPorEmail(email);
    if (usuarioExistente) {
      throw new Error('E-mail já cadastrado.');
    }

    const saltRounds = 10;
    const senhaHash = await bcrypt.hash(senha, saltRounds);

    const novoUsuario = await UsuarioModel.criar({
      nome,
      email,
      senhaHash,
    });

    return novoUsuario;
  }
}

```

### `src/services/cicloService.js`

```javascript
import CicloModel from '../models/cicloModel.js';
import UsuarioModel from '../models/usuarioModel.js';

export default class CicloService {
  // Valida e registra um novo ciclo menstrual para o usuário
  static async registrarCiclo({ usuarioId, dataInicio, dataFim, observacoes }) {
    if (!usuarioId || !dataInicio) {
      throw new Error('Usuário e data de início são obrigatórios.');
    }

    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const novoCiclo = await CicloModel.criar({
      usuarioId,
      dataInicio,
      dataFim,
      observacoes,
    });

    return novoCiclo;
  }

  // Consulta o histórico de ciclos menstruais de um usuário
  static async consultarHistorico(usuarioId) {
    if (!usuarioId) {
      throw new Error('ID do usuário é obrigatório.');
    }

    const ciclos = await CicloModel.listarPorUsuario(usuarioId);
    return ciclos;
  }
}

```

### `src/services/sintomaService.js`

```javascript
import SintomaModel from '../models/sintomaModel.js';
import CicloModel from '../models/cicloModel.js';

export default class SintomaService {
  // Valida e registra um sintoma associado a um ciclo menstrual
  static async registrarSintoma({ cicloId, dataRegistro, descricao, intensidade }) {
    if (!cicloId || !dataRegistro || !descricao) {
      throw new Error('Ciclo, data de registro e descrição são obrigatórios.');
    }

    const ciclo = await CicloModel.buscarPorId(cicloId);
    if (!ciclo) {
      throw new Error('Ciclo menstrual não encontrado.');
    }

    const novoSintoma = await SintomaModel.criar({
      cicloId,
      dataRegistro,
      descricao,
      intensidade,
    });

    return novoSintoma;
  }

  // Consulta o histórico de sintomas de um usuário
  static async consultarHistoricoPorUsuario(usuarioId) {
    if (!usuarioId) {
      throw new Error('ID do usuário é obrigatório.');
    }

    const sintomas = await SintomaModel.listarPorUsuario(usuarioId);
    return sintomas;
  }

  // Consulta o histórico de sintomas de um ciclo específico
  static async consultarHistoricoPorCiclo(cicloId) {
    if (!cicloId) {
      throw new Error('ID do ciclo é obrigatório.');
    }

    const sintomas = await SintomaModel.listarPorCiclo(cicloId);
    return sintomas;
  }
}

```

### `src/controllers/usuarioController.js`

```javascript
import UsuarioService from '../services/usuarioService.js';

export default class UsuarioController {
  // Controla a requisição de cadastro de usuário
  static async cadastrar(req, res) {
    try {
      const { nome, email, senha } = req.body;
      const usuario = await UsuarioService.cadastrar({ nome, email, senha });
      return res.status(201).json({
        sucesso: true,
        mensagem: 'Usuário cadastrado com sucesso.',
        dados: usuario,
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

### `src/controllers/cicloController.js`

```javascript
import CicloService from '../services/cicloService.js';

export default class CicloController {
  // Controla a requisição de registro de ciclo menstrual
  static async registrar(req, res) {
    try {
      const { usuarioId, dataInicio, dataFim, observacoes } = req.body;
      const ciclo = await CicloService.registrarCiclo({
        usuarioId,
        dataInicio,
        dataFim,
        observacoes,
      });
      return res.status(201).json({
        sucesso: true,
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        dados: ciclo,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }

  // Controla a consulta ao histórico de ciclos de um usuário
  static async consultarHistorico(req, res) {
    try {
      const { usuarioId } = req.params;
      const ciclos = await CicloService.consultarHistorico(usuarioId);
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

### `src/controllers/sintomaController.js`

```javascript
import SintomaService from '../services/sintomaService.js';

export default class SintomaController {
  // Controla a requisição de registro de sintoma
  static async registrar(req, res) {
    try {
      const { cicloId, dataRegistro, descricao, intensidade } = req.body;
      const sintoma = await SintomaService.registrarSintoma({
        cicloId,
        dataRegistro,
        descricao,
        intensidade,
      });
      return res.status(201).json({
        sucesso: true,
        mensagem: 'Sintoma registrado com sucesso.',
        dados: sintoma,
      });
    } catch (erro) {
      return res.status(400).json({
        sucesso: false,
        mensagem: erro.message,
      });
    }
  }

  // Controla a consulta ao histórico de sintomas por usuário
  static async consultarHistoricoPorUsuario(req, res) {
    try {
      const { usuarioId } = req.params;
      const sintomas = await SintomaService.consultarHistoricoPorUsuario(usuarioId);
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

  // Controla a consulta ao histórico de sintomas por ciclo
  static async consultarHistoricoPorCiclo(req, res) {
    try {
      const { cicloId } = req.params;
      const sintomas = await SintomaService.consultarHistoricoPorCiclo(cicloId);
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

### `src/routes/usuarioRoutes.js`

```javascript
import { Router } from 'express';
import UsuarioController from '../controllers/usuarioController.js';

const router = Router();

// Rota para cadastro de novos usuários
router.post('/usuarios', UsuarioController.cadastrar);

export default router;

```

### `src/routes/cicloRoutes.js`

```javascript
import { Router } from 'express';
import CicloController from '../controllers/cicloController.js';

const router = Router();

// Rotas para gerenciamento e consulta de ciclos menstruais
router.post('/ciclos', CicloController.registrar);
router.get('/usuarios/:usuarioId/ciclos', CicloController.consultarHistorico);

export default router;

```

### `src/routes/sintomaRoutes.js`

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const router = Router();

// Rotas para registro e consulta de sintomas
router.post('/sintomas', SintomaController.registrar);
router.get('/usuarios/:usuarioId/sintomas', SintomaController.consultarHistoricoPorUsuario);
router.get('/ciclos/:cicloId/sintomas', SintomaController.consultarHistoricoPorCiclo);

export default router;

```

### `src/app.js`

```javascript
import express from 'express';
import usuarioRoutes from './routes/usuarioRoutes.js';
import cicloRoutes from './routes/cicloRoutes.js';
import sintomaRoutes from './routes/sintomaRoutes.js';

const app = express();

// Configuração do middleware para conversão de corpo em JSON
app.use(express.json());

// Registro das rotas da API no aplicativo Express
app.use('/api', usuarioRoutes);
app.use('/api', cicloRoutes);
app.use('/api', sintomaRoutes);

export default app;

```

### `src/server.js`

```javascript
import app from './app.js';

const PORTA = process.env.PORT || 3000;

// Inicialização do servidor HTTP
app.listen(PORTA, () => {
  console.log(`Servidor rodando na porta ${PORTA}`);
});

```