# Quickstart Guide: Agent Orchestration Framework

**Version**: 1.0.0
**Last Updated**: 2025-10-30
**Audience**: Framework developers and users building web applications with multi-agent orchestration

## Overview

This framework enables building advanced web applications through coordinated AI agents. Instead of a single AI agent handling all development tasks, the orchestrator spawns specialized agents (Research, UX Design, Frontend Dev, Backend Dev, QA) that work in parallel, achieving 70%+ time reduction and 90%+ quality improvement.

## Prerequisites

- Access to Anthropic Claude API with sufficient quota for parallel requests (3-5 concurrent)
- Filesystem with read/write permissions for artifact storage
- Basic understanding of AI agent concepts and web application development
- Familiarity with Next.js/React/Tailwind (frontend) and Node.js or Python (backend)

## Installation

### Step 1: Clone the Framework

```bash
git clone https://github.com/your-org/subagent-orchestration.git
cd subagent-orchestration
```

### Step 2: Review Framework Structure

```
framework/
├── agents/               # Agent role definitions (6 roles)
├── prompts/              # Orchestrator coordination logic
├── schemas/              # Artifact validation schemas (JSON Schema)
├── config/               # Model configuration (models.yaml)
└── evaluation/           # LLM-as-judge rubrics and test cases
```

### Step 3: Configure API Access

Create `config/api.yaml`:
```yaml
anthropic:
  api_key: ${ANTHROPIC_API_KEY}  # Set via environment variable
  default_model: claude-sonnet-4-20250514
  rate_limit:
    max_concurrent: 5
    requests_per_minute: 50
```

## Basic Usage

### 1. Define Your Project

Create a project specification describing what you want to build:

```yaml
# projects/my-blog-app/project.yaml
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

### 2. Run the Orchestrator

```bash
# Using default model configuration
./orchestrate.sh projects/my-blog-app/project.yaml

# Or specify custom models
./orchestrate.sh projects/my-blog-app/project.yaml \
  --orchestrator claude-sonnet-4.5-20241022 \
  --research-agent claude-opus-4-20250514
```

### 3. Orchestrator Decision Flow

The orchestrator will:

1. **Analyze project type**: Identifies it as `web_application`
2. **Select agents**: Spawns Research, UX Design, Frontend Dev, Backend Dev agents in parallel
3. **Delegate tasks**:
   ```
   Research Agent: "Research authentication libraries for Node.js/TypeScript.
                    Use 8-12 web searches. Output: artifacts/my-blog-app/research-auth.json"

   UX Designer: "Design user flows for blog posting and commenting.
                 Use 5-10 tool calls. Output: artifacts/my-blog-app/ux-flows.json"

   Frontend Dev: "Plan React component architecture for blog platform.
                  Use 10-15 tool calls. Output: artifacts/my-blog-app/frontend-plan.json"

   Backend Dev: "Design API endpoints and data models for blog platform.
                 Use 10-15 tool calls. Output: artifacts/my-blog-app/backend-plan.json"
   ```

4. **Wait for artifacts**: All agents work in parallel, writing outputs to filesystem
5. **Synthesize results**: Orchestrator reads all artifacts and creates unified project plan

### 4. Review Artifacts

```bash
# View generated artifacts
ls -la artifacts/my-blog-app/

# Output:
# research-auth.json          (Research Agent output)
# ux-flows.json               (UX Designer output)
# frontend-plan.json          (Frontend Dev output)
# backend-plan.json           (Backend Dev output)
# orchestrator-synthesis.md   (Final consolidated plan)
```

### 5. Validate with LLM-as-Judge

```bash
# Run evaluation on generated artifacts
./evaluate.sh artifacts/my-blog-app/

# Output:
# ✅ Research Agent - Accuracy: 4.5/5, Completeness: 4.8/5, Efficiency: 4.2/5, Quality: 4.7/5
# ✅ UX Designer   - Accuracy: 4.6/5, Completeness: 4.5/5, Efficiency: 4.0/5, Quality: 4.4/5
# ✅ Frontend Dev  - Accuracy: 4.7/5, Completeness: 4.9/5, Efficiency: 4.3/5, Quality: 4.6/5
# ✅ Backend Dev   - Accuracy: 4.8/5, Completeness: 4.7/5, Efficiency: 4.5/5, Quality: 4.8/5
#
# Overall Score: 4.5/5 (PASS - exceeds 4.0 threshold)
```

## Agent Roles Reference

### Orchestrator Agent
- **Model**: Sonnet 4.5 (default) or Opus 4 (complex projects)
- **Role**: Plans, delegates, synthesizes
- **Outputs**: Unified project plan, agent coordination log

### Research Agent
- **Model**: Sonnet 4 (default) or Opus 4 (ML/AI projects)
- **Role**: Technology research, best practices, security considerations
- **Tool Budget**: 5-15 calls
- **Outputs**: Technology recommendations, source citations, alternatives

### UX Designer Agent
- **Model**: Sonnet 4 (default) or Sonnet 4.5 (complex UX)
- **Role**: User flows, wireframes, component hierarchy
- **Tool Budget**: 3-10 calls
- **Outputs**: User journey maps, interaction patterns, accessibility guidelines

### Frontend Developer Agent
- **Model**: Sonnet 4 (default) or Sonnet 4.5 (complex UI)
- **Role**: Component architecture, state management, routing
- **Tool Budget**: 8-15 calls
- **Outputs**: Component specs, state flow diagrams, routing structure

### Backend Developer Agent
- **Model**: Sonnet 4 (default) or Sonnet 4.5 (complex architecture)
- **Role**: API design, data models, authentication strategy
- **Tool Budget**: 8-15 calls
- **Outputs**: API endpoints (OpenAPI spec), database schemas, service architecture

### QA Agent
- **Model**: Sonnet 4 (default) or Haiku (simple tests)
- **Role**: Test strategy, edge cases, validation
- **Tool Budget**: 5-12 calls
- **Outputs**: Test plan, edge case list, acceptance criteria

## Advanced Usage

### Custom Model Configuration

Override models for specific projects:

```yaml
# projects/ml-image-app/models.yaml
overrides:
  research_agent: claude-opus-4-20250514  # Upgrade for ML research
  qa_agent: claude-haiku-4-20250228       # Downgrade for simple tests
```

### Artifact Schema Validation

Validate artifacts against schemas before orchestrator synthesis:

```bash
# Validate single artifact
./validate-artifact.sh artifacts/my-blog-app/research-auth.json \
  framework/schemas/research-artifact.schema.json

# Validate all artifacts
./validate-all.sh artifacts/my-blog-app/
```

### Custom Agent Definitions

Extend the framework with project-specific agents:

```markdown
# projects/my-blog-app/agents/seo-agent.md

# Agent Role: SEO Specialist

## Responsibilities
- Analyze content structure for search optimization
- Recommend meta tags and schema markup
- Plan sitemap and robots.txt strategy

## Expected Outputs
- Format: JSON
- Schema: projects/my-blog-app/schemas/seo-artifact.schema.json
- Location: artifacts/{project-id}/seo-recommendations.json

## Tool Budget
- Minimum: 5 calls
- Typical: 8-12 calls
- Maximum: 15 calls

## Scope
### In-Scope
- On-page SEO (meta tags, headings, content structure)
- Technical SEO (sitemaps, structured data, performance)

### Out-of-Scope
- Content writing (leave to human authors)
- Link building campaigns
- Social media strategy
```

## Performance Tuning

### Optimize for Speed (70%+ time reduction)

```yaml
# config/performance.yaml
parallelization:
  max_concurrent_agents: 5
  max_concurrent_tools_per_agent: 3
  agent_timeout_seconds: 300

optimization:
  enable_caching: true
  reuse_research_artifacts: true  # Across similar projects
```

### Optimize for Cost

```yaml
# config/cost-optimization.yaml
budget:
  monthly_token_limit: 1000000
  alert_threshold: 0.8  # Alert at 80% usage

model_downgrade_rules:
  - condition: "simple_validation_tasks"
    agent: "qa_agent"
    model: "claude-haiku-4-20250228"

  - condition: "repetitive_formatting"
    agent: "any"
    model: "claude-haiku-4-20250228"
```

## Troubleshooting

### Problem: Orchestrator spawns wrong agents

**Solution**: Check project type classification in `project.yaml`:
```yaml
project:
  type: "web_application"  # Must match orchestrator decision tree
```

### Problem: Agent exceeds tool budget

**Solution**: Adjust budget in agent definition or project config:
```yaml
# projects/my-blog-app/budgets.yaml
overrides:
  research_agent:
    maximum: 20  # Increase from default 15
```

### Problem: Artifacts don't validate against schema

**Solution**: Check schema version compatibility:
```bash
# View artifact schema version
jq '.metadata.schema_version' artifacts/my-blog-app/research-auth.json

# Output: "v1.0.0"

# Ensure agent definition references correct schema version
grep "schema_version" framework/agents/research-agent.md
```

### Problem: LLM-as-Judge scores below 4.0

**Solution**: Review evaluation rubrics and agent outputs:
```bash
# Detailed evaluation report
./evaluate.sh artifacts/my-blog-app/ --verbose

# Shows specific failures:
# ❌ Research Agent - Completeness: 3.2/5
#    Issue: Missing security considerations for authentication
#    Fix: Add security requirements to delegation prompt
```

## Next Steps

1. **Explore Example Projects**: See `projects/examples/` for blog, e-commerce, and dashboard templates
2. **Customize Agent Roles**: Modify agent definitions in `framework/agents/` to fit your needs
3. **Add Evaluation Test Cases**: Contribute to `framework/evaluation/tests/` with your project scenarios
4. **Run Framework Tests**: Execute `./test-framework.sh` to validate 20+ built-in test cases

## Support & Resources

- **Documentation**: [docs/](docs/)
- **Agent Templates**: [framework/agents/](framework/agents/)
- **Example Projects**: [projects/examples/](projects/examples/)
- **Troubleshooting Guide**: [docs/troubleshooting.md](docs/troubleshooting.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Project Spec                         │
│                      (projects/my-app/)                          │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│                    Orchestrator Agent                            │
│                 (Sonnet 4.5 / Opus 4)                           │
│                                                                   │
│  • Analyzes project type                                        │
│  • Selects agents (3-5)                                         │
│  • Creates delegations (objective + output + budget + bounds)   │
│  • Spawns agents IN PARALLEL                                    │
└───────┬──────────┬──────────┬──────────┬──────────┬────────────┘
        │          │          │          │          │
        ↓          ↓          ↓          ↓          ↓
    ┌──────┐  ┌──────┐  ┌───────┐  ┌───────┐  ┌──────┐
    │Research│ │  UX  │  │Frontend│ │Backend│  │  QA  │
    │ Agent │  │Designer│ │  Dev  │  │  Dev │  │Agent │
    │(Sonnet4)│(Sonnet4)│(Sonnet4)│(Sonnet4)│(Sonnet4)│
    └───┬────┘ └───┬──┘  └───┬───┘  └───┬──┘  └───┬──┘
        │          │         │          │         │
        │ Parallel │ Parallel│ Parallel │ Parallel│ Parallel
        │ Tools    │ Tools   │ Tools    │ Tools   │ Tools
        │ (3-5)    │ (3-5)   │ (3-5)    │ (3-5)   │ (3-5)
        │          │         │          │         │
        ↓          ↓         ↓          ↓         ↓
    ┌──────────────────────────────────────────────────┐
    │           Filesystem Artifacts                    │
    │  • research-*.json                               │
    │  • ux-*.json                                     │
    │  • frontend-*.json                               │
    │  • backend-*.json                                │
    │  • qa-*.json                                     │
    │                                                   │
    │  (Validated against JSON Schemas)                │
    └───────────────────┬──────────────────────────────┘
                        │
                        ↓
    ┌──────────────────────────────────────────────────┐
    │         Orchestrator Synthesis                    │
    │  • Reads all artifacts                           │
    │  • Identifies integration points                 │
    │  • Creates unified project plan                  │
    └───────────────────┬──────────────────────────────┘
                        │
                        ↓
    ┌──────────────────────────────────────────────────┐
    │         LLM-as-Judge Evaluation                  │
    │  • Accuracy scoring (1-5)                        │
    │  • Completeness scoring (1-5)                    │
    │  • Tool efficiency scoring (1-5)                 │
    │  • Source quality scoring (1-5)                  │
    │                                                   │
    │  Overall: ≥4.0 required for PASS                │
    └──────────────────────────────────────────────────┘
```

## Expected Outcomes

After running the orchestration framework:

1. **Time Savings**: 70%+ reduction vs sequential agent execution
2. **Quality Improvement**: 90%+ better outcomes vs single-agent (per Anthropic research)
3. **Cost Awareness**: 15× more tokens than single-agent, but quality justifies cost for complex projects
4. **Consistent Artifacts**: All outputs validated against JSON Schemas
5. **Measurable Quality**: LLM-as-Judge scores across 4 dimensions with clear pass/fail thresholds

## Limitations

- **Web Applications Only**: Framework optimized for Next.js/React frontend + Node.js/Python backend
- **Asynchronous Only**: No real-time agent coordination (filesystem-based communication)
- **Anthropic Models Only**: Requires Claude API access (Opus 4, Sonnet 4.5, Sonnet 4, Haiku)
- **English Language**: Agent prompts and artifacts currently English-only
- **Fixed Agent Types**: Initial framework has 6 agent roles (extensible but requires schema updates)

## Version History

- **v1.0.0** (2025-10-30): Initial release with 6 agent roles, LLM-as-Judge evaluation, 20+ test cases
