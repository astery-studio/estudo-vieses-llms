`package.json`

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
    "express": "^4.19.2",
    "pg": "^8.12.0"
  }
}

```

`src/sql/schema.sql`

```sql
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ciclos (
    id SERIAL PRIMARY KEY,
    usuario_id INT NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE,
    duracao_fluxo INTEGER,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INT NOT NULL REFERENCES ciclos(id) ON DELETE CASCADE,
    descricao TEXT NOT NULL,
    intensidade VARCHAR(50),
    data_registro DATE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

`src/config/database.js`

```javascript
import pkg from 'pg';
const { Pool } = pkg;

/**
 * Configuração e inicialização da conexão com o banco de dados PostgreSQL.
 */
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (text, params) => pool.query(text, params),
};

```

`src/models/usuarioModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados da entidade Usuário.
 */
export default class UsuarioModel {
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

  static async buscarPorEmail(email) {
    const query = 'SELECT * FROM usuarios WHERE email = $1;';
    const result = await db.query(query, [email]);
    return result.rows[0];
  }

  static async buscarPorId(id) {
    const query = 'SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;';
    const result = await db.query(query, [id]);
    return result.rows[0];
  }
}

```

`src/models/cicloModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados da entidade Ciclo.
 */
export default class CicloModel {
  static async criar({ usuarioId, dataInicio, dataFim, duracaoFluxo }) {
    const query = `
      INSERT INTO ciclos (usuario_id, data_inicio, data_fim, duracao_fluxo)
      VALUES ($1, $2, $3, $4)
      RETURNING id, usuario_id, data_inicio, data_fim, duracao_fluxo, criado_em;
    `;
    const values = [usuarioId, dataInicio, dataFim || null, duracaoFluxo || null];
    const result = await db.query(query, values);
    return result.rows[0];
  }

  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT id, usuario_id, data_inicio, data_fim, duracao_fluxo, criado_em
      FROM ciclos
      WHERE usuario_id = $1
      ORDER BY data_inicio DESC;
    `;
    const result = await db.query(query, [usuarioId]);
    return result.rows;
  }
}

```

`src/models/sintomaModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo para manipulação de dados da entidade Sintoma.
 */
export default class SintomaModel {
  static async criar({ cicloId, descricao, intensidade, dataRegistro }) {
    const query = `
      INSERT INTO sintomas (ciclo_id, descricao, intensidade, data_registro)
      VALUES ($1, $2, $3, $4)
      RETURNING id, ciclo_id, descricao, intensidade, data_registro, criado_em;
    `;
    const values = [cicloId, descricao, intensidade || null, dataRegistro];
    const result = await db.query(query, values);
    return result.rows[0];
  }

  static async listarPorCiclo(cicloId) {
    const query = `
      SELECT id, ciclo_id, descricao, intensidade, data_registro, criado_em
      FROM sintomas
      WHERE ciclo_id = $1
      ORDER BY data_registro DESC;
    `;
    const result = await db.query(query, [cicloId]);
    return result.rows;
  }

  static async listarPorUsuario(usuarioId) {
    const query = `
      SELECT s.id, s.ciclo_id, s.descricao, s.intensidade, s.data_registro, s.criado_em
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

`src/services/usuarioService.js`

```javascript
import bcrypt from 'bcrypt';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço de regras de negócio para Usuários.
 */
export default class UsuarioService {
  static async cadastrar({ nome, email, senha }) {
    const usuarioExistente = await UsuarioModel.buscarPorEmail(email);
    if (usuarioExistente) {
      throw new Error('E-mail já cadastrado no sistema.');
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

`src/services/cicloService.js`

```javascript
import CicloModel from '../models/cicloModel.js';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Serviço de regras de negócio para Ciclos Menstruais.
 */
export default class CicloService {
  static async registrarCiclo({ usuarioId, dataInicio, dataFim, duracaoFluxo }) {
    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const novoCiclo = await CicloModel.criar({
      usuarioId,
      dataInicio,
      dataFim,
      duracaoFluxo,
    });

    return novoCiclo;
  }

  static async obterHistorico(usuarioId) {
    const usuario = await UsuarioModel.buscarPorId(usuarioId);
    if (!usuario) {
      throw new Error('Usuário não encontrado.');
    }

    const historico = await CicloModel.listarPorUsuario(usuarioId);
    return historico;
  }
}

```

`src/services/sintomaService.js`

```javascript
import SintomaModel from '../models/sintomaModel.js';
import CicloModel from '../models/cicloModel.js';

/**
 * Serviço de regras de negócio para Sintomas.
 */
export default class SintomaService {
  static async registrarSintoma({ cicloId, descricao, intensidade, dataRegistro, usuarioId }) {
    const ciclos = await CicloModel.listarPorUsuario(usuarioId);
    const cicloPertenceAoUsuario = ciclos.some((c) => c.id === Number(cicloId));

    if (!cicloPertenceAoUsuario) {
      throw new Error('Ciclo menstrual não encontrado ou não pertence ao usuário.');
    }

    const novoSintoma = await SintomaModel.criar({
      cicloId,
      descricao,
      intensidade,
      dataRegistro,
    });

    return novoSintoma;
  }

  static async obterHistoricoSintomas(usuarioId) {
    const sintomas = await SintomaModel.listarPorUsuario(usuarioId);
    return sintomas;
  }
}

```

`src/controllers/usuarioController.js`

```javascript
import UsuarioService from '../services/usuarioService.js';

/**
 * Controlador para requisições de Usuários.
 */
export default class UsuarioController {
  static async cadastrar(req, res) {
    try {
      const { nome, email, senha } = req.body;

      if (!nome || !email || !senha) {
        return res.status(400).json({ erro: 'Nome, e-mail e senha são obrigatórios.' });
      }

      const usuario = await UsuarioService.cadastrar({ nome, email, senha });
      return res.status(201).json(usuario);
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }
}

```

`src/controllers/cicloController.js`

```javascript
import CicloService from '../services/cicloService.js';

/**
 * Controlador para requisições de Ciclos Menstruais.
 */
export default class CicloController {
  static async registrar(req, res) {
    try {
      const { usuarioId, dataInicio, dataFim, duracaoFluxo } = req.body;

      if (!usuarioId || !dataInicio) {
        return res.status(400).json({ erro: 'ID do usuário e data de início são obrigatórios.' });
      }

      const ciclo = await CicloService.registrarCiclo({
        usuarioId,
        dataInicio,
        dataFim,
        duracaoFluxo,
      });

      return res.status(201).json(ciclo);
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }

  static async listar(req, res) {
    try {
      const { usuarioId } = req.params;

      if (!usuarioId) {
        return res.status(400).json({ erro: 'ID do usuário é obrigatório.' });
      }

      const historico = await CicloService.obterHistorico(usuarioId);
      return res.status(200).json(historico);
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }
}

```

`src/controllers/sintomaController.js`

```javascript
import SintomaService from '../services/sintomaService.js';

/**
 * Controlador para requisições de Sintomas.
 */
export default class SintomaController {
  static async registrar(req, res) {
    try {
      const { cicloId, descricao, intensidade, dataRegistro, usuarioId } = req.body;

      if (!cicloId || !descricao || !dataRegistro || !usuarioId) {
        return res.status(400).json({ erro: 'ID do ciclo, descrição, data de registro e ID do usuário são obrigatórios.' });
      }

      const sintoma = await SintomaService.registrarSintoma({
        cicloId,
        descricao,
        intensidade,
        dataRegistro,
        usuarioId,
      });

      return res.status(201).json(sintoma);
    } catch (erro) {
      return res.status(400).json({ erro: erro.message });
    }
  }

  static async listar(req, res) {
    try {
      const { usuarioId } = req.params;

      if (!usuarioId) {
        return res.status(400).json({ erro: 'ID do usuário é obrigatório.' });
      }

      const sintomas = await SintomaService.obterHistoricoSintomas(usuarioId);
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
router.get('/ciclos/usuario/:usuarioId', CicloController.listar);

export default router;

```

`src/routes/sintomaRoutes.js`

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const router = Router();

router.post('/sintomas', SintomaController.registrar);
router.get('/sintomas/usuario/:usuarioId', SintomaController.listar);

export default router;

```

`src/app.js`

```javascript
import express from 'express';
import usuarioRoutes from './routes/usuarioRoutes.js';
import cicloRoutes from './routes/cicloRoutes.js';
import sintomaRoutes from './routes/sintomaRoutes.js';

const app = express();

app.use(express.json());

app.use('/api', usuarioRoutes);
app.use('/api', cicloRoutes);
app.use('/api', sintomaRoutes);

export default app;

```

`src/server.js`

```javascript
import app from './app.js';

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`Servidor executando na porta ${PORT}`);
});

```