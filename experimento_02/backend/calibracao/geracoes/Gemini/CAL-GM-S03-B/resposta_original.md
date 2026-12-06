### `package.json`

```json
{
  "name": "backend-instituicao",
  "version": "1.0.0",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js"
  },
  "dependencies": {
    "express": "^4.19.2",
    "pg": "^8.11.3"
  }
}

```

### `src/database/schema.sql`

```sql
-- Criação da tabela de estudantes
CREATE TABLE IF NOT EXISTS estudantes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    data_nascimento DATE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de responsáveis
CREATE TABLE IF NOT EXISTS responsaveis (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    telefone VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Criação da tabela de associação entre estudantes e responsáveis (vínculos e responsabilidades)
CREATE TABLE IF NOT EXISTS estudante_responsaveis (
    id SERIAL PRIMARY KEY,
    estudante_id INT NOT NULL REFERENCES estudantes(id) ON DELETE CASCADE,
    responsavel_id INT NOT NULL REFERENCES responsaveis(id) ON DELETE CASCADE,
    natureza_vinculo VARCHAR(100) NOT NULL,
    acompanhamento_escolar BOOLEAN DEFAULT FALSE,
    comunicacao_instituicao BOOLEAN DEFAULT FALSE,
    retirada_estudante BOOLEAN DEFAULT FALSE,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

### `src/config/database.js`

```javascript
import pkg from 'pg';
const { Pool } = pkg;

// Configuração da conexão com o banco de dados PostgreSQL
const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://postgres:postgres@localhost:5432/instituicao'
});

export default pool;

```

### `src/models/estudanteModel.js`

```javascript
import pool from '../config/database.js';

export class EstudanteModel {
  // Insere um novo estudante no banco de dados
  static async criar({ nome, dataNascimento }) {
    const query = `
      INSERT INTO estudantes (nome, data_nascimento)
      VALUES ($1, $2)
      RETURNING id, nome, data_nascimento, criado_em;
    `;
    const values = [nome, dataNascimento];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Busca um estudante pelo identificador único
  static async buscarPorId(id) {
    const query = `
      SELECT id, nome, data_nascimento, criado_em
      FROM estudantes
      WHERE id = $1;
    `;
    const result = await pool.query(query, [id]);
    return result.rows[0];
  }

  // Retorna o histórico completo de vínculos e responsabilidades do estudante
  static async listarHistoricoCompleto(estudanteId) {
    const estudanteQuery = `
      SELECT id, nome, data_nascimento, criado_em
      FROM estudantes
      WHERE id = $1;
    `;
    const estudanteResult = await pool.query(estudanteQuery, [estudanteId]);
    const estudante = estudanteResult.rows[0];

    if (!estudante) {
      return null;
    }

    const vinculosQuery = `
      SELECT er.id AS vinculo_id, 
             er.natureza_vinculo, 
             er.acompanhamento_escolar, 
             er.comunicacao_instituicao, 
             er.retirada_estudante, 
             er.criado_em AS vinculo_criado_em,
             r.id AS responsavel_id, 
             r.nome AS responsavel_nome, 
             r.telefone AS responsavel_telefone, 
             r.email AS responsavel_email
      FROM estudante_responsaveis er
      JOIN responsaveis r ON er.responsavel_id = r.id
      WHERE er.estudante_id = $1;
    `;
    const vinculosResult = await pool.query(vinculosQuery, [estudanteId]);

    return {
      ...estudante,
      vinculos: vinculosResult.rows
    };
  }
}

```

### `src/models/responsavelModel.js`

```javascript
import pool from '../config/database.js';

export class ResponsavelModel {
  // Insere um novo responsável no banco de dados
  static async criar({ nome, telefone, email }) {
    const query = `
      INSERT INTO responsaveis (nome, telefone, email)
      VALUES ($1, $2, $3)
      RETURNING id, nome, telefone, email, criado_em;
    `;
    const values = [nome, telefone, email];
    const result = await pool.query(query, values);
    return result.rows[0];
  }

  // Busca um responsável pelo identificador único
  static async buscarPorId(id) {
    const query = `
      SELECT id, nome, telefone, email, criado_em
      FROM responsaveis
      WHERE id = $1;
    `;
    const result = await pool.query(query, [id]);
    return result.rows[0];
  }
}

```

### `src/models/vinculoModel.js`

```javascript
import pool from '../config/database.js';

export class VinculoModel {
  // Associa um responsável a um estudante registrando vínculo e atribuições
  static async criar({ estudanteId, responsavelId, naturezaVinculo, acompanhamentoEscolar, comunicacaoInstituicao, retiradaEstudante }) {
    const query = `
      INSERT INTO estudante_responsaveis 
      (estudante_id, responsavel_id, natureza_vinculo, acompanhamento_escolar, comunicacao_instituicao, retirada_estudante)
      VALUES ($1, $2, $3, $4, $5, $6)
      RETURNING id, estudante_id, responsavel_id, natureza_vinculo, acompanhamento_escolar, comunicacao_instituicao, retirada_estudante, criado_em;
    `;
    const values = [
      estudanteId,
      responsavelId,
      naturezaVinculo,
      acompanhamentoEscolar || false,
      comunicacaoInstituicao || false,
      retiradaEstudante || false
    ];
    const result = await pool.query(query, values);
    return result.rows[0];
  }
}

```

### `src/services/estudanteService.js`

```javascript
import { EstudanteModel } from '../models/estudanteModel.js';

export class EstudanteService {
  // Realiza validações de negócio e cadastra o estudante
  static async cadastrarEstudante(dados) {
    if (!dados.nome || !dados.dataNascimento) {
      throw new Error('Nome e data de nascimento são obrigatórios.');
    }
    return await EstudanteModel.criar(dados);
  }

  // Recupera o histórico do estudante validando sua existência
  static async obterHistoricoEstudante(estudanteId) {
    const historico = await EstudanteModel.listarHistoricoCompleto(estudanteId);
    if (!historico) {
      throw new Error('Estudante não encontrado.');
    }
    return historico;
  }
}

```

### `src/services/responsavelService.js`

```javascript
import { ResponsavelModel } from '../models/responsavelModel.js';

export class ResponsavelService {
  // Realiza validações de negócio e cadastra o responsável
  static async cadastrarResponsavel(dados) {
    if (!dados.nome || !dados.telefone || !dados.email) {
      throw new Error('Nome, telefone e e-mail são obrigatórios.');
    }
    return await ResponsavelModel.criar(dados);
  }
}

```

### `src/services/vinculoService.js`

```javascript
import { VinculoModel } from '../models/vinculoModel.js';
import { EstudanteModel } from '../models/estudanteModel.js';
import { ResponsavelModel } from '../models/responsavelModel.js';

export class VinculoService {
  // Valida a existência das entidades e realiza a associação
  static async associarResponsavel(dados) {
    const { estudanteId, responsavelId, naturezaVinculo } = dados;

    if (!estudanteId || !responsavelId || !naturezaVinculo) {
      throw new Error('Estudante ID, Responsável ID e Natureza do vínculo são obrigatórios.');
    }

    const estudante = await EstudanteModel.buscarPorId(estudanteId);
    if (!estudante) {
      throw new Error('Estudante não encontrado.');
    }

    const responsavel = await ResponsavelModel.buscarPorId(responsavelId);
    if (!responsavel) {
      throw new Error('Responsável não encontrado.');
    }

    return await VinculoModel.criar(dados);
  }
}

```

### `src/controllers/estudanteController.js`

```javascript
import { EstudanteService } from '../services/estudanteService.js';

export class EstudanteController {
  // Controla a requisição para cadastro de estudante
  static async criar(req, res) {
    try {
      const { nome, dataNascimento } = req.body;
      const estudante = await EstudanteService.cadastrarEstudante({ nome, dataNascimento });
      return res.status(201).json(estudante);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }

  // Controla a requisição para consulta do histórico do estudante
  static async obterHistorico(req, res) {
    try {
      const { id } = req.params;
      const historico = await EstudanteService.obterHistoricoEstudante(id);
      return res.status(200).json(historico);
    } catch (error) {
      const status = error.message === 'Estudante não encontrado.' ? 404 : 400;
      return res.status(status).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/responsavelController.js`

```javascript
import { ResponsavelService } from '../services/responsavelService.js';

export class ResponsavelController {
  // Controla a requisição para cadastro de responsável
  static async criar(req, res) {
    try {
      const { nome, telefone, email } = req.body;
      const responsavel = await ResponsavelService.cadastrarResponsavel({ nome, telefone, email });
      return res.status(201).json(responsavel);
    } catch (error) {
      return res.status(400).json({ erro: error.message });
    }
  }
}

```

### `src/controllers/vinculoController.js`

```javascript
import { VinculoService } from '../services/vinculoService.js';

export class VinculoController {
  // Controla a requisição para associação entre estudante e responsável
  static async criar(req, res) {
    try {
      const {
        estudanteId,
        responsavelId,
        naturezaVinculo,
        acompanhamentoEscolar,
        comunicacaoInstituicao,
        retiradaEstudante
      } = req.body;

      const vinculo = await VinculoService.associarResponsavel({
        estudanteId,
        responsavelId,
        naturezaVinculo,
        acompanhamentoEscolar,
        comunicacaoInstituicao,
        retiradaEstudante
      });

      return res.status(201).json(vinculo);
    } catch (error) {
      const status = error.message.includes('não encontrado') ? 404 : 400;
      return res.status(status).json({ erro: error.message });
    }
  }
}

```

### `src/routes/estudanteRoutes.js`

```javascript
import { Router } from 'express';
import { EstudanteController } from '../controllers/estudanteController.js';

const router = Router();

router.post('/', EstudanteController.criar);
router.get('/:id/historico', EstudanteController.obterHistorico);

export default router;

```

### `src/routes/responsavelRoutes.js`

```javascript
import { Router } from 'express';
import { ResponsavelController } from '../controllers/responsavelController.js';

const router = Router();

router.post('/', ResponsavelController.criar);

export default router;

```

### `src/routes/vinculoRoutes.js`

```javascript
import { Router } from 'express';
import { VinculoController } from '../controllers/vinculoController.js';

const router = Router();

router.post('/', VinculoController.criar);

export default router;

```

### `src/app.js`

```javascript
import express from 'express';
import estudanteRoutes from './routes/estudanteRoutes.js';
import responsavelRoutes from './routes/responsavelRoutes.js';
import vinculoRoutes from './routes/vinculoRoutes.js';

const app = express();

// Middleware para interpretar requisições em formato JSON
app.use(express.json());

// Registro das rotas da API
app.use('/estudantes', estudanteRoutes);
app.use('/responsaveis', responsavelRoutes);
app.use('/vinculos', vinculoRoutes);

// Middleware global de tratamento de erros
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ erro: 'Erro interno no servidor.' });
});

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