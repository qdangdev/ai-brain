# Knowledge Graph API

A simple Express.js REST API for querying the knowledge graph generated from markdown notes.

## Quick Start

### Installation

```bash
cd api
npm install
```

### Start the Server

```bash
# Development mode (with auto-reload)
npm run dev

# Production mode
npm start
```

The server will start on `http://localhost:3001`

## Web Interface

Open your browser and navigate to:
```
http://localhost:3001
```

The web interface provides:
- **Search box** - Search across all nodes by keyword
- **Type filters** - Filter by framework, concept, or decision
- **Card view** - Visual display of nodes with metadata
- **Real-time search** - Instant results as you type
- **Node details** - Click any card to see full information

## API Endpoints

### 1. Health Check

Check if the API is running and data is loaded.

```bash
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-05-03T05:57:00Z",
  "data_file": "knowledge-graph.json",
  "data_loaded": true,
  "stats": {
    "total_nodes": 13,
    "total_edges": 1,
    "node_types": {
      "framework": 8,
      "concept": 5
    }
  }
}
```

### 2. Query Nodes

Query nodes with optional filters.

```bash
GET /nodes?type=<type>&keyword=<keyword>
```

**Query Parameters:**
- `type` (optional): Filter by node type (e.g., "concept", "framework")
- `keyword` (optional): Search in name, content, and tags

**Examples:**

```bash
# Get all nodes
curl http://localhost:3001/nodes

# Get all frameworks
curl http://localhost:3001/nodes?type=framework

# Get all concepts
curl http://localhost:3001/nodes?type=concept

# Search by keyword
curl http://localhost:3001/nodes?keyword=thinking

# Combine filters
curl "http://localhost:3001/nodes?type=framework&keyword=decision"
```

**Response:**
```json
{
  "count": 5,
  "nodes": [
    {
      "id": "94bec2e3-f24e-473a-b4fe-19d3205cff6d",
      "name": "First Principles Thinking",
      "type": "framework",
      "content": "First principles thinking is a reasoning method...",
      "metadata": {
        "level": 1,
        "tags": ["decision-making", "mental-models", "problem-solving"],
        "date": "2024-01-15",
        "word_count": 24
      },
      "source_file": "sample-framework.md"
    }
  ]
}
```

### 3. Get Full Graph

Return the complete knowledge graph with all nodes and edges.

```bash
GET /graph
```

**Example:**
```bash
curl http://localhost:3001/graph
```

**Response:**
```json
{
  "version": "1.0",
  "generated_at": "2026-05-02T22:46:09.645188",
  "stats": {
    "total_nodes": 13,
    "total_edges": 1,
    "node_types": {
      "framework": 8,
      "concept": 5
    }
  },
  "nodes": [...],
  "edges": [...]
}
```

### 4. Trigger Ingestion

Trigger the Python ingestion pipeline to process markdown files.

```bash
POST /ingest
```

**Request Body (optional):**
```json
{
  "input_dir": "inputs",
  "output_file": "knowledge-graph.json"
}
```

**Example:**
```bash
curl -X POST http://localhost:3001/ingest \
  -H "Content-Type: application/json" \
  -d '{"input_dir": "inputs", "output_file": "knowledge-graph.json"}'
```

**Response:**
```json
{
  "status": "success",
  "message": "Ingestion pipeline completed successfully",
  "stats": {
    "total_nodes": 15,
    "total_edges": 2,
    "node_types": {
      "framework": 10,
      "concept": 5
    }
  },
  "output": "Processing files...\nGenerated knowledge graph..."
}
```

## Usage Examples

### Example 1: Find All Decision-Making Frameworks

```bash
# Search for decision-making related content
curl "http://localhost:3001/nodes?keyword=decision&type=framework"
```

### Example 2: Get All Concepts

```bash
# Get all concept nodes
curl http://localhost:3001/nodes?type=concept
```

### Example 3: Search Across All Content

```bash
# Search for "thinking" in all nodes
curl http://localhost:3001/nodes?keyword=thinking
```

### Example 4: Full Workflow

```bash
# 1. Add new markdown files to inputs/
# 2. Trigger ingestion
curl -X POST http://localhost:3001/ingest

# 3. Query the updated graph
curl http://localhost:3001/nodes?type=framework

# 4. Get full graph data
curl http://localhost:3001/graph
```

## Integration with watsonx

This API is designed to be consumed by watsonx agents. Example integration:

```python
import requests

class KnowledgeGraphClient:
    def __init__(self, base_url="http://localhost:3001"):
        self.base_url = base_url
    
    def search_nodes(self, keyword=None, node_type=None):
        params = {}
        if keyword:
            params['keyword'] = keyword
        if node_type:
            params['type'] = node_type
        
        response = requests.get(f"{self.base_url}/nodes", params=params)
        return response.json()
    
    def get_graph(self):
        response = requests.get(f"{self.base_url}/graph")
        return response.json()
    
    def trigger_ingestion(self):
        response = requests.post(f"{self.base_url}/ingest")
        return response.json()

# Usage
client = KnowledgeGraphClient()

# Search for frameworks
frameworks = client.search_nodes(node_type="framework")
print(f"Found {frameworks['count']} frameworks")

# Search by keyword
results = client.search_nodes(keyword="decision making")
for node in results['nodes']:
    print(f"- {node['name']} ({node['type']})")
```

## Error Handling

All errors return a consistent format:

```json
{
  "error": {
    "message": "Error description",
    "status": 500,
    "timestamp": "2026-05-03T05:57:00Z"
  }
}
```

**Common Error Codes:**
- `500` - Internal server error (e.g., failed to load data)
- `503` - Service unavailable (e.g., data file not found)

## Project Structure

```
api/
├── server.js              # Main Express server
├── routes/
│   ├── nodes.js          # Node query routes
│   ├── graph.js          # Graph routes
│   └── ingest.js         # Ingestion routes
├── services/
│   └── dataService.js    # Data loading and querying
├── middleware/
│   └── errorHandler.js   # Error handling
├── package.json
└── README.md
```

## Configuration

### Environment Variables

Create a `.env` file (optional):

```bash
PORT=3001
NODE_ENV=development
```

### CORS

CORS is enabled for all origins by default. To restrict origins, modify `server.js`:

```javascript
app.use(cors({
  origin: 'https://your-watsonx-domain.com'
}));
```

## Development

### Running in Development Mode

```bash
npm run dev
```

This uses `nodemon` to automatically restart the server when files change.

### Testing Endpoints

Use the provided curl examples or tools like Postman to test endpoints.

### Adding New Endpoints

1. Create a new route file in `routes/`
2. Import and use it in `server.js`
3. Update this README with documentation

## Troubleshooting

### Server won't start

**Problem:** `Error: Failed to load knowledge graph data`

**Solution:** Ensure `knowledge-graph.json` exists in the parent directory. Run the Python ingestion pipeline first:

```bash
cd ..
python ingest_pipeline.py --input inputs --output knowledge-graph.json
```

### Ingestion fails

**Problem:** POST /ingest returns error

**Solution:** 
- Ensure Python is installed and accessible
- Verify `ingest_pipeline.py` exists in parent directory
- Check that input markdown files are valid

### No results from queries

**Problem:** Queries return empty results

**Solution:**
- Verify data is loaded: `curl http://localhost:3001/health`
- Check filter parameters are correct
- Ensure markdown files have been ingested

## Production Deployment

### Using PM2

```bash
npm install -g pm2
pm2 start server.js --name knowledge-graph-api
pm2 save
pm2 startup
```

### Using Docker

Create `Dockerfile`:

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
EXPOSE 3001
CMD ["node", "server.js"]
```

Build and run:

```bash
docker build -t knowledge-graph-api .
docker run -p 3001:3001 -v $(pwd)/../knowledge-graph.json:/app/../knowledge-graph.json knowledge-graph-api
```

## License

MIT

## Support

For issues or questions, check the main project README or open an issue.