const express = require('express');
const cors = require('cors');
const path = require('path');
const nodesRouter = require('./routes/nodes');
const graphRouter = require('./routes/graph');
const ingestRouter = require('./routes/ingest');
const errorHandler = require('./middleware/errorHandler');
const dataService = require('./services/dataService');

const app = express();
const PORT = process.env.PORT || 3001;

// Middleware
app.use(cors()); // Enable CORS for all routes
app.use(express.json()); // Parse JSON request bodies
app.use(express.static(path.join(__dirname, 'public'))); // Serve static files

// Request logging middleware
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
  next();
});

// Health check endpoint
app.get('/health', (req, res) => {
  try {
    const stats = dataService.getStats();
    res.json({
      status: 'healthy',
      timestamp: new Date().toISOString(),
      data_file: 'knowledge-graph.json',
      data_loaded: true,
      stats: stats
    });
  } catch (error) {
    res.status(503).json({
      status: 'unhealthy',
      timestamp: new Date().toISOString(),
      data_file: 'knowledge-graph.json',
      data_loaded: false,
      error: error.message
    });
  }
});

// API Routes
app.use('/nodes', nodesRouter);
app.use('/graph', graphRouter);
app.use('/ingest', ingestRouter);

// OpenAPI spec endpoint
app.get('/openapi.json', (req, res) => {
  res.sendFile(path.join(__dirname, 'openapi.json'));
});

// Root endpoint
app.get('/', (req, res) => {
  res.json({
    message: 'Knowledge Graph API',
    version: '1.0.0',
    endpoints: {
      health: 'GET /health',
      nodes: 'GET /nodes?type=<type>&keyword=<keyword>',
      graph: 'GET /graph',
      ingest: 'POST /ingest',
      openapi: 'GET /openapi.json'
    },
    documentation: 'See README.md for full API documentation'
  });
});

// Error handling middleware (must be last)
app.use(errorHandler);

// Start server
app.listen(PORT, () => {
  console.log('='.repeat(50));
  console.log('Knowledge Graph API Server');
  console.log('='.repeat(50));
  console.log(`Server running on: http://localhost:${PORT}`);
  console.log(`Health check: http://localhost:${PORT}/health`);
  console.log(`API endpoints:`);
  console.log(`  - GET  /nodes?type=<type>&keyword=<keyword>`);
  console.log(`  - GET  /graph`);
  console.log(`  - POST /ingest`);
  console.log('='.repeat(50));
  
  // Load initial data
  try {
    dataService.loadData();
    console.log('✓ Knowledge graph data loaded successfully');
  } catch (error) {
    console.error('✗ Failed to load knowledge graph data:', error.message);
  }
  console.log('='.repeat(50));
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('SIGTERM received, shutting down gracefully...');
  process.exit(0);
});

process.on('SIGINT', () => {
  console.log('\nSIGINT received, shutting down gracefully...');
  process.exit(0);
});

// Made with Bob
