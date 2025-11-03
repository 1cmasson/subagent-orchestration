# Orchestrator Prompts

This directory contains prompt templates and coordination logic for the Orchestrator Agent to manage multi-agent workflows.

## Overview

The Orchestrator Agent is the master coordinator in the multi-agent framework. It analyzes project requirements, spawns specialized agents, creates proper delegations, manages parallel execution, and synthesizes results into a unified project plan.

## Directory Structure

```
prompts/
├── orchestrator-coordination.md    # Agent selection and delegation logic
├── orchestrator-synthesis.md       # Result synthesis guidelines
├── examples/                       # Delegation template examples
│   ├── research-auth-delegation.md
│   ├── ux-blog-delegation.md
│   └── frontend-architecture-delegation.md
└── README.md                       # This file
```

---

## Orchestrator Workflow

The Orchestrator follows a multi-phase workflow:

```
┌─────────────────────────────────────┐
│  1. ANALYZE PROJECT REQUIREMENTS    │
│     - Project type identification   │
│     - Complexity assessment          │
│     - Feature extraction             │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  2. DETERMINE AGENTS TO SPAWN       │
│     - Use decision tree              │
│     - Select required agents         │
│     - Identify optional agents       │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  3. CREATE DELEGATIONS              │
│     - 4 components per delegation    │
│     - Clear objectives               │
│     - Tool budgets                   │
│     - Task boundaries                │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  4. SPAWN AGENTS IN PARALLEL        │
│     - Phase 1: Research (if needed)  │
│     - Phase 2: Development (3-5)     │
│     - Phase 3: QA (if needed)        │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  5. MONITOR ARTIFACT GENERATION     │
│     - Poll for agent completion      │
│     - Read artifacts by path ref     │
│     - Handle errors gracefully       │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  6. SYNTHESIZE RESULTS              │
│     - Identify integration points    │
│     - Resolve conflicts              │
│     - Create unified architecture    │
│     - Define implementation phases   │
│     - Identify risks & mitigations   │
└───────────────┬─────────────────────┘
                ↓
┌─────────────────────────────────────┐
│  7. OUTPUT ORCHESTRATOR PLAN        │
│     - orchestrator-plan.schema.json  │
│     - Ready for implementation       │
└─────────────────────────────────────┘
```

---

## Prompts Overview

### 1. `orchestrator-coordination.md`

**Purpose**: Master coordination logic for the Orchestrator Agent

**Use When**: At the start of orchestration to determine which agents to spawn and how to delegate tasks

**Key Contents**:
- **Orchestrator Identity**: Role definition, model configuration, core principles
- **Decision Tree**: Project type → Agent selection mapping
- **Delegation Template**: 4-component pattern (objective, output, budget, boundaries)
- **Parallel Execution Strategy**: How to spawn agents efficiently
- **Error Handling**: Agent failures, budget overruns, retry logic
- **Context Management**: Compact state principle, artifact reading

**Example Use**:
```yaml
Project Type: web_application (standard)
Complexity: 5-10 features

Decision Tree Result:
  Required Agents:
    - research
    - ux_designer
    - frontend_developer
    - backend_developer
  Optional Agents:
    - qa (recommended)

Parallel Strategy:
  Phase 1: research (informs others)
  Phase 2: ux_designer + frontend_developer + backend_developer (parallel)
  Phase 3: qa (after architecture defined)
```

---

### 2. `orchestrator-synthesis.md`

**Purpose**: Guidelines for synthesizing multi-agent results into unified plan

**Use When**: After all agents complete, to combine their outputs

**Key Contents**:
- **Reading Artifacts**: Path references vs content copying
- **Integration Points**: Connecting agent outputs (Research → Backend, UX → Frontend)
- **Conflict Resolution**: Handling disagreements between agents
- **Unified Architecture**: Combining system/data/security/performance views
- **Implementation Phases**: Breaking down work into actionable tasks
- **Risk Identification**: Proactive risk management

**Example Use**:
```yaml
Integration Point:
  From: Research Agent
  To: Backend Developer Agent
  Connection: |
    Research recommends NextAuth.js with JWT sessions.
    Backend Developer implemented authentication using NextAuth.js
    with access tokens (15min) and refresh tokens (7 days) in
    httpOnly cookies, following Research security recommendations.
  Priority: Critical

Conflict Resolved:
  Issue: State management library choice
  Agents: Research (Zustand) vs Frontend (Redux)
  Decision: Use Zustand
  Rationale: Project complexity doesn't justify Redux overhead...
```

---

## Delegation Examples

The `examples/` directory contains three complete delegation examples demonstrating the 4-component pattern:

### Example 1: Research Agent - Authentication Libraries

**File**: `research-auth-delegation.md`

**Demonstrates**:
- Clear objective with project context
- Specific output requirements referencing schema
- Realistic tool budget (8-12 calls) with usage guidelines
- Well-defined boundaries (in-scope vs out-of-scope)

**Key Learnings**:
- Research should compare 3+ alternatives
- Security considerations are in-scope
- Implementation code is out-of-scope
- 3+ authoritative sources required

---

### Example 2: UX Designer Agent - Blog Platform UI

**File**: `ux-blog-delegation.md`

**Demonstrates**:
- Comprehensive objective covering all UX deliverables
- Detailed output format (user flows, wireframes, hierarchy, accessibility)
- Tool budget for UX research (5-10 calls)
- Clear boundaries separating UX from visual design

**Key Learnings**:
- UX focuses on structure, not visual styling
- WCAG 2.1 AA compliance is mandatory
- Coordination with Frontend Developer is noted
- User flows inform both Frontend and QA agents

---

### Example 3: Frontend Developer Agent - Component Architecture

**File**: `frontend-architecture-delegation.md`

**Demonstrates**:
- Technical objective with specific tech stack
- Comprehensive architecture deliverables (components, state, routing, styling)
- Higher tool budget for frontend research (10-15 calls)
- Multiple coordination points with other agents

**Key Learnings**:
- Frontend architecture includes TypeScript types
- State management strategy is critical decision
- SSR/SSG/CSR decisions need rationale
- Performance optimization considered upfront

---

## Using the Prompts

### For Orchestrator Agent Implementation

1. **Load Coordination Prompt**: Use `orchestrator-coordination.md` as system prompt or reference
2. **Analyze Project**: Apply decision tree to determine agents
3. **Create Delegations**: Follow 4-component template, reference examples for each agent type
4. **Execute Orchestration**: Spawn agents in parallel using coordination strategy
5. **Synthesize Results**: Apply `orchestrator-synthesis.md` guidelines to combine outputs

### For Framework Users

1. **Review Examples**: Study delegation examples to understand proper delegation
2. **Customize Templates**: Adapt examples for your specific project requirements
3. **Validate Delegations**: Ensure all 4 components present (objective, output, budget, boundaries)
4. **Monitor Budgets**: Track tool usage vs budget allocations
5. **Iterate**: Refine delegations based on agent performance

---

## Delegation Best Practices

### 1. Specific Objectives

**Bad**: "Research authentication"
**Good**: "Research authentication solutions for a Next.js SaaS application requiring JWT-based auth, RBAC, and OAuth providers (Google, GitHub)"

**Why**: Specificity helps agent focus on relevant research and make appropriate recommendations

---

### 2. Schema-Referenced Outputs

**Bad**: "Produce research findings"
**Good**: "Output format: framework/schemas/research-artifact.schema.json containing: Summary (100-300 words), Sources (3+ with citations), Recommendations (prioritized with rationale)"

**Why**: Schema reference ensures structured, parseable outputs that the orchestrator can reliably synthesize

---

### 3. Realistic Tool Budgets

**Bad**: "Use as many tools as needed"
**Good**: "Tool Budget: 8-12 tool calls - Search for NextAuth.js docs (2-3 calls), Compare Auth0 vs Supabase (2-3 calls), JWT security best practices (2-3 calls), RBAC patterns (1-2 calls)"

**Why**: Budgets prevent runaway costs while ensuring agents have sufficient resources. Specific guidelines help agents allocate tool usage effectively.

---

### 4. Clear Boundaries

**Bad**: "Research authentication, but don't do everything"
**Good**:
```yaml
In Scope:
  - Authentication library comparisons
  - Security best practices (OWASP)
  - RBAC implementation patterns

Out of Scope:
  - Implementation code (Backend Developer)
  - Database schema (Backend Developer)
  - Login UI design (UX Designer)
```

**Why**: Boundaries prevent duplicated work, scope creep, and ensure proper separation of concerns

---

## Troubleshooting

### Problem: Agent Outputs Conflict

**Solution**: Use conflict resolution pattern from `orchestrator-synthesis.md`

1. Identify the conflict clearly
2. Weigh pros/cons of each recommendation
3. Make decision based on project needs
4. Document rationale and trade-offs
5. Communicate decision in synthesis

**Example**: Research recommends Zustand, Frontend recommends Redux → Choose Zustand based on project simplicity, document team learning investment required

---

### Problem: Agent Exceeds Tool Budget

**Solution**: Apply budget overrun strategy from `orchestrator-coordination.md`

1. **Soft Limit**: Allow completion if close to max budget
2. **Log Warning**: Record overrun in agent metadata
3. **Assess Quality**: Did extra tools improve output?
4. **Adjust Future**: Increase typical budget if consistently exceeded

**Example**: Research agent uses 17 calls (max 15) → Allow completion, note in synthesis, consider 12-18 range for future similar delegations

---

### Problem: Missing Integration Points

**Solution**: Review integration point patterns in `orchestrator-synthesis.md`

Common integration points to check:
- ✅ Research → All implementation agents (technology choices)
- ✅ UX → Frontend (wireframes → components)
- ✅ Backend → Frontend (API contracts → data fetching)
- ✅ UX → QA (user flows → test scenarios)

If missing, add to synthesis explicitly

---

### Problem: Vague Implementation Phases

**Solution**: Use phase template from `orchestrator-synthesis.md`

Each phase needs:
- Phase name and description
- Specific tasks with owners and hour estimates
- Dependencies between tasks
- Success criteria (measurable)
- Realistic duration

**Bad**: "Phase 1: Build the backend"
**Good**: "Phase 1: Foundation (4-5 days) - Tasks: Initialize Next.js (2h), Configure Prisma (3h), Implement NextAuth.js (6h), Create schema (4h) - Success: Users can register and login"

---

## Customization Guide

### Adding New Project Types

To support new project types (e.g., `mobile_app`, `cli_tool`):

1. **Update Decision Tree** in `orchestrator-coordination.md`:
   ```yaml
   project_type: mobile_app
   required_agents:
     - research  # Mobile frameworks (React Native, Flutter)
     - ux_designer  # Mobile-specific UX patterns
     - frontend_developer  # Mobile app architecture (rename to "mobile_developer"?)
     - backend_developer  # API for mobile app
   ```

2. **Create Delegation Example** in `examples/`:
   - Follow 4-component template
   - Reference appropriate agent definition
   - Adapt tool budgets for mobile development research needs

3. **Test with Sample Project**: Validate decision tree produces correct agent selection

---

### Adjusting Agent Models

To upgrade/downgrade models for specific project types:

1. **Update Model Overrides** in `orchestrator-coordination.md`:
   ```yaml
   project_type: ml_pipeline
   model_overrides:
     research: claude-opus-4-20250514  # ML research needs deep reasoning
     backend_developer: claude-sonnet-4.5-20250514  # Complex ML integration
   ```

2. **Document Rationale**: Explain why model upgrade/downgrade is needed

3. **Update Cost Estimates**: Adjust expected token usage multipliers

---

## Metrics and Performance

### Orchestration Performance Metrics

Track these metrics to evaluate orchestration quality:

```yaml
Quality Metrics:
  - agents_completed_successfully / total_agents_spawned
  - average_tool_budget_utilization (target: 70-90%)
  - artifacts_validated (target: 100%)
  - integration_points_identified (target: 1+ per agent pair)
  - conflicts_resolved_count
  - orchestration_quality_score (1-5, target: ≥4.0)

Performance Metrics:
  - total_execution_time (compare to sequential baseline)
  - parallel_efficiency (3-5 agents → ~85-90% faster)
  - tool_calls_total (monitor API costs)
  - token_usage_total (expect 15× vs single-agent per Anthropic research)
```

### Expected Performance

**Sequential Baseline** (5 agents, 1 hour each):
- Total time: 5 hours
- Token usage: 1× baseline

**Parallel Orchestration** (3 phases):
- Phase 1: Research (12 minutes)
- Phase 2: UX + Frontend + Backend in parallel (15 minutes)
- Phase 3: QA (10 minutes)
- **Total time**: ~45 minutes (85% faster)
- **Token usage**: 15× baseline (more tokens, much faster)

---

## Contributing

When improving prompts:

1. **Test Changes**: Validate with real project orchestrations
2. **Update Examples**: Keep delegation examples synchronized with prompt changes
3. **Version Prompts**: Increment version number for breaking changes
4. **Document Rationale**: Explain why changes improve orchestration quality

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for detailed guidelines.

---

## References

- [Anthropic Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Agent Definitions](../agents/)
- [Artifact Schemas](../schemas/)
- [Orchestrator Agent Definition](../agents/orchestrator.md)

---

**Prompts Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
