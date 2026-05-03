# AI Brain - Personal Knowledge Graph

A comprehensive system for storing notes, frameworks, and thinking patterns in a knowledge graph that enables AI to reason and generate content in your unique style.

## Overview

AI Brain transforms your markdown notes into an intelligent knowledge graph that:
- **Captures** your thoughts, frameworks, and mental models
- **Connects** related concepts through semantic relationships
- **Learns** your writing style and thinking patterns
- **Generates** content that matches your voice and reasoning approach
- **Assists** with decisions by referencing your past thinking

## Key Features

### 📝 Knowledge Capture
- Rich markdown note editor with frontmatter support
- Automatic entity extraction (concepts, frameworks, mental models)
- Wikilink-style connections between notes
- Tag and category management

### 🕸️ Knowledge Graph
- Visual graph explorer with interactive navigation
- Multiple relationship types (references, influences, contradicts, extends)
- Semantic similarity detection
- Temporal tracking of idea evolution

### 🤖 AI Integration
- Writing style analysis and learning
- Content generation in your voice
- Semantic search across all notes
- Decision support based on past thinking patterns
- Workflow memory extraction

### 🎯 Workflow Memories
- Automatic detection of thinking patterns
- Decision framework extraction
- Mental model identification
- Reusable cognitive templates

## Architecture

### Technology Stack

**Backend:**
- FastAPI (Python) - High-performance async API
- PostgreSQL + pgvector - Relational data + vector embeddings
- Neo4j - Graph database for relationship queries
- Redis - Caching and session management

**Frontend:**
- Next.js 14+ - React framework with App Router
- TypeScript - Type-safe development
- shadcn/ui + Tailwind - Modern UI components
- React Flow - Interactive graph visualization

**AI/ML:**
- OpenAI API - LLM and embeddings
- text-embedding-3-large - Semantic search
- Custom style analysis - Writing pattern detection

**Query API:**
- Express.js - Simple REST API for watsonx agents
- JSON file storage - Lightweight data access
- CORS enabled - Cross-origin support

## Project Structure

├── api/              # Express.js REST API
│   ├── routes/       # API endpoints
│   ├── services/     # Data access layer
│   └── middleware/   # CORS, error handling
│
```
ai-brain/
├── backend/          # FastAPI backend service
│   ├── app/
│   │   ├── api/      # REST API endpoints
│   │   ├── ingestion/# Markdown processing pipeline
│   │   ├── services/ # Business logic
│   │   ├── models/   # Database models
│   │   └── ai/       # AI/ML integration
│   └── tests/        # Backend tests
│
├── frontend/         # Next.js web application
│   ├── src/
│   │   ├── app/      # Next.js pages
│   │   ├── components/# React components
│   │   ├── hooks/    # Custom hooks
│   │   └── store/    # State management
│   └── tests/        # Frontend tests
├── inputs/           # Sample markdown notes
├── knowledge-graph.json  # Generated graph data
│
├── data/             # Local data storage
│   ├── notes/        # Raw markdown notes
│   └── exports/      # JSON exports
│
├── config/           # Configuration files
└── docs/             # Documentation
```

- **[Query API](api/README.md)** - Express.js REST API for watsonx agents
## Documentation

- **[Architecture](docs/ARCHITECTURE.md)** - System design and technology decisions
- **[Ingestion Pipeline](docs/INGESTION_PIPELINE.md)** - How notes are processed into the knowledge graph
- **[Project Structure](docs/PROJECT_STRUCTURE.md)** - Complete folder layout and file organization
- **[API Documentation](docs/API.md)** - API endpoints and usage (coming soon)
- **[Development Guide](docs/DEVELOPMENT.md)** - Setup and development workflow (coming soon)

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for frontend development)
- Python 3.11+ (for backend development)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ai-brain
```

2. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

3. **Start services with Docker Compose**
```bash
docker-compose up -d
```

4. **Initialize the database**
```bash
docker-compose exec backend python scripts/init_db.py
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Development Mode

**Backend:**
```bash
cd backend
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Usage

### 1. Add Notes

Create markdown notes in `data/notes/` with frontmatter:

```markdown
---
title: "First Principles Thinking"
tags: [decision-making, mental-models]
date: 2024-01-15
type: framework
---

# First Principles Thinking

Break down complex problems into fundamental truths.

## Steps
1. Identify assumptions
2. Break down to basics
3. Rebuild from ground up

Related: [[Socratic Method]], [[Systems Thinking]]
```

### 2. Ingest Notes

```bash
# Single note
curl -X POST http://localhost:8000/api/v1/notes/ingest \
  -F "file=@data/notes/my-note.md"

# Batch ingest
python backend/scripts/batch_ingest.py data/notes/
```

### 3. Explore the Graph

Visit http://localhost:3000/graph to:
- Visualize concept relationships
- Filter by node type or relationship
- Zoom and pan through your knowledge
- Click nodes to see details

### 4. Search Your Knowledge

Use semantic search to find relevant notes:
```bash
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "how do I make decisions?", "limit": 10}'
```

### 5. Generate Content

Ask AI to generate content in your style:
```bash
curl -X POST http://localhost:8000/api/v1/ai/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a blog post about decision-making",
    "style": "analytical",
    "length": "medium"
  }'
```

## Ingestion Pipeline

The system processes markdown notes through a multi-stage pipeline:

1. **Parse** - Extract markdown structure and frontmatter
2. **Extract Metadata** - Identify title, tags, dates, structure
3. **Extract Concepts** - Use NER, keyword extraction, and wikilinks
4. **Detect Relationships** - Find explicit and implicit connections
5. **Extract Workflows** - Identify thinking patterns and decision frameworks
6. **Generate Embeddings** - Create vector representations for semantic search
7. **Store** - Save to PostgreSQL and sync to Neo4j

See [Ingestion Pipeline Documentation](docs/INGESTION_PIPELINE.md) for details.

## Data Models

### Concept Node
```json
{
  "id": "uuid",
  "name": "First Principles Thinking",
  "type": "framework",
  "definition": "A reasoning method...",
  "embedding": [0.123, -0.456, ...],
  "properties": {
    "domain": "problem-solving",
    "complexity": "intermediate"
  }
}
```

### Relationship Edge
```json
{
  "id": "uuid",
  "source_id": "concept-1",
  "target_id": "concept-2",
  "type": "EXTENDS",
  "confidence": 0.92,
  "evidence": [...]
}
```

### Workflow Memory
```json
{
  "id": "uuid",
  "type": "decision_framework",
  "name": "Problem-Solving Approach",
  "trigger": {"context": "complex problem"},
  "workflow": {"steps": [...]},
  "metadata": {"usage_count": 12}
}
```

## API Endpoints

### Notes
- `POST /api/v1/notes` - Create note
- `GET /api/v1/notes/{id}` - Get note
- `PUT /api/v1/notes/{id}` - Update note
- `DELETE /api/v1/notes/{id}` - Delete note
- `POST /api/v1/notes/ingest` - Ingest markdown file

### Concepts
- `GET /api/v1/concepts` - List concepts
- `GET /api/v1/concepts/{id}` - Get concept details
- `GET /api/v1/concepts/{id}/relationships` - Get relationships

### Search
- `POST /api/v1/search` - Semantic + keyword search
- `POST /api/v1/search/similar` - Find similar notes

### Graph
- `GET /api/v1/graph` - Get graph data
- `GET /api/v1/graph/subgraph` - Get filtered subgraph

### AI
- `POST /api/v1/ai/generate` - Generate content
- `POST /api/v1/ai/analyze-style` - Analyze writing style
- `POST /api/v1/ai/decision-support` - Get decision support

## Configuration

### Ingestion Pipeline (`config/ingestion.yaml`)
```yaml
concept_extraction:
  methods: [ner, keyword_extraction, wikilink_analysis]
  min_mentions: 2

relationship_detection:
  semantic_similarity_threshold: 0.85
  co_occurrence_threshold: 3

embeddings:
  model: "text-embedding-3-large"
  dimensions: 3072
```

### AI Services (`config/ai.yaml`)
```yaml
llm:
  provider: "openai"
  model: "gpt-4-turbo-preview"
  temperature: 0.7

embeddings:
  provider: "openai"
  model: "text-embedding-3-large"
```

## Testing

### Backend Tests
```bash
cd backend
pytest                          # Run all tests
pytest tests/unit/              # Unit tests only
pytest tests/integration/       # Integration tests only
pytest --cov=app                # With coverage
```

### Frontend Tests
```bash
cd frontend
npm test                        # Run all tests
npm test -- --coverage          # With coverage
```

## Deployment

See [Deployment Guide](docs/DEPLOYMENT.md) for production deployment instructions.

## Contributing

Contributions are welcome! Please read our contributing guidelines before submitting PRs.

## License

[MIT License](LICENSE)

## Roadmap

- [ ] Multi-user support with authentication
- [ ] Mobile app (React Native)
- [ ] Browser extension for web clipping
- [ ] Obsidian plugin for bidirectional sync
- [ ] Fine-tuning on personal writing samples
- [ ] Voice note transcription and ingestion
- [ ] Collaborative knowledge graphs
- [ ] Export to various formats (PDF, EPUB, etc.)

## Support

For questions and support:
- Open an issue on GitHub
- Check the [documentation](docs/)
- Join our community discussions

---

Built with ❤️ for knowledge workers who want AI that thinks like them.