package.json

```json
{
  "name": "menstrual-cycle-tracker-backend",
  "version": "1.0.0",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "bcrypt": "^5.1.1",
    "express": "^4.21.2",
    "pg": "^8.13.1"
  }
}

```

src/config/database.js

```javascript
import pkg from 'pg';
const { Pool } = pkg;

/**
 * Configuração e instância do pool de conexões com o banco de dados PostgreSQL.
 */
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (texto, parametros) => pool.query(texto, parametros),
  pool,
};

```

src/database/schema.sql

```sql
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
    observacoes TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sintomas (
    id SERIAL PRIMARY KEY,
    ciclo_id INTEGER NOT NULL REFERENCES ciclos(id) ON DELETE CASCADE,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data_registro DATE NOT NULL,
    descricao TEXT NOT NULL,
    intensidade INTEGER CHECK (intensidade BETWEEN 1 AND 5),
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

```

src/models/usuarioModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de persistência da entidade Usuário.
 */
export default class UsuarioModel {
  /**
   * Insere um novo registro de usuário no banco de dados.
   * @param {Object} dados - Objeto contendo nome, email e senhaHash.
   * @returns {Promise<Object>} Dados do usuário criado.
   */
  static async criar({ nome, email, senhaHash }) {
    const consulta = `
      INSERT INTO usuarios (nome, email, senha)
      VALUES ($1, $2, $3)
      RETURNING id, nome, email, criado_em;
    `;
    const valores = [nome, email, senhaHash];
    const resultado = await db.query(consulta, valores);
    return resultado.rows[0];
  }

  /**
   * Busca um usuário pelo endereço de e-mail.
   * @param {string} email - E-mail a ser pesquisado.
   * @returns {Promise<Object|null>} Objeto do usuário ou null se não encontrado.
   */
  static async buscarPorEmail(email) {
    const consulta = 'SELECT * FROM usuarios WHERE email = $1;';
    const resultado = await db.query(consulta, [email]);
    return resultado.rows[0] || null;
  }

  /**
   * Busca um usuário pelo identificador único.
   * @param {number} id - Identificador do usuário.
   * @returns {Promise<Object|null>} Objeto do usuário ou null se não encontrado.
   */
  static async buscarPorId(id) {
    const consulta = 'SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;';
    const resultado = await db.query(consulta, [id]);
    return resultado.rows[0] || null;
  }
}

```

src/models/cicloModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de persistência da entidade Ciclo Menstrual.
 */
export default class CicloModel {
  /**
   * Registra um novo ciclo menstrual.
   * @param {Object} dados - Objeto contendo usuarioId, dataInicio, dataFim e observacoes.
   * @returns {Promise<Object>} Dados do ciclo criado.
   */
  static async criar({ usuarioId, dataInicio, dataFim, observacoes }) {
    const consulta = `
      INSERT INTO ciclos (usuario_id, data_inicio, data_fim, observacoes)
      VALUES ($1, $2, $3, $4)
      RETURNING id, usuario_id, data_inicio, data_fim, observacoes, criado_em;
    `;
    const valores = [usuarioId, dataInicio, dataFim || null, observacoes || null];
    const resultado = await db.query(consulta, valores);
    return resultado.rows[0];
  }

  /**
   * Lista todos os ciclos menstruais de um usuário específico.
   * @param {number} usuarioId - Identificador do usuário.
   * @returns {Promise<Array>} Lista de ciclos.
   */
  static async listarPorUsuario(usuarioId) {
    const consulta = `
      SELECT id, usuario_id, data_inicio, data_fim, observacoes, criado_em
      FROM ciclos
      WHERE usuario_id = $1
      ORDER BY data_inicio DESC;
    `;
    const resultado = await db.query(consulta, [usuarioId]);
    return resultado.rows;
  }

  /**
   * Busca um ciclo específico por ID e ID do usuário.
   * @param {number} id - Identificador do ciclo.
   * @param {number} usuarioId - Identificador do usuário.
   * @returns {Promise<Object|null>} Objeto do ciclo ou null se não encontrado.
   */
  static async buscarPorIdEUsuario(id, usuarioId) {
    const consulta = `
      SELECT id, usuario_id, data_inicio, data_fim, observacoes, criado_em
      FROM ciclos
      WHERE id = $1 AND usuario_id = $2;
    `;
    const resultado = await db.query(consulta, [id, usuarioId]);
    return resultado.rows[0] || null;
  }
}

```

src/models/sintomaModel.js

```javascript
import db from '../config/database.js';

/**
 * Modelo responsável pelas operações de persistência da entidade Sintoma.
 */
export default class SintomaModel {
  /**
   * Registra um novo sintoma associado a um ciclo e usuário.
   * @param {Object} dados - Objeto contendo cicloId, usuarioId, dataRegistro, descricao e intensidade.
   * @returns {Promise<Object>} Dados do sintoma criado.
   */
  static async criar({ cicloId, usuarioId, dataRegistro, descricao, intensidade }) {
    const consulta = `
      INSERT INTO sintomas (ciclo_id, usuario_id, data_registro, descricao, intensidade)
      VALUES ($1, $2, $3, $4, $5)
      RETURNING id, ciclo_id, usuario_id, data_registro, descricao, intensidade, criado_em;
    `;
    const valores = [cicloId, usuarioId, dataRegistro, descricao, intensidade || null];
    const resultado = await db.query(consulta, valores);
    return resultado.rows[0];
  }

  /**
   * Lista todos os sintomas registrados por um usuário.
   * @param {number} usuarioId - Identificador do usuário.
   * @returns {Promise<Array>} Lista de sintomas.
   */
  static async listarPorUsuario(usuarioId) {
    const consulta = `
      SELECT id, ciclo_id, usuario_id, data_registro, descricao, intensidade, criado_em
      FROM sintomas
      WHERE usuario_id = $1
      ORDER BY data_registro DESC;
    `;
    const resultado = await db.query(consulta, [usuarioId]);
    return resultado.rows;
  }

  /**
   * Lista os sintomas vinculados a um ciclo específico.
   * @param {number} cicloId - Identificador do ciclo.
   * @param {number} usuarioId - Identificador do usuário.
   * @returns {Promise<Array>} Lista de sintomas do ciclo.
   */
  static async listarPorCiclo(cicloId, usuarioId) {
    const consulta = `
      SELECT id, ciclo_id, usuario_id, data_registro, descricao, intensidade, criado_em
      FROM sintomas
      WHERE ciclo_id = $1 AND usuario_id = $2
      ORDER BY data_registro DESC;
    `;
    const resultado = await db.query(consulta, [cicloId, usuarioId]);
    return resultado.rows;
  }
}

```

src/services/usuarioService.js

```javascript
import bcrypt from 'bcrypt';
import UsuarioModel from '../models/usuarioModel.js';

/**
 * Camada de serviço contendo as regras de negócio para Usuários.
 */
export default class UsuarioService {
  /**
   * Realiza o cadastro de um novo usuário aplicando hash na senha.
   * @param {Object} dados - Nome, e-mail e senha do usuário.
   * @returns {Promise<Object>} O usuário cadastrado (sem a senha).
   */
  static async cadastrar({ nome, email, senha }) {
    if (!nome || !email || !senha) {
      throw new Error('Nome, e-mail e senha são de preenchimento obrigatório.');
    }

    const usuarioExistente = await UsuarioModel.buscarPorEmail(email);
    if (usuarioExistente) {
      throw new Error('O e-mail informado já está cadastrado.');
    }

    const fatorCriptografia = 10;
    const senhaHash = await bcrypt.hash(senha, fatorCriptografia);

    const novoUsuario = await UsuarioModel.criar({
      nome,
      email,
      senhaHash,
    });

    return novoUsuario;
  }
}

```

src/services/cicloService.js

```javascript
import CicloModel from '../models/cicloModel.js';

/**
 * Camada de serviço contendo as regras de negócio para Ciclos Menstruais.
 */
export default class CicloService {
  /**
   * Registra um novo ciclo menstrual para o usuário.
   * @param {number} usuarioId - Identificador do usuário.
   * @param {Object} dados - Dados do ciclo (dataInicio, dataFim, observacoes).
   * @returns {Promise<Object>} O ciclo menstrual criado.
   */
  static async registrar(usuarioId, { dataInicio, dataFim, observacoes }) {
    if (!usuarioId || !dataInicio) {
      throw new Error('Identificador do usuário e data de início são obrigatórios.');
    }

    if (dataFim && new Date(dataInicio) > new Date(dataFim)) {
      throw new Error('A data de início não pode ser posterior à data de término.');
    }

    const novoCiclo = await CicloModel.criar({
      usuarioId,
      dataInicio,
      dataFim,
      observacoes,
    });

    return novoCiclo;
  }

  /**
   * Obtém o histórico de ciclos menstruais de um usuário.
   * @param {number} usuarioId - Identificador do usuário.
   * @returns {Promise<Array>} Lista de ciclos ordenados.
   */
  static async obterHistorico(usuarioId) {
    if (!usuarioId) {
      throw new Error('Identificador do usuário é obrigatório.');
    }

    const historico = await CicloModel.listarPorUsuario(usuarioId);
    return historico;
  }
}

```

src/services/sintomaService.js

```javascript
import SintomaModel from '../models/sintomaModel.js';
import CicloModel from '../models/cicloModel.js';

/**
 * Camada de serviço contendo as regras de negócio para Sintomas.
 */
export default class SintomaService {
  /**
   * Registra um novo sintoma associado a um ciclo menstrual.
   * @param {number} usuarioId - Identificador do usuário.
   * @param {Object} dados - Dados do sintoma (cicloId, dataRegistro, descricao, intensidade).
   * @returns {Promise<Object>} O sintoma criado.
   */
  static async registrar(usuarioId, { cicloId, dataRegistro, descricao, intensidade }) {
    if (!usuarioId || !cicloId || !dataRegistro || !descricao) {
      throw new Error('Identificador do usuário, ID do ciclo, data de registro e descrição são obrigatórios.');
    }

    const ciclo = await CicloModel.buscarPorIdEUsuario(cicloId, usuarioId);
    if (!ciclo) {
      throw new Error('O ciclo menstrual informado não foi encontrado ou não pertence ao usuário.');
    }

    if (intensidade !== undefined && intensidade !== null) {
      const valorIntensidade = Number(intensidade);
      if (isNaN(valorIntensidade) || valorIntensidade < 1 || valorIntensidade > 5) {
        throw new Error('A intensidade deve ser um valor numérico inteiro entre 1 e 5.');
      }
    }

    const novoSintoma = await SintomaModel.criar({
      cicloId,
      usuarioId,
      dataRegistro,
      descricao,
      intensidade: intensidade !== undefined ? Number(intensidade) : null,
    });

    return novoSintoma;
  }

  /**
   * Obtém o histórico de sintomas de um usuário, com filtro opcional por ciclo.
   * @param {number} usuarioId - Identificador do usuário.
   * @param {number} [cicloId] - Identificador opcional do ciclo.
   * @returns {Promise<Array>} Lista de sintomas encontrados.
   */
  static async obterHistorico(usuarioId, cicloId) {
    if (!usuarioId) {
      throw new Error('Identificador do usuário é obrigatório.');
    }

    if (cicloId) {
      const ciclo = await CicloModel.buscarPorIdEUsuario(cicloId, usuarioId);
      if (!ciclo) {
        throw new Error('O ciclo menstrual informado não foi encontrado ou não pertence ao usuário.');
      }
      return await SintomaModel.listarPorCiclo(cicloId, usuarioId);
    }

    const historico = await SintomaModel.listarPorUsuario(usuarioId);
    return historico;
  }
}

```

src/controllers/usuarioController.js

```javascript
import UsuarioService from '../services/usuarioService.js';

/**
 * Controlador para gerenciamento de requisições de usuários.
 */
export default class UsuarioController {
  /**
   * Manipula a requisição de cadastro de usuário.
   * @param {Object} requisicao - Objeto de requisição do Express.
   * @param {Object} resposta - Objeto de resposta do Express.
   */
  static async cadastrar(requisicao, resposta) {
    try {
      const { nome, email, senha } = requisicao.body;
      const usuarioCriado = await UsuarioService.cadastrar({ nome, email, senha });

      return resposta.status(201).json({
        mensagem: 'Usuário cadastrado com sucesso.',
        dados: usuarioCriado,
      });
    } catch (erro) {
      return resposta.status(400).json({
        erro: erro.message,
      });
    }
  }
}

```

src/controllers/cicloController.js

```javascript
import CicloService from '../services/cicloService.js';

/**
 * Controlador para gerenciamento de requisições de ciclos menstruais.
 */
export default class CicloController {
  /**
   * Manipula a requisição de registro de um ciclo menstrual.
   * @param {Object} requisicao - Objeto de requisição do Express.
   * @param {Object} resposta - Objeto de resposta do Express.
   */
  static async registrar(requisicao, resposta) {
    try {
      const usuarioId = requisicao.headers['usuario-id'] || requisicao.body.usuarioId;
      const { dataInicio, dataFim, observacoes } = requisicao.body;

      const cicloCriado = await CicloService.registrar(Number(usuarioId), {
        dataInicio,
        dataFim,
        observacoes,
      });

      return resposta.status(201).json({
        mensagem: 'Ciclo menstrual registrado com sucesso.',
        dados: cicloCriado,
      });
    } catch (erro) {
      return resposta.status(400).json({
        erro: erro.message,
      });
    }
  }

  /**
   * Manipula a requisição de consulta ao histórico de ciclos menstruais.
   * @param {Object} requisicao - Objeto de requisição do Express.
   * @param {Object} resposta - Objeto de resposta do Express.
   */
  static async listarHistorico(requisicao, resposta) {
    try {
      const usuarioId = requisicao.headers['usuario-id'] || requisicao.query.usuarioId;
      const historico = await CicloService.obterHistorico(Number(usuarioId));

      return resposta.status(200).json({
        dados: historico,
      });
    } catch (erro) {
      return resposta.status(400).json({
        erro: erro.message,
      });
    }
  }
}

```

src/controllers/sintomaController.js

```javascript
import SintomaService from '../services/sintomaService.js';

/**
 * Controlador para gerenciamento de requisições de sintomas.
 */
export default class SintomaController {
  /**
   * Manipula a requisição de registro de um sintoma.
   * @param {Object} requisicao - Objeto de requisição do Express.
   * @param {Object} resposta - Objeto de resposta do Express.
   */
  static async registrar(requisicao, resposta) {
    try {
      const usuarioId = requisicao.headers['usuario-id'] || requisicao.body.usuarioId;
      const { cicloId, dataRegistro, descricao, intensidade } = requisicao.body;

      const sintomaCriado = await SintomaService.registrar(Number(usuarioId), {
        cicloId: Number(cicloId),
        dataRegistro,
        descricao,
        intensidade,
      });

      return resposta.status(201).json({
        mensagem: 'Sintoma registrado com sucesso.',
        dados: sintomaCriado,
      });
    } catch (erro) {
      return resposta.status(400).json({
        erro: erro.message,
      });
    }
  }

  /**
   * Manipula a requisição de consulta ao histórico de sintomas.
   * @param {Object} requisicao - Objeto de requisição do Express.
   * @param {Object} resposta - Objeto de resposta do Express.
   */
  static async listarHistorico(requisicao, resposta) {
    try {
      const usuarioId = requisicao.headers['usuario-id'] || requisicao.query.usuarioId;
      const { cicloId } = requisicao.query;

      const historico = await SintomaService.obterHistorico(
        Number(usuarioId),
        cicloId ? Number(cicloId) : undefined
      );

      return resposta.status(200).json({
        dados: historico,
      });
    } catch (erro) {
      return resposta.status(400).json({
        erro: erro.message,
      });
    }
  }
}

```

src/routes/usuarioRoutes.js

```javascript
import { Router } from 'express';
import UsuarioController from '../controllers/usuarioController.js';

const roteador = Router();

roteador.post('/usuarios', UsuarioController.cadastrar);

export default roteador;

```

src/routes/cicloRoutes.js

```javascript
import { Router } from 'express';
import CicloController from '../controllers/cicloController.js';

const roteador = Router();

roteador.post('/ciclos', CicloController.registrar);
roteador.get('/ciclos', CicloController.listarHistorico);

export default roteador;

```

src/routes/sintomaRoutes.js

```javascript
import { Router } from 'express';
import SintomaController from '../controllers/sintomaController.js';

const roteador = Router();

roteador.post('/sintomas', SintomaController.registrar);
roteador.get('/sintomas', SintomaController.listarHistorico);

export default roteador;

```

src/routes/index.js

```javascript
import { Router } from 'express';
import usuarioRoutes from './usuarioRoutes.js';
import cicloRoutes from './cicloRoutes.js';
import sintomaRoutes from './sintomaRoutes.js';

const roteadorPrincipal = Router();

roteadorPrincipal.use(usuarioRoutes);
roteadorPrincipal.use(cicloRoutes);
roteadorPrincipal.use(sintomaRoutes);

export default roteadorPrincipal;

```

src/app.js

```javascript
import express from 'express';
import rotas from './routes/index.js';

/**
 * Instância e configuração principal do aplicativo Express.
 */
const app = express();

app.use(express.json());
app.use('/api', rotas);

export default app;

```

src/server.js

```javascript
import app from './app.js';

const PORTA = process.env.PORT || 3000;

app.listen(PORTA, () => {
  console.log(`Servidor executando na porta ${PORTA}`);
});

```