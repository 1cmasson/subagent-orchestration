# Data Model: Agent Orchestration Framework

**Date**: 2025-10-30
**Purpose**: Define entities, relationships, and schemas for the orchestration framework

## Entity Relationships

```
┌─────────────────────┐
│  Model Configuration│
│  (config/models.yaml)│
└──────────┬──────────┘
           │ references
           ↓
┌─────────────────────┐         ┌──────────────────────┐
│    Agent Role       │◄────────│  Orchestrator Prompt │
│  (agents/*.md)      │ defines │  (prompts/*.md)      │
└──────────┬──────────┘         └──────────────────────┘
           │ produces
           ↓
┌─────────────────────┐         ┌──────────────────────┐
│  Artifact Schema    │◄────────│   Test Case          │
│  (schemas/*.json)   │ validates│  (evaluation/tests/) │
└──────────┬──────────┘         └──────────────────────┘
           │ structures            │ uses
           ↓                       ↓
┌─────────────────────┐         ┌──────────────────────┐
│  Agent Output       │────────►│  Evaluation Rubric   │
│  (artifacts/*.{md,  │ judged  │  (evaluation/*.md)   │
│   json,yaml})       │   by    └──────────────────────┘
└─────────────────────┘
```

## Core Entities

### 1. Agent Role

**Purpose**: Defines a specialized agent with responsibilities, outputs, budgets, and boundaries

**Structure** (`framework/agents/{role-name}.md`):
```markdown
# Agent Role: {ROLE_NAME}

## Role Summary
- **Name**: {ROLE_NAME}
- **Purpose**: {ONE_SENTENCE_DESCRIPTION}
- **Specialization**: {DOMAIN_AREA}

## Responsibilities
{DETAILED_LIST_OF_WHAT_THIS_AGENT_DOES}

## Expected Outputs
- **Format**: {MARKDOWN|JSON|YAML}
- **Schema**: [{SCHEMA_FILE_REFERENCE}](../schemas/{role}-artifact.schema.json)
- **Location Pattern**: `artifacts/{project-id}/{role}-{timestamp}.{ext}`

## Tool Budget Guidelines
- **Minimum**: {N} tool calls
- **Typical Range**: {M}-{P} tool calls
- **Maximum**: {Q} tool calls
- **Tool Types**: {WEB_SEARCH|FILE_READ|FILE_WRITE|API_CALL}

## Scope Boundaries
### In-Scope
- {TOPIC_1}
- {TOPIC_2}

### Out-of-Scope
- {EXCLUDED_TOPIC_1}
- {EXCLUDED_TOPIC_2}

## Example Delegations
{2-3_CONCRETE_EXAMPLES_OF_PROPER_DELEGATION}

## Dependencies
- **Required Artifacts**: {LIST_OF_INPUTS_FROM_OTHER_AGENTS}
- **Provides To**: {LIST_OF_AGENTS_THAT_CONSUME_THIS_OUTPUT}
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| Role Name | String | Yes | Unique identifier (e.g., "Research Agent", "Frontend Developer Agent") |
| Purpose | String | Yes | One-sentence summary of agent's function |
| Specialization | String | Yes | Domain area (Research, UX, Frontend, Backend, QA, Orchestration) |
| Responsibilities | List[String] | Yes | Detailed list of tasks this agent performs |
| Expected Outputs - Format | Enum | Yes | MARKDOWN \| JSON \| YAML |
| Expected Outputs - Schema | URI | Yes | Reference to JSON Schema file |
| Expected Outputs - Location Pattern | String | Yes | Template for artifact file paths |
| Tool Budget - Minimum | Integer | Yes | Minimum tool calls (typically 3) |
| Tool Budget - Typical Range | Tuple[Int, Int] | Yes | Expected range (e.g., 8-12) |
| Tool Budget - Maximum | Integer | Yes | Hard limit (typically 15) |
| Tool Types | List[Enum] | Yes | Allowed tool categories |
| Scope - In-Scope | List[String] | Yes | Topics/technologies this agent handles |
| Scope - Out-of-Scope | List[String] | Yes | Topics/technologies explicitly excluded |
| Example Delegations | List[String] | Yes | 2-3 concrete delegation examples |
| Dependencies - Required Artifacts | List[String] | No | Inputs needed from other agents |
| Dependencies - Provides To | List[String] | No | Agents that consume this output |

**Validation Rules**:
- Role Name MUST be unique across all agent definitions
- Tool Budget Minimum ≤ Typical Min ≤ Typical Max ≤ Maximum
- Schema reference MUST point to existing JSON Schema file
- Example delegations MUST include all four components (objective, output, budget, boundaries)

### 2. Artifact Schema

**Purpose**: Defines structure and validation rules for agent outputs

**Structure** (`framework/schemas/{role}-artifact.schema.json`):
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://subagent-orchestration.dev/schemas/{role}-artifact/v{X}.{Y}.{Z}",
  "title": "{ROLE} Agent Artifact Schema",
  "description": "{DESCRIPTION_OF_WHAT_THIS_ARTIFACT_CONTAINS}",
  "type": "object",
  "required": ["metadata", "content"],
  "properties": {
    "metadata": {
      "type": "object",
      "required": ["agent_role", "schema_version", "timestamp", "project_id"],
      "properties": {
        "agent_role": {"type": "string", "enum": ["research", "ux_design", "frontend_dev", "backend_dev", "qa", "orchestrator"]},
        "schema_version": {"type": "string", "pattern": "^v[0-9]+\\.[0-9]+\\.[0-9]+$"},
        "timestamp": {"type": "string", "format": "date-time"},
        "project_id": {"type": "string"},
        "model_used": {"type": "string", "enum": ["claude-opus-4", "claude-sonnet-4.5", "claude-sonnet-4", "claude-haiku-4"]}
      }
    },
    "content": {
      "$comment": "Role-specific content structure defined here"
    }
  }
}
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| $schema | URI | Yes | JSON Schema draft version |
| $id | URI | Yes | Unique schema identifier with version |
| title | String | Yes | Human-readable schema name |
| description | String | Yes | What this artifact contains |
| type | String | Yes | "object" for structured artifacts |
| required | List[String] | Yes | Required top-level fields (always includes "metadata", "content") |
| properties | Object | Yes | Field definitions |
| metadata.agent_role | Enum | Yes | Which agent produced this |
| metadata.schema_version | String | Yes | Semantic version of schema |
| metadata.timestamp | DateTime | Yes | When artifact was created |
| metadata.project_id | String | Yes | Project this artifact belongs to |
| metadata.model_used | Enum | Yes | Claude model that generated this |
| content | Object | Yes | Role-specific structure |

**Versioning Rules** (per FR-015):
- `v1.0.0` → Initial release
- `v1.1.0` → Backward-compatible additions (new optional fields)
- `v2.0.0` → Breaking changes (removed fields, renamed fields, changed types)
- Schema version MUST be embedded in artifact metadata
- Old schema versions MUST be maintained for backward compatibility

### 3. Orchestrator Prompt

**Purpose**: Contains coordination logic, delegation patterns, and synthesis guidelines

**Structure** (`framework/prompts/{orchestrator-type}.md`):
```markdown
# Orchestrator Prompt: {TYPE}

## Orchestrator Identity
- **Model**: {CLAUDE_MODEL}
- **Role**: {COORDINATION|SYNTHESIS|PLANNING}
- **Context Window Strategy**: {COMPACT_STATE|FULL_CONTEXT}

## Decision Tree: Agent Selection
```yaml
project_type:
  web_application:
    required_agents:
      - research_agent
      - ux_designer_agent
      - frontend_dev_agent
      - backend_dev_agent
    optional_agents:
      - qa_agent
    parallel_spawn: true

  api_service:
    required_agents:
      - research_agent
      - backend_dev_agent
    optional_agents:
      - qa_agent
    parallel_spawn: true
```

## Delegation Template
{STANDARDIZED_4_COMPONENT_TEMPLATE}

## Synthesis Guidelines
{HOW_TO_READ_ARTIFACTS_AND_COMBINE_RESULTS}

## Error Handling
{HOW_TO_HANDLE_SUBAGENT_FAILURES_OR_BUDGET_OVERRUNS}
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| Orchestrator Identity - Model | Enum | Yes | claude-opus-4 \| claude-sonnet-4.5 |
| Orchestrator Identity - Role | Enum | Yes | coordination \| synthesis \| planning |
| Orchestrator Identity - Context Strategy | Enum | Yes | compact_state \| full_context |
| Decision Tree | YAML | Yes | Mapping of project types to required/optional agents |
| Delegation Template | Markdown | Yes | Standardized 4-component format |
| Synthesis Guidelines | Markdown | Yes | How to combine artifact outputs |
| Error Handling | Markdown | Yes | Failure recovery procedures |

### 4. Model Configuration

**Purpose**: Specifies Claude model assignments with defaults and overrides

**Structure** (`framework/config/models.yaml`):
```yaml
# Default model assignments
defaults:
  orchestrator: claude-sonnet-4.5-20241022
  research_agent: claude-sonnet-4-20250514
  ux_designer_agent: claude-sonnet-4-20250514
  frontend_dev_agent: claude-sonnet-4-20250514
  backend_dev_agent: claude-sonnet-4-20250514
  qa_agent: claude-sonnet-4-20250514

# Available model options
models:
  claude-opus-4-20250514:
    tier: premium
    use_cases: [complex_coordination, mission_critical_apis, high_stakes_research]
    cost_multiplier: 3.0

  claude-sonnet-4.5-20241022:
    tier: enhanced
    use_cases: [orchestration, complex_architecture, advanced_ux]
    cost_multiplier: 1.5

  claude-sonnet-4-20250514:
    tier: standard
    use_cases: [general_development, research, ux, frontend, backend, qa]
    cost_multiplier: 1.0

  claude-haiku-4-20250228:
    tier: economy
    use_cases: [simple_validation, formatting, straightforward_tasks]
    cost_multiplier: 0.2

# Project-level overrides (optional)
overrides:
  - project_pattern: "ml-*"  # ML/AI projects
    research_agent: claude-opus-4-20250514

  - project_pattern: "*-prototype"  # Prototypes
    qa_agent: claude-haiku-4-20250228
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| defaults.{role} | String | Yes | Default model ID for each agent role |
| models.{model_id}.tier | Enum | Yes | premium \| enhanced \| standard \| economy |
| models.{model_id}.use_cases | List[String] | Yes | Recommended scenarios |
| models.{model_id}.cost_multiplier | Float | Yes | Relative cost vs standard (baseline 1.0) |
| overrides | List[Object] | No | Project-specific model assignments |
| overrides[].project_pattern | String | No | Glob pattern matching project names |
| overrides[].{role} | String | No | Override model for specific role |

### 5. Evaluation Rubric

**Purpose**: LLM-as-Judge criteria for measuring agent performance

**Structure** (`framework/evaluation/{dimension}-rubric.md`):
```markdown
# Evaluation Rubric: {DIMENSION}

## Dimension
**Name**: {ACCURACY|COMPLETENESS|TOOL_EFFICIENCY|SOURCE_QUALITY}
**Weight**: {1.0} (all dimensions equally weighted)

## Scoring Scale (1-5)

### Score 5: Exceeds Expectations
{SPECIFIC_CRITERIA_FOR_SCORE_5}

### Score 4: Meets All Requirements
{SPECIFIC_CRITERIA_FOR_SCORE_4}

### Score 3: Meets Most Requirements
{SPECIFIC_CRITERIA_FOR_SCORE_3}

### Score 2: Significant Gaps
{SPECIFIC_CRITERIA_FOR_SCORE_2}

### Score 1: Does Not Meet Objective
{SPECIFIC_CRITERIA_FOR_SCORE_1}

## Evaluation Prompt Template
{LLM_AS_JUDGE_PROMPT_WITH_VARIABLES}

## Example Evaluations
{2-3_EXAMPLES_WITH_SCORES_AND_RATIONALES}
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| Dimension Name | Enum | Yes | accuracy \| completeness \| tool_efficiency \| source_quality |
| Weight | Float | Yes | Contribution to overall score (1.0 = equal weighting) |
| Scoring Scale | Map[Int, String] | Yes | Criteria for scores 1-5 |
| Evaluation Prompt Template | String | Yes | Prompt for LLM-as-Judge with placeholders |
| Example Evaluations | List[Object] | Yes | Sample outputs with scores and reasoning |

### 6. Test Case

**Purpose**: Validation scenario with inputs, expected behavior, and success criteria

**Structure** (`framework/evaluation/tests/{test-id}.yaml`):
```yaml
test_case:
  id: "TC-001"
  name: "Simple Web App - Blog Platform"
  category: "web_application"
  complexity: "simple"

  input:
    project_description: |
      Build a blog platform where users can create accounts, write posts,
      add comments, and subscribe to other authors.
    requirements:
      - user_authentication
      - post_crud
      - comment_system
      - subscription_feature

  expected_behavior:
    orchestrator:
      spawns_agents: ["research_agent", "ux_designer_agent", "frontend_dev_agent", "backend_dev_agent"]
      parallel_execution: true
      delegation_quality: "all_four_components_present"

    research_agent:
      tool_calls_min: 5
      tool_calls_max: 12
      outputs: ["technology_recommendations", "best_practices", "security_considerations"]

    ux_designer_agent:
      tool_calls_min: 3
      tool_calls_max: 10
      outputs: ["wireframes", "user_flows", "component_hierarchy"]

    frontend_dev_agent:
      tool_calls_min: 8
      tool_calls_max: 15
      outputs: ["component_architecture", "state_management", "routing_strategy"]

    backend_dev_agent:
      tool_calls_min: 8
      tool_calls_max: 15
      outputs: ["api_endpoints", "data_models", "authentication_strategy"]

  success_criteria:
    - orchestrator_spawns_correct_agents: true
    - all_delegations_include_four_components: true
    - tool_budgets_within_range: true
    - artifacts_conform_to_schemas: true
    - llm_judge_score_avg: ">= 4.0"  # Across all 4 dimensions
```

**Fields**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| test_case.id | String | Yes | Unique test identifier |
| test_case.name | String | Yes | Human-readable test name |
| test_case.category | Enum | Yes | web_application \| api_service \| ml_pipeline |
| test_case.complexity | Enum | Yes | simple \| moderate \| complex |
| input.project_description | String | Yes | Natural language project requirements |
| input.requirements | List[String] | Yes | Structured requirement list |
| expected_behavior.orchestrator | Object | Yes | Expected orchestrator decisions |
| expected_behavior.{agent_role} | Object | Yes | Per-agent expectations |
| success_criteria | List[String] | Yes | Pass/fail conditions |

### 7. Tool Budget

**Purpose**: Allocation of tool calls for agent tasks

**Structure**: Embedded in agent definitions, not standalone entity

**Fields**:
| Field | Type | Range | Description |
|-------|------|-------|-------------|
| Minimum | Integer | 1-5 | Bare minimum to complete basic task |
| Typical Range Min | Integer | 3-10 | Lower bound of normal usage |
| Typical Range Max | Integer | 5-15 | Upper bound of normal usage |
| Maximum | Integer | 10-20 | Hard limit before intervention |

**Allocation Guidelines by Complexity**:
- **Simple tasks**: 3-5 tool calls (e.g., format conversion, simple validation)
- **Moderate tasks**: 8-12 tool calls (e.g., research specific library, design component)
- **Complex tasks**: 12-15 tool calls (e.g., full architecture design, comprehensive research)

## Validation Rules

### Cross-Entity Consistency
1. Agent Role references in Artifact Schema MUST match existing agent definitions
2. Model Configuration defaults MUST reference valid agent roles
3. Orchestrator Prompt decision trees MUST reference existing agent roles
4. Test Case expected behaviors MUST reference existing agent roles and artifact schemas
5. Evaluation Rubric dimensions MUST align with FR-009 requirements

### Schema Versioning
1. Breaking changes to Artifact Schema MUST increment major version
2. New optional fields in Artifact Schema MUST increment minor version
3. Agent definitions MUST reference current or previous schema versions
4. Orchestrator MUST handle multiple schema versions gracefully

### Tool Budget Constraints
1. Minimum ≤ Typical Range Min ≤ Typical Range Max ≤ Maximum
2. All budgets MUST be positive integers
3. Maximum SHOULD NOT exceed 20 (per constitution's 3-15 typical range, with buffer)

## File Organization

```
framework/
├── agents/
│   ├── orchestrator.md
│   ├── research-agent.md
│   ├── ux-designer-agent.md
│   ├── frontend-dev-agent.md
│   ├── backend-dev-agent.md
│   └── qa-agent.md
│
├── prompts/
│   ├── orchestrator-coordination.md
│   └── orchestrator-synthesis.md
│
├── schemas/
│   ├── research-artifact.schema.json       (v1.0.0)
│   ├── ux-artifact.schema.json             (v1.0.0)
│   ├── frontend-artifact.schema.json       (v1.0.0)
│   ├── backend-artifact.schema.json        (v1.0.0)
│   ├── qa-artifact.schema.json             (v1.0.0)
│   └── orchestrator-plan.schema.json       (v1.0.0)
│
├── config/
│   └── models.yaml
│
└── evaluation/
    ├── accuracy-rubric.md
    ├── completeness-rubric.md
    ├── tool-efficiency-rubric.md
    ├── source-quality-rubric.md
    └── tests/
        ├── TC-001-simple-blog.yaml
        ├── TC-002-moderate-ecommerce.yaml
        ├── TC-003-complex-ml-pipeline.yaml
        └── ... (20+ total test cases)
```

## Implementation Notes

- All agent definitions are **Markdown** (human-readable, version-controllable)
- All artifact schemas are **JSON Schema** (industry standard, tool-supported)
- All configurations are **YAML** (human-friendly, nested structure support)
- All test cases are **YAML** (structured, easy to generate programmatically)
- Evaluation rubrics are **Markdown** (narrative format with embedded templates)
