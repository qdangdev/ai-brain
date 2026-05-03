# Ingestion Pipeline

A Python script that reads markdown files from the `/inputs` folder, classifies sections into node types (concept, framework, workflow, entity), and outputs a `knowledge-graph.json` file with nodes and edges.

## Features

- ✅ **Markdown Parsing**: Extracts frontmatter, sections, and wikilinks
- ✅ **Section Classification**: Automatically classifies sections into 4 node types
- ✅ **Knowledge Graph**: Builds nodes and edges with relationships
- ✅ **No External Dependencies**: Uses only Python standard library (no PyYAML needed)

## Node Types

The classifier automatically determines node types based on content:

1. **Concept** - Definitions, ideas, theories, principles
2. **Framework** - Models, methodologies, systems, approaches
3. **Workflow** - Step-by-step processes, procedures, guides
4. **Entity** - People, organizations, tools, technologies

## Usage

### 1. Add Markdown Files

Place your markdown files in the `/inputs` folder:

```bash
inputs/
├── my-framework.md
├── my-concept.md
└── my-workflow.md
```

### 2. Markdown Format

Use frontmatter to provide metadata:

```markdown
---
title: "First Principles Thinking"
tags: [decision-making, mental-models]
date: 2024-01-15
type: framework
---

# First Principles Thinking

Your content here...

## Section 1

Content with [[Wikilinks]] to other concepts.
```

### 3. Run the Pipeline

```bash
python3 ingest_pipeline.py
```

### 4. Output

The script generates `knowledge-graph.json`:

```json
{
  "version": "1.0",
  "generated_at": "2024-01-15T10:30:00",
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

## Node Structure

Each node contains:

```json
{
  "id": "uuid",
  "name": "Section Heading",
  "type": "concept|framework|workflow|entity",
  "content": "Section content...",
  "metadata": {
    "level": 2,
    "tags": ["tag1", "tag2"],
    "date": "2024-01-15",
    "word_count": 42
  },
  "source_file": "filename.md"
}
```

## Edge Structure

Edges represent relationships between nodes:

```json
{
  "id": "uuid",
  "source_id": "node-uuid-1",
  "target_id": "node-uuid-2",
  "type": "REFERENCES",
  "confidence": 1.0
}
```

## Classification Logic

The classifier uses keyword matching and pattern detection:

### Concept Keywords
- definition, meaning, what is, concept, idea, theory, principle

### Framework Keywords
- framework, model, approach, methodology, system, structure, pattern

### Workflow Keywords
- steps, process, workflow, procedure, how to, guide, tutorial
- Detects numbered lists and step-by-step patterns

### Entity Keywords
- person, organization, company, tool, technology, software

## Wikilinks

Use `[[Target]]` syntax to create relationships:

```markdown
This builds on [[Socratic Method]] and complements [[Systems Thinking]].
```

The pipeline automatically creates REFERENCES edges between linked sections.

## Example Output

Running the pipeline on the sample files produces:

```
🚀 Starting ingestion pipeline...
📂 Input directory: inputs
📄 Found 2 markdown file(s)
   Processing: sample-framework.md
   Processing: socratic-method.md

🔨 Building knowledge graph...
📊 Graph statistics:
   - Total nodes: 13
   - Total edges: 1
   - Node types: {'framework': 8, 'concept': 5}

💾 Saving to knowledge-graph.json...
✅ Pipeline complete! Knowledge graph saved to knowledge-graph.json
```

## Customization

### Change Input/Output Paths

Edit the `IngestionPipeline` initialization in `ingest_pipeline.py`:

```python
pipeline = IngestionPipeline(
    input_dir='my-notes',
    output_file='my-graph.json'
)
```

### Adjust Classification Keywords

Modify the keyword lists in the `SectionClassifier` class:

```python
CONCEPT_KEYWORDS = ['definition', 'meaning', ...]
FRAMEWORK_KEYWORDS = ['framework', 'model', ...]
WORKFLOW_KEYWORDS = ['steps', 'process', ...]
ENTITY_KEYWORDS = ['person', 'organization', ...]
```

## Requirements

- Python 3.7+
- No external dependencies required

## Troubleshooting

### No files found
- Ensure markdown files are in the `/inputs` folder
- Check file extensions are `.md`

### Frontmatter not parsed
- Ensure frontmatter is wrapped in `---` delimiters
- Use simple YAML format (key: value)

### Missing edges
- Verify wikilink syntax: `[[Target]]`
- Ensure target section exists in the same or another file
- Section names must match exactly

## Next Steps

1. Add more markdown files to `/inputs`
2. Run the pipeline to generate the knowledge graph
3. Use the JSON output for visualization or further processing
4. Integrate with graph databases (Neo4j, etc.)
5. Add semantic similarity detection for implicit relationships

## License

MIT