# watsonx API - Usage Examples

Quick reference guide for watsonx agents to query the knowledge graph.

## Base URL

```
http://localhost:3001
```

## Authentication

Currently no authentication required. Future versions may include API key authentication.

## Common Response Format

### Success Response
```json
{
  "data": { ... },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Response
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "status": 400,
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

## API Endpoints

### 1. Health Check

Check if the API is running and database is connected.

```bash
curl http://localhost:3001/health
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

---

### 2. List Available Node Types

Get all available node types and their counts.

```bash
curl http://localhost:3001/api/types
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
    }
  ]
}
```

---

### 3. Query Nodes by Type

Retrieve all nodes of a specific type with pagination.

#### Get All Frameworks
```bash
curl "http://localhost:3001/api/nodes/framework?limit=10&offset=0"
```

#### Get All Concepts
```bash
curl "http://localhost:3001/api/nodes/concept?limit=20&offset=0"
```

#### Get Mental Models
```bash
curl "http://localhost:3001/api/nodes/mental-model?limit=15&offset=0"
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
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "name": "First Principles Thinking",
      "type": "framework",
      "definition": "A reasoning method that breaks down complex problems into fundamental truths and rebuilds solutions from the ground up.",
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
      }
    }
  ]
}
```

**Query Parameters:**
- `limit` (optional): Number of results (1-200, default: 50)
- `offset` (optional): Pagination offset (default: 0)

**Valid Node Types:**
- `concept` - Abstract ideas and notions
- `framework` - Structured thinking frameworks
- `mental-model` - Mental models and heuristics
- `decision` - Decision records and patterns
- `tool` - Software tools and technologies
- `person` - People mentioned in notes
- `organization` - Organizations and companies

---

### 4. Search by Keyword

Search across all nodes using keywords.

#### Simple Search
```bash
curl "http://localhost:3001/api/search?q=decision+making"
```

#### Search with Type Filter
```bash
curl "http://localhost:3001/api/search?q=systems&type=framework&limit=10"
```

#### Search for Specific Concept
```bash
curl "http://localhost:3001/api/search?q=first+principles"
```

**Response:**
```json
{
  "query": "decision making",
  "type": null,
  "count": 3,
  "results": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "name": "First Principles Thinking",
      "type": "framework",
      "definition": "A reasoning method for decision making...",
      "relevance_score": 0.95,
      "matched_fields": ["name", "definition"],
      "properties": {
        "domain": "problem-solving"
      }
    }
  ]
}
```

**Query Parameters:**
- `q` (required): Search keyword(s)
- `type` (optional): Filter by node type
- `limit` (optional): Max results (1-100, default: 20)

**Search Tips:**
- Use `+` for multiple keywords: `decision+making`
- Search is case-insensitive
- Searches across: name, definition, and aliases
- Results ordered by relevance (name matches first)

---

### 5. Get Node Details

Retrieve complete information about a specific node.

```bash
curl http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000
```

**Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "First Principles Thinking",
  "type": "framework",
  "definition": "A reasoning method that breaks down complex problems into fundamental truths and rebuilds solutions from the ground up.",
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

---

### 6. Get Node Relationships

Retrieve all relationships for a specific node.

#### Get All Relationships
```bash
curl http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000/relationships
```

#### Get Outgoing Relationships Only
```bash
curl "http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000/relationships?direction=outgoing"
```

#### Get Specific Relationship Type
```bash
curl "http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000/relationships?type=EXTENDS"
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
    },
    {
      "id": "rel-uuid-2",
      "type": "RELATED_TO",
      "direction": "outgoing",
      "target": {
        "id": "target-uuid-2",
        "name": "Systems Thinking",
        "type": "framework"
      },
      "confidence": 0.85,
      "properties": {
        "strength": 0.7,
        "created_at": "2024-01-14T09:00:00Z"
      }
    }
  ],
  "count": 5
}
```

**Query Parameters:**
- `direction` (optional): "outgoing", "incoming", or "both" (default: "both")
- `type` (optional): Filter by relationship type

**Relationship Types:**
- `REFERENCES` - Direct reference/citation
- `EXTENDS` - Builds upon or extends
- `CONTRADICTS` - Contradicts or opposes
- `SIMILAR_TO` - Similar concept
- `RELATED_TO` - General relationship
- `EVOLVES_FROM` - Temporal evolution

---

## Common Use Cases for watsonx Agents

### Use Case 1: Find All Decision-Making Frameworks

```bash
# Step 1: Get all frameworks
curl "http://localhost:3001/api/nodes/framework?limit=50"

# Step 2: Search for decision-related ones
curl "http://localhost:3001/api/search?q=decision&type=framework"
```

### Use Case 2: Explore a Concept and Its Connections

```bash
# Step 1: Search for the concept
curl "http://localhost:3001/api/search?q=first+principles"

# Step 2: Get full details (use ID from search result)
curl http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000

# Step 3: Get all related concepts
curl http://localhost:3001/api/nodes/550e8400-e29b-41d4-a716-446655440000/relationships
```

### Use Case 3: Find Related Mental Models

```bash
# Step 1: Get all mental models
curl "http://localhost:3001/api/nodes/mental-model?limit=100"

# Step 2: For each model, get relationships to find connections
curl http://localhost:3001/api/nodes/{id}/relationships?type=SIMILAR_TO
```

### Use Case 4: Build a Knowledge Map

```bash
# Step 1: Get all node types and counts
curl http://localhost:3001/api/types

# Step 2: For each type, get all nodes
curl "http://localhost:3001/api/nodes/concept?limit=200"
curl "http://localhost:3001/api/nodes/framework?limit=200"

# Step 3: For key nodes, get relationships
curl http://localhost:3001/api/nodes/{id}/relationships
```

---

## Error Handling

### Common Error Codes

| Code | Status | Description |
|------|--------|-------------|
| `INVALID_NODE_TYPE` | 400 | Invalid node type provided |
| `INVALID_PARAMETERS` | 400 | Invalid query parameters |
| `NODE_NOT_FOUND` | 404 | Node with specified ID not found |
| `INTERNAL_SERVER_ERROR` | 500 | Server error occurred |
| `DATABASE_ERROR` | 503 | Database connection failed |

### Example Error Response

```json
{
  "error": {
    "code": "NODE_NOT_FOUND",
    "message": "Node with id '550e8400-e29b-41d4-a716-446655440000' not found",
    "status": 404,
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

---

## Rate Limiting

Current implementation has no rate limiting. Future versions may include:
- 100 requests per minute per IP
- Higher limits for authenticated requests

---

## Best Practices for watsonx Agents

1. **Check Health First**: Always verify API is available before making requests
2. **Use Type Filters**: When searching, use type filters to narrow results
3. **Paginate Large Results**: Use limit/offset for large datasets
4. **Cache Results**: Cache frequently accessed nodes to reduce API calls
5. **Handle Errors Gracefully**: Always check for error responses
6. **Use Specific Searches**: More specific keywords return better results

---

## Integration Example (Python)

```python
import requests

class KnowledgeGraphClient:
    def __init__(self, base_url="http://localhost:3001"):
        self.base_url = base_url
    
    def search(self, keyword, node_type=None, limit=20):
        params = {"q": keyword, "limit": limit}
        if node_type:
            params["type"] = node_type
        
        response = requests.get(f"{self.base_url}/api/search", params=params)
        return response.json()
    
    def get_node(self, node_id):
        response = requests.get(f"{self.base_url}/api/nodes/{node_id}")
        return response.json()
    
    def get_relationships(self, node_id, direction="both"):
        params = {"direction": direction}
        response = requests.get(
            f"{self.base_url}/api/nodes/{node_id}/relationships",
            params=params
        )
        return response.json()

# Usage
client = KnowledgeGraphClient()

# Search for frameworks
results = client.search("decision making", node_type="framework")

# Get details of first result
if results["results"]:
    node_id = results["results"][0]["id"]
    details = client.get_node(node_id)
    relationships = client.get_relationships(node_id)
```

---

## Support

For issues or questions:
- Check API health: `GET /health`
- Review error messages in responses
- Verify Neo4j database is running and accessible
- Check logs for detailed error information