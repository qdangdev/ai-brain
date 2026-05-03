# watsonx Knowledge Graph Query API - Implementation Plan

## Overview

A lightweight Express.js REST API that enables watsonx agents to query the AI Brain knowledge graph. This service provides simple, focused endpoints for retrieving nodes by type and searching by keywords.

## Architecture

### High-Level Design

```mermaid
graph LR
    WATSONX[watsonx Agents] -->|HTTP/REST| EXPRESS[Express API]
    EXPRESS -->|Cypher Queries| NEO4J[(Neo4j Graph DB)]
    EXPRESS -->|Validation| MIDDLEWARE[Middleware Layer]
    MIDDLEWARE --> ROUTES[Route Handlers]
    ROUTES --> SERVICES[Service Layer]
    SERVICES --> NEO4J
```

### Technology Stack

- **Runtime**: Node.js 18+
- **Framework**: Express.js 4.x
- **Language**: TypeScript 5.x
- **Database**: Neo4j (existing instance)
- **Database Driver**: neo4j-driver
- **Validation**: Zod
- **Documentation**: Swagger/OpenAPI 3.0
- **Testing**: Jest + Supertest
- **Containerization**: Docker

### Port Allocation

- **API Server**: 3001 (to avoid conflict with Next.js frontend on 3000)
- **Neo4j**: 7687 (existing Bolt protocol)

## API Endpoints

### 1. Health Check
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "database": "connected",
  "version": "1.0.0"
}
```

### 2. Query Nodes by Type
```
GET /api/nodes/:type
```

**Parameters:**
- `type` (path): Node type (concept, framework, mental-model, decision, tool, person, organization)
- `limit` (query, optional): Max results (default: 50, max: 200)
- `offset` (query, optional): Pagination offset (default: 0)

**Example Request:**
```
GET /api/nodes/framework?limit=10&offset=0
```

**Response:**
```json
{
  "type": "framework",
  "count": 10,
  "total": 45,
  "offset": 0,
  "nodes": [
    {
      "id": "uuid-v4",
      "name": "First Principles Thinking",
      "type": "framework",
      "definition": "A reasoning method that breaks down...",
      "properties": {
        "domain": "problem-solving",
        "complexity": "intermediate"
      },
      "created_at": "2024-01-15T10:30:00Z",
      "relationship_count": 5
    }
  ]
}
```

### 3. Keyword Search
```
GET /api/search
```

**Parameters:**
- `q` (query, required): Search keyword(s)
- `type` (query, optional): Filter by node type
- `limit` (query, optional): Max results (default: 20, max: 100)

**Example Request:**
```
GET /api/search?q=decision+making&type=framework&limit=10
```

**Response:**
```json
{
  "query": "decision making",
  "type": "framework",
  "count": 3,
  "results": [
    {
      "id": "uuid-v4",
      "name": "First Principles Thinking",
      "type": "framework",
      "definition": "A reasoning method...",
      "relevance_score": 0.95,
      "matched_fields": ["name", "definition"],
      "properties": {}
    }
  ]
}
```

### 4. Get Node Details
```
GET /api/nodes/:id
```

**Parameters:**
- `id` (path): Node UUID

**Example Request:**
```
GET /api/nodes/550e8400-e29b-41d4-a716-446655440000
```

**Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "First Principles Thinking",
  "type": "framework",
  "definition": "A reasoning method that breaks down complex problems...",
  "aliases": ["First Principles", "FP Thinking"],
  "properties": {
    "domain": "problem-solving",
    "complexity": "intermediate",
    "applicability": ["business", "engineering", "philosophy"]
  },
  "metadata": {
    "mentions_count": 5,
    "first_seen": "2024-01-10T08:00:00Z",
    "last_updated": "2024-01-15T10:30:00Z",
    "source_notes": ["note-uuid-1", "note-uuid-2"]
  },
  "relationships": {
    "outgoing": 3,
    "incoming": 2
  }
}
```

### 5. Get Node Relationships
```
GET /api/nodes/:id/relationships
```

**Parameters:**
- `id` (path): Node UUID
- `direction` (query, optional): "outgoing", "incoming", or "both" (default: "both")
- `type` (query, optional): Filter by relationship type

**Example Request:**
```
GET /api/nodes/550e8400-e29b-41d4-a716-446655440000/relationships?direction=outgoing
```

**Response:**
```json
{
  "node_id": "550e8400-e29b-41d4-a716-446655440000",
  "node_name": "First Principles Thinking",
  "relationships": [
    {
      "id": "rel-uuid-1",
      "type": "EXTENDS",
      "direction": "outgoing",
      "target": {
        "id": "target-uuid",
        "name": "Socratic Method",
        "type": "framework"
      },
      "confidence": 0.92,
      "properties": {
        "strength": 0.8,
        "created_at": "2024-01-15T10:30:00Z"
      }
    }
  ],
  "count": 5
}
```

### 6. List Available Node Types
```
GET /api/types
```

**Response:**
```json
{
  "types": [
    {
      "name": "concept",
      "count": 120,
      "description": "Abstract ideas and notions"
    },
    {
      "name": "framework",
      "count": 45,
      "description": "Structured thinking frameworks"
    },
    {
      "name": "mental-model",
      "count": 67,
      "description": "Mental models and heuristics"
    },
    {
      "name": "decision",
      "count": 34,
      "description": "Decision records and patterns"
    }
  ]
}
```

## Project Structure

```
watsonx-api/
├── src/
│   ├── index.ts                 # Application entry point
│   ├── app.ts                   # Express app configuration
│   ├── config/
│   │   ├── database.ts          # Neo4j connection config
│   │   ├── environment.ts       # Environment variables
│   │   └── swagger.ts           # OpenAPI configuration
│   ├── routes/
│   │   ├── index.ts             # Route aggregator
│   │   ├── health.routes.ts     # Health check routes
│   │   ├── nodes.routes.ts      # Node query routes
│   │   ├── search.routes.ts     # Search routes
│   │   └── types.routes.ts      # Node types routes
│   ├── controllers/
│   │   ├── health.controller.ts
│   │   ├── nodes.controller.ts
│   │   ├── search.controller.ts
│   │   └── types.controller.ts
│   ├── services/
│   │   ├── neo4j.service.ts     # Neo4j query service
│   │   ├── nodes.service.ts     # Node operations
│   │   ├── search.service.ts    # Search logic
│   │   └── types.service.ts     # Type operations
│   ├── models/
│   │   ├── node.model.ts        # Node type definitions
│   │   ├── relationship.model.ts # Relationship types
│   │   └── response.model.ts    # API response types
│   ├── middleware/
│   │   ├── error.middleware.ts  # Error handling
│   │   ├── validation.middleware.ts # Request validation
│   │   ├── cors.middleware.ts   # CORS configuration
│   │   └── logger.middleware.ts # Request logging
│   ├── utils/
│   │   ├── logger.ts            # Winston logger
│   │   ├── validators.ts        # Zod schemas
│   │   └── cypher.ts            # Cypher query builders
│   └── types/
│       ├── express.d.ts         # Express type extensions
│       └── neo4j.d.ts           # Neo4j type definitions
├── tests/
│   ├── unit/
│   │   ├── services/
│   │   └── utils/
│   ├── integration/
│   │   └── routes/
│   └── fixtures/
│       └── sample-data.ts
├── docs/
│   └── openapi.yaml             # OpenAPI specification
├── .env.example                 # Environment template
├── .gitignore
├── package.json
├── tsconfig.json
├── jest.config.js
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Data Models

### Node Interface
```typescript
interface Node {
  id: string;                    // UUID
  name: string;
  type: NodeType;
  definition?: string;
  aliases?: string[];
  properties: Record<string, any>;
  metadata: {
    mentions_count: number;
    first_seen: string;          // ISO-8601
    last_updated: string;        // ISO-8601
    source_notes: string[];
  };
}

type NodeType = 
  | 'concept'
  | 'framework'
  | 'mental-model'
  | 'decision'
  | 'tool'
  | 'person'
  | 'organization';
```

### Relationship Interface
```typescript
interface Relationship {
  id: string;
  type: RelationshipType;
  direction: 'outgoing' | 'incoming';
  source: NodeReference;
  target: NodeReference;
  confidence: number;
  properties: Record<string, any>;
}

type RelationshipType =
  | 'REFERENCES'
  | 'EXTENDS'
  | 'CONTRADICTS'
  | 'SIMILAR_TO'
  | 'RELATED_TO'
  | 'EVOLVES_FROM';

interface NodeReference {
  id: string;
  name: string;
  type: NodeType;
}
```

## Neo4j Query Patterns

### Query Nodes by Type
```cypher
MATCH (n:Concept)
WHERE n.type = $type
RETURN n
ORDER BY n.name
SKIP $offset
LIMIT $limit
```

### Keyword Search
```cypher
MATCH (n:Concept)
WHERE n.name CONTAINS $keyword
   OR n.definition CONTAINS $keyword
   OR any(alias IN n.aliases WHERE alias CONTAINS $keyword)
OPTIONAL MATCH (n)-[r]-()
WITH n, count(r) as rel_count
RETURN n, rel_count
ORDER BY 
  CASE 
    WHEN n.name CONTAINS $keyword THEN 1
    WHEN n.definition CONTAINS $keyword THEN 2
    ELSE 3
  END,
  n.name
LIMIT $limit
```

### Get Node with Relationships
```cypher
MATCH (n:Concept {id: $id})
OPTIONAL MATCH (n)-[r]-(related)
RETURN n, collect({
  relationship: r,
  node: related
}) as relationships
```

### Count by Type
```cypher
MATCH (n:Concept)
RETURN n.type as type, count(n) as count
ORDER BY type
```

## Error Handling

### Error Response Format
```json
{
  "error": {
    "code": "NODE_NOT_FOUND",
    "message": "Node with id 'xyz' not found",
    "status": 404,
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

### Error Codes
- `400` - Bad Request (invalid parameters)
- `404` - Not Found (node/resource doesn't exist)
- `500` - Internal Server Error (database/server issues)
- `503` - Service Unavailable (database connection failed)

## Configuration

### Environment Variables
```bash
# Server
NODE_ENV=development
PORT=3001
API_PREFIX=/api

# Neo4j
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password
NEO4J_DATABASE=neo4j

# CORS
CORS_ORIGIN=*
CORS_CREDENTIALS=true

# Logging
LOG_LEVEL=info
LOG_FORMAT=json

# Rate Limiting
RATE_LIMIT_WINDOW_MS=60000
RATE_LIMIT_MAX_REQUESTS=100
```

### TypeScript Configuration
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

## Dependencies

### Core Dependencies
```json
{
  "express": "^4.18.2",
  "neo4j-driver": "^5.14.0",
  "dotenv": "^16.3.1",
  "cors": "^2.8.5",
  "helmet": "^7.1.0",
  "morgan": "^1.10.0",
  "winston": "^3.11.0",
  "zod": "^3.22.4"
}
```

### Dev Dependencies
```json
{
  "typescript": "^5.3.3",
  "@types/express": "^4.17.21",
  "@types/cors": "^2.8.17",
  "@types/morgan": "^1.9.9",
  "@types/node": "^20.10.5",
  "jest": "^29.7.0",
  "ts-jest": "^29.1.1",
  "supertest": "^6.3.3",
  "@types/supertest": "^6.0.2",
  "ts-node": "^10.9.2",
  "nodemon": "^3.0.2",
  "swagger-jsdoc": "^6.2.8",
  "swagger-ui-express": "^5.0.0"
}
```

## Testing Strategy

### Unit Tests
- Service layer logic
- Utility functions
- Cypher query builders
- Validation schemas

### Integration Tests
- API endpoint responses
- Database queries
- Error handling
- CORS configuration

### Test Coverage Goals
- Statements: >80%
- Branches: >75%
- Functions: >80%
- Lines: >80%

## Deployment

### Docker Configuration
```dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY dist/ ./dist/

EXPOSE 3001

CMD ["node", "dist/index.js"]
```

### Docker Compose Integration
```yaml
version: '3.8'
services:
  watsonx-api:
    build: ./watsonx-api
    ports:
      - "3001:3001"
    environment:
      - NEO4J_URI=bolt://neo4j:7687
      - NEO4J_USER=neo4j
      - NEO4J_PASSWORD=password
    depends_on:
      - neo4j
    networks:
      - ai-brain-network

networks:
  ai-brain-network:
    external: true
```

## Security Considerations

### CORS Configuration
- Allow specific origins for watsonx agents
- Enable credentials if needed for authentication
- Restrict methods to GET only (read-only API)

### Rate Limiting
- 100 requests per minute per IP
- Higher limits for authenticated watsonx agents
- Separate limits for search vs. node queries

### Input Validation
- Validate all query parameters
- Sanitize search keywords
- Limit result set sizes
- Validate UUID formats

### Error Information
- Don't expose internal database errors
- Log detailed errors server-side
- Return generic error messages to clients

## Performance Optimization

### Caching Strategy
- Cache frequently accessed nodes (Redis optional)
- Cache node type counts
- Cache search results for common queries

### Database Optimization
- Ensure proper Neo4j indexes on:
  - Node IDs
  - Node types
  - Node names
  - Relationship types

### Query Optimization
- Use parameterized queries
- Limit result sets appropriately
- Use OPTIONAL MATCH for relationships
- Avoid expensive operations in search

## Monitoring & Observability

### Health Checks
- Database connectivity
- Response time monitoring
- Memory usage tracking

### Logging
- Request/response logging
- Error logging with stack traces
- Performance metrics
- Database query logging (debug mode)

### Metrics
- Request count by endpoint
- Response times
- Error rates
- Database query performance

This plan provides a comprehensive foundation for building a focused, efficient Express API that watsonx agents can easily consume to query the knowledge graph.