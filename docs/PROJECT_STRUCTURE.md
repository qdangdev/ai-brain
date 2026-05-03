# AI Brain - Project Folder Structure

## Complete Directory Layout

```
ai-brain/
├── backend/                          # FastAPI backend service
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # FastAPI application entry point
│   │   ├── config.py                 # Configuration management
│   │   ├── dependencies.py           # Dependency injection
│   │   │
│   │   ├── api/                      # API routes
│   │   │   ├── __init__.py
│   │   │   ├── v1/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── notes.py          # Note CRUD endpoints
│   │   │   │   ├── concepts.py       # Concept management
│   │   │   │   ├── relationships.py  # Relationship queries
│   │   │   │   ├── workflows.py      # Workflow memory endpoints
│   │   │   │   ├── search.py         # Search and query endpoints
│   │   │   │   ├── graph.py          # Graph visualization data
│   │   │   │   └── ai.py             # AI generation endpoints
│   │   │   └── deps.py               # API dependencies
│   │   │
│   │   ├── core/                     # Core business logic
│   │   │   ├── __init__.py
│   │   │   ├── security.py           # Auth and security
│   │   │   ├── logging.py            # Logging configuration
│   │   │   └── exceptions.py         # Custom exceptions
│   │   │
│   │   ├── models/                   # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── note.py               # Note model
│   │   │   ├── concept.py            # Concept model
│   │   │   ├── relationship.py       # Relationship model
│   │   │   ├── workflow.py           # Workflow memory model
│   │   │   └── user.py               # User model (future)
│   │   │
│   │   ├── schemas/                  # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── note.py               # Note request/response schemas
│   │   │   ├── concept.py            # Concept schemas
│   │   │   ├── relationship.py       # Relationship schemas
│   │   │   ├── workflow.py           # Workflow schemas
│   │   │   └── graph.py              # Graph data schemas
│   │   │
│   │   ├── services/                 # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── note_service.py       # Note operations
│   │   │   ├── concept_service.py    # Concept extraction
│   │   │   ├── relationship_service.py # Relationship detection
│   │   │   ├── workflow_service.py   # Workflow extraction
│   │   │   ├── search_service.py     # Search functionality
│   │   │   ├── graph_service.py      # Graph queries
│   │   │   └── ai_service.py         # AI integration
│   │   │
│   │   ├── ingestion/                # Ingestion pipeline
│   │   │   ├── __init__.py
│   │   │   ├── pipeline.py           # Main pipeline orchestrator
│   │   │   ├── parser.py             # Markdown parser
│   │   │   ├── metadata_extractor.py # Metadata extraction
│   │   │   ├── concept_extractor.py  # Concept extraction (NER, keywords)
│   │   │   ├── relationship_detector.py # Relationship detection
│   │   │   ├── workflow_extractor.py # Workflow pattern extraction
│   │   │   ├── embedding_generator.py # Vector embeddings
│   │   │   └── validators.py         # Input validation
│   │   │
│   │   ├── ai/                       # AI/ML components
│   │   │   ├── __init__.py
│   │   │   ├── llm_client.py         # LLM API client (OpenAI/Anthropic)
│   │   │   ├── embeddings.py         # Embedding generation
│   │   │   ├── style_analyzer.py     # Writing style analysis
│   │   │   ├── content_generator.py  # Content generation
│   │   │   ├── prompts/              # Prompt templates
│   │   │   │   ├── __init__.py
│   │   │   │   ├── style_analysis.py
│   │   │   │   ├── content_generation.py
│   │   │   │   └── decision_support.py
│   │   │   └── utils.py              # AI utilities
│   │   │
│   │   ├── db/                       # Database layer
│   │   │   ├── __init__.py
│   │   │   ├── session.py            # Database session management
│   │   │   ├── base.py               # Base model class
│   │   │   ├── repositories/         # Data access layer
│   │   │   │   ├── __init__.py
│   │   │   │   ├── note_repository.py
│   │   │   │   ├── concept_repository.py
│   │   │   │   ├── relationship_repository.py
│   │   │   │   └── workflow_repository.py
│   │   │   └── migrations/           # Alembic migrations
│   │   │       ├── env.py
│   │   │       ├── script.py.mako
│   │   │       └── versions/
│   │   │
│   │   ├── graph/                    # Graph database integration
│   │   │   ├── __init__.py
│   │   │   ├── neo4j_client.py       # Neo4j connection
│   │   │   ├── queries.py            # Cypher queries
│   │   │   └── sync.py               # PostgreSQL <-> Neo4j sync
│   │   │
│   │   └── utils/                    # Utility functions
│   │       ├── __init__.py
│   │       ├── text_processing.py    # Text utilities
│   │       ├── date_utils.py         # Date/time utilities
│   │       └── file_utils.py         # File operations
│   │
│   ├── tests/                        # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py               # Pytest configuration
│   │   ├── unit/                     # Unit tests
│   │   │   ├── test_parser.py
│   │   │   ├── test_concept_extractor.py
│   │   │   ├── test_relationship_detector.py
│   │   │   └── test_workflow_extractor.py
│   │   ├── integration/              # Integration tests
│   │   │   ├── test_ingestion_pipeline.py
│   │   │   ├── test_api_endpoints.py
│   │   │   └── test_search.py
│   │   └── fixtures/                 # Test data
│   │       ├── sample_notes/
│   │       └── expected_outputs/
│   │
│   ├── scripts/                      # Utility scripts
│   │   ├── init_db.py                # Database initialization
│   │   ├── seed_data.py              # Seed sample data
│   │   ├── migrate.py                # Run migrations
│   │   └── export_graph.py           # Export graph data
│   │
│   ├── requirements.txt              # Python dependencies
│   ├── requirements-dev.txt          # Development dependencies
│   ├── pyproject.toml                # Python project config
│   ├── pytest.ini                    # Pytest configuration
│   └── Dockerfile                    # Backend container
│
├── frontend/                         # Next.js frontend
│   ├── src/
│   │   ├── app/                      # Next.js App Router
│   │   │   ├── layout.tsx            # Root layout
│   │   │   ├── page.tsx              # Home page
│   │   │   ├── globals.css           # Global styles
│   │   │   │
│   │   │   ├── notes/                # Notes pages
│   │   │   │   ├── page.tsx          # Notes list
│   │   │   │   ├── [id]/
│   │   │   │   │   └── page.tsx      # Note detail
│   │   │   │   └── new/
│   │   │   │       └── page.tsx      # Create note
│   │   │   │
│   │   │   ├── graph/                # Graph visualization
│   │   │   │   └── page.tsx          # Interactive graph
│   │   │   │
│   │   │   ├── search/               # Search interface
│   │   │   │   └── page.tsx          # Search page
│   │   │   │
│   │   │   ├── workflows/            # Workflow memories
│   │   │   │   ├── page.tsx          # Workflows list
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx      # Workflow detail
│   │   │   │
│   │   │   └── api/                  # API routes (if needed)
│   │   │       └── [...].ts
│   │   │
│   │   ├── components/               # React components
│   │   │   ├── ui/                   # shadcn/ui components
│   │   │   │   ├── button.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── dialog.tsx
│   │   │   │   ├── input.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   ├── layout/               # Layout components
│   │   │   │   ├── Header.tsx
│   │   │   │   ├── Sidebar.tsx
│   │   │   │   └── Footer.tsx
│   │   │   │
│   │   │   ├── notes/                # Note components
│   │   │   │   ├── NoteEditor.tsx    # Rich text editor
│   │   │   │   ├── NoteList.tsx      # Notes list view
│   │   │   │   ├── NoteCard.tsx      # Note preview card
│   │   │   │   └── NoteMetadata.tsx  # Metadata display
│   │   │   │
│   │   │   ├── graph/                # Graph components
│   │   │   │   ├── GraphVisualization.tsx # Main graph view
│   │   │   │   ├── NodeDetail.tsx    # Node detail panel
│   │   │   │   ├── GraphControls.tsx # Zoom, filter controls
│   │   │   │   └── GraphLegend.tsx   # Legend for node types
│   │   │   │
│   │   │   ├── search/               # Search components
│   │   │   │   ├── SearchBar.tsx     # Search input
│   │   │   │   ├── SearchResults.tsx # Results display
│   │   │   │   └── SearchFilters.tsx # Filter options
│   │   │   │
│   │   │   ├── workflows/            # Workflow components
│   │   │   │   ├── WorkflowCard.tsx
│   │   │   │   ├── WorkflowDetail.tsx
│   │   │   │   └── WorkflowSteps.tsx
│   │   │   │
│   │   │   └── ai/                   # AI components
│   │   │       ├── AIChat.tsx        # Chat interface
│   │   │       ├── ContentGenerator.tsx # Generation UI
│   │   │       └── StyleAnalysis.tsx # Style insights
│   │   │
│   │   ├── lib/                      # Utilities and helpers
│   │   │   ├── api.ts                # API client
│   │   │   ├── utils.ts              # General utilities
│   │   │   ├── constants.ts          # Constants
│   │   │   └── types.ts              # TypeScript types
│   │   │
│   │   ├── hooks/                    # Custom React hooks
│   │   │   ├── useNotes.ts           # Notes data hook
│   │   │   ├── useGraph.ts           # Graph data hook
│   │   │   ├── useSearch.ts          # Search hook
│   │   │   └── useAI.ts              # AI operations hook
│   │   │
│   │   ├── store/                    # State management (Zustand)
│   │   │   ├── notesStore.ts         # Notes state
│   │   │   ├── graphStore.ts         # Graph state
│   │   │   ├── searchStore.ts        # Search state
│   │   │   └── uiStore.ts            # UI state
│   │   │
│   │   └── styles/                   # Additional styles
│   │       └── graph.css             # Graph-specific styles
│   │
│   ├── public/                       # Static assets
│   │   ├── icons/
│   │   └── images/
│   │
│   ├── tests/                        # Frontend tests
│   │   ├── components/
│   │   ├── hooks/
│   │   └── integration/
│   │
│   ├── package.json                  # Node dependencies
│   ├── tsconfig.json                 # TypeScript config
│   ├── next.config.js                # Next.js config
│   ├── tailwind.config.ts            # Tailwind config
│   ├── postcss.config.js             # PostCSS config
│   ├── vitest.config.ts              # Vitest config
│   └── Dockerfile                    # Frontend container
│
├── shared/                           # Shared types and schemas
│   ├── types/
│   │   ├── note.ts                   # Note types
│   │   ├── concept.ts                # Concept types
│   │   ├── relationship.ts           # Relationship types
│   │   ├── workflow.ts               # Workflow types
│   │   └── graph.ts                  # Graph types
│   └── schemas/
│       └── validation.ts             # Shared validation schemas
│
├── data/                             # Data storage (local development)
│   ├── notes/                        # Raw markdown notes
│   │   ├── frameworks/
│   │   ├── concepts/
│   │   ├── decisions/
│   │   └── journal/
│   ├── exports/                      # Exported data
│   │   ├── concepts.json
│   │   ├── relationships.json
│   │   └── workflows.json
│   └── backups/                      # Database backups
│
├── config/                           # Configuration files
│   ├── ingestion.yaml                # Ingestion pipeline config
│   ├── ai.yaml                       # AI service config
│   ├── database.yaml                 # Database config
│   └── logging.yaml                  # Logging config
│
├── docs/                             # Documentation
│   ├── ARCHITECTURE.md               # System architecture
│   ├── INGESTION_PIPELINE.md         # Pipeline documentation
│   ├── PROJECT_STRUCTURE.md          # This file
│   ├── API.md                        # API documentation
│   ├── DEPLOYMENT.md                 # Deployment guide
│   └── DEVELOPMENT.md                # Development guide
│
├── scripts/                          # Project-level scripts
│   ├── setup.sh                      # Initial setup
│   ├── dev.sh                        # Start development servers
│   ├── test.sh                       # Run all tests
│   └── deploy.sh                     # Deployment script
│
├── .github/                          # GitHub configuration
│   └── workflows/
│       ├── ci.yml                    # CI pipeline
│       └── deploy.yml                # Deployment workflow
│
├── docker-compose.yml                # Docker Compose config
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore rules
├── README.md                         # Project README
└── LICENSE                           # License file
```

## Key Directories Explained

### Backend (`/backend`)
The FastAPI backend handles all data processing, storage, and AI operations.

**Core Components:**
- **`app/api/`**: RESTful API endpoints organized by resource
- **`app/ingestion/`**: Complete ingestion pipeline implementation
- **`app/services/`**: Business logic layer (service pattern)
- **`app/models/`**: SQLAlchemy ORM models for PostgreSQL
- **`app/schemas/`**: Pydantic schemas for request/response validation
- **`app/ai/`**: AI/ML integration (LLM, embeddings, style analysis)
- **`app/db/`**: Database layer with repositories pattern
- **`app/graph/`**: Neo4j integration for graph queries

### Frontend (`/frontend`)
Next.js 14+ application with App Router for the web interface.

**Core Components:**
- **`src/app/`**: Next.js pages using App Router
- **`src/components/`**: Reusable React components
- **`src/components/graph/`**: Graph visualization components (React Flow/D3)
- **`src/hooks/`**: Custom React hooks for data fetching
- **`src/store/`**: Zustand stores for client state
- **`src/lib/`**: API client and utilities

### Data (`/data`)
Local storage for development and testing.

**Structure:**
- **`notes/`**: Raw markdown notes organized by type
- **`exports/`**: JSON exports of graph data
- **`backups/`**: Database backups

### Config (`/config`)
YAML configuration files for different services.

**Files:**
- **`ingestion.yaml`**: Pipeline stages, thresholds, models
- **`ai.yaml`**: LLM settings, prompts, API keys
- **`database.yaml`**: Connection strings, pool settings
- **`logging.yaml`**: Log levels, formats, outputs

## File Naming Conventions

### Backend (Python)
- **Files**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions**: `snake_case()`
- **Constants**: `UPPER_SNAKE_CASE`

### Frontend (TypeScript)
- **Components**: `PascalCase.tsx`
- **Hooks**: `useCamelCase.ts`
- **Utilities**: `camelCase.ts`
- **Types**: `PascalCase` or `camelCase` depending on context

### Configuration
- **YAML files**: `lowercase.yaml`
- **Environment**: `.env.example`, `.env.local`

## Data Flow

```mermaid
graph TB
    subgraph "Input"
        MD[Markdown Notes]
    end
    
    subgraph "Backend Processing"
        PARSE[Parser]
        EXTRACT[Extractors]
        DETECT[Detectors]
        EMBED[Embeddings]
    end
    
    subgraph "Storage"
        PG[(PostgreSQL)]
        NEO[(Neo4j)]
        REDIS[(Redis)]
    end
    
    subgraph "Frontend"
        UI[Web Interface]
        GRAPH[Graph Viz]
        SEARCH[Search]
    end
    
    MD --> PARSE
    PARSE --> EXTRACT
    EXTRACT --> DETECT
    DETECT --> EMBED
    EMBED --> PG
    PG --> NEO
    PG --> REDIS
    
    UI --> PG
    GRAPH --> NEO
    SEARCH --> PG
```

## Development Workflow

### 1. Initial Setup
```bash
# Clone repository
git clone <repo-url>
cd ai-brain

# Run setup script
./scripts/setup.sh

# Start services
docker-compose up -d
```

### 2. Development
```bash
# Start backend (with hot reload)
cd backend
uvicorn app.main:app --reload

# Start frontend (with hot reload)
cd frontend
npm run dev
```

### 3. Testing
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### 4. Ingestion
```bash
# Ingest markdown notes
curl -X POST http://localhost:8000/api/v1/notes/ingest \
  -F "file=@data/notes/my-note.md"

# Batch ingest directory
python backend/scripts/batch_ingest.py data/notes/
```

## Environment Variables

### Backend (`.env`)
```bash
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/ai_brain
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password
REDIS_URL=redis://localhost:6379

# AI Services
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
EMBEDDING_MODEL=text-embedding-3-large

# Application
DEBUG=true
LOG_LEVEL=INFO
SECRET_KEY=your-secret-key
```

### Frontend (`.env.local`)
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## Port Allocation

| Service | Port | Purpose |
|---------|------|---------|
| Frontend | 3000 | Next.js dev server |
| Backend | 8000 | FastAPI application |
| PostgreSQL | 5432 | Main database |
| Neo4j | 7474 | Neo4j browser |
| Neo4j Bolt | 7687 | Neo4j protocol |
| Redis | 6379 | Cache and sessions |

## Storage Estimates

### Per 1000 Notes (Average)
- **Raw markdown**: ~5 MB
- **PostgreSQL data**: ~50 MB
- **Embeddings**: ~12 MB (3072 dims × 1000 notes × 4 bytes)
- **Neo4j graph**: ~20 MB
- **Total**: ~87 MB per 1000 notes

### Scaling Considerations
- 10,000 notes: ~870 MB
- 100,000 notes: ~8.7 GB
- Vector index grows linearly
- Graph database grows with relationships (O(n²) worst case)

## Next Steps

1. **Initialize project structure**: Create all directories
2. **Set up development environment**: Docker Compose, databases
3. **Implement ingestion pipeline**: Core parsing and extraction
4. **Build API endpoints**: CRUD operations for notes/concepts
5. **Create frontend components**: Basic UI and graph visualization
6. **Integrate AI services**: LLM client and embeddings
7. **Add search functionality**: Semantic + keyword search
8. **Implement workflow extraction**: Pattern detection
9. **Build graph visualization**: Interactive explorer
10. **Add content generation**: AI-powered writing assistant