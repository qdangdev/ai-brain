# watsonx Knowledge Graph Query API - Planning Summary

## Overview

A lightweight Express.js REST API that enables watsonx agents to query the AI Brain knowledge graph by node type and keyword. This is a **separate service** that runs alongside the existing FastAPI backend.

## Key Design Decisions

### 1. Architecture
- **Separate Service**: Runs independently on port 3001
- **Direct Database Access**: Queries Neo4j directly (no dependency on FastAPI)
- **Read-Only**: Focused on querying, not modifying the graph
- **Simple & Fast**: Optimized for watsonx agent consumption

### 2. Technology Stack
- **Runtime**: Node.js 18+ with TypeScript
- **Framework**: Express.js 4.x
- **Database**: Neo4j (existing instance via bolt protocol)
- **Validation**: Zod for request validation
- **Documentation**: OpenAPI/Swagger

### 3. Core Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check and database status |
| `/api/types` | GET | List available node types |
| `/api/nodes/:type` | GET | Query nodes by type with pagination |
| `/api/nodes/:id` | GET | Get detailed node information |
| `/api/nodes/:id/relationships` | GET | Get node relationships |
| `/api/search` | GET | Keyword search across nodes |

### 4. Node Types Supported
- `concept` - Abstract ideas and notions
- `framework` - Structured thinking frameworks
- `mental-model` - Mental models and heuristics
- `decision` - Decision records and patterns
- `tool` - Software tools and technologies
- `person` - People mentioned in notes
- `organization` - Organizations and companies

### 5. Relationship Types
- `REFERENCES` - Direct reference/citation
- `EXTENDS` - Builds upon or extends
- `CONTRADICTS` - Contradicts or opposes
- `SIMILAR_TO` - Similar concept
- `RELATED_TO` - General relationship
- `EVOLVES_FROM` - Temporal evolution

## Project Structure

```
watsonx-api/
├── src/
│   ├── index.ts              # Entry point
│   ├── app.ts                # Express configuration
│   ├── config/               # Configuration
│   │   ├── database.ts       # Neo4j connection
│   │   └── environment.ts    # Environment variables
│   ├── routes/               # API routes
│   │   ├── health.routes.ts
│   │   ├── nodes.routes.ts
│   │   ├── search.routes.ts
│   │   └── types.routes.ts
│   ├── controllers/          # Request handlers
│   ├── services/             # Business logic
│   │   ├── neo4j.service.ts
│   │   ├── nodes.service.ts
│   │   └── search.service.ts
│   ├── models/               # TypeScript interfaces
│   ├── middleware/           # Express middleware
│   └── utils/                # Utilities
├── tests/                    # Unit & integration tests
├── docs/                     # Documentation
├── Dockerfile
├── docker-compose.yml
└── package.json
```

## Implementation Phases

### Phase 1: Setup (1.5 hours)
- Initialize Node.js project with TypeScript
- Install dependencies
- Configure environment variables
- Set up project structure

### Phase 2: Core Implementation (3 hours)
- Database connection and service layer
- Data models and validation
- API routes and controllers
- Middleware (error handling, CORS, validation)

### Phase 3: Testing & Documentation (1.5 hours)
- Unit and integration tests
- OpenAPI/Swagger documentation
- Docker configuration
- README and usage examples

**Total Estimated Time**: ~6 hours for MVP

## Key Features

### 1. Simple Query Interface
```bash
# Get all frameworks
GET /api/nodes/framework?limit=10

# Search by keyword
GET /api/search?q=decision+making&type=framework

# Get node details
GET /api/nodes/{id}

# Get relationships
GET /api/nodes/{id}/relationships
```

### 2. Pagination Support
- Configurable limits (max 200 for nodes, 100 for search)
- Offset-based pagination
- Total count included in responses

### 3. Flexible Search
- Search across name, definition, and aliases
- Optional type filtering
- Relevance-based ordering
- Case-insensitive matching

### 4. Relationship Traversal
- Query outgoing, incoming, or both directions
- Filter by relationship type
- Include confidence scores
- Show connected node details

### 5. Error Handling
- Consistent error response format
- Appropriate HTTP status codes
- Detailed error messages
- Request validation

## Integration with watsonx

### Authentication
- **Current**: No authentication (open API)
- **Future**: API key authentication for production

### CORS Configuration
- Configurable allowed origins
- Support for credentials if needed
- Restricted to GET methods (read-only)

### Rate Limiting
- **Current**: No rate limiting
- **Future**: 100 requests/minute per IP

### Response Format
All responses follow consistent JSON structure:
```json
{
  "data": { ... },
  "timestamp": "ISO-8601"
}
```

## Database Schema Assumptions

The API assumes Neo4j contains nodes with these properties:
```cypher
(:Concept {
  id: String (UUID),
  name: String,
  type: String,
  definition: String,
  aliases: [String],
  properties: Map,
  mentions_count: Integer,
  first_seen: String (ISO-8601),
  last_updated: String (ISO-8601),
  source_notes: [String]
})
```

Relationships:
```cypher
(:Concept)-[r:RELATIONSHIP_TYPE {
  confidence: Float,
  strength: Float,
  created_at: String (ISO-8601)
}]->(:Concept)
```

## Performance Considerations

### Query Optimization
- Use parameterized Cypher queries
- Limit result sets appropriately
- Use OPTIONAL MATCH for relationships
- Leverage Neo4j indexes

### Caching Strategy (Future)
- Cache frequently accessed nodes
- Cache node type counts
- Cache common search queries
- Use Redis for distributed caching

### Monitoring
- Request/response logging
- Query performance tracking
- Error rate monitoring
- Database connection health

## Security Considerations

### Input Validation
- Validate all query parameters with Zod
- Sanitize search keywords
- Validate UUID formats
- Limit result set sizes

### Error Handling
- Don't expose internal errors
- Log detailed errors server-side
- Return generic error messages
- Include error codes for debugging

### CORS & Headers
- Helmet.js for security headers
- Configurable CORS origins
- Rate limiting (future)
- Request size limits

## Deployment

### Docker Support
- Multi-stage build for optimization
- Alpine-based image for small size
- Health check configuration
- Environment variable support

### Integration with Existing Stack
```yaml
# Add to existing docker-compose.yml
watsonx-api:
  build: ./watsonx-api
  ports:
    - "3001:3001"
  environment:
    - NEO4J_URI=bolt://neo4j:7687
  depends_on:
    - neo4j
  networks:
    - ai-brain-network
```

## Documentation Deliverables

1. **WATSONX_API_PLAN.md** ✅
   - Complete API specification
   - Endpoint details
   - Data models
   - Configuration

2. **WATSONX_API_IMPLEMENTATION_GUIDE.md** ✅
   - Step-by-step implementation
   - Code examples
   - Phase-by-phase breakdown
   - Testing strategy

3. **WATSONX_API_EXAMPLES.md** ✅
   - Usage examples
   - Common use cases
   - Integration examples
   - Error handling

4. **WATSONX_API_SUMMARY.md** ✅ (this document)
   - High-level overview
   - Key decisions
   - Implementation timeline

## Next Steps

### Ready to Implement?

The planning phase is complete. You can now:

1. **Review the Plan**: Check all documentation files
2. **Ask Questions**: Clarify any unclear aspects
3. **Switch to Code Mode**: Begin implementation
4. **Follow the Guide**: Use the implementation guide as a roadmap

### Recommended Approach

1. Start with Phase 1 (Setup) from the implementation guide
2. Implement core functionality (Phases 2-3)
3. Test with real Neo4j data
4. Add documentation and Docker support
5. Deploy and integrate with watsonx

### Questions to Consider

- Do you have access to the Neo4j instance?
- What are the Neo4j connection credentials?
- Should we add authentication now or later?
- Any specific watsonx integration requirements?

## Success Criteria

The API will be considered complete when:

- ✅ All 6 core endpoints are implemented
- ✅ Connects successfully to Neo4j
- ✅ Returns properly formatted JSON responses
- ✅ Handles errors gracefully
- ✅ Includes basic tests
- ✅ Has OpenAPI documentation
- ✅ Can be deployed via Docker
- ✅ watsonx agents can successfully query the graph

## Estimated Effort

- **Planning**: ✅ Complete (~1 hour)
- **Implementation**: ~6 hours
- **Testing**: ~1 hour
- **Documentation**: ~0.5 hours
- **Deployment**: ~0.5 hours
- **Total**: ~9 hours from start to production-ready

---

**Status**: Planning Complete ✅  
**Next Phase**: Implementation  
**Ready to Code**: Yes