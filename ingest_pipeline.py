#!/usr/bin/env python3
"""
AI Brain - Ingestion Pipeline
Reads markdown files from /inputs folder, classifies sections into node types,
and outputs a knowledge-graph.json with nodes and edges.
"""

import os
import re
import json
import uuid
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Node:
    """Represents a node in the knowledge graph"""
    id: str
    name: str
    type: str  # concept, framework, workflow, entity
    content: str
    metadata: Dict[str, Any]
    source_file: str
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Edge:
    """Represents an edge (relationship) in the knowledge graph"""
    id: str
    source_id: str
    target_id: str
    type: str  # REFERENCES, EXTENDS, RELATED_TO, etc.
    confidence: float
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class MarkdownParser:
    """Parses markdown files and extracts structure"""
    
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.content = ""
        self.frontmatter = {}
        self.sections = []
        
    def parse(self) -> Dict[str, Any]:
        """Parse markdown file and extract frontmatter and sections"""
        with open(self.file_path, 'r', encoding='utf-8') as f:
            self.content = f.read()
        
        # Extract frontmatter
        self.frontmatter = self._extract_frontmatter()
        
        # Extract sections
        self.sections = self._extract_sections()
        
        # Extract wikilinks
        wikilinks = self._extract_wikilinks()
        
        return {
            'frontmatter': self.frontmatter,
            'sections': self.sections,
            'wikilinks': wikilinks,
            'raw_content': self.content
        }
    
    def _extract_frontmatter(self) -> Dict[str, Any]:
        """Extract YAML frontmatter from markdown (simple parser)"""
        frontmatter_pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.match(frontmatter_pattern, self.content, re.DOTALL)
        
        if match:
            try:
                return self._parse_simple_yaml(match.group(1))
            except Exception:
                return {}
        return {}
    
    def _parse_simple_yaml(self, yaml_text: str) -> Dict[str, Any]:
        """Simple YAML parser for frontmatter (handles basic key-value pairs and lists)"""
        result = {}
        for line in yaml_text.strip().split('\n'):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip()
                value = value.strip()
                
                # Handle lists [item1, item2]
                if value.startswith('[') and value.endswith(']'):
                    items = value[1:-1].split(',')
                    result[key] = [item.strip().strip('"').strip("'") for item in items]
                # Handle quoted strings
                elif value.startswith('"') and value.endswith('"'):
                    result[key] = value[1:-1]
                elif value.startswith("'") and value.endswith("'"):
                    result[key] = value[1:-1]
                # Handle booleans
                elif value.lower() in ['true', 'false']:
                    result[key] = value.lower() == 'true'
                # Handle numbers
                elif value.isdigit():
                    result[key] = int(value)
                # Handle dates and strings
                else:
                    result[key] = value
        
        return result
    
    def _extract_sections(self) -> List[Dict[str, Any]]:
        """Extract sections based on markdown headings"""
        # Remove frontmatter first
        content = re.sub(r'^---\s*\n.*?\n---\s*\n', '', self.content, flags=re.DOTALL)
        
        sections = []
        # Match headings and their content
        heading_pattern = r'^(#{1,6})\s+(.+?)$'
        lines = content.split('\n')
        
        current_section = None
        current_content = []
        
        for line in lines:
            heading_match = re.match(heading_pattern, line)
            if heading_match:
                # Save previous section
                if current_section:
                    current_section['content'] = '\n'.join(current_content).strip()
                    sections.append(current_section)
                
                # Start new section
                level = len(heading_match.group(1))
                heading = heading_match.group(2).strip()
                current_section = {
                    'heading': heading,
                    'level': level,
                    'content': ''
                }
                current_content = []
            else:
                if current_section:
                    current_content.append(line)
        
        # Add last section
        if current_section:
            current_section['content'] = '\n'.join(current_content).strip()
            sections.append(current_section)
        
        return sections
    
    def _extract_wikilinks(self) -> List[str]:
        """Extract wikilinks [[Target]] from content"""
        wikilink_pattern = r'\[\[([^\]]+)\]\]'
        matches = re.findall(wikilink_pattern, self.content)
        
        # Handle aliased links [[Target|Alias]]
        links = []
        for match in matches:
            if '|' in match:
                target = match.split('|')[0].strip()
            else:
                target = match.strip()
            links.append(target)
        
        return list(set(links))  # Remove duplicates


class SectionClassifier:
    """Classifies sections into node types: concept, framework, workflow, entity"""
    
    # Keywords that indicate different node types
    CONCEPT_KEYWORDS = [
        'definition', 'meaning', 'what is', 'concept', 'idea', 'theory',
        'principle', 'notion', 'understanding'
    ]
    
    FRAMEWORK_KEYWORDS = [
        'framework', 'model', 'approach', 'methodology', 'system',
        'structure', 'architecture', 'pattern', 'template'
    ]
    
    WORKFLOW_KEYWORDS = [
        'steps', 'process', 'workflow', 'procedure', 'how to',
        'guide', 'tutorial', 'method', 'approach', 'when deciding',
        'i tend to', 'my approach', 'usually', 'always start'
    ]
    
    ENTITY_KEYWORDS = [
        'person', 'organization', 'company', 'tool', 'technology',
        'software', 'product', 'service', 'author', 'creator'
    ]
    
    def classify(self, section: Dict[str, Any], frontmatter: Dict[str, Any]) -> str:
        """Classify a section into a node type"""
        heading = section['heading'].lower()
        content = section['content'].lower()
        combined_text = f"{heading} {content}"
        
        # Check frontmatter type first
        if 'type' in frontmatter:
            fm_type = frontmatter['type'].lower()
            if fm_type in ['concept', 'framework', 'workflow', 'entity']:
                return fm_type
        
        # Score each type based on keyword matches
        scores = {
            'concept': self._score_keywords(combined_text, self.CONCEPT_KEYWORDS),
            'framework': self._score_keywords(combined_text, self.FRAMEWORK_KEYWORDS),
            'workflow': self._score_keywords(combined_text, self.WORKFLOW_KEYWORDS),
            'entity': self._score_keywords(combined_text, self.ENTITY_KEYWORDS)
        }
        
        # Check for numbered lists (often indicate workflows)
        if re.search(r'^\d+\.', content, re.MULTILINE):
            scores['workflow'] += 2
        
        # Check for step-by-step patterns
        if any(pattern in content for pattern in ['step 1', 'first,', 'then,', 'finally,']):
            scores['workflow'] += 2
        
        # Return type with highest score, default to concept
        max_type = max(scores.items(), key=lambda x: x[1])[0]
        return max_type if scores[max_type] > 0 else 'concept'
    
    def _score_keywords(self, text: str, keywords: List[str]) -> int:
        """Score text based on keyword matches"""
        score = 0
        for keyword in keywords:
            if keyword in text:
                score += 1
        return score


class KnowledgeGraphBuilder:
    """Builds knowledge graph from parsed markdown files"""
    
    def __init__(self):
        self.nodes: List[Node] = []
        self.edges: List[Edge] = []
        self.node_name_to_id: Dict[str, str] = {}
        
    def add_file(self, file_path: str) -> None:
        """Process a markdown file and add to knowledge graph"""
        parser = MarkdownParser(file_path)
        parsed = parser.parse()
        
        classifier = SectionClassifier()
        
        # Create nodes from sections
        for section in parsed['sections']:
            node_type = classifier.classify(section, parsed['frontmatter'])
            node_id = str(uuid.uuid4())
            
            node = Node(
                id=node_id,
                name=section['heading'],
                type=node_type,
                content=section['content'],
                metadata={
                    'level': section['level'],
                    'tags': parsed['frontmatter'].get('tags', []),
                    'date': parsed['frontmatter'].get('date', datetime.now().isoformat()),
                    'word_count': len(section['content'].split())
                },
                source_file=os.path.basename(file_path)
            )
            
            self.nodes.append(node)
            self.node_name_to_id[section['heading']] = node_id
        
        # Create edges from wikilinks
        for wikilink in parsed['wikilinks']:
            self._create_reference_edges(wikilink, parsed['sections'])
    
    def _create_reference_edges(self, target_name: str, sections: List[Dict[str, Any]]) -> None:
        """Create edges for wikilink references"""
        # Find which section contains this wikilink
        for section in sections:
            if f"[[{target_name}]]" in section['content'] or f"[[{target_name}|" in section['content']:
                source_name = section['heading']
                
                # Create edge if both nodes exist
                if source_name in self.node_name_to_id and target_name in self.node_name_to_id:
                    edge_id = str(uuid.uuid4())
                    edge = Edge(
                        id=edge_id,
                        source_id=self.node_name_to_id[source_name],
                        target_id=self.node_name_to_id[target_name],
                        type='REFERENCES',
                        confidence=1.0
                    )
                    self.edges.append(edge)
    
    def build_graph(self) -> Dict[str, Any]:
        """Build the final knowledge graph structure"""
        return {
            'version': '1.0',
            'generated_at': datetime.now().isoformat(),
            'stats': {
                'total_nodes': len(self.nodes),
                'total_edges': len(self.edges),
                'node_types': self._count_node_types()
            },
            'nodes': [node.to_dict() for node in self.nodes],
            'edges': [edge.to_dict() for edge in self.edges]
        }
    
    def _count_node_types(self) -> Dict[str, int]:
        """Count nodes by type"""
        counts = {}
        for node in self.nodes:
            counts[node.type] = counts.get(node.type, 0) + 1
        return counts


class IngestionPipeline:
    """Main ingestion pipeline orchestrator"""
    
    def __init__(self, input_dir: str = 'inputs', output_file: str = 'knowledge-graph.json'):
        self.input_dir = Path(input_dir)
        self.output_file = output_file
        self.graph_builder = KnowledgeGraphBuilder()
    
    def run(self) -> None:
        """Run the complete ingestion pipeline"""
        print(f"🚀 Starting ingestion pipeline...")
        print(f"📂 Input directory: {self.input_dir}")
        
        # Check if input directory exists
        if not self.input_dir.exists():
            print(f"❌ Error: Input directory '{self.input_dir}' does not exist")
            return
        
        # Find all markdown files
        md_files = list(self.input_dir.glob('**/*.md'))
        
        if not md_files:
            print(f"⚠️  No markdown files found in '{self.input_dir}'")
            return
        
        print(f"📄 Found {len(md_files)} markdown file(s)")
        
        # Process each file
        for md_file in md_files:
            print(f"   Processing: {md_file.name}")
            try:
                self.graph_builder.add_file(str(md_file))
            except Exception as e:
                print(f"   ⚠️  Error processing {md_file.name}: {e}")
        
        # Build and save knowledge graph
        print(f"\n🔨 Building knowledge graph...")
        graph = self.graph_builder.build_graph()
        
        print(f"📊 Graph statistics:")
        print(f"   - Total nodes: {graph['stats']['total_nodes']}")
        print(f"   - Total edges: {graph['stats']['total_edges']}")
        print(f"   - Node types: {graph['stats']['node_types']}")
        
        # Save to JSON
        print(f"\n💾 Saving to {self.output_file}...")
        with open(self.output_file, 'w', encoding='utf-8') as f:
            json.dump(graph, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Pipeline complete! Knowledge graph saved to {self.output_file}")


def main():
    """Main entry point"""
    pipeline = IngestionPipeline()
    pipeline.run()


if __name__ == '__main__':
    main()

# Made with Bob
