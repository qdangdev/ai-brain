const express = require('express');
const router = express.Router();
const dataService = require('../services/dataService');

// GET /nodes - Query nodes with optional filters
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

// Made with Bob
