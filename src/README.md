# Runtime System Documentation

**Version**: 1.0.0
**Python Requirement**: ≥3.9

## Overview

The runtime system provides Python-based orchestration for the multi-agent framework, enabling parallel agent execution, artifact management with versioning, and LLM-as-judge evaluation.

## Architecture

### Core Components

```
src/
├── parallel.py         # ParallelOrchestrator - rate-limited parallel execution
├── artifacts.py        # ArtifactManager - versioned artifact storage
├── agents.py           # AgentRegistry - Markdown agent definition parsing
├── orchestrator.py     # MultiAgentOrchestrator - main workflow coordination
├── evaluation.py       # LLMJudge - 4-dimension evaluation system
└── cli.py              # Command-line interface
```

### Component Responsibilities

**ParallelOrchestrator** (`parallel.py`):
- Manages concurrent Claude API requests with semaphore-based rate limiting
- Supports 5-12 concurrent agents (configurable, default: 5)
- Handles API errors and provides detailed execution results
- Uses asyncio for true parallel execution

**ArtifactManager** (`artifacts.py`):
- Saves artifacts with MD5 content-hash versioning: `{type}_{timestamp}_{hash}.json`
- Creates "latest" symlinks for easy access to most recent artifacts
- Validates artifacts against JSON Schemas
- Lists artifacts by project and type

**AgentRegistry** (`agents.py`):
- Loads agent definitions from Markdown files (`framework/agents/`)
- Parses 4 required components: objective, output format, tool budget, boundaries
- Converts agent definitions to Claude system prompts
- Validates agent definitions for completeness

**MultiAgentOrchestrator** (`orchestrator.py`):
- Implements full orchestration workflow:
  1. Load project specification
  2. Determine agents to spawn based on project type
  3. Create delegations with 4 components
  4. Spawn agents in parallel
  5. Poll for artifact completion
  6. Synthesize results from all agents
  7. Output final unified plan
- Reads model configuration from `framework/config/models.yaml`
- Generates synthesis in Markdown format

**LLMJudge** (`evaluation.py`):
- Evaluates artifacts across 4 dimensions: accuracy, completeness, tool efficiency, source quality
- Uses separate Claude API calls per dimension for consistency
- Loads rubrics from `framework/evaluation/*.md`
- Generates detailed reports with pass/fail (≥4.0 threshold)
- Creates summary reports for multiple artifacts

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/your-org/subagent-orchestration.git
cd subagent-orchestration
```

### Step 2: Install Dependencies

```bash
pip install -e .
```

This installs the package in editable mode with all dependencies:
- `anthropic>=0.18.0` - Claude API client
- `aiofiles>=23.0.0` - Async file I/O
- `pyyaml>=6.0` - YAML parsing
- `jsonschema>=4.17.0` - Artifact validation
- `click>=8.1.0` - CLI framework

### Step 3: Set API Key

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

Add to `~/.bashrc` or `~/.zshrc` for persistence.

## Usage

### Command 1: Orchestrate

Run multi-agent orchestration for a project.

```bash
orchestrate --project projects/example-blog/project.yaml
```

**Options:**
- `--project` (required): Path to project specification YAML
- `--output` (default: `./artifacts`): Artifact output directory
- `--max-concurrent` (default: 5): Maximum concurrent agents (5-12)
- `--orchestrator-model` (default: `claude-sonnet-4.5-20241022`): Model for orchestrator

**Example:**

```bash
orchestrate \
  --project projects/my-blog-app/project.yaml \
  --output ./artifacts \
  --max-concurrent 5 \
  --orchestrator-model claude-sonnet-4.5-20241022
```

**Output:**
```
🚀 Starting orchestration...
   Project: projects/my-blog-app/project.yaml
   Output: ./artifacts
   Max Concurrent: 5

[Orchestrator] Starting orchestration for project: my-blog-app
[Orchestrator] Spawning 4 agents: research-agent, ux-designer-agent, frontend-dev-agent, backend-dev-agent
[Orchestrator] Spawning 4 agents in parallel...
[Orchestrator] Completed: 4/4 successful
[Orchestrator] Polling for artifacts (timeout: 300s)...
[Orchestrator] ✓ Received artifact from research-agent
[Orchestrator] ✓ Received artifact from ux-designer-agent
[Orchestrator] ✓ Received artifact from frontend-dev-agent
[Orchestrator] ✓ Received artifact from backend-dev-agent
[Orchestrator] Synthesizing results from 4 artifacts...
[Orchestrator] ✓ Final plan written to artifacts/my-blog-app/orchestrator-synthesis.md

✅ Orchestration complete!
   Project ID: my-blog-app
   Agents Spawned: 4
   Artifacts: 4
   Final Plan: artifacts/my-blog-app/orchestrator-synthesis.md
```

### Command 2: Validate

Validate artifacts against JSON schemas.

```bash
validate-artifact \
  --artifacts artifacts/my-blog-app \
  --schemas framework/schemas
```

**Options:**
- `--artifacts` (required): Path to artifacts directory
- `--schemas` (required): Path to schemas directory

**Output:**
```
🔍 Validating artifacts...
   Artifacts: artifacts/my-blog-app
   Schemas: framework/schemas

  Checking: research-agent-output_2025-10-30T12:00:00_a3b2c1d4.json
    ✅ Valid

  Checking: ux-designer-agent-output_2025-10-30T12:00:15_e5f6g7h8.json
    ✅ Valid

  Checking: frontend-dev-agent-output_2025-10-30T12:00:30_i9j0k1l2.json
    ✅ Valid

  Checking: backend-dev-agent-output_2025-10-30T12:00:45_m3n4o5p6.json
    ✅ Valid

📊 Validation Summary:
   Valid: 4
   Invalid: 0
```

### Command 3: Evaluate

Evaluate artifacts using LLM-as-judge.

```bash
evaluate \
  --artifacts artifacts/my-blog-app \
  --rubrics framework/evaluation \
  --output evaluation-report.md \
  --verbose
```

**Options:**
- `--artifacts` (required): Path to artifacts directory
- `--rubrics` (default: `./framework/evaluation`): Path to evaluation rubrics
- `--output` (default: `./evaluation-report.md`): Path to output report
- `--verbose`: Show detailed per-dimension rationales

**Output:**
```
📊 Evaluating artifacts with LLM-as-judge...
   Artifacts: artifacts/my-blog-app
   Rubrics: framework/evaluation
   Output: evaluation-report.md

  Evaluating: research-agent-output_2025-10-30T12:00:00_a3b2c1d4.json
    Score: 4.5/5.0 ✅ PASS
      accuracy: 4.5/5.0
      completeness: 4.8/5.0
      tool_efficiency: 4.2/5.0
      source_quality: 4.7/5.0

  Evaluating: ux-designer-agent-output_2025-10-30T12:00:15_e5f6g7h8.json
    Score: 4.4/5.0 ✅ PASS
      accuracy: 4.6/5.0
      completeness: 4.5/5.0
      tool_efficiency: 4.0/5.0
      source_quality: 4.4/5.0

[Evaluation] Reports saved to evaluation-report.md and evaluation-report.json

📈 Evaluation Summary:
   Total: 4
   Passed: 4 (100.0%)
   Failed: 0
   Report: evaluation-report.md
```

## Configuration

### Model Configuration

Edit `framework/config/models.yaml` to set default models per agent:

```yaml
defaults:
  orchestrator: claude-sonnet-4.5-20241022
  research-agent: claude-sonnet-4-20250514
  ux-designer-agent: claude-sonnet-4-20250514
  frontend-dev-agent: claude-sonnet-4-20250514
  backend-dev-agent: claude-sonnet-4-20250514
  qa-agent: claude-sonnet-4-20250514

alternatives:
  orchestrator:
    - claude-opus-4-20250514  # For complex coordination
  research-agent:
    - claude-sonnet-4.5-20241022  # For complex research
    - claude-haiku-4-20250228     # For simple fact-finding
```

### API Configuration

Edit `framework/config/api.yaml`:

```yaml
anthropic:
  api_key: ${ANTHROPIC_API_KEY}
  default_model: claude-sonnet-4-20250514
  rate_limit:
    max_concurrent: 5
    requests_per_minute: 50
```

### Project Specification

Create `projects/{project-name}/project.yaml`:

```yaml
project:
  name: "Personal Blog Platform"
  type: "web_application"
  description: |
    A blog platform where users can create accounts, write posts,
    add comments, and subscribe to other authors.

  requirements:
    - user_authentication
    - post_crud_operations
    - comment_system
    - author_subscriptions

  tech_preferences:
    frontend: "Next.js + React + Tailwind"
    backend: "Node.js + TypeScript"
    database: "PostgreSQL"
```

## Troubleshooting

### Issue: API Rate Limit Errors

**Symptoms:**
```
❌ Orchestration failed: Rate limit exceeded
```

**Solution:**
Reduce `--max-concurrent` parameter:
```bash
orchestrate --project project.yaml --max-concurrent 3
```

Or adjust in `framework/config/api.yaml`:
```yaml
rate_limit:
  max_concurrent: 3
```

### Issue: Artifact Validation Failures

**Symptoms:**
```
❌ Invalid: 'summary' is a required property
```

**Solution:**
Check that agent definitions specify correct output schemas. Verify schema version matches:

```bash
jq '.metadata.schema_version' artifacts/my-blog-app/research-agent-output_latest.json
# Should output: "v1.0.0"

grep "schema_version" framework/agents/research-agent.md
# Should reference: v1.0.0
```

### Issue: Missing Agent Definitions

**Symptoms:**
```
[Warning] Agent definition not found: research-agent
```

**Solution:**
Ensure agent definition file exists:
```bash
ls framework/agents/research-agent.md
```

Create missing agent definition with 4 required components:
- Role summary and responsibilities
- Expected outputs (format, schema, location)
- Tool budget (minimum, typical, maximum)
- Scope boundaries (in-scope, out-of-scope)

### Issue: Artifacts Not Found During Polling

**Symptoms:**
```
[Warning] Timeout waiting for artifacts. Got 2/4
```

**Solution:**
1. Check agent API calls completed successfully
2. Verify agents have write permissions to artifacts directory
3. Increase timeout in orchestrator settings
4. Check Claude API status for service disruptions

### Issue: LLM-Judge Low Scores

**Symptoms:**
```
❌ FAIL (3.2/5.0)
   Issue: Missing security considerations
```

**Solution:**
1. Review detailed rationales in evaluation report
2. Update agent definitions to address gaps
3. Add specific requirements to delegation prompts
4. Verify rubric criteria match project needs

Edit `framework/evaluation/{dimension}-rubric.md` to adjust scoring criteria.

## Performance Optimization

### Speed Optimization (70%+ time reduction)

```yaml
# framework/config/performance.yaml
parallelization:
  max_concurrent_agents: 5      # Increase to 8-12 for faster execution
  max_concurrent_tools_per_agent: 3
  agent_timeout_seconds: 300

optimization:
  enable_caching: true
  reuse_research_artifacts: true  # Across similar projects
```

### Cost Optimization

```yaml
# framework/config/cost-optimization.yaml
budget:
  monthly_token_limit: 1000000
  alert_threshold: 0.8

model_downgrade_rules:
  - condition: "simple_validation_tasks"
    agent: "qa-agent"
    model: "claude-haiku-4-20250228"

  - condition: "repetitive_formatting"
    agent: "any"
    model: "claude-haiku-4-20250228"
```

**Cost Multipliers** (relative to Sonnet 4 baseline):
- Haiku: 0.2×
- Sonnet 4: 1.0× (baseline)
- Sonnet 4.5: 1.5×
- Opus 4: 3.0×

## Development Workflow

### 1. Define Agent Roles

Create agent definitions in `framework/agents/{role}.md` with 4 components.

### 2. Create Artifact Schemas

Define JSON Schemas in `framework/schemas/{role}-artifact.schema.json`.

### 3. Configure Models

Set model assignments in `framework/config/models.yaml`.

### 4. Create Project Spec

Write project specification in `projects/{project}/project.yaml`.

### 5. Run Orchestration

```bash
orchestrate --project projects/{project}/project.yaml
```

### 6. Validate Artifacts

```bash
validate-artifact --artifacts artifacts/{project} --schemas framework/schemas
```

### 7. Evaluate Quality

```bash
evaluate --artifacts artifacts/{project} --output eval-report.md --verbose
```

## API Reference

See inline docstrings in source files for detailed API documentation:

```python
from src.orchestrator import MultiAgentOrchestrator

# Initialize orchestrator
orchestrator = MultiAgentOrchestrator(
    api_key='your-key',
    max_concurrent=5
)

# Run orchestration
results = await orchestrator.orchestrate('path/to/project.yaml')
```

## Support & Contributing

- **Issues**: [GitHub Issues](https://github.com/your-org/subagent-orchestration/issues)
- **Contributing**: See [CONTRIBUTING.md](../CONTRIBUTING.md)
- **Documentation**: [Framework Docs](../framework/README.md)
- **Examples**: [projects/examples/](../projects/examples/)
