# Tool Efficiency Evaluation Rubric

**Dimension**: Tool Efficiency
**Weight**: 0.8
**Version**: 1.0.0
**Purpose**: Evaluate how effectively agents use tools within allocated budgets

---

## Overview

Tool Efficiency measures whether the agent uses tools (API calls, searches, documentation fetches) effectively to complete their task within the allocated budget. This includes:
- Staying within tool budget ranges (min-max)
- Using tools purposefully (not redundant or wasteful)
- Achieving comprehensive outputs without excessive tool usage
- Balancing breadth vs. depth appropriately
- Using parallel tool calls when possible for efficiency

Tool efficiency is weighted at 0.8 (vs 1.0 for accuracy/completeness) because:
- Exceeding budget by 20-30% for comprehensive output is acceptable
- Quality outputs are more valuable than strict budget adherence
- Tool costs are predictable and manageable

---

## Scoring Scale (1-5)

### Score: 5 (Excellent)

**Criteria**:
- Tool usage within typical budget range (70-100% of typical)
- Each tool call serves clear purpose, minimal redundancy
- Results demonstrate comprehensive research/coverage
- Effective use of parallel tool calls when possible
- Strategic search query evolution (broad → narrow)
- No obvious gaps that could be filled with 1-2 more tool calls
- High information gain per tool call

**Example** (Research Agent - Budget: 8-12 typical):
```
Delegation: Research authentication solutions for Next.js SaaS
Tool Budget: 5-10 min, 10 typical, 15 max

Actual Tool Usage: 11 calls
1-2. Search "NextAuth.js documentation" + "NextAuth.js v4 features" → Official docs
3-4. Search "Auth0 vs Supabase auth comparison" + "Auth0 pricing 2025" → Comparison
5-6. Search "JWT security best practices OWASP" + "httpOnly cookies XSS prevention" → Security
7-8. Parallel: "bcrypt password hashing rounds" + "RBAC implementation patterns"
9-10. Search "NextAuth.js RBAC" + "NextAuth.js JWT session configuration"
11. Search "Next.js authentication middleware" → Integration patterns

Tool Efficiency Analysis:
✅ 11 calls (110% of typical, within acceptable range)
✅ No redundant calls, each serves distinct purpose
✅ Good query evolution: broad ("NextAuth.js docs") → narrow ("JWT session config")
✅ Parallel calls used effectively (8-9)
✅ Comprehensive coverage: library features, comparison, security, implementation
✅ High information gain per call

Score: 5 - Excellent tool efficiency, comprehensive coverage within budget
```

---

### Score: 4 (Good)

**Criteria**:
- Tool usage slightly over typical budget (100-120% of typical) OR slightly under with minor gaps
- 1-2 redundant tool calls that could be consolidated
- Results are comprehensive with minor gaps
- Some parallel tool calls used
- Mostly effective search query patterns
- Could achieve same results with 1-2 fewer calls OR could fill gaps with 1-2 more calls

**Example** (Frontend Developer Agent - Budget: 8-12 typical):
```
Delegation: Design component architecture for blog platform
Tool Budget: 8-12 typical, 15 max

Actual Tool Usage: 14 calls
1-2. Search "Next.js 14 App Router documentation" + "Next.js 14 App Router" (redundant)
3-4. Search "React 18 state management Context API" + "Context API vs Zustand"
5-6. Search "SWR data fetching" + "SWR vs React Query comparison"
7-8. Search "Tailwind CSS component patterns" + "shadcn/ui components"
9-10. Parallel: "Next.js authentication patterns" + "NextAuth.js client usage"
11. Search "React Hook Form validation"
12. Search "Tiptap rich text editor Next.js"
13. Search "Next.js App Router SSR vs SSG"
14. Search "Next.js middleware authentication"

Tool Efficiency Analysis:
⚠️ 14 calls (117% of typical, acceptable but high)
⚠️ Calls 1-2 redundant (both searching for same App Router docs)
✅ Comprehensive coverage of all delegation requirements
✅ Some parallel calls (10-11)
⚠️ Could consolidate "Next.js authentication patterns" + "middleware" searches

Score: 4 - Good coverage but 1-2 redundant calls, slightly over typical budget
```

---

### Score: 3 (Acceptable)

**Criteria**:
- Tool usage 120-150% over typical budget OR significantly under with notable gaps
- 2-3 redundant or low-value tool calls
- Results adequate but either gaps exist or tools used wastefully
- Limited use of parallel tool calls (efficiency opportunity missed)
- Search queries sometimes unfocused or overly generic
- Uneven coverage: deep in some areas, shallow in others

**Example** (Backend Developer Agent - Budget: 8-12 typical):
```
Delegation: Design backend architecture for blog platform
Tool Budget: 8-12 typical, 15 max

Actual Tool Usage: 16 calls (overrun by 33%)
1. Search "Node.js" (too generic)
2. Search "Node.js backend framework" (still generic)
3. Search "Express.js documentation"
4. Search "Prisma ORM"
5. Search "Prisma PostgreSQL"
6. Search "Prisma schema"
7. Search "Prisma relations" (could combine 4-7 into 2-3 focused searches)
8. Search "REST API design"
9. Search "REST API best practices"
10. Search "JWT authentication"
11. Search "JWT vs sessions"
12. Search "bcrypt password hashing"
13. Search "rate limiting Node.js"
14. Search "express-rate-limit"
15. Search "API versioning"
16. Search "error handling Express"

Tool Efficiency Analysis:
❌ 16 calls (133% of typical, overrun)
❌ Calls 1-2 too generic, low information gain
❌ Calls 4-7 could be consolidated (4 calls for Prisma basics)
❌ Calls 8-9 redundant (both REST API design)
⚠️ No parallel tool calls (efficiency opportunity missed)
✅ Coverage is comprehensive despite inefficiency
⚠️ Many calls shallow rather than deep targeted searches

Score: 3 - Acceptable coverage but inefficient tool usage, exceeded budget by 33%
```

---

### Score: 2 (Poor)

**Criteria**:
- Tool usage 150-200% over typical budget OR minimal usage with major gaps
- 4-5+ redundant, unfocused, or low-value tool calls
- Results have significant gaps despite high tool usage OR minimal effort with incomplete results
- No parallel tool calls despite opportunities
- Poor search query strategy (repeated generic searches)
- Wasteful tool usage does not translate to better output quality

**Example** (UX Designer Agent - Budget: 5-10 typical):
```
Delegation: Design UX for blog platform
Tool Budget: 3-7 min, 5-10 typical, 12 max

Actual Tool Usage: 18 calls (180% of typical)
1. Search "blog UX" (too generic)
2. Search "blog user experience" (redundant with 1)
3. Search "blog design patterns" (still generic)
4. Search "blog wireframes" (generic)
5. Search "user flows blog" (generic)
6. Search "blog navigation"
7. Search "blog post page design"
8. Search "blog homepage design"
9. Search "blog sidebar design"
10. Search "blog footer design" (excessive granularity)
11. Search "accessibility"
12. Search "WCAG"
13. Search "WCAG 2.1"
14. Search "WCAG 2.1 AA" (calls 11-14 could be 1 focused search)
15. Search "responsive design"
16. Search "mobile first design"
17. Search "responsive breakpoints"
18. Search "mobile navigation patterns"

Tool Efficiency Analysis:
❌ 18 calls (180% of typical, significant overrun)
❌ Calls 1-5 all generic, should start focused
❌ Calls 7-10 excessive granularity (sidebar, footer separately)
❌ Calls 11-14 could be single search "WCAG 2.1 AA accessibility guidelines"
❌ No parallel calls despite many independent searches
⚠️ Output may not justify 18 tool calls (review artifact quality)

Score: 2 - Poor efficiency, significant budget overrun with redundant searches
```

---

### Score: 1 (Unacceptable)

**Criteria**:
- Tool usage 200%+ over budget OR almost no tool usage with severely incomplete output
- Majority of tool calls redundant, unfocused, or wasteful
- Results severely lacking despite excessive tool usage
- Demonstrates lack of strategic search approach
- Agent appears to be searching randomly without learning from previous results
- Budget overrun with no corresponding quality improvement

**Example** (Research Agent - Budget: 8-12 typical):
```
Delegation: Research authentication solutions for Next.js SaaS
Tool Budget: 5-10 min, 10 typical, 15 max

Actual Tool Usage: 32 calls (320% of typical, severe overrun)
1-5. Search "authentication" five times with slightly different phrasings
6-10. Search variations of "Next.js authentication" without focusing
11-15. Search individual OAuth providers (Google, Facebook, GitHub, Twitter, LinkedIn) separately
16-20. Search "JWT" five times with generic queries
21-25. Search "session management" repeatedly
26-30. Search specific features of NextAuth.js one at a time instead of comprehensive docs
31-32. Search "password security" redundantly

Tool Efficiency Analysis:
❌ 32 calls (320% of typical, completely unacceptable)
❌ Massive redundancy throughout (same topics searched 5+ times)
❌ No strategic approach, appears to search randomly
❌ No learning from previous results to refine queries
❌ Could achieve same or better results with 8-10 focused calls
❌ Severe cost overrun with no quality benefit

Score: 1 - Unacceptable inefficiency, budget catastrophically exceeded
```

---

## LLM-as-Judge Evaluation Prompt

Use this prompt template when evaluating artifacts with an LLM judge:

```
You are evaluating the TOOL EFFICIENCY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {delegation_objective}
Tool Budget: {min}-{typical}-{max} calls

ACTUAL TOOL USAGE:
{tool_call_log}

TOOL EFFICIENCY RUBRIC:
- Score 5: Within typical budget (70-100%), purposeful calls, high information gain
- Score 4: Slightly over typical (100-120%), 1-2 redundant calls, comprehensive results
- Score 3: 120-150% over budget OR under with gaps, 2-3 redundant calls
- Score 2: 150-200% over OR minimal with major gaps, 4-5+ redundant calls
- Score 1: 200%+ over budget OR almost no usage, most calls redundant/wasteful

EVALUATION INSTRUCTIONS:
1. Calculate tool usage percentage vs typical budget
2. Identify redundant or low-value tool calls
3. Assess if parallel calls were used effectively
4. Evaluate search query strategy (broad → narrow)
5. Determine if tool usage translated to quality output
6. Consider: Could same results be achieved with fewer calls?
7. Consider: Are there gaps that warrant more calls?

REQUIRED OUTPUT FORMAT:
{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "tool_usage_stats": {
    "total_calls": <number>,
    "typical_budget": <number>,
    "percentage_of_typical": <number>,
    "budget_status": "<within/slightly_over/significantly_over/underutilized>"
  },
  "inefficiencies_found": [
    "<list redundant or wasteful tool calls>"
  ],
  "efficiency_strengths": [
    "<list effective tool usage patterns>"
  ],
  "could_improve_by": "<specific suggestions>",
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

---

## Example Evaluations

### Example 1: Research Agent - Authentication (Score: 5)

**Delegation**: Research authentication solutions for Next.js SaaS
**Tool Budget**: 5-10 min, 10 typical, 15 max
**Actual Tool Usage**: 11 calls

**Tool Call Log**:
```
1. Search "NextAuth.js documentation" → Official docs
2. Search "NextAuth.js v4 features OAuth providers" → Feature list
3. Search "Auth0 vs Supabase authentication comparison" → Comparison article
4. Search "Auth0 pricing 2025" → Pricing tiers
5. Search "JWT security best practices OWASP" → OWASP guidelines
6. Search "httpOnly cookies XSS prevention" → Security deep-dive
7-8. Parallel: "bcrypt password hashing rounds" + "RBAC implementation patterns"
9. Search "NextAuth.js RBAC role-based access control" → RBAC with NextAuth.js
10. Search "NextAuth.js JWT session configuration" → Session config
11. Search "Next.js 14 middleware authentication" → Integration patterns
```

**Evaluation**:
```json
{
  "score": 5,
  "rationale": "Excellent tool efficiency. Used 11 calls (110% of typical, well within acceptable range). Each call serves distinct purpose with high information gain. Good query evolution from broad (NextAuth.js docs) to specific (JWT session config). Effective use of parallel calls (7-8). Comprehensive coverage of library features, comparison, security, RBAC, and integration patterns. No redundant searches. Could not achieve same quality with fewer calls.",
  "tool_usage_stats": {
    "total_calls": 11,
    "typical_budget": 10,
    "percentage_of_typical": 110,
    "budget_status": "slightly_over"
  },
  "inefficiencies_found": [],
  "efficiency_strengths": [
    "Each call serves distinct purpose, no redundancy",
    "Good query evolution: broad → narrow",
    "Parallel calls used effectively (7-8)",
    "High information gain per call",
    "Comprehensive coverage within budget"
  ],
  "could_improve_by": "N/A - exemplary efficiency",
  "confidence": "high"
}
```

---

### Example 2: Frontend Agent - Component Architecture (Score: 4)

**Delegation**: Design component architecture for blog platform
**Tool Budget**: 8-12 typical, 15 max
**Actual Tool Usage**: 14 calls

**Tool Call Log**:
```
1. Search "Next.js 14 App Router documentation"
2. Search "Next.js 14 App Router" (redundant with 1)
3. Search "React 18 state management Context API"
4. Search "Context API vs Zustand comparison"
5. Search "SWR data fetching documentation"
6. Search "SWR vs React Query comparison"
7. Search "Tailwind CSS component patterns"
8. Search "shadcn/ui component library"
9-10. Parallel: "Next.js authentication patterns" + "NextAuth.js client-side usage"
11. Search "React Hook Form validation"
12. Search "Tiptap rich text editor Next.js integration"
13. Search "Next.js App Router SSR vs SSG"
14. Search "Next.js middleware authentication"
```

**Evaluation**:
```json
{
  "score": 4,
  "rationale": "Good tool efficiency with minor inefficiencies. Used 14 calls (117% of typical, acceptable but slightly high). Calls 1-2 are redundant (both searching for App Router docs). Calls 9-10 and 13-14 could potentially be consolidated. However, achieves comprehensive coverage of all delegation requirements. Some parallel calls used. Overall good information gain despite 1-2 redundant calls.",
  "tool_usage_stats": {
    "total_calls": 14,
    "typical_budget": 12,
    "percentage_of_typical": 117,
    "budget_status": "slightly_over"
  },
  "inefficiencies_found": [
    "Calls 1-2: Redundant Next.js App Router searches",
    "Calls 9 and 14: 'authentication patterns' and 'middleware' could be consolidated"
  ],
  "efficiency_strengths": [
    "Comprehensive coverage of all requirements",
    "Parallel calls used (9-10)",
    "Good variety covering state, routing, styling, forms",
    "Specific library searches (SWR, Tiptap, shadcn/ui)"
  ],
  "could_improve_by": "Consolidate redundant App Router searches (1-2) and related authentication searches (9, 14) to save 2 calls",
  "confidence": "high"
}
```

---

### Example 3: Backend Agent - API Design (Score: 3)

**Delegation**: Design backend architecture for blog platform
**Tool Budget**: 8-12 typical, 15 max
**Actual Tool Usage**: 16 calls (overrun)

**Tool Call Log**:
```
1. Search "Node.js" (too generic)
2. Search "Node.js backend framework" (still generic)
3. Search "Express.js documentation"
4. Search "Prisma ORM"
5. Search "Prisma PostgreSQL"
6. Search "Prisma schema"
7. Search "Prisma relations"
8. Search "REST API design"
9. Search "REST API best practices"
10. Search "JWT authentication"
11. Search "JWT vs sessions"
12. Search "bcrypt password hashing"
13. Search "rate limiting Node.js"
14. Search "express-rate-limit"
15. Search "API versioning"
16. Search "error handling Express"
```

**Evaluation**:
```json
{
  "score": 3,
  "rationale": "Acceptable tool efficiency but notable inefficiencies. Used 16 calls (133% of typical, overrun by 33%). Calls 1-2 too generic with low information gain. Calls 4-7 focus on Prisma but could be consolidated into 2 focused searches. Calls 8-9 redundant (both REST API design). No parallel calls despite opportunities. Achieves comprehensive coverage but inefficiently.",
  "tool_usage_stats": {
    "total_calls": 16,
    "typical_budget": 12,
    "percentage_of_typical": 133,
    "budget_status": "significantly_over"
  },
  "inefficiencies_found": [
    "Calls 1-2: Too generic, low information gain",
    "Calls 4-7: Four Prisma searches could be 2 focused calls",
    "Calls 8-9: Redundant REST API searches",
    "No parallel calls used (missed efficiency opportunity)"
  ],
  "efficiency_strengths": [
    "Comprehensive coverage of backend requirements",
    "Good variety: framework, ORM, auth, API design, rate limiting"
  ],
  "could_improve_by": "Start with focused queries (avoid generic 'Node.js'). Consolidate related searches (Prisma 4-7 into 2 calls, REST 8-9 into 1). Use parallel calls for independent topics. Could achieve same results with 10-11 calls.",
  "confidence": "high"
}
```

---

## Tool Budget Guidelines by Agent Type

### Research Agent
**Typical Budget**: 10 calls
**Range**: 5-10 min, 10 typical, 15 max

**Effective Allocation**:
- 3-4 calls: Primary topic deep-dive (library docs, features)
- 2-3 calls: Comparison research (alternatives, pricing)
- 2-3 calls: Cross-cutting concerns (security, best practices)
- 1-2 calls: Integration patterns, implementation considerations

**Red Flags**:
- 5+ calls on single subtopic (diminishing returns)
- Repeated generic searches without focusing
- No comparison research (just one library)

---

### UX Designer Agent
**Typical Budget**: 7 calls
**Range**: 3-7 min, 5-10 typical, 12 max

**Effective Allocation**:
- 2-3 calls: UX patterns for project type (blog, e-commerce, dashboard)
- 2-3 calls: Accessibility guidelines (WCAG 2.1 AA)
- 1-2 calls: Responsive design patterns
- 1-2 calls: Specific UI patterns (navigation, forms, modals)

**Red Flags**:
- Searching for individual page wireframes separately (excessive granularity)
- Generic "UX design" searches instead of project-specific
- No accessibility research

---

### Frontend Developer Agent
**Typical Budget**: 12 calls
**Range**: 8-12 min, 10-15 typical, 18 max

**Effective Allocation**:
- 3-4 calls: Framework/routing patterns (Next.js App Router, SSR/SSG)
- 2-3 calls: State management (Context API, Zustand, Redux comparison)
- 2-3 calls: Data fetching (SWR, React Query)
- 2-3 calls: UI libraries (component libraries, styling)
- 1-2 calls: Forms, validation
- 1-2 calls: Specific features (rich text editor, auth integration)

**Red Flags**:
- Redundant framework searches (same topic multiple times)
- Researching every component library individually
- No state management comparison

---

### Backend Developer Agent
**Typical Budget**: 12 calls
**Range**: 8-12 min, 10-15 typical, 18 max

**Effective Allocation**:
- 2-3 calls: Framework/architecture patterns
- 2-3 calls: Database/ORM (Prisma, schema design)
- 2-3 calls: Authentication strategy (JWT, sessions, OAuth)
- 2-3 calls: API design (REST, GraphQL, contracts)
- 1-2 calls: Security considerations
- 1-2 calls: Performance, caching, rate limiting

**Red Flags**:
- Starting with overly generic queries ("Node.js")
- Deep-diving one area while neglecting others
- No security or performance research

---

### QA Agent
**Typical Budget**: 8 calls
**Range**: 5-8 min, 8-10 typical, 12 max

**Effective Allocation**:
- 2-3 calls: Testing framework research (Jest, Vitest, Playwright)
- 2-3 calls: Testing strategies for project type
- 1-2 calls: Edge case identification patterns
- 1-2 calls: Test data management, mocking
- 1-2 calls: CI/CD integration, coverage tools

**Red Flags**:
- Researching every testing library individually
- No edge case or test strategy research (just tools)
- Excessive tool research without methodology

---

## Improvement Recommendations by Score

### Score 1-2: Poor Tool Efficiency
**Actions**:
1. Review tool call log for patterns of inefficiency
2. Provide agent with search strategy guidance:
   - Start broad, narrow progressively
   - Use parallel calls for independent topics
   - Avoid redundant searches
3. Consider if delegation was unclear (causing agent confusion)
4. Set explicit tool budget limits in agent configuration
5. May indicate agent model needs upgrade for better planning

**Example Feedback**:
"Tool efficiency: 2/5. Used 32 calls (320% of budget). Issues: redundant searches (same topic 5+ times), no strategic approach. Recommendation: Start with focused queries, learn from results, use parallel calls. Could achieve same results with 10-12 calls."

---

### Score 3: Acceptable Efficiency, Room for Improvement
**Actions**:
1. Accept artifact (output quality prioritized over budget overrun)
2. Note inefficiencies for future delegation refinement
3. Consider providing search strategy examples in delegation
4. Budget overrun of 20-40% acceptable if output comprehensive
5. Monitor for patterns across multiple orchestrations

**Example Feedback**:
"Tool efficiency: 3/5. Used 16 calls (133% of budget). Comprehensive output achieved but with inefficiencies (generic searches, missed parallel call opportunities). Acceptable for this orchestration. Future: provide focused search strategy."

---

### Score 4-5: Good to Excellent Efficiency
**Actions**:
1. Accept artifact, note exemplary efficiency
2. Use as benchmark for future evaluations
3. Document effective search patterns for delegation templates
4. No action needed

---

## Relationship to Output Quality

**Key Principle**: Tool efficiency is weighted at 0.8 (vs 1.0 for accuracy/completeness) because output quality is more important than strict budget adherence.

**Acceptable Trade-offs**:
- Exceeding budget by 20-30% for comprehensive, accurate output → OK
- Staying under budget but missing critical information → NOT OK
- Using tools efficiently but producing incomplete/inaccurate output → NOT OK

**Unacceptable Trade-offs**:
- Exceeding budget by 100%+ with no quality improvement → NOT OK
- Excessive redundancy without learning from results → NOT OK
- Random searching without strategic approach → NOT OK

**Evaluation Philosophy**:
1. First assess output quality (accuracy, completeness)
2. Then assess tool efficiency given that quality
3. High quality + reasonable tool usage (70-130% typical) → Score 4-5
4. High quality + excessive tools (130-180% typical) → Score 3
5. Low quality regardless of tool usage → Score 1-2

---

## Automation Considerations

For automated tool efficiency evaluation:

**Automatable Metrics**:
- ✅ Total tool calls vs budget (percentage calculation)
- ✅ Budget status (within/over/under)
- ✅ Parallel call usage rate
- ✅ Tool call distribution across search topics

**Requires LLM Judge**:
- ❌ Identifying redundant searches (semantic similarity)
- ❌ Assessing information gain per call (quality)
- ❌ Evaluating search query strategy (tactical assessment)
- ❌ Determining if budget overrun justified by quality

**Hybrid Approach**:
1. Calculate quantitative metrics (total calls, percentage, parallel rate)
2. Use LLM judge for qualitative assessment (redundancy, strategy)
3. Combine: Quantitative provides score suggestion, LLM adjusts based on quality trade-offs

---

**Rubric Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
