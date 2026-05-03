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
      console.log(`Loaded knowledge graph: ${this.data.stats.total_nodes} nodes, ${this.data.stats.total_edges} edges`);
      return this.data;
    } catch (error) {
      console.error('Error loading data:', error.message);
      throw new Error('Failed to load knowledge graph data');
    }
  }

  getGraph() {
    if (!this.data) this.loadData();
    return this.data;
  }

  getNodes(filters = {}) {
    if (!this.data) this.loadData();
    
    let nodes = [...this.data.nodes]; // Create a copy

    // Filter by type
    if (filters.type) {
      const typeFilter = filters.type.toLowerCase();
      nodes = nodes.filter(node => 
        node.type.toLowerCase() === typeFilter
      );
    }

    // Filter by keyword (search in name and content)
    if (filters.keyword) {
      const keyword = filters.keyword.toLowerCase();
      nodes = nodes.filter(node => {
        const nameMatch = node.name.toLowerCase().includes(keyword);
        const contentMatch = node.content.toLowerCase().includes(keyword);
        const tagsMatch = node.metadata.tags && 
          node.metadata.tags.some(tag => tag.toLowerCase().includes(keyword));
        return nameMatch || contentMatch || tagsMatch;
      });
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

  getStats() {
    if (!this.data) this.loadData();
    return this.data.stats;
  }
}

module.exports = new DataService();

// Made with Bob
