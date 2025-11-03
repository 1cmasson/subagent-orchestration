# Research: Agent Orchestration Framework

**Date**: 2025-10-30
**Research Focus**: Evaluation frameworks, multi-agent orchestration patterns, artifact schema validation

## Research Question 1: Evaluation Approach for Agent Definitions and Orchestrator Prompts

**Decision**: Use LLM-as-a-Judge with structured rubrics across 4 dimensions

**Rationale**:
- LLM-as-a-Judge has become the standard for evaluating AI agent outputs (2024-2025 research)
- Provides scalable, cost-effective, and consistent assessments vs manual expert evaluation
- Often aligns with human judgments more closely than humans agree with each other
- Well-suited for framework validation where we need consistent scoring across 20+ test cases

**Implementation Approach**:
1. **Four-Dimension Rubric** (as specified in FR-009):
   - **Accuracy**: Does agent output meet its stated objective? (sources correct, facts verified)
   - **Completeness**: Are all requirements from delegation addressed? (no missing components)
   - **Tool Efficiency**: Appropriate tool budget usage? (within 3-15 call range, no waste)
   - **Source Quality**: Reliable information sources? (authoritative references, not hallucinated)

2. **Scoring Method**: Pointwise grading (1-5 scale) per dimension with explicit rubrics
   - Score 5: Exceeds expectations
   - Score 4: Meets all requirements
   - Score 3: Meets most requirements, minor gaps
   - Score 2: Significant gaps, partial completion
   - Score 1: Does not meet objective

3. **Separate Evaluators**: Split each dimension into independent evaluators for consistency (research best practice)

4. **Reference-Based Evaluation**: Include boundary score descriptions in prompts for alignment

**Alternatives Considered**:
- **Human evaluation only**: Too expensive, not scalable to 20+ test cases, subjective variation
- **Automated metrics (BLEU, ROUGE)**: Not suitable for open-ended agent outputs, misses semantic quality
- **Pairwise comparison**: Requires multiple baseline agents, adds complexity for framework validation

## Research Question 2: Multi-Agent Orchestration Patterns with Claude API

**Decision**: Implement two-level parallelization with orchestrator-worker pattern per Anthropic's architecture

**Rationale**:
- Anthropic's multi-agent research system achieved 90.2% performance improvement using this pattern
- Two levels of parallelization maximize token utilization efficiency
- Aligns perfectly with constitution Principle IV (Parallel-First Execution)

**Implementation Pattern**:

### Level 1: Orchestrator Spawns 3-5 Subagents in Parallel
```
Orchestrator (Sonnet 4.5 / Opus 4)
    ↓
Spawns in parallel:
├── Research Agent (Sonnet 4)
├── UX Designer Agent (Sonnet 4)
├── Frontend Dev Agent (Sonnet 4)
├── Backend Dev Agent (Sonnet 4)
└── QA Agent (Sonnet 4)
```

### Level 2: Each Subagent Uses 3+ Tools in Parallel
```
Research Agent
    ↓
Parallel tool calls:
├── WebSearch("React canvas libraries")
├── WebSearch("bounding box UI patterns")
└── WebSearch("image segmentation best practices")
```

**Best Practices from Research**:
1. **Orchestrator responsibilities**: Global planning, delegation, state management - keep tool permissions narrow ("read and route")
2. **Subagent design**: Clear inputs/outputs, single goal per agent, isolated context
3. **Context management**: Orchestrator maintains compact global state, not every detail
4. **Performance tradeoff**: 15× more tokens than single-agent, but 90%+ quality improvement justifies cost for complex tasks
5. **Infrastructure**: Ensure API rate limits accommodate 3-5 parallel requests

**Delegation Template** (per Principle III):
```markdown
**Objective**: [Clear, specific goal - what success looks like]
**Output Format**: [Exact artifact path and schema]
**Tool Budget**: [N-M tool calls, e.g., 8-12 web searches]
**Scope Boundaries**:
  - In-scope: [Specific topics, technologies, approaches]
  - Out-of-scope: [Excluded topics to prevent drift]
```

**Alternatives Considered**:
- **Sequential execution**: Simpler but 70% slower, violates constitution
- **Single LLM with long context**: Can't exceed context window, single point of failure
- **More than 5 parallel agents**: Diminishing returns, rate limit issues, coordination complexity

## Research Question 3: Artifact Schema Validation and Structure

**Decision**: Use JSON Schema for YAML/JSON artifacts, Markdown templates for narrative outputs

**Rationale**:
- JSON Schema is the standard for validating YAML/JSON structures (highly compatible)
- Supports complex validation: data types, regex patterns, required fields, relationships
- Many editors provide autocompletion and inline validation for JSON Schema
- Separates concerns: structured data (JSON/YAML) vs narrative (Markdown)

**Schema Strategy**:

### Structured Data Artifacts (JSON/YAML)
Use JSON Schema with versioning:
```yaml
# Example: research-artifact.schema.json (v1.0.0)
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["summary", "sources", "recommendations"],
  "properties": {
    "summary": {"type": "string", "minLength": 100},
    "sources": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["title", "url", "relevance"],
        "properties": {
          "title": {"type": "string"},
          "url": {"type": "string", "format": "uri"},
          "relevance": {"type": "string", "enum": ["high", "medium", "low"]}
        }
      }
    },
    "recommendations": {"type": "array", "items": {"type": "string"}}
  }
}
```

### Narrative Artifacts (Markdown)
Use template structures with required sections:
```markdown
# Agent Definition Template
## Role Name
## Responsibilities
## Expected Outputs
- Format: [schema reference]
- Location: [artifact path pattern]
## Tool Budget
- Minimum: X calls
- Typical: Y-Z calls
- Maximum: W calls
## Scope Boundaries
### In-Scope
### Out-of-Scope
## Example Delegations
```

**Validation Tools**:
- **Python**: `pyyaml` + `jsonschema` libraries for runtime validation
- **TypeScript**: `ajv` (Another JSON Schema Validator) for tooling
- **Editors**: VSCode/Cursor with JSON Schema support for authoring

**Schema Versioning** (per FR-015):
- Semantic versioning: `v1.0.0`, `v1.1.0`, `v2.0.0`
- Breaking changes increment major version
- Backward-compatible additions increment minor version
- Schema version referenced in artifact metadata

**Alternatives Considered**:
- **XML Schema**: Verbose, less human-readable than YAML
- **Protocol Buffers**: Binary format, not suitable for human-editable artifacts
- **No schema validation**: Risk of inconsistent formats breaking orchestrator synthesis

## Research Question 4: Anthropic Claude API Model Selection

**Decision**: Implement configuration-based model selection with sensible defaults

**Rationale**:
- Different agent roles have different complexity requirements
- Cost optimization critical (15× token multiplication)
- Flexibility allows users to balance quality vs budget per project

**Default Model Assignments**:
```yaml
# framework/config/models.yaml
orchestrator:
  default: claude-sonnet-4.5-20241022
  alternatives:
    - claude-opus-4-20250514  # For complex coordination

research_agent:
  default: claude-sonnet-4-20250514
  alternatives:
    - claude-sonnet-4.5-20241022  # For complex research
    - claude-haiku-4-20250228  # For simple fact-finding

ux_designer_agent:
  default: claude-sonnet-4-20250514
  alternatives:
    - claude-sonnet-4.5-20241022  # For complex UX challenges

frontend_dev_agent:
  default: claude-sonnet-4-20250514
  alternatives:
    - claude-sonnet-4.5-20241022  # For complex UI/interactions

backend_dev_agent:
  default: claude-sonnet-4-20250514
  alternatives:
    - claude-sonnet-4.5-20241022  # For complex architecture
    - claude-opus-4-20250514  # For mission-critical APIs

qa_agent:
  default: claude-sonnet-4-20250514
  alternatives:
    - claude-haiku-4-20250228  # For simple validation tasks
```

**Configuration Override Pattern**:
```yaml
# project-level override: projects/image-segmentation/config.yaml
agents:
  research_agent:
    model: claude-opus-4-20250514  # Upgrade for ML/AI research
  qa_agent:
    model: claude-haiku-4-20250228  # Downgrade for simple tests
```

**Cost Optimization Guidelines**:
- **Haiku**: Simple validation, formatting, straightforward tasks (~80% cost reduction vs Sonnet)
- **Sonnet 4**: Balanced cost/performance for most agent work (baseline)
- **Sonnet 4.5**: Enhanced reasoning for architecture, UX, complex frontend/backend
- **Opus 4**: Mission-critical decisions, complex orchestration, high-stakes research

**Alternatives Considered**:
- **Fixed models per role**: Less flexible, can't optimize costs per project
- **Automatic model selection**: Too complex, unpredictable costs, harder to debug
- **Single model for all agents**: Wastes tokens on simple tasks, expensive at scale

## Summary of Resolved Clarifications

| Original Question | Resolution |
|------------------|------------|
| Testing approach for agent definitions/prompts | LLM-as-a-Judge with 4-dimension rubrics (accuracy, completeness, efficiency, quality), 1-5 scoring, separate evaluators |
| Multi-agent orchestration pattern | Two-level parallelization: orchestrator spawns 3-5 subagents in parallel, each subagent uses 3+ parallel tools |
| Artifact schema validation | JSON Schema for YAML/JSON artifacts, Markdown templates for narrative, semantic versioning |
| Model selection implementation | Configuration-based with defaults (Sonnet 4.5 orchestrator, Sonnet 4 subagents) and project-level overrides |

## References

- [LLM-as-a-Judge: The Complete Guide](https://www.confident-ai.com/blog/why-llm-as-a-judge-is-the-best-llm-evaluation-method)
- [Anthropic Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)
- [JSON Schema for YAML Validation](https://json-schema-everywhere.github.io/yaml)
- [Claude Subagents: Multi-Agent AI Systems Guide](https://www.cursor-ide.com/blog/claude-subagents)
- [LLMs-as-Judges: Comprehensive Survey](https://arxiv.org/html/2412.05579v2)
