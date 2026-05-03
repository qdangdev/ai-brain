const express = require('express');
const router = express.Router();
const dataService = require('../services/dataService');

// GET /graph - Return the complete knowledge graph
router.get('/', (req, res, next) => {
  try {
    const graph = dataService.getGraph();
    res.json(graph);
  } catch (error) {
    next(error);
  }
});

module.exports = router;

// Made with Bob
