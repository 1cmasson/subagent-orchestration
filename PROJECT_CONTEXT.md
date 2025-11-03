# Detailed Project Context: Multi-Agent Image Segmentation System

## Background & Motivation

I'm learning about AI agent orchestration and want to build a practical multi-agent system inspired by Anthropic's multi-agent research system (https://www.anthropic.com/engineering/multi-agent-research-system).

**Long-term Vision:** Build complex projects using AI agent orchestration with specialized roles like:
- Deep Research Agent
- UX Designer Agent
- UI Developer Agent
- Backend Developer Agent
- Team Lead/Orchestrator Agent

**Immediate Project:** Image Segmentation & Manipulation Tool (to test and learn orchestration patterns)

---

## The Image Segmentation Project

### Core Concept
A web application that allows users to:
1. Upload an image
2. Create bounding boxes around objects in the image via an intuitive UI
3. Choose one of two actions per selected object:
   - **Extract as Asset**: Remove the object and export it as a transparent PNG/asset
   - **Remove from Image**: Delete the object and intelligently fill the background (inpainting)

### Technical Approach Considerations
- **Object Removal**: Use `rembg` library for background removal
- **Background Filling**: Need inpainting solution when objects are removed (possibly Stable Diffusion inpainting or similar)
- **UI**: Canvas-based bounding box selection interface (likely React with canvas API, possibly Fabric.js or Konva.js)
- **Architecture**: Full-stack web application (Frontend + Backend + Processing Pipeline)

---

## Multi-Agent Orchestration Architecture

Based on Anthropic's research system, here's what I learned:

### Key Architecture Patterns

**1. Orchestrator-Worker Pattern**
- **Lead Agent** (Claude Opus 4 / Sonnet 4.5): Coordinates, plans, delegates
- **Subagents** (Claude Sonnet 4): Specialized workers executing in parallel

**2. How It Works**
```
User Request
    ↓
Orchestrator creates plan
    ↓
Spawns 3-5 subagents in parallel (each with own context window)
    ↓
Subagents work independently with their own tools
    ↓
Write outputs to filesystem (not through orchestrator)
    ↓
Orchestrator synthesizes results from artifacts
    ↓
Return final output
```

**3. Why Multi-Agent?**
- Token usage explains 80% of performance variance
- Multi-agent = more tokens working in parallel
- 90.2% performance improvement over single-agent
- Trade-off: Uses 15× more tokens than regular chat

### Critical Prompt Engineering Principles (from Anthropic)

1. **Teach Orchestrator to Delegate Properly**
   - Give subagents: objective, output format, tool budget, task boundaries
   - Bad: "Research semiconductor shortage"
   - Good: "Investigate 2025 auto chip supply constraints for TSMC/Samsung. Use 10-15 calls. Output: affected companies with impact."

2. **Scale Effort to Query Complexity**
   - Simple facts: 1 agent, 3-10 tool calls
   - Comparisons: 2-4 agents, 10-15 calls each
   - Complex research: 10+ agents with divided responsibilities

3. **Search Strategy: Start Wide, Then Narrow**
   - Begin with broad 1-3 word queries
   - Evaluate results
   - Progressively narrow focus

4. **Extended Thinking Mode**
   - Let orchestrator plan before acting
   - Assess tools, determine subagent count, define roles

5. **Parallel Execution**
   - Spawn 3-5 subagents in parallel
   - Each subagent uses 3+ tools in parallel
   - 90% speed improvement

6. **Subagent Outputs to Filesystem**
   - Avoid "telephone game" through orchestrator
   - Subagents write artifacts directly
   - Orchestrator reads artifact references

### Evaluation Strategy

- Start with 20 test cases (not hundreds)
- Use LLM-as-judge for: accuracy, completeness, tool efficiency, source quality
- Human evaluation for edge cases
- Focus on end-state evaluation, not turn-by-turn

---

## Proposed Multi-Agent Structure for Image Segmentation Project

### Phase 1: Planning & Architecture
**Orchestrator** receives requirements, then delegates to:

1. **Research Agent** (1 agent, 5-10 tool calls)
   - Research: rembg, Segment Anything Model, inpainting solutions
   - Find UI patterns for bounding box selection
   - Output: Technology recommendations document

2. **Architecture Agent** (1 agent, 10-15 tool calls)
   - Design system architecture (frontend, backend, processing)
   - Define API contracts
   - Plan data flow
   - Output: Architecture diagram + API spec

### Phase 2: Parallel Development
**Orchestrator** spawns specialized agent teams:

**Frontend Team Lead Agent** manages:
- **UX Designer Agent**: Wireframes, user flows for bounding box UI
- **UI Developer Agent**: Build React/canvas-based image editor

**Backend Team Lead Agent** manages:
- **API Developer Agent**: Create upload, processing, download endpoints
- **Processing Pipeline Agent**: Integrate rembg, inpainting models
- **Storage Agent**: Handle image asset management

### Phase 3: Integration & Testing
**Orchestrator**:
- Collects outputs from all agents (via filesystem artifacts)
- Identifies integration points
- Delegates testing to QA Agent
- Coordinates fixes through relevant agents

---

## What We Need: Spec Kit Components

### Required Spec Kit Components:

1. **Product Requirements Document (PRD)**
   - User stories
   - Feature requirements
   - Success criteria

2. **Technical Specifications**
   - System architecture
   - API contracts
   - Data models
   - Technology stack decisions

3. **Agent Task Definitions**
   - Specific objectives for each agent role
   - Tool budgets (how many tool calls)
   - Output format expectations
   - Task boundaries
   - Dependencies between agents

4. **Orchestrator Prompts**
   - How to delegate tasks
   - When to spawn which agents
   - How to synthesize results

5. **Subagent Prompts**
   - For Research Agent
   - For UX Designer Agent
   - For Frontend Developer Agent
   - For Backend Developer Agent
   - Each with: objective, tools, budget, boundaries

6. **Evaluation Criteria**
   - 20 test cases
   - LLM-as-judge rubrics
   - Success metrics

7. **Implementation Plan**
   - Phased rollout
   - Checkpoints
   - Risk mitigation

---

## Key Constraints & Considerations

- This is a learning project to understand orchestration
- Should be buildable as a real, working application
- Need to balance complexity with learning goals
- Want to follow Anthropic's proven patterns
- Budget-conscious: aware that multi-agent uses 15× more tokens

---

## Next Steps

The spec kit should be detailed enough that we could hand it to the orchestrator agent and have it successfully coordinate the entire project build following:
1. Multi-agent orchestration best practices
2. Anthropic's proven patterns
3. Proper delegation with clear objectives and boundaries
4. Filesystem-based artifact outputs
5. Comprehensive evaluation criteria
