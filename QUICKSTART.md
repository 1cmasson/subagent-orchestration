# Quickstart Guide

**Multi-Agent Orchestration Framework**
**Version**: 1.0.0

Get started with the multi-agent orchestration framework in 5 minutes.

---

## What This Framework Does

Coordinates multiple specialized AI agents (Research, UX Designer, Frontend Developer, Backend Developer, QA) to design complete software applications in parallel, following patterns from [Anthropic's multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system).

**Key Benefits**:
- 🚀 **85-90% faster** than single-agent (parallel execution)
- 🎯 **Higher quality** through specialized agents
- 📊 **Systematic evaluation** using LLM-as-judge
- 💰 **Cost-efficient** with flexible model selection

---

## Quick Example

**Input**: "Build a blog platform with authentication and comments"

**Output** (in ~40 minutes):
- ✅ Research report on NextAuth.js, rich text editors, security
- ✅ UX wireframes and user flows
- ✅ Frontend architecture (Next.js + React + Tailwind)
- ✅ Backend API design (Prisma + PostgreSQL)
- ✅ QA test strategy with edge cases
- ✅ Unified orchestrator plan with implementation phases

**vs. Single Agent**: Would take ~2 hours with lower quality

---

## Installation

### Prerequisites

- Python 3.9+ (for evaluation scripts)
- Anthropic API key ([get one here](https://console.anthropic.com/))

### Setup

```bash
# Clone repository
git clone https://github.com/your-org/subagent-orchestration.git
cd subagent-orchestration

# Install evaluation dependencies
cd framework/evaluation/
pip install -r requirements.txt

# Set API key
export ANTHROPIC_API_KEY="your-api-key-here"
```

---

## Usage

### Option 1: Use Framework Components (Recommended for Learning)

The framework provides **reusable components** you can use in your own orchestration:

**1. Agent Definitions** - See `framework/agents/`
```yaml
# Example: Research Agent
role: "Deep research specialist"
responsibilities:
  - Compare 3+ technology alternatives
  - Cite authoritative sources (official docs, OWASP)
  - Provide security best practices
tool_budget: 5-15 calls
```

**2. Orchestrator Prompts** - See `framework/prompts/`
```yaml
# Decision tree for agent selection
project_type: web_application
required_agents: [research, ux_designer, frontend_developer, backend_developer]
parallel_strategy:
  phase_1: research
  phase_2: [ux, frontend, backend]  # parallel
```

**3. Artifact Schemas** - See `framework/schemas/`
```json
{
  "metadata": {
    "agent_role": "research",
    "schema_version": "1.0.0"
  },
  "content": {
    "summary": "...",
    "sources": [...],
    "recommendations": [...]
  }
}
```

**4. Evaluation Rubrics** - See `framework/evaluation/`
```
Accuracy (1-5): Factual correctness
Completeness (1-5): All deliverables present
Tool Efficiency (1-5): Budget adherence
Source Quality (1-5): Authoritative sources
```

---

### Option 2: Run Example Test Case

Test the framework with pre-defined test cases:

```bash
# Prepare example artifacts (manual for now)
mkdir -p artifacts/TC-001/

# Create sample artifact (or use your orchestration system)
cat > artifacts/TC-001/research-artifact.json << 'EOF'
{
  "metadata": {
    "agent_role": "research",
    "schema_version": "1.0.0",
    "timestamp": "2025-01-15T10:00:00Z",
    "project_id": "blog-platform",
    "model_used": "claude-sonnet-4-20250514"
  },
  "content": {
    "summary": "NextAuth.js v4.24 is recommended for authentication...",
    "sources": [
      {
        "title": "NextAuth.js Documentation",
        "url": "https://next-auth.js.org",
        "type": "official_docs"
      }
    ],
    "recommendations": [
      {
        "name": "NextAuth.js",
        "pros": ["Easy Next.js integration", "JWT support"],
        "cons": ["Limited OAuth providers compared to Auth0"]
      }
    ]
  }
}
EOF

# Evaluate artifact
cd framework/evaluation/
python llm_judge.py ../../artifacts/TC-001/research-artifact.json
```

**Output**:
```
============================================================
Evaluation Results: research
============================================================
Accuracy:        5/5
Completeness:    5/5
Tool Efficiency: 5/5
Source Quality:  5/5

Weighted Score:  5.0/5.0
============================================================
```

---

## Framework Structure

```
framework/
├── agents/                    # Agent role definitions
│   ├── research-agent.md
│   ├── ux-designer-agent.md
│   ├── frontend-dev-agent.md
│   ├── backend-dev-agent.md
│   └── qa-agent.md
│
├── prompts/                   # Orchestrator coordination logic
│   ├── orchestrator-coordination.md
│   ├── orchestrator-synthesis.md
│   └── examples/
│       ├── research-auth-delegation.md
│       └── frontend-architecture-delegation.md
│
├── schemas/                   # Artifact JSON schemas
│   ├── research-artifact.schema.json
│   ├── frontend-artifact.schema.json
│   └── orchestrator-plan.schema.json
│
├── config/                    # Model configuration
│   ├── models.yaml           # Default model per agent
│   ├── api.yaml              # API settings
│   └── README.md
│
└── evaluation/                # Quality assessment
    ├── accuracy-rubric.md
    ├── completeness-rubric.md
    ├── llm_judge.py          # LLM-as-judge evaluator
    ├── test_runner.py        # Test case runner
    └── tests/
        ├── TC-001-simple-blog.yaml
        └── TC-002-moderate-ecommerce.yaml

projects/
└── example-blog/              # Example project configuration
    ├── project.yaml
    └── models.yaml           # Project-specific model overrides
```

---

## Key Concepts

### 1. Agent Roles

**5 specialized agents** work together:

| Agent | Purpose | Tool Budget | Example Output |
|-------|---------|-------------|----------------|
| **Research** | Technology recommendations | 10 calls | "Use NextAuth.js for auth, Tiptap for editor" |
| **UX Designer** | User flows, wireframes | 7 calls | "Login flow: email → verify → dashboard" |
| **Frontend Dev** | Component architecture | 12 calls | "25 React components, Zustand state, SSG routing" |
| **Backend Dev** | API design, database | 12 calls | "8 REST endpoints, Prisma schema, JWT auth" |
| **QA** | Test strategy, edge cases | 8 calls | "Test authentication flows, handle XSS, 80% coverage" |

**Orchestrator**: Coordinates agents, synthesizes outputs into unified plan

---

### 2. Delegation Pattern

Every agent receives **4 components**:

```yaml
1. Objective: What to accomplish
   "Research authentication solutions for Next.js SaaS with JWT and RBAC"

2. Output Format: Expected deliverables
   "research-artifact.schema.json with summary, 3+ sources, recommendations"

3. Tool Budget: Resource limits
   "5-10 min, 10 typical, 15 max tool calls"

4. Task Boundaries: Scope definition
   In Scope: Authentication libraries, security best practices
   Out of Scope: Implementation code, database schema
```

---

### 3. Parallel Execution

**3-phase orchestration**:

```
Phase 1: Research (12 min)
   └─> Informs all other agents with technology choices

Phase 2: UX + Frontend + Backend (15 min, parallel)
   ├─> UX designs user flows
   ├─> Frontend designs components (uses Research recommendations)
   └─> Backend designs API (uses Research recommendations)

Phase 3: QA (10 min)
   └─> Analyzes all artifacts, identifies edge cases

Total: ~37 minutes (vs 2+ hours sequential)
```

---

### 4. Model Flexibility

**Configure models per agent**:

```yaml
# framework/config/models.yaml (defaults)
default_models:
  orchestrator: claude-sonnet-4-20250514
  research_agent: claude-sonnet-4-20250514
  frontend_dev_agent: claude-sonnet-4-20250514

# projects/my-project/models.yaml (overrides)
overrides:
  research_agent: claude-sonnet-4.5-20250514  # Upgrade for security research
```

**Cost multipliers**:
- Haiku: 0.3x (not recommended)
- Sonnet 4: 1.0x (default)
- Sonnet 4.5: 1.5x (selective upgrades)
- Opus 4: 3.0x (critical only)

---

## Common Workflows

### Workflow 1: Design New Web Application

**Goal**: Get complete architecture for blog platform

**Steps**:
1. Define project requirements (see `projects/example-blog/project.yaml`)
2. Run orchestration (spawns 5 agents in parallel)
3. Evaluate artifacts (LLM-as-judge)
4. Review unified orchestrator plan
5. Implement based on architecture

**Time**: ~40 minutes
**Cost**: ~$2-5 (using Sonnet 4 defaults)

---

### Workflow 2: Evaluate Existing Artifacts

**Goal**: Assess quality of agent outputs

**Steps**:
```bash
# Evaluate single artifact
python framework/evaluation/llm_judge.py artifacts/research-artifact.json

# Evaluate all artifacts in test case
python framework/evaluation/test_runner.py TC-001 --artifacts-dir artifacts/TC-001/

# Generate human-readable report
python framework/evaluation/report_generator.py artifacts/TC-001/test-results.json
```

**Output**: Scores (1-5) for accuracy, completeness, tool efficiency, source quality

---

### Workflow 3: Compare Technology Choices

**Goal**: Research best authentication library

**Steps**:
1. Create delegation for Research Agent:
   ```yaml
   objective: "Compare NextAuth.js, Auth0, Supabase for Next.js SaaS"
   deliverables: ["3+ alternatives with pros/cons/pricing"]
   tool_budget: "8-12 calls"
   ```
2. Run Research Agent
3. Evaluate output (accuracy, source quality)
4. Make decision based on recommendations

**Time**: ~12 minutes
**Cost**: ~$0.50

---

## Next Steps

### 1. Explore Framework Components

- **Agent Definitions**: `framework/agents/README.md`
- **Orchestrator Logic**: `framework/prompts/README.md`
- **Artifact Schemas**: `framework/schemas/README.md`
- **Evaluation System**: `framework/evaluation/README.md`

### 2. Review Example Test Cases

- **Simple Blog**: `framework/evaluation/tests/TC-001-simple-blog.yaml`
- **E-commerce**: `framework/evaluation/tests/TC-002-moderate-ecommerce.yaml`
- **ML Pipeline**: `framework/evaluation/tests/TC-003-complex-ml-pipeline.yaml`

### 3. Customize for Your Project

```bash
# Create project directory
mkdir -p projects/my-project/

# Define project requirements
cat > projects/my-project/project.yaml << EOF
name: "My Project"
type: "web_application"
features:
  - "Feature 1"
  - "Feature 2"
EOF

# Override models if needed
cat > projects/my-project/models.yaml << EOF
overrides:
  research_agent: claude-sonnet-4.5-20250514
EOF
```

### 4. Build Orchestration System

The framework provides **components**, not a complete orchestration system. You'll need to:

1. **Implement orchestrator** that:
   - Reads project requirements
   - Uses decision tree to select agents
   - Creates delegations using templates
   - Spawns agents in parallel
   - Synthesizes artifacts

2. **Integrate with Claude API**:
   - Use agent definitions as system prompts
   - Pass delegations as user messages
   - Save outputs to artifact schemas

3. **Run evaluation**:
   - Use `llm_judge.py` to assess quality
   - Iterate on prompts/delegations

**Reference Implementation**: See `src/` directory (if available)

---

## FAQ

### Q: Is this a complete orchestration system?

**A**: No, this is a **framework** with reusable components (agent definitions, prompts, schemas, evaluation rubrics). You'll need to implement the orchestration system that uses these components.

### Q: How much does it cost?

**A**: Typical orchestration (5 agents, 50 tool calls):
- **Sonnet 4 (default)**: ~$2-5 per orchestration
- **With selective upgrades**: ~$3-6 per orchestration
- **All Opus**: ~$10-15 per orchestration

Trade-off: 15× token usage, but 85-90% time savings.

### Q: Can I use different Claude models?

**A**: Yes! Configure per-agent models in `framework/config/models.yaml` or override per-project in `projects/<name>/models.yaml`. Use Haiku for simple tasks, Sonnet for most, Sonnet 4.5/Opus for complex/critical tasks.

### Q: What if I don't have all these agents?

**A**: Framework adapts. The orchestrator should recognize missing agents (e.g., no ML engineer for ML pipeline) and propose workarounds or note limitations.

### Q: How do I ensure quality?

**A**: Use the evaluation framework:
1. Run `test_runner.py` on orchestration outputs
2. Check scores >= 4.0 per dimension
3. Review red flags (hallucinations, dangerous advice)
4. Iterate on agent prompts/delegations

### Q: Can I add custom agents?

**A**: Yes! Follow the template in `framework/agents/README.md`:
- Define role, responsibilities, outputs, tool budget, boundaries
- Create artifact schema in `framework/schemas/`
- Add to orchestrator decision tree
- Test with evaluation framework

---

## Resources

- **Framework Documentation**: [README.md](README.md)
- **Agent Definitions**: [framework/agents/](framework/agents/)
- **Evaluation Guide**: [framework/evaluation/README.md](framework/evaluation/README.md)
- **Test Cases**: [framework/evaluation/tests/](framework/evaluation/tests/)
- **Anthropic Research**: [Multi-Agent System](https://www.anthropic.com/engineering/multi-agent-research-system)

---

## Support

- **Issues**: Open GitHub issue at repository
- **Discussions**: Use GitHub Discussions
- **Documentation**: See [comprehensive docs](DOCUMENTATION.md)

---

**Quickstart Version**: 1.0.0
**Framework Version**: 1.0.0
**Last Updated**: 2025-01-01

Happy orchestrating! 🚀
