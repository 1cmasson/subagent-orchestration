# Multi-Agent Orchestration Framework

**Version**: 1.0.0

This directory contains the reusable framework components for building web applications using coordinated AI agents. The framework follows Anthropic's proven multi-agent orchestration patterns with 90%+ performance improvements through parallel execution.

## Overview

The framework provides standardized agent definitions, artifact schemas, orchestrator prompts, and evaluation rubrics that can be applied to any web application project. All components are project-agnostic and use placeholder tokens for customization.

## Directory Structure

```
framework/
├── agents/          # Reusable agent role definitions
├── prompts/         # Orchestrator coordination and synthesis prompts
├── schemas/         # JSON Schema definitions for agent artifacts
├── config/          # Model and API configuration
├── evaluation/      # LLM-as-judge rubrics and test cases
└── README.md        # This file
```

---

## 📁 agents/

**Purpose**: Define reusable agent roles with clear responsibilities, I/O formats, and tool budgets.

### Structure

Each agent definition is a Markdown file following this template:

```markdown
# [Agent Name] Agent

## Role Summary
Brief description of the agent's purpose and capabilities.

## Responsibilities
- Responsibility 1
- Responsibility 2
- ...

## Expected Outputs
Reference to artifact schema: `schemas/[agent]-artifact.schema.json`

## Tool Budget
- Minimum: X calls
- Typical: Y calls
- Maximum: Z calls

## Scope Boundaries
**In Scope:**
- Task 1
- Task 2

**Out of Scope:**
- Task 3
- Task 4

## Example Delegations
[2-3 examples of proper delegation with objective/output/budget/boundaries]
```

### Available Agents

| Agent | Purpose | Tool Budget | Schema |
|-------|---------|-------------|--------|
| **Research Agent** | Technology research, best practices, security | 5-15 calls | `research-artifact.schema.json` |
| **UX Designer Agent** | User flows, wireframes, component hierarchy | 3-10 calls | `ux-artifact.schema.json` |
| **Frontend Developer Agent** | React/Next.js/Tailwind architecture | 8-15 calls | `frontend-artifact.schema.json` |
| **Backend Developer Agent** | API design, data models, authentication | 8-15 calls | `backend-artifact.schema.json` |
| **QA Agent** | Test strategy, edge cases, validation | 5-12 calls | `qa-artifact.schema.json` |
| **Orchestrator** | Coordinates agents, synthesizes results | Minimal | `orchestrator-plan.schema.json` |

### Usage

1. **Reference in Orchestrator**: Use agent definitions to determine which agents to spawn for a project type
2. **Delegation**: Follow the 4-component pattern (objective, output format, tool budget, task boundaries)
3. **Validation**: Ensure each agent definition has all required components per `agents/README.md`

### Validation Checklist

Before using an agent definition, verify it contains:
- ✅ Role summary (1-2 sentences)
- ✅ Responsibilities list (3-7 items)
- ✅ Expected outputs section with schema reference
- ✅ Tool budget with min/typical/max values
- ✅ Scope boundaries (in-scope and out-of-scope)
- ✅ 2-3 example delegations

---

## 📁 prompts/

**Purpose**: Orchestrator prompts for coordinating agents and synthesizing results.

### Structure

```
prompts/
├── orchestrator-coordination.md   # Main coordination logic
├── orchestrator-synthesis.md      # Result synthesis guidelines
├── examples/                      # Example delegations
└── README.md                      # Usage documentation
```

### Key Prompts

#### `orchestrator-coordination.md`
Defines how the orchestrator:
- Analyzes project requirements
- Determines which agents to spawn (decision tree)
- Creates proper delegations with 4 components
- Handles parallel execution
- Manages errors and budget overruns

**Decision Tree Format** (YAML):
```yaml
project_types:
  web_application:
    required_agents: [research, ux, frontend, backend]
    optional_agents: [qa]
    parallel_spawn: true
```

#### `orchestrator-synthesis.md`
Guidelines for:
- Reading artifacts from filesystem (by path reference, not content)
- Combining multi-agent results without information loss
- Identifying integration points (frontend ↔ backend, UX ↔ frontend)
- Creating unified project plan
- Handling conflicting recommendations

### Delegation Template

All orchestrator delegations must include **4 components** per Anthropic's research:

1. **Objective**: What the agent should accomplish
2. **Output Format**: Expected artifact structure with schema reference
3. **Tool Budget**: Min/typical/max tool calls allowed
4. **Task Boundaries**: Clear in-scope and out-of-scope items

**Example**:
```
Objective: Research authentication libraries for a Next.js application

Output Format: research-artifact.schema.json with:
- Summary of findings
- 3+ sources with citations
- Recommendations with rationale

Tool Budget: 8-12 tool calls

Boundaries:
In Scope: OAuth providers, JWT libraries, session management, security best practices
Out of Scope: Implementation details, specific code examples
```

### Usage

1. Load `orchestrator-coordination.md` as system prompt for orchestrator agent
2. Use decision tree to determine agents for project type
3. Create delegations using 4-component template
4. After agents complete, use `orchestrator-synthesis.md` to combine results

---

## 📁 schemas/

**Purpose**: JSON Schema definitions for agent artifacts enabling reliable communication.

### Structure

```
schemas/
├── research-artifact.schema.json      # Research agent outputs
├── ux-artifact.schema.json            # UX designer outputs
├── frontend-artifact.schema.json      # Frontend dev outputs
├── backend-artifact.schema.json       # Backend dev outputs
├── qa-artifact.schema.json            # QA agent outputs
├── orchestrator-plan.schema.json      # Final orchestrator plan
├── examples/                          # Valid example artifacts
└── README.md                          # Schema versioning docs
```

### Schema Structure

All artifact schemas follow this pattern:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["metadata", "content"],
  "properties": {
    "metadata": {
      "type": "object",
      "required": ["agent_role", "schema_version", "timestamp", "project_id", "model_used"],
      "properties": {
        "agent_role": {"type": "string"},
        "schema_version": {"type": "string"},
        "timestamp": {"type": "string", "format": "date-time"},
        "project_id": {"type": "string"},
        "model_used": {"type": "string"}
      }
    },
    "content": {
      "type": "object",
      "required": ["..."],
      "properties": {
        "...": "agent-specific content"
      }
    }
  }
}
```

### Versioning

Schemas use **semantic versioning** (MAJOR.MINOR.PATCH):
- **MAJOR**: Breaking changes (remove required field, change field type)
- **MINOR**: Backward-compatible additions (new optional field)
- **PATCH**: Clarifications, documentation updates

Example: `v1.2.0` → `v2.0.0` if removing a required field

### Usage

1. **Agent Output**: Agents write artifacts conforming to their schema
2. **Validation**: Use `validate-artifact` CLI to check schema compliance
3. **Orchestrator Input**: Orchestrator reads validated artifacts with confidence
4. **Examples**: See `schemas/examples/` for valid artifact samples

---

## 📁 config/

**Purpose**: Model selection and API configuration for the orchestration system.

### Structure

```
config/
├── models.yaml    # Model assignments per agent role
├── api.yaml       # API configuration and rate limits
└── README.md      # Configuration guidelines
```

### `models.yaml`

Defines which Claude model to use for each agent role:

```yaml
default_models:
  orchestrator: claude-sonnet-4.5-20250514
  research_agent: claude-sonnet-4-20250514
  ux_designer_agent: claude-sonnet-4-20250514
  frontend_dev_agent: claude-sonnet-4-20250514
  backend_dev_agent: claude-sonnet-4-20250514
  qa_agent: claude-sonnet-4-20250514

alternatives:
  orchestrator:
    - model: claude-opus-4-20250514
      tier: premium
      use_cases: ["Complex coordination with 10+ agents"]
      cost_multiplier: 3.0
```

**Model Tiers**:
- **Premium**: Opus 4 (3x cost, maximum reasoning)
- **Enhanced**: Sonnet 4.5 (1.5x cost, enhanced capabilities)
- **Standard**: Sonnet 4 (1.0x cost, balanced performance) ← Default
- **Economy**: Haiku 4 (0.2x cost, simple tasks only)

**Project Overrides**:
Create `projects/your-project/models.yaml` to override models for specific projects:
```yaml
overrides:
  research_agent: claude-opus-4-20250514
  qa_agent: claude-haiku-4-20250514
```

### `api.yaml`

Configures API access and rate limiting:

```yaml
anthropic:
  api_key: "${ANTHROPIC_API_KEY}"
  base_url: "https://api.anthropic.com"

rate_limiting:
  max_concurrent_requests: 12
  requests_per_minute: 50
  tokens_per_minute: 40000

error_handling:
  retry:
    max_attempts: 3
  agent_failure_strategy: "continue_with_partial_results"
```

**Important**: Never commit actual API keys. Use environment variables.

### Usage

1. **Set API Key**: `export ANTHROPIC_API_KEY='your-key-here'`
2. **Choose Models**: Start with defaults, upgrade specific agents as needed
3. **Monitor Costs**: Framework uses 15x tokens vs. single-agent (per Anthropic research)
4. **Override Per Project**: Create project-specific config for special requirements

---

## 📁 evaluation/

**Purpose**: LLM-as-judge rubrics and test cases for measuring agent performance.

### Structure

```
evaluation/
├── accuracy-rubric.md          # Factual correctness evaluation
├── completeness-rubric.md      # Requirement coverage evaluation
├── tool-efficiency-rubric.md   # Tool budget adherence evaluation
├── source-quality-rubric.md    # Source reliability evaluation
├── tests/                      # Test case definitions
│   ├── test-case-template.yaml
│   ├── TC-001-simple-blog.yaml
│   ├── TC-002-moderate-ecommerce.yaml
│   └── TC-003-complex-ml-pipeline.yaml
└── README.md                   # Evaluation framework docs
```

### Evaluation Dimensions

The framework evaluates agent outputs across **4 dimensions** (1-5 scale):

| Dimension | Weight | Pass Threshold | Evaluator Model |
|-----------|--------|----------------|-----------------|
| **Accuracy** | 1.0 | ≥4.0 | Claude Sonnet 4 |
| **Completeness** | 1.0 | ≥4.0 | Claude Sonnet 4 |
| **Tool Efficiency** | 1.0 | ≥4.0 | Claude Sonnet 4 |
| **Source Quality** | 1.0 | ≥4.0 | Claude Sonnet 4 |

**Overall Pass**: Average score ≥4.0 across all dimensions

### Scoring Scale

- **5**: Exceeds requirements, authoritative sources, optimal tool usage
- **4**: Meets all requirements fully, appropriate tool usage
- **3**: Meets most requirements with minor gaps
- **2**: Significant gaps or errors
- **1**: Fundamentally inadequate

### Test Cases

Test cases cover **3 complexity levels**:

1. **Simple** (TC-001): Basic web app (blog, portfolio)
   - Agents: Research, UX, Frontend, Backend
   - Tool calls: 5-10 per agent
   - Expected: Straightforward architecture

2. **Moderate** (TC-002): E-commerce, dashboards
   - Agents: Research, UX, Frontend, Backend, QA
   - Tool calls: 8-15 per agent
   - Expected: Complex state management, payments

3. **Complex** (TC-003): ML pipelines, real-time systems
   - Agents: All + upgraded models
   - Tool calls: 12-15 per agent
   - Expected: Sophisticated architecture, performance optimization

### Usage

1. **Run Evaluation**: `evaluate --artifacts artifacts/my-project/ --output report.md`
2. **Review Scores**: Check per-dimension scores and rationales
3. **Iterate**: If score <4.0, identify issues and re-run with adjustments
4. **Add Test Cases**: Contribute new test cases covering different scenarios

**Target**: ≥80% test case success rate (per FR-009 functional requirement)

---

## Quick Start

### 1. Set Up API Access

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

### 2. Review Agent Definitions

```bash
ls framework/agents/
cat framework/agents/research-agent.md
```

### 3. Understand Artifact Schemas

```bash
ls framework/schemas/
cat framework/schemas/research-artifact.schema.json
```

### 4. Configure Models (Optional)

```bash
# Edit to upgrade specific agents
vim framework/config/models.yaml
```

### 5. Run Example Orchestration

```bash
orchestrate --project projects/example-blog/project.yaml
```

### 6. Validate Results

```bash
# Check artifact validity
validate-artifact \
  --artifacts artifacts/example-blog \
  --schemas framework/schemas

# Evaluate quality
evaluate \
  --artifacts artifacts/example-blog \
  --output eval-report.md
```

---

## Architecture Principles

### 1. Proper Delegation (4 Components)
✅ **Objective**: Clear goal for the agent
✅ **Output Format**: Schema reference with expected structure
✅ **Tool Budget**: Min/typical/max tool calls
✅ **Task Boundaries**: Explicit in-scope and out-of-scope

### 2. Parallel Execution
- Spawn 3-5 agents in parallel (per Anthropic research)
- Each agent uses 3+ tools in parallel
- 90% performance improvement vs. sequential

### 3. Filesystem-Based Communication
- Agents write artifacts directly to filesystem
- Orchestrator reads artifact paths, not contents
- Avoids "telephone game" through orchestrator
- Enables artifact versioning and validation

### 4. Scale Effort to Complexity
- Simple tasks: 1 agent, 3-10 tool calls
- Moderate tasks: 2-4 agents, 10-15 calls each
- Complex tasks: 5+ agents with divided responsibilities

### 5. Wide-to-Narrow Search
- Start with broad 1-3 word queries
- Evaluate results
- Progressively narrow focus

---

## Cost Optimization

### Token Multiplication Effect
**Key Finding** (Anthropic research): Multi-agent systems use **15× more tokens** than single-agent chat.

### Optimization Strategies

1. **Start with Standard Models**
   - Use Sonnet 4 by default for all agents
   - Only upgrade to Sonnet 4.5 or Opus 4 when justified

2. **Monitor Tool Budgets**
   - Stay within typical ranges: Research (10), UX (7), Dev (12), QA (8)
   - Excess tool calls = wasted tokens

3. **Use Economy Models Selectively**
   - Haiku 4 suitable for: validation, formatting, simple lookups
   - Not suitable for: complex reasoning, architecture, research

4. **Limit Parallel Agents**
   - Optimal: 3-5 agents in parallel
   - Diminishing returns beyond 5 agents

5. **Project-Specific Overrides**
   - Prototype projects: Downgrade QA to Haiku
   - ML projects: Upgrade Research to Opus/Sonnet 4.5
   - Enterprise projects: Upgrade Orchestrator to Opus

---

## Contributing

See [CONTRIBUTING.md](../CONTRIBUTING.md) for:
- Adding new agent roles
- Extending artifact schemas (with versioning)
- Contributing test cases
- Maintaining framework quality

---

## References

- [Anthropic Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Claude API Documentation](https://docs.anthropic.com/)
- [JSON Schema Draft-07](https://json-schema.org/draft-07/schema)

---

## Version History

- **v1.0.0** (2025-01-01): Initial framework release
  - 6 agent definitions
  - 6 artifact schemas
  - Orchestrator coordination and synthesis prompts
  - Model and API configuration
  - 4-dimension LLM-as-judge evaluation
  - 20+ test cases

---

**Framework Status**: ✅ Production Ready

For detailed usage instructions, see [QUICKSTART.md](QUICKSTART.md).
