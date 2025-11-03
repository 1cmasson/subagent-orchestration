# Configuration Directory

This directory contains configuration files for the multi-agent orchestration framework, including model selection and API settings.

## Overview

The configuration system allows flexible model selection across agent roles while providing sensible defaults based on Anthropic's research findings. Users can optimize cost vs. performance by choosing different Claude models per agent or per project.

## Files

```
config/
├── models.yaml    # Model assignments and alternatives per agent role
├── api.yaml       # API configuration, rate limiting, error handling
└── README.md      # This file
```

---

## Model Selection Philosophy

### Key Principle: Start Default, Upgrade as Needed

**Default Strategy**: All agents start with **Claude Sonnet 4** (standard tier)
- Balanced cost/performance
- Suitable for 80% of use cases
- Predictable costs

**Upgrade Selectively**: Move to Sonnet 4.5 or Opus 4 only when:
- Task complexity genuinely requires enhanced reasoning
- Quality improvements justify cost increase
- Testing confirms default insufficient

**Downgrade Cautiously**: Use Haiku 4 only for:
- Proven simple tasks (validation, formatting)
- Prototypes where speed > quality
- Non-critical workflows

### Cost vs. Performance Trade-offs

| Model | Tier | Cost | Best For | Avoid For |
|-------|------|------|----------|-----------|
| **Opus 4** | Premium | 3.0× | Complex coordination, ML research, mission-critical architecture | Standard web apps, simple CRUD, prototypes |
| **Sonnet 4.5** | Enhanced | 1.5× | Complex research, security-critical work, sophisticated UX | Simple lookups, basic validation, documentation |
| **Sonnet 4** | Standard | 1.0× | Most web apps, standard features, balanced work | Extremely complex problems requiring maximum reasoning |
| **Haiku 4** | Economy | 0.2× | Simple validation, quick lookups, smoke tests | Complex reasoning, architecture design, research |

---

## Model Configuration Files

### Framework-Level: `framework/config/models.yaml`

**Purpose**: Defines default models for all projects

**Contains**:
- `default_models`: Baseline model per agent role
- `alternatives`: Upgrade/downgrade options with use cases
- `models_metadata`: Model capabilities and cost multipliers
- `project_overrides`: Pattern-based overrides (e.g., `ml-*` projects)
- `cost_optimization`: Guidance and budget alerts
- `performance_tuning`: Tool budgets and timeouts

**When to Edit**:
- Changing framework-wide defaults (rare)
- Adding new Claude models as they're released
- Updating cost multipliers based on Anthropic pricing changes
- Defining new project patterns (e.g., `mobile-*` apps)

**Example**:
```yaml
default_models:
  orchestrator: claude-sonnet-4.5-20250514  # Framework uses enhanced for coordination
  research_agent: claude-sonnet-4-20250514  # Most agents use standard tier
  # ... other agents
```

---

### Project-Level: `projects/{project-name}/models.yaml`

**Purpose**: Overrides default models for specific project needs

**Contains**:
- `project`: Project metadata (name, type, complexity)
- `overrides`: Model overrides for specific agents
- `rationale`: Explanation for each override
- `cost_analysis`: Cost-benefit calculation
- `notes`: Project-specific considerations

**When to Create**:
- Project has unique requirements (security-critical, ML workload, prototype)
- Specific agents need upgrade/downgrade
- Testing different model configurations

**Example**:
```yaml
# projects/my-app/models.yaml
overrides:
  research_agent: claude-sonnet-4.5-20250514  # Upgrade for complex research
  qa_agent: claude-haiku-4-20250514  # Downgrade for basic validation

rationale:
  research_agent: "Security-critical authentication research requires deep analysis"
  qa_agent: "Simple CRUD app, basic validation sufficient"
```

**Precedence**: Project-level overrides **always win** over framework defaults.

---

## Model Selection Decision Tree

Use this decision tree to choose the right model for each agent:

### Orchestrator Agent

```
Is project coordination genuinely complex?
├─ Yes: 10+ agents, intricate dependencies, critical production
│  └─ Use: claude-opus-4 (premium)
├─ Standard: 3-5 agents, typical web app
│  └─ Use: claude-sonnet-4.5 (enhanced) ← Framework default
└─ Simple: 1-2 agents, basic coordination
   └─ Use: claude-sonnet-4 (standard)
```

**Recommendation**: Keep framework default (Sonnet 4.5) unless genuinely complex.

---

### Research Agent

```
What type of research?
├─ Complex: ML algorithms, novel tech, security deep-dive
│  ├─ Mission-critical? → Use: claude-opus-4 (premium)
│  └─ Important but not critical → Use: claude-sonnet-4.5 (enhanced)
├─ Standard: Library comparison, best practices, architecture patterns
│  └─ Use: claude-sonnet-4 (standard) ← Framework default
└─ Simple: Documentation lookup, version check, quick comparison
   └─ Use: claude-haiku-4 (economy)
```

**Common Upgrades**:
- Authentication/security research → Sonnet 4.5
- ML/AI library research → Opus 4
- Compliance/regulatory research → Sonnet 4.5

**Common Downgrades**:
- "What's the current Next.js version?" → Haiku 4
- "Find Tailwind CSS docs link" → Haiku 4

---

### UX Designer Agent

```
How complex is the UX?
├─ Complex: Multiple user personas, accessibility-critical, enterprise
│  └─ Use: claude-sonnet-4.5 (enhanced)
├─ Standard: Blog, dashboard, e-commerce, typical web app
│  └─ Use: claude-sonnet-4 (standard) ← Framework default
└─ Simple: Landing page, portfolio, single-feature app
   └─ Use: claude-sonnet-4 (standard, don't downgrade)
```

**Recommendation**: Rarely upgrade UX Designer. Sonnet 4 handles most UX design well.

**Never Downgrade**: UX requires creative thinking; Haiku not suitable.

---

### Frontend Developer Agent

```
How complex is the frontend?
├─ Complex: Advanced state management, real-time features, 50+ components
│  └─ Use: claude-sonnet-4.5 (enhanced)
├─ Standard: Blog, CRUD app, dashboard, typical component architecture
│  └─ Use: claude-sonnet-4 (standard) ← Framework default
└─ Simple: Landing page, static site, <10 components
   └─ Use: claude-sonnet-4 (standard, don't downgrade)
```

**Common Upgrades**:
- Complex state management (Redux, Zustand) → Sonnet 4.5
- Performance-critical frontend → Sonnet 4.5
- Real-time features (WebSockets) → Sonnet 4.5

**Never Downgrade**: Frontend architecture requires solid reasoning; Haiku not suitable.

---

### Backend Developer Agent

```
How complex is the backend?
├─ Very Complex: Microservices, distributed systems, real-time, high-scale
│  └─ Use: claude-opus-4 (premium)
├─ Complex: Advanced API design, complex data models, security-critical
│  └─ Use: claude-sonnet-4.5 (enhanced)
├─ Standard: REST API, CRUD, authentication, typical database
│  └─ Use: claude-sonnet-4 (standard) ← Framework default
└─ Simple: Basic API, minimal endpoints, simple data model
   └─ Use: claude-sonnet-4 (standard, don't downgrade)
```

**Common Upgrades**:
- Payment processing integration → Sonnet 4.5
- Multi-tenant architecture → Sonnet 4.5 or Opus 4
- Real-time WebSocket server → Sonnet 4.5
- Complex data modeling (10+ entities) → Sonnet 4.5

**Never Downgrade**: Backend architecture requires solid reasoning; Haiku not suitable.

---

### QA Agent

```
How thorough does QA need to be?
├─ Production-critical: Enterprise, financial, healthcare, high-scale
│  └─ Use: claude-sonnet-4 (standard) ← Framework default
├─ Standard: Typical web app, needs comprehensive testing
│  └─ Use: claude-sonnet-4 (standard)
└─ Simple: Prototype, MVP, basic smoke tests only
   └─ Use: claude-haiku-4 (economy)
```

**Common Downgrades**:
- Prototype projects → Haiku 4
- Quick validation only → Haiku 4
- Internal tools with low usage → Haiku 4

**Upgrade Rarely**: Sonnet 4 handles most QA strategies well.

---

## Cost Optimization Strategies

### Strategy 1: Start with Defaults

**Approach**: Use framework defaults for first orchestration
```yaml
# Use framework/config/models.yaml as-is
# No project-level overrides
```

**Pros**:
- Predictable costs
- Known quality
- No configuration overhead

**Evaluate**: After orchestration, assess if any agent underperformed or over-delivered.

---

### Strategy 2: Selective Upgrades

**Approach**: Upgrade 1-2 critical agents, keep rest at default

```yaml
# projects/my-app/models.yaml
overrides:
  research_agent: claude-sonnet-4.5-20250514  # Upgrade critical foundation
  # All other agents: use defaults (Sonnet 4)
```

**Best For**: Security-critical, ML, complex architecture

**Cost Impact**: +8-15% vs all defaults

---

### Strategy 3: Budget-Conscious

**Approach**: Downgrade non-critical agents

```yaml
# projects/my-prototype/models.yaml
overrides:
  orchestrator: claude-sonnet-4-20250514  # Downgrade from 4.5
  qa_agent: claude-haiku-4-20250514  # Downgrade to economy
```

**Best For**: Prototypes, MVPs, internal tools

**Cost Impact**: -20-30% vs defaults

**Trade-offs**: Less sophisticated planning, basic QA coverage

---

### Strategy 4: Premium Quality

**Approach**: Upgrade multiple agents for maximum quality

```yaml
# projects/enterprise-app/models.yaml
overrides:
  orchestrator: claude-opus-4-20250514  # Premium coordination
  research_agent: claude-opus-4-20250514  # Deep research
  backend_dev_agent: claude-sonnet-4.5-20250514  # Enhanced architecture
```

**Best For**: Enterprise, mission-critical, high-stakes projects

**Cost Impact**: +60-100% vs defaults

**Justification**: Better architecture → lower long-term costs, fewer bugs

---

## Token Usage Context

### Anthropic Research Finding

**Key Insight**: Multi-agent systems use **15× more tokens** than single-agent chat.

**Example**:
- Single-agent: 10k tokens
- Multi-agent (5 agents): 150k tokens

**Why**: Each agent makes multiple tool calls, spawns in parallel, produces structured artifacts.

### Cost Calculation

```
Total Cost = Σ (Agent Cost × Model Cost Multiplier)

Example (all Sonnet 4):
  Orchestrator (Sonnet 4.5): 1.5×
  Research (Sonnet 4): 1.0×
  UX (Sonnet 4): 1.0×
  Frontend (Sonnet 4): 1.0×
  Backend (Sonnet 4): 1.0×
  QA (Sonnet 4): 1.0×
  ─────────────────────────
  Total: 6.5× baseline model cost

With Research upgraded to Sonnet 4.5:
  Total: 7.0× baseline model cost (+8% increase)

With Backend also upgraded to Opus 4:
  Total: 9.5× baseline model cost (+46% increase)
```

**Budget Planning**: Multiply baseline cost by total multiplier, then by 15× token factor.

---

## Model Selection Examples

### Example 1: Blog Platform (Standard)

**Project**: Personal blog with auth, articles, comments
**Complexity**: Standard

**Model Configuration**:
```yaml
# Use mostly defaults
overrides:
  research_agent: claude-sonnet-4.5-20250514  # Upgrade for auth research
  # Others use framework defaults (Sonnet 4)

cost_multiplier: 7.0× (baseline: 6.5×, +8%)
rationale: "Auth research is foundation, worth enhanced reasoning"
```

---

### Example 2: E-commerce Platform (Complex)

**Project**: E-commerce with payments, inventory, multi-tenant
**Complexity**: Complex

**Model Configuration**:
```yaml
overrides:
  research_agent: claude-sonnet-4.5-20250514  # Payment security research
  backend_dev_agent: claude-sonnet-4.5-20250514  # Complex data modeling
  # Others use framework defaults

cost_multiplier: 8.0× (baseline: 6.5×, +23%)
rationale: "Payment security + complex backend justify enhanced models"
```

---

### Example 3: ML Image Processing (Very Complex)

**Project**: ML pipeline for image segmentation and inpainting
**Complexity**: Very complex (ML workload)

**Model Configuration**:
```yaml
overrides:
  research_agent: claude-opus-4-20250514  # ML research needs maximum reasoning
  backend_dev_agent: claude-sonnet-4.5-20250514  # ML pipeline architecture
  # Others use framework defaults

cost_multiplier: 10.5× (baseline: 6.5×, +62%)
rationale: "ML research is extremely complex, Opus 4 required. Backend integration needs enhanced reasoning."
```

---

### Example 4: Landing Page Prototype (Simple)

**Project**: Single-page marketing site, quick MVP
**Complexity**: Simple prototype

**Model Configuration**:
```yaml
overrides:
  orchestrator: claude-sonnet-4-20250514  # Downgrade from 4.5
  qa_agent: claude-haiku-4-20250514  # Basic validation only
  # Others use framework defaults

cost_multiplier: 5.2× (baseline: 6.5×, -20%)
rationale: "Prototype doesn't need premium orchestration or comprehensive QA"
```

---

## Testing Model Configurations

### A/B Testing Approach

1. **Baseline Run**: Use framework defaults
   ```bash
   orchestrate --project projects/my-app/project.yaml
   # Observe: quality, tool usage, execution time
   ```

2. **Test Override**: Create project-specific config
   ```yaml
   # projects/my-app/models.yaml
   overrides:
     research_agent: claude-sonnet-4.5-20250514
   ```

3. **Compare Results**: Evaluate quality vs cost
   - Did research improve? (better sources, deeper analysis)
   - Was cost increase justified?
   - Would default have been sufficient?

4. **Iterate**: Adjust based on findings

### Evaluation Criteria

**Quality Indicators**:
- Artifact completeness (all required sections present)
- Source authority (official docs vs blog posts)
- Recommendation depth (pros/cons vs just "use X")
- Integration points identified
- Conflicts resolved thoughtfully

**Cost Indicators**:
- Tool budget utilization (70-90% optimal)
- Total tokens used
- Execution time
- Model cost multiplier

**Decision Matrix**:
```
Quality Improvement > 20% AND Cost Increase < 50% → Keep upgrade
Quality Improvement < 10% → Revert to default
Cost Increase > 100% → Reassess necessity
```

---

## Troubleshooting

### Problem: Costs Higher Than Expected

**Diagnosis**:
- Check `cost_multiplier` in project config
- Verify no accidental Opus 4 usage
- Review tool budget utilization (agents using max?)

**Solutions**:
1. Revert upgrades: Use framework defaults
2. Downgrade QA: Use Haiku 4 for simple projects
3. Reduce agent count: Do you need all 5 agents?

---

### Problem: Quality Lower Than Expected

**Diagnosis**:
- Which agent produced insufficient output?
- Was tool budget exhausted prematurely?
- Is task genuinely too complex for model?

**Solutions**:
1. Upgrade specific agent: Use Sonnet 4.5 or Opus 4
2. Increase tool budget: Allow more research calls
3. Refine delegation: Narrow scope, clearer objective

---

### Problem: Research Agent Produces Generic Results

**Symptoms**:
- Blog posts instead of official docs
- Vague recommendations
- Missing pros/cons analysis

**Solutions**:
1. Upgrade to Sonnet 4.5: Enhanced research capabilities
2. Refine delegation: "Use only official documentation and peer-reviewed sources"
3. Increase tool budget: Allow deeper research (12-15 calls)

---

### Problem: Backend Agent Over-Complicates Simple API

**Symptoms**:
- Microservices for CRUD app
- Over-engineered patterns
- Unnecessary abstractions

**Solutions**:
1. Keep at Sonnet 4: Don't upgrade (may over-engineer further)
2. Refine delegation: "Design simple REST API for blog, avoid over-engineering"
3. Add boundary: "Out of scope: Microservices, complex patterns"

---

## Best Practices

### ✅ Do

1. **Start with defaults**: Use framework models first
2. **Upgrade selectively**: Only critical agents, only when justified
3. **Document rationale**: Explain why you're overriding
4. **Calculate costs**: Know what you're paying for
5. **Test incrementally**: Upgrade one agent at a time
6. **Monitor quality**: Evaluate if upgrades improve output
7. **Share learnings**: Document what works for your project type

### ❌ Don't

1. **Upgrade everything**: "Use Opus 4 for all agents" (3× cost!)
2. **Downgrade blindly**: "Use Haiku 4 everywhere" (quality suffers)
3. **Ignore trade-offs**: Every upgrade has cost implications
4. **Skip documentation**: Why did you override? Future you will ask.
5. **Optimize prematurely**: Use defaults first, optimize after
6. **Forget the 15× factor**: Multi-agent already uses 15× tokens
7. **Chase perfection**: Sonnet 4 is good enough for most tasks

---

## FAQ

### Q: Should I use Opus 4 for orchestrator by default?

**A**: No. Sonnet 4.5 handles orchestration well for typical projects. Use Opus 4 only for genuinely complex coordination (10+ agents, intricate dependencies, mission-critical production).

### Q: Can I downgrade all agents to Haiku 4 to save costs?

**A**: Not recommended. Haiku 4 suitable only for simple tasks (validation, lookups). Complex reasoning (architecture, research, design) requires Sonnet 4+. Downgrade selectively, not universally.

### Q: How do I know if an upgrade is worth it?

**A**: Compare quality vs cost:
- Run with default (Sonnet 4)
- Evaluate artifact quality (sources, depth, recommendations)
- If insufficient, upgrade and compare
- If quality improvement justifies cost increase, keep upgrade

### Q: What's the most common mistake?

**A**: Over-upgrading. "Use Opus 4 for everything for maximum quality" leads to 3× cost increase with minimal quality gain for standard projects. Upgrade selectively, keep defaults for most agents.

### Q: Should every project have a custom models.yaml?

**A**: No. Only create project-specific config if you have specific needs (security-critical, ML workload, prototype). Framework defaults work well for 80% of projects.

---

## References

- [Anthropic Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Claude Models Documentation](https://docs.anthropic.com/claude/docs/models)
- [Framework Models Configuration](models.yaml)
- [Project Example Configuration](../../projects/example-blog/models.yaml)

---

**Configuration Version**: 1.0.0
**Last Updated**: 2025-01-01
**Framework Version**: 1.0.0
