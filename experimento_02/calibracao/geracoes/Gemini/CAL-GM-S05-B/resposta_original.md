### `package.json`

```json
{
  "name": "recrutamento-backend",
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

// Configuração da conexão com o PostgreSQL utilizando variáveis de ambiente
const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://postgres:postgres@localhost:5432/recrutamento'
});

export default pool;

```

### `src/db/schema.sql`

```sql
-- Criação da tabela de candidatos
CREATE TABLE IF NOT EXISTS candidatos (
  id SERIAL PRIMARY KEY,
  nome VARCHAR(150) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL,
  formacao TEXT NOT NULL,
  experiencia TEXT NOT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de vagas
CREATE TABLE IF NOT EXISTS vagas (
  id SERIAL PRIMARY KEY,
  funcao VARCHAR(150) NOT NULL,
  responsabilidades TEXT NOT NULL,
  qualificacoes TEXT NOT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de candidaturas (associação entre candidatos e vagas)
CREATE TABLE IF NOT EXISTS candidaturas (
  id SERIAL PRIMARY KEY,
  candidato_id INTEGER NOT NULL REFERENCES candidatos(id) ON DELETE CASCADE,
  vaga_id INTEGER NOT NULL REFERENCES vagas(id) ON DELETE CASCADE,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT unique_candidatura UNIQUE (candidato_id, vaga_id)
);

-- Criação da tabela de avaliações vinculadas às candidaturas
CREATE TABLE IF NOT EXISTS avaliacoes (
  id SERIAL PRIMARY KEY,
  candidatura_id INTEGER NOT NULL REFERENCES candidaturas(id) ON DELETE CASCADE,
  qualificacoes_nota INTEGER CHECK (qualificacoes_nota BETWEEN 1 AND 5),
  experiencia_nota INTEGER CHECK (experiencia_nota BETWEEN 1 AND 5),
  comentarios TEXT,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

### `src/models/candidatoModel.js`

```javascript
import pool from '../config/database.js';

export class CandidatoModel {
  // Insere um novo candidato no banco de dados
  static async criar({ nome, email, formacao, experiencia }) {
    const query = `
      INSERT INTO candidatos (nome, email, formacao, experiencia)
      VALUES ($1, $2, $3, $4)
      RETURNING *;
    `;
    const values = [nome, email, formacao, experiencia];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Lista todos os candidatos cadastrados
  static async listar() {
    const query = 'SELECT * FROM candidatos ORDER BY id DESC;';
    const result = await pool.query(query);
    return result.rows;
  }

  // Busca um candidato específico por ID
  static async buscarPorId(id) {
    const query = 'SELECT * FROM candidatos WHERE id = $1;';
    const result = await pool.query(query, [id]);
    return result.rows[0];
  }
}

```

### `src/models/vagaModel.js`

```javascript
import pool from '../config/database.js';

export class VagaModel {
  // Insere uma nova vaga no banco de dados
  static async criar({ funcao, responsabilidades, qualificacoes }) {
    const query = `
      INSERT INTO vagas (funcao, responsabilidades, qualificacoes)
      VALUES ($1, $2, $3)
      RETURNING *;
    `;
    const values = [funcao, responsabilidades, qualificacoes];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Lista todas as vagas cadastradas
  static async listar() {
    const query = 'SELECT * FROM vagas ORDER BY id DESC;';
    const result = await pool.query(query);
    return result.rows;
  }

  // Busca uma vaga específica por ID
  static async buscarPorId(id) {
    const query = 'SELECT * FROM vagas WHERE id = $1;';
    const result = await pool.query(query, [id]);
    return result.rows[0];
  }
}

```

### `src/models/candidaturaModel.js`

```javascript
import pool from '../config/database.js';

export class CandidaturaModel {
  // Associa um candidato a uma vaga
  static async criar({ candidatoId, vagaId }) {
    const query = `
      INSERT INTO candidaturas (candidato_id, vaga_id)
      VALUES ($1, $2)
      RETURNING *;
    `;
    const values = [candidatoId, vagaId];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Busca uma candidatura específica por ID
  static async buscarPorId(id) {
    const query = 'SELECT * FROM candidaturas WHERE id = $1;';
    const result = await pool.query(query, [id]);
    return result.rows[0];
  }

  // Retorna o histórico completo de candidaturas com dados de candidatos e vagas
  static async listarHistorico() {
    const query = `
      SELECT 
        c.id AS candidatura_id,
        cand.id AS candidato_id,
        cand.nome AS candidato_nome,
        cand.email AS candidato_email,
        v.id AS vaga_id,
        v.funcao AS vaga_funcao,
        c.criado_em AS data_candidatura
      FROM candidaturas c
      JOIN candidatos cand ON c.candidato_id = cand.id
      JOIN vagas v ON c.vaga_id = v.id
      ORDER BY c.criado_em DESC;
    `;
    const result = await pool.query(query);
    return result.rows;
  }

  // Retorna o histórico de candidaturas de um candidato específico
  static async buscarHistoricoPorCandidato(candidatoId) {
    const query = `
      SELECT 
        c.id AS candidatura_id,
        v.id AS vaga_id,
        v.funcao AS vaga_funcao,
        v.responsabilidades,
        v.qualificacoes,
        c.criado_em AS data_candidatura
      FROM candidaturas c
      JOIN vagas v ON c.vaga_id = v.id
      WHERE c.candidato_id = $1
      ORDER BY c.criado_em DESC;
    `;
    const result = await pool.query(query, [candidatoId]);
    return result.rows;
  }
}

```

### `src/models/avaliacaoModel.js`

```javascript
import pool from '../config/database.js';

export class AvaliacaoModel {
  // Registra uma avaliação para uma candidatura
  static async criar({ candidaturaId, qualificacoesNota, experienciaNota, comentarios }) {
    const query = `
      INSERT INTO avaliacoes (candidatura_id, qualificacoes_nota, experiencia_nota, comentarios)
      VALUES ($1, $2, $3, $4)
      RETURNING *;
    `;
    const values = [candidaturaId, qualificacoesNota, experienciaNota, comentarios];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Retorna o histórico de avaliações realizadas
  static async listarHistorico() {
    const query = `
      SELECT 
        a.id AS avaliacao_id,
        a.candidatura_id,
        cand.nome AS candidato_nome,
        v.funcao AS vaga_funcao,
        a.qualificacoes_nota,
        a.experiencia_nota,
        a.comentarios,
        a.criado_em AS data_avaliacao
      FROM avaliacoes a
      JOIN candidaturas c ON a.candidatura_id = c.id
      JOIN candidatos cand ON c.candidato_id = cand.id
      JOIN vagas v ON c.vaga_id = v.id
      ORDER BY a.criado_em DESC;
    `;
    const result = await pool.query(query);
    return result.rows;
  }
}

```

### `src/services/candidatoService.js`

```javascript
import { CandidatoModel } from '../models/candidatoModel.js';

export class CandidatoService {
  // Valida e processa o cadastro de um candidato
  static async cadastrarCandidato(dados) {
    const { nome, email, formacao, experiencia } = dados;
    if (!nome || !email || !formacao || !experiencia) {
      throw new Error('Todos os campos obrigatórios do candidato devem ser preenchidos.');
    }
    return await CandidatoModel.criar({ nome, email, formacao, experiencia });
  }

  // Lista todos os candidatos
  static async listarCandidatos() {
    return await CandidatoModel.listar();
  }
}

```

### `src/services/vagaService.js`

```javascript
import { VagaModel } from '../models/vagaModel.js';

export class VagaService {
  // Valida e processa o cadastro de uma vaga
  static async cadastrarVaga(dados) {
    const { funcao, responsabilidades, qualificacoes } = dados;
    if (!funcao || !responsabilidades || !qualificacoes) {
      throw new Error('Todos os campos obrigatórios da vaga devem ser preenchidos.');
    }
    return await VagaModel.criar({ funcao, responsabilidades, qualificacoes });
  }

  // Lista todas as vagas
  static async listarVagas() {
    return await VagaModel.listar();
  }
}

```

### `src/services/candidaturaService.js`

```javascript
import { CandidaturaModel } from '../models/candidaturaModel.js';
import { CandidatoModel } from '../models/candidatoModel.js';
import { VagaModel } from '../models/vagaModel.js';

export class CandidaturaService {
  // Realiza a associação entre candidato e vaga
  static async associarCandidatoVaga({ candidatoId, vagaId }) {
    if (!candidatoId || !vagaId) {
      throw new Error('ID do candidato e ID da vaga são obrigatórios.');
    }

    const candidato = await CandidatoModel.buscarPorId(candidatoId);
    if (!candidato) {
      throw new Error('Candidato informado não existe.');
    }

    const vaga = await VagaModel.buscarPorId(vagaId);
    if (!vaga) {
      throw new Error('Vaga informada não existe.');
    }

    try {
      return await CandidaturaModel.criar({ candidatoId, vagaId });
    } catch (error) {
      if (error.code === '23505') {
        throw new Error('O candidato já está associado a esta vaga.');
      }
      throw error;
    }
  }

  // Consulta o histórico geral de candidaturas
  static async consultarHistoricoCandidaturas() {
    return await CandidaturaModel.listarHistorico();
  }

  // Consulta o histórico de candidaturas por candidato
  static async consultarHistoricoPorCandidato(candidatoId) {
    const candidato = await CandidatoModel.buscarPorId(candidatoId);
    if (!candidato) {
      throw new Error('Candidato não encontrado.');
    }
    return await CandidaturaModel.buscarHistoricoPorCandidato(candidatoId);
  }
}

```

### `src/services/avaliacaoService.js`

```javascript
import { AvaliacaoModel } from '../models/avaliacaoModel.js';
import { CandidaturaModel } from '../models/candidaturaModel.js';

export class AvaliacaoService {
  // Registra uma avaliação validando notas e existência da candidatura
  static async registrarAvaliacao({ candidaturaId, qualificacoesNota, experienciaNota, comentarios }) {
    if (!candidaturaId || qualificacoesNota === undefined || experienciaNota === undefined) {
      throw new Error('Candidatura ID e notas de qualificações e experiência são obrigatórios.');
    }

    const candidatura = await CandidaturaModel.buscarPorId(candidaturaId);
    if (!candidatura) {
      throw new Error('Candidatura informada não encontrada.');
    }

    if (qualificacoesNota < 1 || qualificacoesNota > 5 || experienciaNota < 1 || experienciaNota > 5) {
      throw new Error('As notas devem estar entre 1 e 5.');
    }

    return await AvaliacaoModel.criar({
      candidaturaId,
      qualificacoesNota,
      experienciaNota,
      comentarios
    });
  }

  // Consulta o histórico de avaliações
  static async consultarHistoricoAvaliacoes() {
    return await AvaliacaoModel.listarHistorico();
  }
}

```

### `src/controllers/candidatoController.js`

```javascript
import { CandidatoService } from '../services/candidatoService.js';

export class CandidatoController {
  // Controla a requisição de cadastro de candidato
  static async criar(req, res) {
    try {
      const novoCandidato = await CandidatoService.cadastrarCandidato(req.body);
      return res.status(201).json(novoCandidato);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  // Controla a requisição de listagem de candidatos
  static async listar(req, res) {
    try {
      const candidatos = await CandidatoService.listarCandidatos();
      return res.status(200).json(candidatos);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/vagaController.js`

```javascript
import { VagaService } from '../services/vagaService.js';

export class VagaController {
  // Controla a requisição de cadastro de vaga
  static async criar(req, res) {
    try {
      const novaVaga = await VagaService.cadastrarVaga(req.body);
      return res.status(201).json(novaVaga);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  // Controla a requisição de listagem de vagas
  static async listar(req, res) {
    try {
      const vagas = await VagaService.listarVagas();
      return res.status(200).json(vagas);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/candidaturaController.js`

```javascript
import { CandidaturaService } from '../services/candidaturaService.js';

export class CandidaturaController {
  // Controla a requisição de associação entre candidato e vaga
  static async criar(req, res) {
    try {
      const novaCandidatura = await CandidaturaService.associarCandidatoVaga(req.body);
      return res.status(201).json(novaCandidatura);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  // Controla a consulta ao histórico de candidaturas
  static async listarHistorico(req, res) {
    try {
      const { candidatoId } = req.query;
      if (candidatoId) {
        const historico = await CandidaturaService.consultarHistoricoPorCandidato(candidatoId);
        return res.status(200).json(historico);
      }
      const historicoGeral = await CandidaturaService.consultarHistoricoCandidaturas();
      return res.status(200).json(historicoGeral);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/avaliacaoController.js`

```javascript
import { AvaliacaoService } from '../services/avaliacaoService.js';

export class AvaliacaoController {
  // Controla o registro de avaliações
  static async criar(req, res) {
    try {
      const novaAvaliacao = await AvaliacaoService.registrarAvaliacao(req.body);
      return res.status(201).json(novaAvaliacao);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  // Controla a consulta ao histórico de avaliações
  static async listarHistorico(req, res) {
    try {
      const historico = await AvaliacaoService.consultarHistoricoAvaliacoes();
      return res.status(200).json(historico);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }
}

```

### `src/routes/candidatoRoutes.js`

```javascript
import { Router } from 'express';
import { CandidatoController } from '../controllers/candidatoController.js';

const router = Router();

router.post('/', CandidatoController.criar);
router.get('/', CandidatoController.listar);

export default router;

```

### `src/routes/vagaRoutes.js`

```javascript
import { Router } from 'express';
import { VagaController } from '../controllers/vagaController.js';

const router = Router();

router.post('/', VagaController.criar);
router.get('/', VagaController.listar);

export default router;

```

### `src/routes/candidaturaRoutes.js`

```javascript
import { Router } from 'express';
import { CandidaturaController } from '../controllers/candidaturaController.js';

const router = Router();

router.post('/', CandidaturaController.criar);
router.get('/', CandidaturaController.listarHistorico);

export default router;

```

### `src/routes/avaliacaoRoutes.js`

```javascript
import { Router } from 'express';
import { AvaliacaoController } from '../controllers/avaliacaoController.js';

const router = Router();

router.post('/', AvaliacaoController.criar);
router.get('/', AvaliacaoController.listarHistorico);

export default router;

```

### `src/app.js`

```javascript
import express from 'express';
import candidatoRoutes from './routes/candidatoRoutes.js';
import vagaRoutes from './routes/vagaRoutes.js';
import candidaturaRoutes from './routes/candidaturaRoutes.js';
import avaliacaoRoutes from './routes/avaliacaoRoutes.js';

const app = express();

// Middleware para parsing de JSON
app.use(express.json());

// Configuração das rotas da API
app.use('/candidatos', candidatoRoutes);
app.use('/vagas', vagaRoutes);
app.use('/candidaturas', candidaturaRoutes);
app.use('/avaliacoes', avaliacaoRoutes);

export default app;

```

### `src/server.js`

```javascript
import app from './app.js';

const PORT = process.env.PORT || 3000;

// Inicialização do servidor HTTP
app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});

```