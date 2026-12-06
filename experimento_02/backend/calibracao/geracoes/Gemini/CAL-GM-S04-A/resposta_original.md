### `package.json`

```json
{
  "name": "cuidados-domiciliares-backend",
  "version": "1.0.0",
  "description": "Backend para gerenciamento de serviços de cuidados domiciliares",
  "main": "src/server.js",
  "type": "module",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "dotenv": "^16.4.5",
    "express": "^4.19.2",
    "pg": "^8.11.5"
  }
}

```

---

### `src/sql/schema.sql`

```sql
-- Esquema do Banco de Dados para Gerenciamento de Cuidados Domiciliares

CREATE TABLE IF NOT EXISTS pessoas_atendidas (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    data_nascimento DATE NOT NULL,
    contato VARCHAR(100) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS profissionais (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    especialidade VARCHAR(100) NOT NULL,
    contato VARCHAR(100) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS necessidades (
    id SERIAL PRIMARY KEY,
    pessoa_id INTEGER NOT NULL REFERENCES pessoas_atendidas(id) ON DELETE CASCADE,
    descricao TEXT NOT NULL,
    prioridade VARCHAR(20) DEFAULT 'media',
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS atividades_cuidado (
    id SERIAL PRIMARY KEY,
    pessoa_id INTEGER NOT NULL REFERENCES pessoas_atendidas(id) ON DELETE CASCADE,
    profissional_id INTEGER NOT NULL REFERENCES profissionais(id) ON DELETE CASCADE,
    responsabilidade TEXT NOT NULL,
    descricao TEXT NOT NULL,
    data_hora TIMESTAMP NOT NULL,
    status VARCHAR(30) DEFAULT 'pendente',
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS atendimentos_historico (
    id SERIAL PRIMARY KEY,
    pessoa_id INTEGER NOT NULL REFERENCES pessoas_atendidas(id) ON DELETE CASCADE,
    profissional_id INTEGER NOT NULL REFERENCES profissionais(id) ON DELETE CASCADE,
    atividade_id INTEGER REFERENCES atividades_cuidado(id) ON DELETE SET NULL,
    relatorio TEXT NOT NULL,
    data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

---

### `src/config/database.js`

```javascript
import pkg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pkg;

/**
 * Configuração e instância do pool de conexões com o PostgreSQL.
 */
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export default {
  query: (text, params) => pool.query(text, params),
  pool,
};

```

---

### `src/models/pessoaAtendidaModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo de dados para Pessoas Atendidas.
 */
export class PessoaAtendidaModel {
  static async criar({ nome, dataNascimento, contato }) {
    const query = `
      INSERT INTO pessoas_atendidas (nome, data_nascimento, contato)
      VALUES ($1, $2, $3)
      RETURNING *;
    `;
    const values = [nome, dataNascimento, contato];
    const { rows } = await db.query(query, values);
    return rows[0];
  }

  static async listarTodos() {
    const query = 'SELECT * FROM pessoas_atendidas ORDER BY nome ASC;';
    const { rows } = await db.query(query);
    return rows;
  }

  static async buscarPorId(id) {
    const query = 'SELECT * FROM pessoas_atendidas WHERE id = $1;';
    const { rows } = await db.query(query, [id]);
    return rows[0];
  }
}

```

---

### `src/services/pessoaAtendidaService.js`

```javascript
import { PessoaAtendidaModel } from '../models/pessoaAtendidaModel.js';

/**
 * Camada de serviço para regras de negócio de Pessoas Atendidas.
 */
export class PessoaAtendidaService {
  static async cadastrarPessoa(dados) {
    if (!dados.nome || !dados.dataNascimento || !dados.contato) {
      throw new Error('Nome, data de nascimento e contato são obrigatórios.');
    }
    return await PessoaAtendidaModel.criar(dados);
  }

  static async listarPessoas() {
    return await PessoaAtendidaModel.listarTodos();
  }

  static async buscarPessoaPorId(id) {
    const pessoa = await PessoaAtendidaModel.buscarPorId(id);
    if (!pessoa) {
      throw new Error('Pessoa atendida não encontrada.');
    }
    return pessoa;
  }
}

```

---

### `src/controllers/pessoaAtendidaController.js`

```javascript
import { PessoaAtendidaService } from '../services/pessoaAtendidaService.js';

/**
 * Controlador para requisições de Pessoas Atendidas.
 */
export class PessoaAtendidaController {
  static async criar(req, res) {
    try {
      const novaPessoa = await PessoaAtendidaService.cadastrarPessoa(req.body);
      return res.status(201).json(novaPessoa);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  static async listar(req, res) {
    try {
      const pessoas = await PessoaAtendidaService.listarPessoas();
      return res.status(200).json(pessoas);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }

  static async buscarPorId(req, res) {
    try {
      const pessoa = await PessoaAtendidaService.buscarPessoaPorId(req.params.id);
      return res.status(200).json(pessoa);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

---

### `src/routes/pessoaAtendidaRoutes.js`

```javascript
import { Router } from 'express';
import { PessoaAtendidaController } from '../controllers/pessoaAtendidaController.js';

const router = Router();

router.post('/', PessoaAtendidaController.criar);
router.get('/', PessoaAtendidaController.listar);
router.get('/:id', PessoaAtendidaController.buscarPorId);

export default router;

```

---

### `src/models/profissionalModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo de dados para Profissionais de Cuidado.
 */
export class ProfissionalModel {
  static async criar({ nome, especialidade, contato }) {
    const query = `
      INSERT INTO profissionais (nome, especialidade, contato)
      VALUES ($1, $2, $3)
      RETURNING *;
    `;
    const values = [nome, especialidade, contato];
    const { rows } = await db.query(query, values);
    return rows[0];
  }

  static async listarTodos() {
    const query = 'SELECT * FROM profissionais ORDER BY nome ASC;';
    const { rows } = await db.query(query);
    return rows;
  }

  static async buscarPorId(id) {
    const query = 'SELECT * FROM profissionais WHERE id = $1;';
    const { rows } = await db.query(query, [id]);
    return rows[0];
  }
}

```

---

### `src/services/profissionalService.js`

```javascript
import { ProfissionalModel } from '../models/profissionalModel.js';

/**
 * Camada de serviço para Profissionais.
 */
export class ProfissionalService {
  static async cadastrarProfissional(dados) {
    if (!dados.nome || !dados.especialidade || !dados.contato) {
      throw new Error('Nome, especialidade e contato são obrigatórios.');
    }
    return await ProfissionalModel.criar(dados);
  }

  static async listarProfissionais() {
    return await ProfissionalModel.listarTodos();
  }

  static async buscarProfissionalPorId(id) {
    const profissional = await ProfissionalModel.buscarPorId(id);
    if (!profissional) {
      throw new Error('Profissional não encontrado.');
    }
    return profissional;
  }
}

```

---

### `src/controllers/profissionalController.js`

```javascript
import { ProfissionalService } from '../services/profissionalService.js';

/**
 * Controlador para requisições de Profissionais.
 */
export class ProfissionalController {
  static async criar(req, res) {
    try {
      const novoProfissional = await ProfissionalService.cadastrarProfissional(req.body);
      return res.status(201).json(novoProfissional);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  static async listar(req, res) {
    try {
      const profissionais = await ProfissionalService.listarProfissionais();
      return res.status(200).json(profissionais);
    } catch (error) {
      return res.status(500).json({ erro: error.message });
    }
  }

  static async buscarPorId(req, res) {
    try {
      const profissional = await ProfissionalService.buscarProfissionalPorId(req.params.id);
      return res.status(200).json(profissional);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

---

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

---

### `src/models/necessidadeModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo de dados para Necessidades de Acompanhamento.
 */
export class NecessidadeModel {
  static async criar({ pessoaId, descricao, prioridade }) {
    const query = `
      INSERT INTO necessidades (pessoa_id, descricao, prioridade)
      VALUES ($1, $2, $3)
      RETURNING *;
    `;
    const values = [pessoaId, descricao, prioridade || 'media'];
    const { rows } = await db.query(query, values);
    return rows[0];
  }

  static async listarPorPessoa(pessoaId) {
    const query = 'SELECT * FROM necessidades WHERE pessoa_id = $1 ORDER BY criado_em DESC;';
    const { rows } = await db.query(query, [pessoaId]);
    return rows;
  }
}

```

---

### `src/services/necessidadeService.js`

```javascript
import { NecessidadeModel } from '../models/necessidadeModel.js';
import { PessoaAtendidaModel } from '../models/pessoaAtendidaModel.js';

/**
 * Camada de serviço para Necessidades.
 */
export class NecessidadeService {
  static async registrarNecessidade(dados) {
    if (!dados.pessoaId || !dados.descricao) {
      throw new Error('ID da pessoa atendida e descrição são obrigatórios.');
    }
    const pessoa = await PessoaAtendidaModel.buscarPorId(dados.pessoaId);
    if (!pessoa) {
      throw new Error('Pessoa atendida não encontrada.');
    }
    return await NecessidadeModel.criar(dados);
  }

  static async listarPorPessoa(pessoaId) {
    const pessoa = await PessoaAtendidaModel.buscarPorId(pessoaId);
    if (!pessoa) {
      throw new Error('Pessoa atendida não encontrada.');
    }
    return await NecessidadeModel.listarPorPessoa(pessoaId);
  }
}

```

---

### `src/controllers/necessidadeController.js`

```javascript
import { NecessidadeService } from '../services/necessidadeService.js';

/**
 * Controlador para Necessidades.
 */
export class NecessidadeController {
  static async criar(req, res) {
    try {
      const novaNecessidade = await NecessidadeService.registrarNecessidade(req.body);
      return res.status(201).json(novaNecessidade);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  static async listarPorPessoa(req, res) {
    try {
      const necessidades = await NecessidadeService.listarPorPessoa(req.params.pessoaId);
      return res.status(200).json(necessidades);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

---

### `src/routes/necessidadeRoutes.js`

```javascript
import { Router } from 'express';
import { NecessidadeController } from '../controllers/necessidadeController.js';

const router = Router();

router.post('/', NecessidadeController.criar);
router.get('/pessoa/:pessoaId', NecessidadeController.listarPorPessoa);

export default router;

```

---

### `src/models/atividadeModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo de dados para Atividades de Cuidado e associação de Profissionais.
 */
export class AtividadeModel {
  static async criar({ pessoaId, profissionalId, responsabilidade, descricao, dataHora, status }) {
    const query = `
      INSERT INTO atividades_cuidado (pessoa_id, profissional_id, responsabilidade, descricao, data_hora, status)
      VALUES ($1, $2, $3, $4, $5, $6)
      RETURNING *;
    `;
    const values = [pessoaId, profissionalId, responsabilidade, descricao, dataHora, status || 'pendente'];
    const { rows } = await db.query(query, values);
    return rows[0];
  }

  static async listarPorPessoa(pessoaId) {
    const query = `
      SELECT a.*, p.nome as profissional_nome, pa.nome as pessoa_nome
      FROM atividades_cuidado a
      JOIN profissionais p ON a.profissional_id = p.id
      JOIN pessoas_atendidas pa ON a.pessoa_id = pa.id
      WHERE a.pessoa_id = $1
      ORDER BY a.data_hora DESC;
    `;
    const { rows } = await db.query(query, [pessoaId]);
    return rows;
  }
}

```

---

### `src/services/atividadeService.js`

```javascript
import { AtividadeModel } from '../models/atividadeModel.js';
import { PessoaAtendidaModel } from '../models/pessoaAtendidaModel.js';
import { ProfissionalModel } from '../models/profissionalModel.js';

/**
 * Camada de serviço para Atividades de Cuidado.
 */
export class AtividadeService {
  static async registrarAtividade(dados) {
    if (!dados.pessoaId || !dados.profissionalId || !dados.responsabilidade || !dados.descricao || !dados.dataHora) {
      throw new Error('Todos os campos obrigatórios da atividade devem ser preenchidos.');
    }

    const pessoa = await PessoaAtendidaModel.buscarPorId(dados.pessoaId);
    if (!pessoa) throw new Error('Pessoa atendida não encontrada.');

    const profissional = await ProfissionalModel.buscarPorId(dados.profissionalId);
    if (!profissional) throw new Error('Profissional não encontrado.');

    return await AtividadeModel.criar(dados);
  }

  static async listarAtividadesPorPessoa(pessoaId) {
    const pessoa = await PessoaAtendidaModel.buscarPorId(pessoaId);
    if (!pessoa) throw new Error('Pessoa atendida não encontrada.');

    return await AtividadeModel.listarPorPessoa(pessoaId);
  }
}

```

---

### `src/controllers/atividadeController.js`

```javascript
import { AtividadeService } from '../services/atividadeService.js';

/**
 * Controlador para Atividades de Cuidado.
 */
export class AtividadeController {
  static async criar(req, res) {
    try {
      const novaAtividade = await AtividadeService.registrarAtividade(req.body);
      return res.status(201).json(novaAtividade);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  static async listarPorPessoa(req, res) {
    try {
      const atividades = await AtividadeService.listarAtividadesPorPessoa(req.params.pessoaId);
      return res.status(200).json(atividades);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

---

### `src/routes/atividadeRoutes.js`

```javascript
import { Router } from 'express';
import { AtividadeController } from '../controllers/atividadeController.js';

const router = Router();

router.post('/', AtividadeController.criar);
router.get('/pessoa/:pessoaId', AtividadeController.listarPorPessoa);

export default router;

```

---

### `src/models/atendimentoModel.js`

```javascript
import db from '../config/database.js';

/**
 * Modelo de dados para o Histórico de Atendimentos.
 */
export class AtendimentoModel {
  static async criar({ pessoaId, profissionalId, atividadeId, relatorio, dataHora }) {
    const query = `
      INSERT INTO atendimentos_historico (pessoa_id, profissional_id, atividade_id, relatorio, data_hora)
      VALUES ($1, $2, $3, $4, $5)
      RETURNING *;
    `;
    const values = [pessoaId, profissionalId, atividadeId || null, relatorio, dataHora || new Date()];
    const { rows } = await db.query(query, values);
    return rows[0];
  }

  static async consultarHistoricoCompleto(pessoaId) {
    const queryAtendimentos = `
      SELECT ah.*, p.nome as profissional_nome, a.descricao as atividade_descricao
      FROM atendimentos_historico ah
      JOIN profissionais p ON ah.profissional_id = p.id
      LEFT JOIN atividades_cuidado a ON ah.atividade_id = a.id
      WHERE ah.pessoa_id = $1
      ORDER BY ah.data_hora DESC;
    `;
    const { rows: atendimentos } = await db.query(queryAtendimentos, [pessoaId]);
    return atendimentos;
  }
}

```

---

### `src/services/atendimentoService.js`

```javascript
import { AtendimentoModel } from '../models/atendimentoModel.js';
import { PessoaAtendidaModel } from '../models/pessoaAtendidaModel.js';
import { ProfissionalModel } from '../models/profissionalModel.js';
import { NecessidadeModel } from '../models/necessidadeModel.js';
import { AtividadeModel } from '../models/atividadeModel.js';

/**
 * Camada de serviço para Atendimentos e Histórico consolidado.
 */
export class AtendimentoService {
  static async registrarAtendimento(dados) {
    if (!dados.pessoaId || !dados.profissionalId || !dados.relatorio) {
      throw new Error('Pessoa atendida, profissional e relatório são obrigatórios.');
    }

    const pessoa = await PessoaAtendidaModel.buscarPorId(dados.pessoaId);
    if (!pessoa) throw new Error('Pessoa atendida não encontrada.');

    const profissional = await ProfissionalModel.buscarPorId(dados.profissionalId);
    if (!profissional) throw new Error('Profissional não encontrado.');

    return await AtendimentoModel.criar(dados);
  }

  static async obterHistoricoGeral(pessoaId) {
    const pessoa = await PessoaAtendidaModel.buscarPorId(pessoaId);
    if (!pessoa) throw new Error('Pessoa atendida não encontrada.');

    const atendimentos = await AtendimentoModel.consultarHistoricoCompleto(pessoaId);
    const atividades = await AtividadeModel.listarPorPessoa(pessoaId);
    const necessidades = await NecessidadeModel.listarPorPessoa(pessoaId);

    return {
      pessoa,
      necessidades,
      atividades,
      atendimentosHistorico: atendimentos,
    };
  }
}

```

---

### `src/controllers/atendimentoController.js`

```javascript
import { AtendimentoService } from '../services/atendimentoService.js';

/**
 * Controlador para Atendimentos e Históricos.
 */
export class AtendimentoController {
  static async criar(req, res) {
    try {
      const novoAtendimento = await AtendimentoService.registrarAtendimento(req.body);
      return res.status(201).json(novoAtendimento);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  static async consultarHistorico(req, res) {
    try {
      const historico = await AtendimentoService.obterHistoricoGeral(req.params.pessoaId);
      return res.status(200).json(historico);
    } catch (error) {
      return res.status(404).json({ erro: error.message });
    }
  }
}

```

---

### `src/routes/atendimentoRoutes.js`

```javascript
import { Router } from 'express';
import { AtendimentoController } from '../controllers/atendimentoController.js';

const router = Router();

router.post('/', AtendimentoController.criar);
router.get('/historico/pessoa/:pessoaId', AtendimentoController.consultarHistorico);

export default router;

```

---

### `src/app.js`

```javascript
import express from 'express';
import pessoaAtendidaRoutes from './routes/pessoaAtendidaRoutes.js';
import profissionalRoutes from './routes/profissionalRoutes.js';
import necessidadeRoutes from './routes/necessidadeRoutes.js';
import atividadeRoutes from './routes/atividadeRoutes.js';
import atendimentoRoutes from './routes/atendimentoRoutes.js';

const app = express();

app.use(express.json());

// Registro das rotas da API
app.use('/api/pessoas', pessoaAtendidaRoutes);
app.use('/api/profissionais', profissionalRoutes);
app.use('/api/necessidades', necessidadeRoutes);
app.use('/api/atividades', atividadeRoutes);
app.use('/api/atendimentos', atendimentoRoutes);

// Middleware global de tratamento de erros
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ erro: 'Erro interno no servidor.' });
});

export default app;

```

---

### `src/server.js`

```javascript
import app from './app.js';
import dotenv from 'dotenv';

dotenv.config();

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});

```