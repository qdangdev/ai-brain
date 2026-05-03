# Simple Express API for Knowledge Graph - Implementation Plan

## Overview

A lightweight Express.js REST API that reads from `knowledge-graph.json` and provides query endpoints for watsonx agents.

## Architecture

```
┌─────────────────┐
│  watsonx Agent  │
└────────┬────────┘
         │ HTTP
         ▼
┌─────────────────┐
│  Express API    │
│  (Port 3001)    │
└────────┬────────┘
         │ Read
         ▼
┌─────────────────┐      ┌──────────────┐
│knowledge-graph  │◄─────│   Python     │
│    .json        │      │   Pipeline   │
└─────────────────┘      └──────────────┘
```

## API Endpoints

### 1. GET /nodes
Query nodes with optional filters.

**Query Parameters:**
- `type` (optional): Filter by node type (e.g., "concept", "framework")
- `keyword` (optional): Search in name and content

**Examples:**
```bash
# Get all nodes
GET /nodes

# Get all frameworks
GET /nodes?type=framework

# Search by keyword
GET /nodes?keyword=hormozi

# Combine filters
GET /nodes?type=concept&keyword=thinking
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
      "content": "First principles thinking is...",
      "metadata": {
        "level": 1,
        "tags": ["decision-making", "mental-models"],
        "date": "2024-01-15",
        "word_count": 24
      },
      "source_file": "sample-framework.md"
    }
  ]
}
```

### 2. GET /graph
Return the complete knowledge graph.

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

### 3. POST /ingest
Trigger the Python ingestion pipeline.

**Request Body:**
```json
{
  "input_dir": "inputs",
  "output_file": "knowledge-graph.json"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Ingestion pipeline completed",
  "stats": {
    "files_processed": 5,
    "nodes_created": 13,
    "edges_created": 1
  }
}
```

### 4. GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-05-03T05:53:00Z",
  "data_file": "knowledge-graph.json",
  "data_loaded": true
}
```

## Project Structure

```
api/
├── server.js              # Main Express server
├── routes/
│   ├── nodes.js          # Node query routes
│   ├── graph.js          # Graph routes
│   └── ingest.js         # Ingestion routes
├── services/
│   ├── dataService.js    # Read/parse knowledge-graph.json
│   └── ingestService.js  # Trigger Python pipeline
├── middleware/
│   ├── cors.js           # CORS configuration
│   └── errorHandler.js   # Error handling
├── package.json
└── README.md
```

## Implementation Steps

### Step 1: Initialize Project
```bash
mkdir api
cd api
npm init -y
npm install express cors
npm install --save-dev nodemon
```

### Step 2: Create Data Service
File: `services/dataService.js`
```javascript
const fs = require('fs');
const path = require('path');

class DataService {
  constructor() {
    this.dataPath = path.join(__dirname, '../../knowledge-graph.json');
    this.data = null;
  }

  loadData() {
    try {
      const rawData = fs.readFileSync(this.dataPath, 'utf8');
      this.data = JSON.parse(rawData);
      return this.data;
    } catch (error) {
      console.error('Error loading data:', error);
      throw new Error('Failed to load knowledge graph data');
    }
  }

  getGraph() {
    if (!this.data) this.loadData();
    return this.data;
  }

  getNodes(filters = {}) {
    if (!this.data) this.loadData();
    
    let nodes = this.data.nodes;

    // Filter by type
    if (filters.type) {
      nodes = nodes.filter(node => 
        node.type.toLowerCase() === filters.type.toLowerCase()
      );
    }

    // Filter by keyword
    if (filters.keyword) {
      const keyword = filters.keyword.toLowerCase();
      nodes = nodes.filter(node => 
        node.name.toLowerCase().includes(keyword) ||
        node.content.toLowerCase().includes(keyword)
      );
    }

    return {
      count: nodes.length,
      nodes: nodes
    };
  }

  reloadData() {
    this.data = null;
    return this.loadData();
  }
}

module.exports = new DataService();
```

### Step 3: Create Routes
File: `routes/nodes.js`
```javascript
const express = require('express');
const router = express.Router();
const dataService = require('../services/dataService');

router.get('/', (req, res, next) => {
  try {
    const { type, keyword } = req.query;
    const result = dataService.getNodes({ type, keyword });
    res.json(result);
  } catch (error) {
    next(error);
  }
});

module.exports = router;
```

File: `routes/graph.js`
```javascript
const express = require('express');
const router = express.Router();
const dataService = require('../services/dataService');

router.get('/', (req, res, next) => {
  try {
    const graph = dataService.getGraph();
    res.json(graph);
  } catch (error) {
    next(error);
  }
});

module.exports = router;
```

File: `routes/ingest.js`
```javascript
const express = require('express');
const router = express.Router();
const { exec } = require('child_process');
const dataService = require('../services/dataService');

router.post('/', (req, res, next) => {
  const { input_dir = 'inputs', output_file = 'knowledge-graph.json' } = req.body;

  // Execute Python pipeline
  const command = `python ingest_pipeline.py --input ${input_dir} --output ${output_file}`;
  
  exec(command, (error, stdout, stderr) => {
    if (error) {
      return res.status(500).json({
        status: 'error',
        message: 'Ingestion pipeline failed',
        error: stderr
      });
    }

    // Reload data after ingestion
    try {
      const newData = dataService.reloadData();
      res.json({
        status: 'success',
        message: 'Ingestion pipeline completed',
        stats: newData.stats
      });
    } catch (err) {
      next(err);
    }
  });
});

module.exports = router;
```

### Step 4: Create Main Server
File: `server.js`
```javascript
const express = require('express');
const cors = require('cors');
const nodesRouter = require('./routes/nodes');
const graphRouter = require('./routes/graph');
const ingestRouter = require('./routes/ingest');

const app = express();
const PORT = process.env.PORT || 3001;

// Middleware
app.use(cors());
app.use(express.json());

// Routes
app.get('/health', (req, res) => {
  res.json({
    status: 'healthy',
    timestamp: new Date().toISOString(),
    data_file: 'knowledge-graph.json',
    data_loaded: true
  });
});

app.use('/nodes', nodesRouter);
app.use('/graph', graphRouter);
app.use('/ingest', ingestRouter);

// Error handling
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({
    error: {
      message: err.message || 'Internal server error',
      status: 500
    }
  });
});

// Start server
app.listen(PORT, () => {
  console.log(`API server running on http://localhost:${PORT}`);
  console.log(`Health check: http://localhost:${PORT}/health`);
});
```

### Step 5: Update package.json
```json
{
  "name": "knowledge-graph-api",
  "version": "1.0.0",
  "description": "REST API for querying knowledge graph",
  "main": "server.js",
  "scripts": {
    "start": "node server.js",
    "dev": "nodemon server.js"
  },
  "dependencies": {
    "express": "^4.18.2",
    "cors": "^2.8.5"
  },
  "devDependencies": {
    "nodemon": "^3.0.2"
  }
}
```

## Usage Examples

### Start the API
```bash
cd api
npm install
npm run dev
```

### Query Examples

**Get all nodes:**
```bash
curl http://localhost:3001/nodes
```

**Get frameworks only:**
```bash
curl http://localhost:3001/nodes?type=framework
```

**Search by keyword:**
```bash
curl http://localhost:3001/nodes?keyword=thinking
```

**Get full graph:**
```bash
curl http://localhost:3001/graph
```

**Trigger ingestion:**
```bash
curl -X POST http://localhost:3001/ingest \
  -H "Content-Type: application/json" \
  -d '{"input_dir": "inputs", "output_file": "knowledge-graph.json"}'
```

**Health check:**
```bash
curl http://localhost:3001/health
```

## Testing Strategy

### Manual Testing
1. Start the server
2. Test each endpoint with curl
3. Verify responses match expected format
4. Test error cases (invalid filters, missing data)

### Integration with Python Pipeline
1. Add new markdown file to `inputs/`
2. Call POST `/ingest`
3. Verify new nodes appear in GET `/nodes`
4. Check GET `/graph` includes new data

## Deployment Considerations

### Environment Variables
```bash
PORT=3001
NODE_ENV=production
DATA_PATH=../knowledge-graph.json
```

### Docker Support (Optional)
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
EXPOSE 3001
CMD ["node", "server.js"]
```

## Success Criteria

- ✅ All 4 endpoints working correctly
- ✅ Filters (type, keyword) work as expected
- ✅ POST /ingest triggers Python pipeline
- ✅ CORS enabled for cross-origin requests
- ✅ Error handling for missing data
- ✅ Simple to run and test locally

## Estimated Implementation Time

- Setup & basic structure: 30 minutes
- Implement endpoints: 1 hour
- Testing & debugging: 30 minutes
- Documentation: 30 minutes
- **Total: ~2.5 hours**

This is a much simpler approach than the original Neo4j-based plan, perfect for getting started quickly!