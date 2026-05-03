# watsonx API - Implementation Guide

## Quick Start Implementation Order

This guide provides a step-by-step approach to implementing the watsonx Knowledge Graph Query API.

## Phase 1: Project Setup (30 minutes)

### Step 1: Initialize Project
```bash
mkdir watsonx-api
cd watsonx-api
npm init -y
```

### Step 2: Install Dependencies
```bash
# Core dependencies
npm install express neo4j-driver dotenv cors helmet morgan winston zod

# TypeScript and dev dependencies
npm install -D typescript @types/express @types/cors @types/morgan @types/node
npm install -D ts-node nodemon jest ts-jest supertest @types/supertest
npm install -D swagger-jsdoc swagger-ui-express @types/swagger-ui-express
```

### Step 3: Configure TypeScript
Create [`tsconfig.json`](tsconfig.json:1):
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "tests"]
}
```

### Step 4: Create Project Structure
```bash
mkdir -p src/{config,routes,controllers,services,models,middleware,utils,types}
mkdir -p tests/{unit,integration,fixtures}
mkdir -p docs
```

## Phase 2: Core Configuration (45 minutes)

### Step 1: Environment Configuration
Create [`.env.example`](.env.example:1):
```bash
NODE_ENV=development
PORT=3001
API_PREFIX=/api

NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password
NEO4J_DATABASE=neo4j

CORS_ORIGIN=*
LOG_LEVEL=info
```

### Step 2: Database Connection
Create [`src/config/database.ts`](src/config/database.ts:1):
```typescript
import neo4j, { Driver, Session } from 'neo4j-driver';
import { config } from './environment';
import logger from '../utils/logger';

class Neo4jConnection {
  private driver: Driver | null = null;

  async connect(): Promise<void> {
    try {
      this.driver = neo4j.driver(
        config.neo4j.uri,
        neo4j.auth.basic(config.neo4j.user, config.neo4j.password)
      );
      
      await this.driver.verifyConnectivity();
      logger.info('Neo4j connection established');
    } catch (error) {
      logger.error('Failed to connect to Neo4j:', error);
      throw error;
    }
  }

  getSession(): Session {
    if (!this.driver) {
      throw new Error('Database not connected');
    }
    return this.driver.session({ database: config.neo4j.database });
  }

  async close(): Promise<void> {
    if (this.driver) {
      await this.driver.close();
      logger.info('Neo4j connection closed');
    }
  }
}

export const neo4jConnection = new Neo4jConnection();
```

### Step 3: Environment Variables
Create [`src/config/environment.ts`](src/config/environment.ts:1):
```typescript
import dotenv from 'dotenv';

dotenv.config();

export const config = {
  env: process.env.NODE_ENV || 'development',
  port: parseInt(process.env.PORT || '3001', 10),
  apiPrefix: process.env.API_PREFIX || '/api',
  
  neo4j: {
    uri: process.env.NEO4J_URI || 'bolt://localhost:7687',
    user: process.env.NEO4J_USER || 'neo4j',
    password: process.env.NEO4J_PASSWORD || 'password',
    database: process.env.NEO4J_DATABASE || 'neo4j',
  },
  
  cors: {
    origin: process.env.CORS_ORIGIN || '*',
    credentials: process.env.CORS_CREDENTIALS === 'true',
  },
  
  logging: {
    level: process.env.LOG_LEVEL || 'info',
  },
};
```

### Step 4: Logger Setup
Create [`src/utils/logger.ts`](src/utils/logger.ts:1):
```typescript
import winston from 'winston';
import { config } from '../config/environment';

const logger = winston.createLogger({
  level: config.logging.level,
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.errors({ stack: true }),
    winston.format.json()
  ),
  transports: [
    new winston.transports.Console({
      format: winston.format.combine(
        winston.format.colorize(),
        winston.format.simple()
      ),
    }),
  ],
});

export default logger;
```

## Phase 3: Data Models (30 minutes)

### Step 1: Node Model
Create [`src/models/node.model.ts`](src/models/node.model.ts:1):
```typescript
export type NodeType = 
  | 'concept'
  | 'framework'
  | 'mental-model'
  | 'decision'
  | 'tool'
  | 'person'
  | 'organization';

export interface Node {
  id: string;
  name: string;
  type: NodeType;
  definition?: string;
  aliases?: string[];
  properties: Record<string, any>;
  metadata: {
    mentions_count: number;
    first_seen: string;
    last_updated: string;
    source_notes: string[];
  };
}

export interface NodeListResponse {
  type: NodeType;
  count: number;
  total: number;
  offset: number;
  nodes: Node[];
}
```

### Step 2: Relationship Model
Create [`src/models/relationship.model.ts`](src/models/relationship.model.ts:1):
```typescript
import { NodeType } from './node.model';

export type RelationshipType =
  | 'REFERENCES'
  | 'EXTENDS'
  | 'CONTRADICTS'
  | 'SIMILAR_TO'
  | 'RELATED_TO'
  | 'EVOLVES_FROM';

export interface NodeReference {
  id: string;
  name: string;
  type: NodeType;
}

export interface Relationship {
  id: string;
  type: RelationshipType;
  direction: 'outgoing' | 'incoming';
  target: NodeReference;
  confidence: number;
  properties: Record<string, any>;
}
```

### Step 3: Validation Schemas
Create [`src/utils/validators.ts`](src/utils/validators.ts:1):
```typescript
import { z } from 'zod';

export const nodeTypeSchema = z.enum([
  'concept',
  'framework',
  'mental-model',
  'decision',
  'tool',
  'person',
  'organization',
]);

export const paginationSchema = z.object({
  limit: z.coerce.number().min(1).max(200).default(50),
  offset: z.coerce.number().min(0).default(0),
});

export const searchQuerySchema = z.object({
  q: z.string().min(1).max(200),
  type: nodeTypeSchema.optional(),
  limit: z.coerce.number().min(1).max(100).default(20),
});

export const uuidSchema = z.string().uuid();
```

## Phase 4: Service Layer (1 hour)

### Step 1: Neo4j Service
Create [`src/services/neo4j.service.ts`](src/services/neo4j.service.ts:1):
```typescript
import { Session } from 'neo4j-driver';
import { neo4jConnection } from '../config/database';
import logger from '../utils/logger';

export class Neo4jService {
  protected async runQuery<T>(
    query: string,
    params: Record<string, any> = {}
  ): Promise<T[]> {
    const session: Session = neo4jConnection.getSession();
    
    try {
      logger.debug('Executing query:', { query, params });
      const result = await session.run(query, params);
      return result.records.map(record => record.toObject() as T);
    } catch (error) {
      logger.error('Query execution failed:', error);
      throw error;
    } finally {
      await session.close();
    }
  }

  protected async runSingleQuery<T>(
    query: string,
    params: Record<string, any> = {}
  ): Promise<T | null> {
    const results = await this.runQuery<T>(query, params);
    return results.length > 0 ? results[0] : null;
  }
}
```

### Step 2: Nodes Service
Create [`src/services/nodes.service.ts`](src/services/nodes.service.ts:1):
```typescript
import { Neo4jService } from './neo4j.service';
import { Node, NodeType } from '../models/node.model';

export class NodesService extends Neo4jService {
  async getNodesByType(
    type: NodeType,
    limit: number,
    offset: number
  ): Promise<{ nodes: Node[]; total: number }> {
    const countQuery = `
      MATCH (n:Concept)
      WHERE n.type = $type
      RETURN count(n) as total
    `;
    
    const nodesQuery = `
      MATCH (n:Concept)
      WHERE n.type = $type
      OPTIONAL MATCH (n)-[r]-()
      WITH n, count(r) as rel_count
      RETURN n, rel_count
      ORDER BY n.name
      SKIP $offset
      LIMIT $limit
    `;

    const [countResult, nodesResult] = await Promise.all([
      this.runSingleQuery<{ total: number }>(countQuery, { type }),
      this.runQuery<any>(nodesQuery, { type, offset, limit }),
    ]);

    const total = countResult?.total || 0;
    const nodes = nodesResult.map(record => this.mapToNode(record.n, record.rel_count));

    return { nodes, total };
  }

  async getNodeById(id: string): Promise<Node | null> {
    const query = `
      MATCH (n:Concept {id: $id})
      OPTIONAL MATCH (n)-[r]-()
      WITH n, count(r) as rel_count
      RETURN n, rel_count
    `;

    const result = await this.runSingleQuery<any>(query, { id });
    return result ? this.mapToNode(result.n, result.rel_count) : null;
  }

  private mapToNode(neo4jNode: any, relationshipCount: number = 0): Node {
    const props = neo4jNode.properties;
    return {
      id: props.id,
      name: props.name,
      type: props.type,
      definition: props.definition,
      aliases: props.aliases || [],
      properties: props.properties || {},
      metadata: {
        mentions_count: props.mentions_count || 0,
        first_seen: props.first_seen,
        last_updated: props.last_updated,
        source_notes: props.source_notes || [],
      },
    };
  }
}
```

### Step 3: Search Service
Create [`src/services/search.service.ts`](src/services/search.service.ts:1):
```typescript
import { Neo4jService } from './neo4j.service';
import { Node, NodeType } from '../models/node.model';

export class SearchService extends Neo4jService {
  async searchNodes(
    keyword: string,
    type?: NodeType,
    limit: number = 20
  ): Promise<Node[]> {
    const typeFilter = type ? 'AND n.type = $type' : '';
    
    const query = `
      MATCH (n:Concept)
      WHERE (n.name CONTAINS $keyword
         OR n.definition CONTAINS $keyword
         OR any(alias IN n.aliases WHERE alias CONTAINS $keyword))
      ${typeFilter}
      OPTIONAL MATCH (n)-[r]-()
      WITH n, count(r) as rel_count,
        CASE 
          WHEN n.name CONTAINS $keyword THEN 1
          WHEN n.definition CONTAINS $keyword THEN 2
          ELSE 3
        END as relevance
      RETURN n, rel_count, relevance
      ORDER BY relevance, n.name
      LIMIT $limit
    `;

    const params: any = { keyword, limit };
    if (type) params.type = type;

    const results = await this.runQuery<any>(query, params);
    return results.map(record => this.mapToSearchResult(record));
  }

  private mapToSearchResult(record: any): Node {
    const props = record.n.properties;
    return {
      id: props.id,
      name: props.name,
      type: props.type,
      definition: props.definition,
      aliases: props.aliases || [],
      properties: props.properties || {},
      metadata: {
        mentions_count: props.mentions_count || 0,
        first_seen: props.first_seen,
        last_updated: props.last_updated,
        source_notes: props.source_notes || [],
      },
    };
  }
}
```

## Phase 5: API Routes & Controllers (1 hour)

### Step 1: Health Check
Create [`src/routes/health.routes.ts`](src/routes/health.routes.ts:1):
```typescript
import { Router } from 'express';
import { healthController } from '../controllers/health.controller';

const router = Router();

router.get('/health', healthController.check);

export default router;
```

Create [`src/controllers/health.controller.ts`](src/controllers/health.controller.ts:1):
```typescript
import { Request, Response } from 'express';
import { neo4jConnection } from '../config/database';

class HealthController {
  async check(req: Request, res: Response): Promise<void> {
    try {
      const session = neo4jConnection.getSession();
      await session.run('RETURN 1');
      await session.close();

      res.json({
        status: 'healthy',
        timestamp: new Date().toISOString(),
        database: 'connected',
        version: '1.0.0',
      });
    } catch (error) {
      res.status(503).json({
        status: 'unhealthy',
        timestamp: new Date().toISOString(),
        database: 'disconnected',
        error: 'Database connection failed',
      });
    }
  }
}

export const healthController = new HealthController();
```

### Step 2: Nodes Routes
Create [`src/routes/nodes.routes.ts`](src/routes/nodes.routes.ts:1):
```typescript
import { Router } from 'express';
import { nodesController } from '../controllers/nodes.controller';
import { validateRequest } from '../middleware/validation.middleware';
import { nodeTypeSchema, paginationSchema, uuidSchema } from '../utils/validators';

const router = Router();

router.get(
  '/:type',
  validateRequest({ params: nodeTypeSchema, query: paginationSchema }),
  nodesController.getByType
);

router.get(
  '/:id',
  validateRequest({ params: uuidSchema }),
  nodesController.getById
);

router.get(
  '/:id/relationships',
  validateRequest({ params: uuidSchema }),
  nodesController.getRelationships
);

export default router;
```

## Phase 6: Middleware (30 minutes)

### Error Handling Middleware
Create [`src/middleware/error.middleware.ts`](src/middleware/error.middleware.ts:1):
```typescript
import { Request, Response, NextFunction } from 'express';
import logger from '../utils/logger';

export class AppError extends Error {
  constructor(
    public statusCode: number,
    public message: string,
    public code?: string
  ) {
    super(message);
    this.name = 'AppError';
  }
}

export const errorHandler = (
  err: Error,
  req: Request,
  res: Response,
  next: NextFunction
): void => {
  logger.error('Error occurred:', err);

  if (err instanceof AppError) {
    res.status(err.statusCode).json({
      error: {
        code: err.code || 'ERROR',
        message: err.message,
        status: err.statusCode,
        timestamp: new Date().toISOString(),
      },
    });
    return;
  }

  res.status(500).json({
    error: {
      code: 'INTERNAL_SERVER_ERROR',
      message: 'An unexpected error occurred',
      status: 500,
      timestamp: new Date().toISOString(),
    },
  });
};
```

## Phase 7: Application Setup (30 minutes)

### Express App Configuration
Create [`src/app.ts`](src/app.ts:1):
```typescript
import express, { Application } from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';
import { config } from './config/environment';
import { errorHandler } from './middleware/error.middleware';
import healthRoutes from './routes/health.routes';
import nodesRoutes from './routes/nodes.routes';
import searchRoutes from './routes/search.routes';

export const createApp = (): Application => {
  const app = express();

  // Middleware
  app.use(helmet());
  app.use(cors(config.cors));
  app.use(express.json());
  app.use(morgan('combined'));

  // Routes
  app.use('/', healthRoutes);
  app.use(`${config.apiPrefix}/nodes`, nodesRoutes);
  app.use(`${config.apiPrefix}/search`, searchRoutes);

  // Error handling
  app.use(errorHandler);

  return app;
};
```

### Application Entry Point
Create [`src/index.ts`](src/index.ts:1):
```typescript
import { createApp } from './app';
import { config } from './config/environment';
import { neo4jConnection } from './config/database';
import logger from './utils/logger';

const startServer = async (): Promise<void> => {
  try {
    // Connect to database
    await neo4jConnection.connect();

    // Create and start Express app
    const app = createApp();
    app.listen(config.port, () => {
      logger.info(`Server running on port ${config.port}`);
      logger.info(`Environment: ${config.env}`);
      logger.info(`API prefix: ${config.apiPrefix}`);
    });

    // Graceful shutdown
    process.on('SIGTERM', async () => {
      logger.info('SIGTERM received, closing server...');
      await neo4jConnection.close();
      process.exit(0);
    });
  } catch (error) {
    logger.error('Failed to start server:', error);
    process.exit(1);
  }
};

startServer();
```

## Phase 8: Testing (1 hour)

### Integration Test Example
Create [`tests/integration/nodes.test.ts`](tests/integration/nodes.test.ts:1):
```typescript
import request from 'supertest';
import { createApp } from '../../src/app';
import { neo4jConnection } from '../../src/config/database';

describe('Nodes API', () => {
  beforeAll(async () => {
    await neo4jConnection.connect();
  });

  afterAll(async () => {
    await neo4jConnection.close();
  });

  describe('GET /api/nodes/:type', () => {
    it('should return nodes of specified type', async () => {
      const response = await request(createApp())
        .get('/api/nodes/framework')
        .expect(200);

      expect(response.body).toHaveProperty('nodes');
      expect(response.body).toHaveProperty('total');
      expect(Array.isArray(response.body.nodes)).toBe(true);
    });

    it('should return 400 for invalid node type', async () => {
      await request(createApp())
        .get('/api/nodes/invalid-type')
        .expect(400);
    });
  });
});
```

## Implementation Checklist

- [ ] Phase 1: Project setup and dependencies
- [ ] Phase 2: Configuration (environment, database, logging)
- [ ] Phase 3: Data models and validation schemas
- [ ] Phase 4: Service layer (Neo4j, nodes, search)
- [ ] Phase 5: Routes and controllers
- [ ] Phase 6: Middleware (error handling, validation, CORS)
- [ ] Phase 7: Application setup and entry point
- [ ] Phase 8: Testing setup and initial tests
- [ ] Phase 9: Docker configuration
- [ ] Phase 10: Documentation (README, API docs)

## Next Steps After Implementation

1. **Test with Real Data**: Connect to existing Neo4j instance with knowledge graph data
2. **Performance Testing**: Test with large datasets and optimize queries
3. **Security Hardening**: Add rate limiting, authentication if needed
4. **Monitoring**: Set up logging and metrics collection
5. **Documentation**: Complete OpenAPI/Swagger documentation
6. **Deployment**: Deploy to production environment

## Estimated Timeline

- **Setup & Configuration**: 1.5 hours
- **Core Implementation**: 3 hours
- **Testing**: 1 hour
- **Documentation**: 0.5 hours
- **Total**: ~6 hours for MVP

This implementation guide provides a clear path from zero to a working API that watsonx agents can use to query the knowledge graph.