### `package.json`

```json
{
  "name": "backend-unidade-saude",
  "version": "1.0.0",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "express": "^4.21.2",
    "pg": "^8.13.1"
  }
}

```

### `src/config/database.js`

```javascript
import pkg from 'pg';
const { Pool } = pkg;

/**
 * Configuração e inicialização do pool de conexões com o banco de dados PostgreSQL.
 */
const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://postgres:postgres@localhost:5432/saude_db'
});

export default pool;

```

### `src/database/schema.sql`

```sql
-- Esboço do esquema relacional do banco de dados para o sistema de gestão de saúde

DROP TABLE IF EXISTS escalas CASCADE;
DROP TABLE IF EXISTS equipe_membros CASCADE;
DROP TABLE IF EXISTS equipes CASCADE;
DROP TABLE IF EXISTS profissionais CASCADE;

-- Tabela de profissionais da unidade de saúde
CREATE TABLE profissionais (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    numero_registro VARCHAR(100) UNIQUE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de equipes de atendimento
CREATE TABLE equipes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    descricao TEXT,
    responsavel_id INTEGER REFERENCES profissionais(id) ON DELETE SET NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de associação entre profissionais e equipes (histórico de composição e responsabilidades)
CREATE TABLE equipe_membros (
    id SERIAL PRIMARY KEY,
    equipe_id INTEGER REFERENCES equipes(id) ON DELETE CASCADE,
    profissional_id INTEGER REFERENCES profissionais(id) ON DELETE CASCADE,
    responsabilidade VARCHAR(255) NOT NULL,
    data_inicio DATE NOT NULL DEFAULT CURRENT_DATE,
    data_fim DATE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de escalas de trabalho das equipes e profissionais
CREATE TABLE escalas (
    id SERIAL PRIMARY KEY,
    equipe_id INTEGER REFERENCES equipes(id) ON DELETE CASCADE,
    profissional_id INTEGER REFERENCES profissionais(id) ON DELETE CASCADE,
    dia_semana VARCHAR(50) NOT NULL,
    horario_inicio TIME NOT NULL,
    horario_fim TIME NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

### `src/models/profissionalModel.js`

```javascript
import pool from '../config/database.js';

/**
 * Modelo de dados responsável pelas operações de persistência de Profissionais.
 */
export class ProfissionalModel {
  /**
   * Insere um novo profissional no banco de dados.
   * @param {Object} dados - Dados do profissional (nome, email, categoria, numeroRegistro).
   * @returns {Object} O profissional cadastrado.
   */
  static async criar({ nome, email, categoria, numeroRegistro }) {
    const query = `
      INSERT INTO profissionais (nome, email, categoria, numero_registro)
      VALUES ($1, $2, $3, $4)
      RETURNING id, nome, email, categoria, numero_registro, criado_em;
    `;
    const values = [nome, email, categoria, numeroRegistro];
    const { rows } = await pool.query(query, values);
    return rows[0];
  }

  /**
   * Lista todos os profissionais cadastrados.
   * @returns {Array} Lista de profissionais.
   */
  static async listarTodos() {
    const query = 'SELECT id, nome, email, categoria, numero_registro, criado_em FROM profissionais ORDER BY nome;';
    const { rows } = await pool.query(query);
    return rows;
  }

  /**
   * Busca um profissional pelo seu identificador único.
   * @param {number} id - ID do profissional.
   * @returns {Object|null} O profissional encontrado ou nulo.
   */
  static async buscarPorId(id) {
    const query = 'SELECT id, nome, email, categoria, numero_registro, criado_em FROM profissionais WHERE id = $1;';
    const { rows } = await pool.query(query, [id]);
    return rows[0];
  }
}

```

### `src/models/equipeModel.js`

```javascript
import pool from '../config/database.js';

/**
 * Modelo de dados responsável pelas operações de Equipes, Membros e Histórico.
 */
export class EquipeModel {
  /**
   * Cria uma nova equipe de atendimento.
   * @param {Object} dados - Dados da equipe (nome, descricao, responsavelId).
   * @returns {Object} A equipe cadastrada.
   */
  static async criar({ nome, descricao, responsavelId }) {
    const query = `
      INSERT INTO equipes (nome, descricao, responsavel_id)
      VALUES ($1, $2, $3)
      RETURNING id, nome, descricao, responsavel_id, criado_em;
    `;
    const values = [nome, descricao, responsavelId || null];
    const { rows } = await pool.query(query, values);
    return rows[0];
  }

  /**
   * Lista todas as equipes com informações do responsável.
   * @returns {Array} Lista de equipes.
   */
  static async listarTodas() {
    const query = `
      SELECT e.id, e.nome, e.descricao, e.responsavel_id, 
             p.nome AS responsavel_nome, e.criado_em
      FROM equipes e
      LEFT JOIN profissionais p ON e.responsavel_id = p.id
      ORDER BY e.nome;
    `;
    const { rows } = await pool.query(query);
    return rows;
  }

  /**
   * Busca uma equipe específica pelo ID.
   * @param {number} id - ID da equipe.
   * @returns {Object|null} A equipe encontrada.
   */
  static async buscarPorId(id) {
    const query = `
      SELECT e.id, e.nome, e.descricao, e.responsavel_id, 
             p.nome AS responsavel_nome, e.criado_em
      FROM equipes e
      LEFT JOIN profissionais p ON e.responsavel_id = p.id
      WHERE e.id = $1;
    `;
    const { rows } = await pool.query(query, [id]);
    return rows[0];
  }

  /**
   * Associa um profissional a uma equipe com uma responsabilidade.
   * @param {Object} dados - Dados da associação (equipeId, profissionalId, responsabilidade, dataInicio).
   * @returns {Object} O registro de membro criado.
   */
  static async adicionarMembro({ equipeId, profissionalId, responsabilidade, dataInicio }) {
    const query = `
      INSERT INTO equipe_membros (equipe_id, profissional_id, responsabilidade, data_inicio)
      VALUES ($1, $2, $3, $4)
      RETURNING id, equipe_id, profissional_id, responsabilidade, data_inicio, data_fim, criado_em;
    `;
    const values = [equipeId, profissionalId, responsabilidade, dataInicio || new Date()];
    const { rows } = await pool.query(query, values);
    return rows[0];
  }

  /**
   * Encerra a participação de um profissional na equipe (atribui data_fim).
   * @param {number} membroId - ID do registro em equipe_membros.
   * @param {string} dataFim - Data de término.
   * @returns {Object} O registro atualizado.
   */
  static async encerrarMembro(membroId, dataFim) {
    const query = `
      UPDATE equipe_membros
      SET data_fim = $1
      WHERE id = $2
      RETURNING id, equipe_id, profissional_id, responsabilidade, data_inicio, data_fim;
    `;
    const values = [dataFim || new Date(), membroId];
    const { rows } = await pool.query(query, values);
    return rows[0];
  }

  /**
   * Consulta o histórico completo de composição e responsabilidades de uma equipe.
   * @param {number} equipeId - ID da equipe.
   * @returns {Array} Histórico de membros.
   */
  static async consultarHistorico(equipeId) {
    const query = `
      SELECT em.id, em.equipe_id, em.profissional_id, p.nome AS profissional_nome,
             p.categoria, em.responsabilidade, em.data_inicio, em.data_fim, em.criado_em
      FROM equipe_membros em
      JOIN profissionais p ON em.profissional_id = p.id
      WHERE em.equipe_id = $1
      ORDER BY em.data_inicio DESC;
    `;
    const { rows } = await pool.query(query, [equipeId]);
    return rows;
  }
}

```

### `src/models/escalaModel.js`

```javascript
import pool from '../config/database.js';

/**
 * Modelo de dados responsável pelas operações de Escalas de Trabalho.
 */
export class EscalaModel {
  /**
   * Cadastra um novo registro de escala para um profissional em uma equipe.
   * @param {Object} dados - Dados da escala (equipeId, profissionalId, diaSemana, horarioInicio, horarioFim).
   * @returns {Object} A escala criada.
   */
  static async criar({ equipeId, profissionalId, diaSemana, horarioInicio, horarioFim }) {
    const query = `
      INSERT INTO escalas (equipe_id, profissional_id, dia_semana, horario_inicio, horario_fim)
      VALUES ($1, $2, $3, $4, $5)
      RETURNING id, equipe_id, profissional_id, dia_semana, horario_inicio, horario_fim, criado_em;
    `;
    const values = [equipeId, profissionalId, diaSemana, horarioInicio, horarioFim];
    const { rows } = await pool.query(query, values);
    return rows[0];
  }

  /**
   * Lista todas as escalas vinculadas a uma equipe específica.
   * @param {number} equipeId - ID da equipe.
   * @returns {Array} Lista de escalas.
   */
  static async listarPorEquipe(equipeId) {
    const query = `
      SELECT es.id, es.equipe_id, es.profissional_id, p.nome AS profissional_nome,
             es.dia_semana, es.horario_inicio, es.horario_fim, es.criado_em
      FROM escalas es
      JOIN profissionais p ON es.profissional_id = p.id
      WHERE es.equipe_id = $1
      ORDER BY es.dia_semana, es.horario_inicio;
    `;
    const { rows } = await pool.query(query, [equipeId]);
    return rows;
  }
}

```

### `src/services/profissionalService.js`

```javascript
import { ProfissionalModel } from '../models/profissionalModel.js';

/**
 * Camada de serviço para regras de negócio relativas a Profissionais.
 */
export class ProfissionalService {
  /**
   * Valida e cadastra um novo profissional.
   * @param {Object} dados - Informações do profissional.
   * @returns {Object} Profissional criado.
   */
  static async cadastrarProfissional(dados) {
    const { nome, email, categoria, numeroRegistro } = dados;
    if (!nome || !email || !categoria || !numeroRegistro) {
      throw new Error('Todos os campos obrigatórios (nome, email, categoria, numeroRegistro) devem ser preenchidos.');
    }
    return await ProfissionalModel.criar({ nome, email, categoria, numeroRegistro });
  }

  /**
   * Retorna a lista de todos os profissionais cadastrados.
   * @returns {Array} Lista de profissionais.
   */
  static async listarProfissionais() {
    return await ProfissionalModel.listarTodos();
  }

  /**
   * Busca um profissional pelo ID ou dispara erro se não encontrado.
   * @param {number} id - ID do profissional.
   * @returns {Object} Profissional encontrado.
   */
  static async buscarProfissionalPorId(id) {
    const profissional = await ProfissionalModel.buscarPorId(id);
    if (!profissional) {
      throw new Error('Profissional não encontrado.');
    }
    return profissional;
  }
}

```

### `src/services/equipeService.js`

```javascript
import { EquipeModel } from '../models/equipeModel.js';
import { ProfissionalModel } from '../models/profissionalModel.js';

/**
 * Camada de serviço para regras de negócio relativas a Equipes e Associações.
 */
export class EquipeService {
  /**
   * Cadastra uma nova equipe, validando o responsável opcional.
   * @param {Object} dados - Dados da equipe.
   * @returns {Object} Equipe criada.
   */
  static async cadastrarEquipe(dados) {
    const { nome, responsavelId } = dados;
    if (!nome) {
      throw new Error('O nome da equipe é obrigatório.');
    }

    if (responsavelId) {
      const responsavel = await ProfissionalModel.buscarPorId(responsavelId);
      if (!responsavel) {
        throw new Error('Profissional responsável indicado não foi encontrado.');
      }
    }

    return await EquipeModel.criar(dados);
  }

  /**
   * Lista todas as equipes cadastradas.
   * @returns {Array} Lista de equipes.
   */
  static async listarEquipes() {
    return await EquipeModel.listarTodas();
  }

  /**
   * Busca uma equipe pelo ID.
   * @param {number} id - ID da equipe.
   * @returns {Object} Equipe encontrada.
   */
  static async buscarEquipePorId(id) {
    const equipe = await EquipeModel.buscarPorId(id);
    if (!equipe) {
      throw new Error('Equipe não encontrada.');
    }
    return equipe;
  }

  /**
   * Associa um profissional à equipe com uma determinada responsabilidade.
   * @param {Object} dados - Dados da associação.
   * @returns {Object} Associação criada.
   */
  static async associarProfissional(dados) {
    const { equipeId, profissionalId, responsabilidade } = dados;
    if (!responsabilidade) {
      throw new Error('A responsabilidade do profissional na equipe é obrigatória.');
    }

    await this.buscarEquipePorId(equipeId);
    
    const profissional = await ProfissionalModel.buscarPorId(profissionalId);
    if (!profissional) {
      throw new Error('Profissional não encontrado.');
    }

    return await EquipeModel.adicionarMembro(dados);
  }

  /**
   * Encerra a atuação de um membro na equipe.
   * @param {number} membroId - ID do vínculo.
   * @param {string} dataFim - Data de encerramento.
   * @returns {Object} Vínculo atualizado.
   */
  static async desassociarProfissional(membroId, dataFim) {
    return await EquipeModel.encerrarMembro(membroId, dataFim);
  }

  /**
   * Consulta o histórico de composição e responsabilidades de uma equipe.
   * @param {number} equipeId - ID da equipe.
   * @returns {Array} Histórico de membros.
   */
  static async consultarHistoricoEquipe(equipeId) {
    await this.buscarEquipePorId(equipeId);
    return await EquipeModel.consultarHistorico(equipeId);
  }
}

```

### `src/services/escalaService.js`

```javascript
import { EscalaModel } from '../models/escalaModel.js';
import { EquipeModel } from '../models/equipeModel.js';
import { ProfissionalModel } from '../models/profissionalModel.js';

/**
 * Camada de serviço para regras de negócio de Escalas de Trabalho.
 */
export class EscalaService {
  /**
   * Cadastra uma escala de trabalho validando a existência da equipe e do profissional.
   * @param {Object} dados - Dados da escala.
   * @returns {Object} Escala criada.
   */
  static async cadastrarEscala(dados) {
    const { equipeId, profissionalId, diaSemana, horarioInicio, horarioFim } = dados;

    if (!equipeId || !profissionalId || !diaSemana || !horarioInicio || !horarioFim) {
      throw new Error('Todos os campos da escala são obrigatórios.');
    }

    await EquipeModel.buscarPorId(equipeId);
    
    const profissional = await ProfissionalModel.buscarPorId(profissionalId);
    if (!profissional) {
      throw new Error('Profissional não encontrado.');
    }

    return await EscalaModel.criar(dados);
  }

  /**
   * Lista as escalas de trabalho de uma equipe.
   * @param {number} equipeId - ID da equipe.
   * @returns {Array} Lista de escalas.
   */
  static async listarEscalasPorEquipe(equipeId) {
    await EquipeModel.buscarPorId(equipeId);
    return await EscalaModel.listarPorEquipe(equipeId);
  }
}

```

### `src/controllers/profissionalController.js`

```javascript
import { ProfissionalService } from '../services/profissionalService.js';

/**
 * Controlador responsável por gerenciar as requisições HTTP para Profissionais.
 */
export class ProfissionalController {
  /**
   * Manipula o cadastro de um novo profissional.
   */
  static async criar(req, res) {
    try {
      const profissional = await ProfissionalService.cadastrarProfissional(req.body);
      return res.status(201).json(profissional);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  /**
   * Manipula a listagem de profissionais.
   */
  static async listar(req, res) {
    try {
      const profissionais = await ProfissionalService.listarProfissionais();
      return res.status(200).json(profissionais);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }

  /**
   * Manipula a busca de um profissional por ID.
   */
  static async buscarPorId(req, res) {
    try {
      const { id } = req.params;
      const profissional = await ProfissionalService.buscarProfissionalPorId(id);
      return res.status(200).json(profissional);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/equipeController.js`

```javascript
import { EquipeService } from '../services/equipeService.js';

/**
 * Controlador responsável por gerenciar as requisições HTTP para Equipes.
 */
export class EquipeController {
  /**
   * Manipula o cadastro de uma nova equipe.
   */
  static async criar(req, res) {
    try {
      const equipe = await EquipeService.cadastrarEquipe(req.body);
      return res.status(201).json(equipe);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  /**
   * Manipula a listagem de equipes.
   */
  static async listar(req, res) {
    try {
      const equipes = await EquipeService.listarEquipes();
      return res.status(200).json(equipes);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }

  /**
   * Manipula a busca de uma equipe por ID.
   */
  static async buscarPorId(req, res) {
    try {
      const { id } = req.params;
      const equipe = await EquipeService.buscarEquipePorId(id);
      return res.status(200).json(equipe);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }

  /**
   * Associa um profissional a uma equipe.
   */
  static async associarProfissional(req, res) {
    try {
      const equipeId = req.params.id;
      const associacao = await EquipeService.associarProfissional({ ...req.body, equipeId });
      return res.status(201).json(associacao);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  /**
   * Encerra a associação de um profissional com a equipe.
   */
  static async desassociarProfissional(req, res) {
    try {
      const { membroId } = req.params;
      const { dataFim } = req.body;
      const resultado = await EquipeService.desassociarProfissional(membroId, dataFim);
      return res.status(200).json(resultado);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  /**
   * Consulta o histórico de membros e responsabilidades da equipe.
   */
  static async consultarHistorico(req, res) {
    try {
      const { id } = req.params;
      const historico = await EquipeService.consultarHistoricoEquipe(id);
      return res.status(200).json(historico);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/escalaController.js`

```javascript
import { EscalaService } from '../services/escalaService.js';

/**
 * Controlador responsável por gerenciar as requisições HTTP para Escalas de Trabalho.
 */
export class EscalaController {
  /**
   * Cadastra uma nova escala.
   */
  static async criar(req, res) {
    try {
      const escala = await EscalaService.cadastrarEscala(req.body);
      return res.status(201).json(escala);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  /**
   * Lista as escalas associadas a uma equipe.
   */
  static async listarPorEquipe(req, res) {
    try {
      const { equipeId } = req.params;
      const escalas = await EscalaService.listarEscalasPorEquipe(equipeId);
      return res.status(200).json(escalas);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

### `src/routes/profissionalRoutes.js`

```javascript
import { Router } from 'express';
import { ProfissionalController } from '../controllers/profissionalController.js';

const router = Router();

router.post('/', ProfissionalController.criar);
router.get('/', ProfissionalController.listar);
router.get('/:id', ProfissionalController.buscarPorId);

export default router;

```

### `src/routes/equipeRoutes.js`

```javascript
import { Router } from 'express';
import { EquipeController } from '../controllers/equipeController.js';

const router = Router();

router.post('/', EquipeController.criar);
router.get('/', EquipeController.listar);
router.get('/:id', EquipeController.buscarPorId);
router.post('/:id/membros', EquipeController.associarProfissional);
router.patch('/membros/:membroId/encerrar', EquipeController.desassociarProfissional);
router.get('/:id/historico', EquipeController.consultarHistorico);

export default router;

```

### `src/routes/escalaRoutes.js`

```javascript
import { Router } from 'express';
import { EscalaController } from '../controllers/escalaController.js';

const router = Router();

router.post('/', EscalaController.criar);
router.get('/equipe/:equipeId', EscalaController.listarPorEquipe);

export default router;

```

### `src/app.js`

```javascript
import express from 'express';
import profissionalRoutes from './routes/profissionalRoutes.js';
import equipeRoutes from './routes/equipeRoutes.js';
import escalaRoutes from './routes/escalaRoutes.js';

const app = express();

app.use(express.json());

// Registro de rotas principais
app.use('/profissionais', profissionalRoutes);
app.use('/equipes', equipeRoutes);
app.use('/escalas', escalaRoutes);

// Middleware global de tratamento de erros
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ erro: 'Ocorreu um erro interno no servidor.' });
});

export default app;

```

### `src/server.js`

```javascript
import app from './app.js';

const PORT = process.env.PORT || 3000;

/**
 * Inicialização do servidor HTTP na porta configurada.
 */
app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});

```