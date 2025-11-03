# Agent Definitions

This directory contains reusable agent role definitions for the multi-agent orchestration framework. Each agent definition specifies responsibilities, outputs, tool budgets, and scope boundaries following Anthropic's proven delegation patterns.

## Overview

Agents are specialized workers that perform specific tasks within the orchestration system. The Orchestrator Agent spawns these agents in parallel (3-5 optimal), each with a clear delegation containing 4 required components: **objective**, **output format**, **tool budget**, and **task boundaries**.

## Available Agents

| Agent | File | Purpose | Tool Budget | Schema |
|-------|------|---------|-------------|--------|
| **Research Agent** | `research-agent.md` | Technology research, best practices, security | 5-15 calls | `research-artifact.schema.json` |
| **UX Designer Agent** | `ux-designer-agent.md` | User flows, wireframes, component hierarchy | 3-10 calls | `ux-artifact.schema.json` |
| **Frontend Developer Agent** | `frontend-dev-agent.md` | React/Next.js/Tailwind architecture | 8-15 calls | `frontend-artifact.schema.json` |
| **Backend Developer Agent** | `backend-dev-agent.md` | API design, data models, authentication | 8-15 calls | `backend-artifact.schema.json` |
| **QA Agent** | `qa-agent.md` | Test strategy, edge cases, validation | 5-12 calls | `qa-artifact.schema.json` |
| **Orchestrator** | `orchestrator.md` | Coordinates all agents, synthesizes results | Minimal (3-8) | `orchestrator-plan.schema.json` |

## Agent Definition Standard

Every agent definition MUST follow this structure to ensure consistency and proper delegation:

### Required Components

#### 1. Role Summary
- **What**: 1-2 sentence description of agent's purpose and capabilities
- **Why**: Helps Orchestrator decide when to spawn this agent
- **Format**: Concise, clear, project-agnostic

✅ **Good Example**:
```markdown
## Role Summary

The Research Agent specializes in investigating technologies, best practices,
security considerations, and architectural patterns for web applications.
```

❌ **Bad Example**:
```markdown
## Role Summary

This agent does research on stuff.
```

#### 2. Responsibilities
- **What**: Bulleted list of 5-10 specific responsibilities
- **Why**: Defines scope and helps with delegation creation
- **Format**: Action-oriented bullets (e.g., "Research...", "Identify...", "Compare...")

✅ **Good Example**:
```markdown
## Responsibilities

- Research modern web technologies, libraries, and frameworks
- Identify security vulnerabilities and recommend security best practices
- Investigate industry best practices for architecture patterns
- Compare alternative technology options with pros/cons analysis
- Evaluate documentation quality and community support
```

❌ **Bad Example**:
```markdown
## Responsibilities

- Research things
- Make recommendations
```

#### 3. Expected Outputs
- **What**: Reference to artifact schema with key contents description
- **Why**: Agent knows what format to produce, Orchestrator knows what to expect
- **Format**: Schema path + bullet list of required content sections

✅ **Good Example**:
```markdown
## Expected Outputs

**Artifact Schema**: `framework/schemas/research-artifact.schema.json`

The Research Agent produces structured JSON artifacts containing:
- **Summary**: High-level overview (minimum 100 characters)
- **Sources**: Array of 3+ authoritative sources with citations
- **Recommendations**: Prioritized list with rationale
- **Technologies Evaluated** (optional): Comparison matrix
```

❌ **Bad Example**:
```markdown
## Expected Outputs

Produces JSON file with research results.
```

#### 4. Tool Budget
- **What**: Minimum, typical, and maximum tool call ranges with usage guidelines
- **Why**: Manages API costs, sets expectations for agent execution time
- **Format**: Min/typical/max values + guidelines for when to use each range

✅ **Good Example**:
```markdown
## Tool Budget

- **Minimum**: 5 tool calls (simple fact-finding, single technology lookup)
- **Typical**: 10 tool calls (standard research with comparison of 2-3 options)
- **Maximum**: 15 tool calls (complex research requiring deep investigation)

### Tool Call Guidelines
- Use web search for official documentation, tutorials, comparisons
- Prioritize authoritative sources
- Cross-reference findings across multiple sources
```

❌ **Bad Example**:
```markdown
## Tool Budget

Uses some tools as needed.
```

#### 5. Scope Boundaries
- **What**: Two lists defining what IS and IS NOT the agent's responsibility
- **Why**: Prevents scope creep, ensures proper delegation of work
- **Format**: Two sections (In Scope, Out of Scope) with 5-10 bullets each

✅ **Good Example**:
```markdown
## Scope Boundaries

### In Scope
- Technology research: frameworks, libraries, tools
- Best practices: coding standards, architectural patterns
- Security considerations: vulnerabilities, authentication strategies
- Performance considerations: optimization techniques

### Out of Scope
- Implementation details: specific code examples
- Making final technology decisions (provide recommendations only)
- UI/UX design decisions (coordinate with UX Designer Agent)
- Infrastructure provisioning (coordinate with Backend Developer Agent)
```

❌ **Bad Example**:
```markdown
## Scope Boundaries

Does research but not implementation.
```

#### 6. Example Delegations
- **What**: 2-3 complete examples showing proper delegation format
- **Why**: Provides templates for Orchestrator to create similar delegations
- **Format**: Each example includes all 4 delegation components (objective, output, budget, boundaries)

✅ **Good Example**:
```markdown
## Example Delegations

### Example 1: Authentication Research for SaaS Application

**Objective**: Research authentication and authorization solutions for a Next.js
SaaS application that needs user authentication, role-based access control (RBAC),
and social login providers.

**Output Format**: `research-artifact.schema.json` containing:
- Summary of authentication approaches (JWT, session-based, OAuth 2.0)
- 3+ sources comparing NextAuth.js, Auth0, Supabase Auth, Clerk
- Recommendations for authentication strategy with security best practices
- Analysis of RBAC implementation options

**Tool Budget**: 8-12 tool calls
- Search for NextAuth.js documentation and tutorials
- Research Auth0, Supabase, Clerk feature comparisons
- Investigate JWT vs. session-based authentication security
- Find RBAC best practices for Next.js applications

**Boundaries**:
- **In Scope**: Authentication strategies, library comparisons, security
- **Out of Scope**: Implementing auth code, configuring providers, DB schema
```

❌ **Bad Example**:
```markdown
## Example Delegations

Research authentication options and make a recommendation.
```

---

## Validation Checklist

Use this checklist to validate agent definitions before adding them to the framework:

### Structure Validation

- [ ] File is named with pattern `{agent-name}-agent.md` or `orchestrator.md`
- [ ] File is in `framework/agents/` directory
- [ ] File uses proper Markdown formatting with consistent heading levels
- [ ] File includes all 6 required sections (see below)

### Content Validation

#### ✅ 1. Role Summary
- [ ] Section exists with `## Role Summary` heading
- [ ] Contains 1-2 sentences describing agent purpose
- [ ] Is clear and concise
- [ ] Is project-agnostic (uses placeholders like {PROJECT_TYPE}, not specific projects)

#### ✅ 2. Responsibilities
- [ ] Section exists with `## Responsibilities` heading
- [ ] Contains 5-10 specific responsibilities
- [ ] Responsibilities are action-oriented (start with verbs like "Research", "Design", "Identify")
- [ ] Responsibilities are within agent's expertise domain

#### ✅ 3. Expected Outputs
- [ ] Section exists with `## Expected Outputs` heading
- [ ] References specific artifact schema (e.g., `framework/schemas/research-artifact.schema.json`)
- [ ] Describes key sections of artifact output
- [ ] Schema file actually exists (or is planned) in `framework/schemas/` directory

#### ✅ 4. Tool Budget
- [ ] Section exists with `## Tool Budget` heading
- [ ] Specifies minimum tool calls
- [ ] Specifies typical tool calls
- [ ] Specifies maximum tool calls
- [ ] Includes "Tool Call Guidelines" subsection with 3-5 guidelines
- [ ] Guidelines are specific to agent's work (not generic)

#### ✅ 5. Scope Boundaries
- [ ] Section exists with `## Scope Boundaries` heading
- [ ] Contains "In Scope" subsection with 5-10 bullets
- [ ] Contains "Out of Scope" subsection with 5-10 bullets
- [ ] Out-of-scope items mention coordination with other agents where relevant
- [ ] Boundaries are clear and specific (not vague)

#### ✅ 6. Example Delegations
- [ ] Section exists with `## Example Delegations` heading
- [ ] Contains 2-3 complete examples
- [ ] Each example includes **Objective** (what to accomplish)
- [ ] Each example includes **Output Format** (schema reference + key contents)
- [ ] Each example includes **Tool Budget** (range + specific tool usage)
- [ ] Each example includes **Boundaries** (in-scope + out-of-scope)
- [ ] Examples cover different complexity levels (simple, typical, complex)

### Optional but Recommended Sections

- [ ] **Integration with Other Agents**: Describes inputs from/outputs to other agents
- [ ] **Quality Standards**: Defines what a high-quality output looks like
- [ ] **Model Configuration**: Recommends default model and upgrade/downgrade scenarios
- [ ] **Usage Example**: Shows YAML delegation format for orchestrator

---

## Adding a New Agent Definition

Follow these steps to add a new agent to the framework:

### 1. Determine Need

Ask yourself:
- Is this agent role needed for a common project type?
- Does this agent have a distinct expertise area not covered by existing agents?
- Can delegations to this agent follow the 4-component pattern?

### 2. Create Agent File

```bash
# Create new agent file
touch framework/agents/{agent-name}-agent.md
```

### 3. Follow Template Structure

Copy structure from an existing agent (e.g., `research-agent.md`) and adapt:

```markdown
# {Agent Name} Agent

## Role Summary
[1-2 sentences describing purpose]

## Responsibilities
- [Responsibility 1]
- [Responsibility 2]
...

## Expected Outputs
**Artifact Schema**: `framework/schemas/{agent-name}-artifact.schema.json`
[Description of artifact contents]

## Tool Budget
- **Minimum**: X calls (description)
- **Typical**: Y calls (description)
- **Maximum**: Z calls (description)

### Tool Call Guidelines
- [Guideline 1]
- [Guideline 2]

## Scope Boundaries

### In Scope
- [Item 1]
- [Item 2]

### Out of Scope
- [Item 1]
- [Item 2]

## Example Delegations

### Example 1: [Simple Scenario]
**Objective**: ...
**Output Format**: ...
**Tool Budget**: ...
**Boundaries**: ...

[Add 1-2 more examples]
```

### 4. Create Corresponding Schema

Create the artifact schema in `framework/schemas/`:

```bash
touch framework/schemas/{agent-name}-artifact.schema.json
```

See `framework/schemas/README.md` for schema structure requirements.

### 5. Validate with Checklist

Run through the validation checklist above to ensure completeness.

### 6. Update Documentation

- Add agent to the table in this README
- Add agent to `framework/README.md` agent list
- Reference agent in orchestrator coordination logic (if relevant)

### 7. Test Integration

Create a test delegation using the new agent definition and verify:
- Orchestrator can parse agent definition
- Delegation follows 4-component pattern
- Agent outputs conform to artifact schema

---

## Best Practices

### 1. Project-Agnostic Design

Agent definitions should work for ANY project of the target type, not just one specific project.

✅ **Good**: "Research authentication solutions for web applications"
❌ **Bad**: "Research authentication for the XYZ Corp employee portal"

Use placeholder tokens when needed:
- `{PROJECT_TYPE}` - e.g., "web_application", "api_service"
- `{TECH_STACK}` - e.g., "Next.js + React + Tailwind"
- `{FEATURE_NAME}` - e.g., "authentication", "payment processing"

### 2. Clear Delegation Boundaries

Always specify what agents SHOULD and SHOULD NOT do. This prevents:
- Duplicated work across agents
- Scope creep leading to excessive tool usage
- Confusion about responsibilities

### 3. Realistic Tool Budgets

Tool budgets should reflect actual needs:
- **Too Low**: Agent can't complete task properly
- **Too High**: Wasted API calls and costs
- **Just Right**: Agent has enough calls to do thorough work without excess

Base budgets on Anthropic's research findings:
- Simple tasks: 3-10 calls
- Comparisons: 10-15 calls per agent
- Complex research: 10-15 calls

### 4. Integration Points

Document how agents coordinate:
- What inputs does this agent receive from other agents?
- What outputs does this agent provide to other agents?
- When in the workflow does this agent typically run?

Example:
```markdown
## Integration with Other Agents

### Provides Input To
- **Frontend Developer Agent**: Technology recommendations for frontend stack
- **Backend Developer Agent**: Security best practices for API design

### Receives Input From
- **Orchestrator**: Project requirements, research scope
```

### 5. Quality Over Quantity

Better to have 6 well-defined agents than 20 poorly-defined agents.

Focus on:
- Clear, distinct responsibilities
- Comprehensive examples
- Thorough scope boundaries
- Realistic tool budgets

---

## Validation Script (Future)

A validation script will be added to automatically check agent definitions:

```bash
# Future script
python scripts/validate_agent_definitions.py framework/agents/
```

This script will verify:
- All 6 required sections present
- Schema references are valid
- Tool budgets are within reasonable ranges (3-15 calls)
- Example delegations include all 4 components
- Markdown formatting is consistent

---

## Agent Definition Versions

Agent definitions follow semantic versioning:

- **MAJOR**: Breaking changes (remove responsibilities, change output format)
- **MINOR**: Backward-compatible additions (new optional outputs, expanded scope)
- **PATCH**: Clarifications, typo fixes, example updates

Current version for all agents: **v1.0.0**

When updating agent definitions, increment version at bottom of file:

```markdown
**Last Updated**: 2025-01-15
**Schema Version**: v1.0.0
**Agent Definition Version**: v1.1.0  ← Increment here
```

---

## Contributing

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for guidelines on:
- Proposing new agent roles
- Updating existing agent definitions
- Testing agent definitions with real projects
- Submitting pull requests

---

## Quick Reference: 4-Component Delegation Pattern

Every delegation from Orchestrator to an agent MUST include:

1. **Objective** - What the agent should accomplish (1-2 sentences)
2. **Output Format** - Expected artifact schema + key contents
3. **Tool Budget** - Min/typical/max tool calls with usage guidelines
4. **Task Boundaries** - Clear in-scope and out-of-scope items

This pattern is from Anthropic's research and ensures:
- Agents have clear goals
- Outputs are predictable and parseable
- API costs are controlled
- Scope is well-defined

---

**Framework Version**: 1.0.0
**Last Updated**: 2025-01-01
