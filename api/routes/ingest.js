const express = require('express');
const router = express.Router();
const { exec } = require('child_process');
const path = require('path');
const dataService = require('../services/dataService');

// POST /ingest - Trigger the Python ingestion pipeline
router.post('/', (req, res, next) => {
  const { input_dir = 'inputs', output_file = 'knowledge-graph.json' } = req.body;

  // Build the command to run the Python pipeline
  const projectRoot = path.join(__dirname, '../..');
  const command = `cd ${projectRoot} && python ingest_pipeline.py --input ${input_dir} --output ${output_file}`;
  
  console.log(`Executing ingestion pipeline: ${command}`);

  exec(command, (error, stdout, stderr) => {
    if (error) {
      console.error('Ingestion pipeline error:', stderr);
      return res.status(500).json({
        status: 'error',
        message: 'Ingestion pipeline failed',
        error: stderr || error.message
      });
    }

    console.log('Ingestion pipeline output:', stdout);

    // Reload data after successful ingestion
    try {
      const newData = dataService.reloadData();
      res.json({
        status: 'success',
        message: 'Ingestion pipeline completed successfully',
        stats: newData.stats,
        output: stdout
      });
    } catch (err) {
      next(err);
    }
  });
});

module.exports = router;

// Made with Bob
