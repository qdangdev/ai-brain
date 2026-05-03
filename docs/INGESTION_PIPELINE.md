# AI Brain - Ingestion Pipeline Design

## Overview
The ingestion pipeline transforms raw markdown notes into a structured knowledge graph with concept nodes, relationship edges, and workflow memories.

## Pipeline Architecture

```mermaid
graph LR
    INPUT[Raw Markdown] --> PARSE[Parser]
    PARSE --> META[Metadata Extractor]
    META --> CONCEPT[Concept Extractor]
    CONCEPT --> REL[Relationship Detector]
    REL --> WORKFLOW[Workflow Analyzer]
    WORKFLOW --> EMBED[Embedding Generator]
    EMBED --> STORE[Storage Layer]
    
    STORE --> NODES[(Concept Nodes)]
    STORE --> EDGES[(Relationship Edges)]
    STORE --> MEM[(Workflow Memories)]
```

## Stage 1: Markdown Parsing

### Input Format
```markdown
---
title: "My Thinking Framework"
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

### Parser Output (JSON)
```json
{
  "metadata": {
    "title": "My Thinking Framework",
    "tags": ["decision-making", "mental-models"],
    "date": "2024-01-15T00:00:00Z",
    "type": "framework",
    "source_file": "notes/frameworks/first-principles.md"
  },
  "content": {
    "raw": "...",
    "sections": [
      {
        "heading": "First Principles Thinking",
        "level": 1,
        "content": "Break down complex problems into fundamental truths."
      },
      {
        "heading": "Steps",
        "level": 2,
        "content": "1. Identify assumptions\n2. Break down to basics\n3. Rebuild from ground up"
      }
    ],
    "links": [
      {"type": "wikilink", "target": "Socratic Method"},
      {"type": "wikilink", "target": "Systems Thinking"}
    ]
  }
}
```

## Stage 2: Metadata Extraction

### Frontmatter Processing
- **Required fields**: title, date
- **Optional fields**: tags, type, author, status
- **Auto-generated**: id (UUID), created_at, updated_at, word_count

### Content Analysis
- Extract headings hierarchy
- Identify code blocks and their languages
- Parse lists (ordered, unordered, task lists)
- Extract inline links and wikilinks
- Detect blockquotes and callouts

### Output Schema
```json
{
  "id": "uuid-v4",
  "title": "string",
  "type": "note|framework|concept|decision",
  "tags": ["string"],
  "date": "ISO-8601",
  "created_at": "ISO-8601",
  "updated_at": "ISO-8601",
  "word_count": "number",
  "reading_time_minutes": "number",
  "structure": {
    "has_headings": "boolean",
    "max_heading_level": "number",
    "has_code": "boolean",
    "has_lists": "boolean"
  }
}
```

## Stage 3: Concept Extraction

### Entity Recognition Methods

#### 1. Named Entity Recognition (NER)
Using spaCy or similar NLP library:
- **PERSON**: People mentioned
- **ORG**: Organizations, companies
- **CONCEPT**: Abstract ideas (custom trained)
- **METHOD**: Techniques, frameworks
- **TOOL**: Software, technologies

#### 2. Keyword Extraction
Using TF-IDF + RAKE algorithm:
- Extract significant phrases (2-4 words)
- Filter by domain relevance
- Score by frequency and position

#### 3. Wikilink Analysis
- Explicit links: `[[Concept Name]]`
- Aliased links: `[[Concept|Display Text]]`
- Build bidirectional reference graph

### Concept Node Schema
```json
{
  "id": "uuid-v4",
  "name": "First Principles Thinking",
  "type": "framework",
  "aliases": ["First Principles", "FP Thinking"],
  "definition": "A reasoning method that breaks down...",
  "source_notes": ["note-uuid-1", "note-uuid-2"],
  "mentions_count": 5,
  "first_seen": "ISO-8601",
  "last_updated": "ISO-8601",
  "embedding": [0.123, -0.456, ...],
  "properties": {
    "domain": "problem-solving",
    "complexity": "intermediate",
    "applicability": ["business", "engineering", "philosophy"]
  }
}
```

## Stage 4: Relationship Detection

### Relationship Types

#### 1. Explicit Relationships (from markdown)
- **REFERENCES**: `[[Target]]` links
- **EXTENDS**: "builds on", "extends", "based on"
- **CONTRADICTS**: "however", "but", "contradicts"
- **SIMILAR_TO**: "like", "similar to", "analogous to"

#### 2. Implicit Relationships (ML-based)

##### Semantic Similarity
```python
# Cosine similarity between embeddings
similarity = cosine_similarity(embedding_a, embedding_b)
if similarity > 0.85:
    create_relationship("SIMILAR_TO", confidence=similarity)
```

##### Co-occurrence Analysis
```python
# Concepts mentioned together frequently
if co_occurrence_count > threshold:
    create_relationship("RELATED_TO", strength=count)
```

##### Temporal Relationships
```python
# Ideas that evolved over time
if concept_b.date > concept_a.date and semantic_similarity > 0.7:
    create_relationship("EVOLVES_FROM", temporal_gap=days)
```

### Relationship Edge Schema
```json
{
  "id": "uuid-v4",
  "source_id": "concept-uuid-1",
  "target_id": "concept-uuid-2",
  "type": "REFERENCES|EXTENDS|CONTRADICTS|SIMILAR_TO|RELATED_TO|EVOLVES_FROM",
  "confidence": 0.95,
  "evidence": [
    {
      "note_id": "note-uuid",
      "excerpt": "This builds on the Socratic Method...",
      "position": "paragraph-3"
    }
  ],
  "properties": {
    "strength": 0.8,
    "bidirectional": false,
    "created_at": "ISO-8601"
  }
}
```

## Stage 5: Workflow Memory Extraction

### What are Workflow Memories?
Patterns in how you think, decide, and solve problems. These are meta-level insights about your cognitive processes.

### Detection Patterns

#### 1. Decision Frameworks
```markdown
When deciding X, I consider:
1. Factor A
2. Factor B
3. Factor C
```

Extracted as:
```json
{
  "type": "decision_framework",
  "trigger": "deciding X",
  "steps": ["Factor A", "Factor B", "Factor C"],
  "context": "problem-solving"
}
```

#### 2. Thinking Patterns
```markdown
I tend to approach problems by first...
My usual process is...
I always start with...
```

Extracted as:
```json
{
  "type": "thinking_pattern",
  "pattern": "approach problems by first...",
  "frequency": "always|usually|sometimes",
  "domain": "general|specific"
}
```

#### 3. Mental Models
```markdown
I think of X as Y
X is like Y because...
```

Extracted as:
```json
{
  "type": "mental_model",
  "concept": "X",
  "model": "Y",
  "reasoning": "because..."
}
```

### Workflow Memory Schema
```json
{
  "id": "uuid-v4",
  "type": "decision_framework|thinking_pattern|mental_model|heuristic",
  "name": "Problem-Solving Approach",
  "description": "How I typically approach complex problems",
  "trigger": {
    "context": "complex problem",
    "keywords": ["complex", "unclear", "ambiguous"]
  },
  "workflow": {
    "steps": [
      {
        "order": 1,
        "action": "Break down into components",
        "reasoning": "Reduces cognitive load"
      },
      {
        "order": 2,
        "action": "Identify assumptions",
        "reasoning": "Reveals hidden constraints"
      }
    ]
  },
  "metadata": {
    "usage_count": 12,
    "success_rate": 0.85,
    "domains": ["engineering", "business"],
    "source_notes": ["note-uuid-1", "note-uuid-2"],
    "created_at": "ISO-8601",
    "last_used": "ISO-8601"
  }
}
```

## Stage 6: Embedding Generation

### Vector Embeddings
- **Model**: OpenAI text-embedding-3-large (3072 dimensions)
- **Scope**: Full note content + title + tags
- **Storage**: PostgreSQL pgvector column
- **Index**: HNSW for fast similarity search

### Embedding Strategy
```python
# Combine multiple text sources with weights
embedding_text = f"""
Title: {note.title} (weight: 3x)
Tags: {', '.join(note.tags)} (weight: 2x)
Content: {note.content} (weight: 1x)
"""

embedding = openai.embeddings.create(
    model="text-embedding-3-large",
    input=embedding_text
)
```

## Stage 7: Storage Layer

### Database Schema

#### PostgreSQL Tables
```sql
-- Notes table
CREATE TABLE notes (
    id UUID PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT,
    metadata JSONB,
    embedding vector(3072),
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Concepts table
CREATE TABLE concepts (
    id UUID PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT,
    definition TEXT,
    properties JSONB,
    embedding vector(3072),
    created_at TIMESTAMP
);

-- Relationships table
CREATE TABLE relationships (
    id UUID PRIMARY KEY,
    source_id UUID REFERENCES concepts(id),
    target_id UUID REFERENCES concepts(id),
    type TEXT NOT NULL,
    confidence FLOAT,
    evidence JSONB,
    properties JSONB,
    created_at TIMESTAMP
);

-- Workflow memories table
CREATE TABLE workflow_memories (
    id UUID PRIMARY KEY,
    type TEXT NOT NULL,
    name TEXT,
    description TEXT,
    trigger JSONB,
    workflow JSONB,
    metadata JSONB,
    created_at TIMESTAMP
);

-- Indexes
CREATE INDEX idx_notes_embedding ON notes USING hnsw (embedding vector_cosine_ops);
CREATE INDEX idx_concepts_embedding ON concepts USING hnsw (embedding vector_cosine_ops);
CREATE INDEX idx_relationships_source ON relationships(source_id);
CREATE INDEX idx_relationships_target ON relationships(target_id);
```

### JSON Storage Format

#### Concept Nodes Export
```json
{
  "version": "1.0",
  "exported_at": "2024-01-15T10:30:00Z",
  "concepts": [
    {
      "id": "uuid",
      "name": "First Principles Thinking",
      "type": "framework",
      "definition": "...",
      "properties": {},
      "relationships": [
        {
          "target": "Socratic Method",
          "type": "RELATED_TO",
          "confidence": 0.92
        }
      ]
    }
  ]
}
```

#### Relationship Edges Export
```json
{
  "version": "1.0",
  "exported_at": "2024-01-15T10:30:00Z",
  "relationships": [
    {
      "id": "uuid",
      "source": "First Principles Thinking",
      "target": "Socratic Method",
      "type": "RELATED_TO",
      "confidence": 0.92,
      "evidence": [
        {
          "note": "My Thinking Framework",
          "excerpt": "..."
        }
      ]
    }
  ]
}
```

#### Workflow Memories Export
```json
{
  "version": "1.0",
  "exported_at": "2024-01-15T10:30:00Z",
  "workflows": [
    {
      "id": "uuid",
      "type": "decision_framework",
      "name": "Problem-Solving Approach",
      "trigger": {
        "context": "complex problem",
        "keywords": ["complex", "unclear"]
      },
      "steps": [
        {
          "order": 1,
          "action": "Break down into components"
        }
      ],
      "metadata": {
        "usage_count": 12,
        "success_rate": 0.85
      }
    }
  ]
}
```

## Error Handling & Validation

### Validation Rules
1. **Markdown syntax**: Must be valid markdown
2. **Frontmatter**: Must be valid YAML
3. **Required fields**: title, date must exist
4. **Duplicate detection**: Check for existing notes with same title
5. **Circular references**: Detect and warn about circular wikilinks
6. **Orphaned concepts**: Flag concepts with no relationships

### Error Recovery
```python
class IngestionError:
    PARSE_ERROR = "markdown_parse_failed"
    MISSING_METADATA = "required_metadata_missing"
    DUPLICATE_NOTE = "duplicate_note_detected"
    EMBEDDING_FAILED = "embedding_generation_failed"
    
# Retry strategy
- Parse errors: Skip note, log error
- Missing metadata: Use defaults, flag for review
- Duplicate: Merge or version
- Embedding failed: Retry 3x, then queue for later
```

## Pipeline Configuration

### config/ingestion.yaml
```yaml
pipeline:
  stages:
    - name: parse
      enabled: true
      timeout: 30s
    - name: extract_concepts
      enabled: true
      min_confidence: 0.7
    - name: detect_relationships
      enabled: true
      similarity_threshold: 0.85
    - name: extract_workflows
      enabled: true
      pattern_matching: true
    - name: generate_embeddings
      enabled: true
      batch_size: 100

concept_extraction:
  methods:
    - ner
    - keyword_extraction
    - wikilink_analysis
  min_mentions: 2
  
relationship_detection:
  explicit: true
  implicit: true
  semantic_similarity_threshold: 0.85
  co_occurrence_threshold: 3

workflow_extraction:
  patterns:
    - "when deciding"
    - "I tend to"
    - "my approach is"
    - "I think of X as Y"
  min_confidence: 0.6

embeddings:
  model: "text-embedding-3-large"
  dimensions: 3072
  batch_size: 100
```

## Performance Considerations

### Batch Processing
- Process notes in batches of 100
- Parallel embedding generation
- Async relationship detection

### Incremental Updates
- Only reprocess changed notes
- Update affected relationships
- Invalidate cached embeddings

### Optimization
- Cache frequently accessed concepts
- Pre-compute common relationship queries
- Index optimization for vector search