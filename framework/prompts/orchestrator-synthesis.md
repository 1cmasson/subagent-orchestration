# Orchestrator Synthesis Prompt

**Version**: 1.0.0
**Last Updated**: 2025-01-01
**Purpose**: Guidelines for synthesizing multi-agent results into a unified, actionable project plan

---

## Synthesis Overview

After all agents complete their work, the Orchestrator must **synthesize** their outputs into a unified project plan. This is the most critical phase - combining diverse perspectives (research, UX, frontend, backend, QA) into a coherent architecture and implementation roadmap.

### Synthesis Goals

1. **Integration**: Connect outputs from different agents (UX → Frontend, Research → Backend, etc.)
2. **Consistency**: Resolve conflicts and ensure recommendations align
3. **Completeness**: Verify all project requirements are addressed
4. **Actionability**: Provide clear next steps for implementation
5. **Risk Awareness**: Identify potential issues and mitigations

---

## Step 1: Read Artifacts by Path Reference

### ⚠️ CRITICAL: Avoid the "Telephone Game"

**Problem**: Copying full artifact contents through the orchestrator creates information loss and context bloat.

**Solution**: Read artifacts directly from filesystem using path references.

### Reading Strategy

For each agent artifact:

1. **Note the Path**: Record artifact file path
   ```
   Research Agent: artifacts/project-001/research-20250101-abc123.json
   UX Designer: artifacts/project-001/ux-20250101-def456.json
   ```

2. **Extract Key Findings**: Pull out 3-5 main points (not entire artifact)
   ```
   Research Agent Key Findings:
   - Recommends NextAuth.js for authentication
   - Suggests PostgreSQL with Prisma ORM
   - Identifies JWT security concerns (store in httpOnly cookies)
   ```

3. **Reference, Don't Copy**: In synthesis, reference findings by path
   ```yaml
   ✅ Good:
   "Research Agent (research-20250101-abc123.json) recommends NextAuth.js for
   authentication. See artifact for detailed comparison with Auth0 and Supabase."

   ❌ Bad:
   "Research Agent output: [pastes 3000 words of research content...]"
   ```

### Benefits of Path References

- **Reduced Context**: Orchestrator synthesis stays compact
- **No Information Loss**: Original artifacts preserved in full
- **Direct Access**: Readers can access full artifacts when needed
- **Scalability**: Works with 10+ agents without context explosion

---

## Step 2: Identify Integration Points

Integration points are where outputs from different agents must connect and work together.

### Common Integration Patterns

#### 1. Research → Implementation Agents

**Pattern**: Research findings inform technology choices for implementation agents.

**Example**:
```yaml
Integration Point:
  From: Research Agent
  To: Backend Developer Agent
  Connection: |
    Research recommends NextAuth.js with JWT sessions. Backend Developer
    designed API authentication using NextAuth.js API routes with 15-minute
    access tokens and 7-day refresh tokens stored in httpOnly cookies,
    implementing Research's security recommendations.
  Priority: Critical
  Dependencies:
    - NextAuth.js must be configured before API routes can use authentication
```

#### 2. UX Designer → Frontend Developer

**Pattern**: UX wireframes and component hierarchy guide frontend implementation.

**Example**:
```yaml
Integration Point:
  From: UX Designer Agent
  To: Frontend Developer Agent
  Connection: |
    UX Designer defined component hierarchy (Header, ArticleList, ArticleCard,
    CommentThread). Frontend Developer implemented these as React components
    with matching naming and structure. UX wireframes specified mobile-first
    responsive layout which Frontend Developer implemented using Tailwind
    responsive utilities (sm:, md:, lg: breakpoints).
  Priority: High
  Dependencies:
    - Frontend components should follow UX component naming for clarity
    - Responsive breakpoints must match UX specifications
```

#### 3. Backend Developer → Frontend Developer

**Pattern**: Backend API contracts define frontend data fetching patterns.

**Example**:
```yaml
Integration Point:
  From: Backend Developer Agent
  To: Frontend Developer Agent
  Connection: |
    Backend Developer designed REST API with /api/articles, /api/comments
    endpoints returning paginated responses (20 items/page). Frontend Developer
    specified SWR for data fetching with these exact endpoints. API returns
    JSON in format { data: [...], meta: { page, total } } which Frontend
    Developer's components expect.
  Priority: Critical
  Dependencies:
    - Backend API contracts must be finalized before frontend integration
    - Both teams must agree on error response format
```

#### 4. UX Designer → QA Agent

**Pattern**: UX user flows inform QA test scenarios.

**Example**:
```yaml
Integration Point:
  From: UX Designer Agent
  To: QA Agent
  Connection: |
    UX Designer defined critical user flow: Register → Login → Create Article
    → Publish → View Published Article. QA Agent created E2E test covering
    this exact flow with additional edge cases (invalid email, duplicate
    username, empty article content).
  Priority: Medium
  Dependencies:
    - E2E tests should cover all critical user flows from UX Designer
```

#### 5. All Agents → Orchestrator

**Pattern**: Orchestrator synthesizes all outputs into unified architecture.

**Example**:
```yaml
Integration Point:
  From: All Agents
  To: Unified Architecture
  Connection: |
    Orchestrator combines:
    - Research tech stack → Technology choices
    - UX user flows → Application features
    - Frontend architecture → Client-side implementation
    - Backend API design → Server-side implementation
    - QA test strategy → Quality assurance

    Result: Full-stack Next.js app with NextAuth.js, React, Tailwind, Prisma,
    PostgreSQL implementing all user flows with comprehensive test coverage.
  Priority: Critical
```

### How to Identify Integration Points

For each pair of agents, ask:

1. **Does Agent A's output inform Agent B's decisions?**
   - If yes → Integration point exists
   - Document the connection

2. **Do Agent A and Agent B need to agree on contracts?**
   - Examples: API contracts, component names, data formats
   - If yes → Critical integration point

3. **Can Agent B's work proceed without Agent A's output?**
   - If no → Dependency exists
   - Document in integration point

---

## Step 3: Resolve Conflicts

Conflicts occur when agents provide inconsistent or contradictory recommendations.

### Types of Conflicts

#### 1. Technology Choice Conflicts

**Example**:
```
Research Agent recommends: Zustand for state management (simplicity)
Frontend Developer recommends: Redux (team familiarity)
```

**Resolution Process**:

1. **Identify Conflict**: State both recommendations clearly
2. **Weigh Pros/Cons**: Analyze trade-offs of each approach
3. **Make Decision**: Choose based on project needs
4. **Document Rationale**: Explain why chosen over alternative
5. **Note Trade-offs**: Acknowledge what was sacrificed

**Example Resolution**:
```yaml
Conflict:
  Issue: State management library disagreement
  Agents: Research Agent (Zustand) vs Frontend Developer (Redux)

Resolution:
  Decision: Use Zustand
  Rationale: |
    Project complexity is moderate (blog platform with auth, articles, comments).
    Redux overhead (actions, reducers, boilerplate) not justified for this scope.
    Research shows Zustand learning curve is minimal (2-day ramp-up) and team
    can adopt quickly. Long-term maintenance benefits (less boilerplate, simpler
    debugging) outweigh short-term team familiarity with Redux.

  Trade-offs:
    - Team must learn Zustand (2-day investment)
    - Lose Redux DevTools (Zustand has simpler debugging)
    - Gain simplicity and reduced boilerplate
```

#### 2. Architecture Pattern Conflicts

**Example**:
```
UX Designer suggests: Infinite scroll for article list
Frontend Developer suggests: Pagination for performance
```

**Resolution**:
```yaml
Conflict:
  Issue: Article list loading pattern
  Agents: UX Designer (infinite scroll) vs Frontend Developer (pagination)

Resolution:
  Decision: Implement pagination with option for infinite scroll later
  Rationale: |
    Frontend Developer raises valid performance concern: infinite scroll can
    cause memory issues with 1000+ articles loaded. UX Designer's goal is
    smooth browsing experience. Compromise: Start with pagination (20/page)
    for stability, implement infinite scroll in Phase 2 with virtualization
    to handle memory concerns.

  Trade-offs:
    - Pagination less seamless than infinite scroll
    - Better performance and stability
    - Can add infinite scroll later without breaking existing code
```

#### 3. Priority Conflicts

**Example**:
```
Backend Developer prioritizes: Database optimization (indexes, query performance)
Frontend Developer prioritizes: State management and component architecture
QA Agent prioritizes: Comprehensive test coverage
```

**Resolution**:
```yaml
Conflict:
  Issue: Implementation phase priorities
  Agents: Backend, Frontend, QA all have different phase 1 priorities

Resolution:
  Decision: Phased approach with all concerns addressed
  Rationale: |
    All three concerns are valid. Create implementation phases that address
    each in proper sequence:

    Phase 1 (Foundation): Database schema + basic API + auth (Backend priority)
    Phase 2 (Core Features): Components + state management (Frontend priority)
    Phase 3 (Quality): Tests + optimization (QA priority)

  This ensures stable foundation before building features, then quality assurance.
```

### When NO Conflict Exists

If agents independently reached same conclusions → **Reinforce consensus**:

```yaml
Consensus:
  Finding: All agents recommend TypeScript for type safety
  Agents: Research, Frontend Developer, Backend Developer
  Strength: High confidence - independent agreement across 3 agents
  Action: Implement TypeScript throughout project
```

---

## Step 4: Create Unified Architecture Overview

Synthesize all agent outputs into a single, coherent architecture description.

### Architecture Components

#### 1. System Architecture

**Purpose**: High-level view of the entire system

**Template**:
```
[Frontend Framework] application with [Rendering Strategy] for [Pages].
Frontend uses [UI Library] for components, [State Library] for state management.
Backend implemented as [Backend Type] handling [Key Functions].
Database: [Database Type] with [ORM/Query Tool].
Authentication: [Auth Solution] with [Auth Strategy].
Deployment: [Hosting Platform] with [CI/CD Strategy].
```

**Example**:
```
Full-stack Next.js 14 application leveraging App Router for file-based routing
and server-side rendering. Frontend uses React 18 with Tailwind CSS for styling
and TypeScript for type safety. State management split between Context API
(authentication state) and SWR (server data with automatic caching). Backend
implemented as Next.js API routes handling authentication (NextAuth.js), article
CRUD, comments, and tags. PostgreSQL database accessed via Prisma ORM providing
type-safe queries and automated migrations. Deployed on Vercel with automatic
preview deployments per pull request.
```

#### 2. Data Flow

**Purpose**: How data moves through the system

**Template**:
```
[User Action] → [Frontend Component] → [API Call] → [API Route] →
[Authentication Check] → [Database Query] → [Data Return] → [Frontend Update] →
[UI Render]
```

**Example**:
```
User creates article → ArticleEditor component → POST /api/articles → API route
validates JWT token → Prisma creates article in PostgreSQL → Returns article
with ID → SWR caches response → Component redirects to article detail page →
UI shows published article
```

#### 3. Security Architecture

**Purpose**: How security is implemented across layers

**Covers**:
- Authentication method and token management
- Authorization (RBAC, permissions)
- Input validation (client and server)
- SQL injection prevention
- XSS prevention
- CSRF protection
- Password hashing

**Example**:
```
Authentication via NextAuth.js with JWT access tokens (15min expiry) and
refresh tokens (7 days) stored in httpOnly secure cookies. Password hashing
using bcrypt (12 rounds). CSRF protection on state-changing operations via
NextAuth.js middleware. Input validation on client (React Hook Form) and
server (Zod schemas). SQL injection prevention via Prisma parameterized queries.
XSS prevention via React's automatic escaping plus Content Security Policy headers.
```

#### 4. Performance Strategy

**Purpose**: How performance is optimized

**Covers**:
- Rendering strategy (SSR, SSG, CSR, ISR)
- Code splitting
- Caching
- Database optimization
- Image optimization
- Bundle size management

**Example**:
```
SSG for public article pages with ISR (revalidate every 60s) for fresh content.
Automatic code splitting per route via Next.js. Image optimization using Next.js
Image component with WebP conversion and lazy loading. SWR provides client-side
caching reducing redundant API calls. Database queries optimized with indexes
on user_id, created_at, and tag fields. Tailwind CSS purging unused styles
for minimal CSS bundle.
```

---

## Step 5: Define Implementation Phases

Break down the unified architecture into actionable implementation phases.

### Phase Structure

Each phase should have:

1. **Phase Name**: Clear identifier (e.g., "Phase 1: Foundation")
2. **Description**: What this phase accomplishes
3. **Tasks**: Specific actionable tasks with owners
4. **Dependencies**: What must complete before this phase
5. **Estimated Duration**: Realistic time estimate
6. **Success Criteria**: How to know phase is complete

### Phasing Principles

1. **Foundation First**: Database, authentication, core infrastructure
2. **Core Features Next**: Main user flows and functionality
3. **Polish Last**: Error handling, edge cases, testing, optimization
4. **Incremental Value**: Each phase delivers usable functionality

### Phase Template

```yaml
Phase: Phase [N]: [Name]

Description: |
  [What this phase accomplishes in 1-2 sentences]

Tasks:
  - Task: [Specific actionable task]
    Owner: [frontend/backend/fullstack/qa/devops]
    Dependencies: [List of prerequisite tasks]
    Estimated Hours: [Realistic estimate]

  - Task: [Next task]
    Owner: [owner]
    Dependencies: []
    Estimated Hours: [hours]

Estimated Duration: [X-Y days]

Success Criteria:
  - [Measurable criterion 1]
  - [Measurable criterion 2]
  - [Measurable criterion 3]
```

### Example Phases

```yaml
Phase 1: Foundation & Setup
Description: |
  Initialize project infrastructure, configure authentication, create
  database schema, set up development environment.

Tasks:
  - Task: Initialize Next.js 14 project with TypeScript and Tailwind CSS
    Owner: fullstack
    Dependencies: []
    Estimated Hours: 2

  - Task: Set up PostgreSQL database and configure Prisma ORM
    Owner: backend
    Dependencies: []
    Estimated Hours: 3

  - Task: Configure NextAuth.js with JWT and OAuth providers
    Owner: backend
    Dependencies: ["Set up PostgreSQL database"]
    Estimated Hours: 6

  - Task: Create Prisma schema for User, Article, Comment, Tag models
    Owner: backend
    Dependencies: ["Set up PostgreSQL database"]
    Estimated Hours: 4

  - Task: Implement authentication Context provider
    Owner: frontend
    Dependencies: ["Configure NextAuth.js"]
    Estimated Hours: 3

Estimated Duration: 4-5 days

Success Criteria:
  - Project builds successfully with no TypeScript errors
  - Users can register and login via email/password and OAuth
  - Database schema is created and seeded
  - Authentication persists across page refreshes
```

### Task Dependencies

**Parallel Tasks**: No dependencies, can run simultaneously
```yaml
- Task A (no dependencies)
- Task B (no dependencies)
- Task C (no dependencies)
# All 3 can run in parallel
```

**Sequential Tasks**: Dependencies create ordering
```yaml
- Task A (no dependencies)
- Task B (depends on Task A)
- Task C (depends on Task B)
# Must run A → B → C
```

**Mixed Dependencies**: Some parallel, some sequential
```yaml
- Task A (no dependencies)
- Task B (depends on Task A)
- Task C (depends on Task A)  # B and C can run in parallel after A
- Task D (depends on B and C)
```

---

## Step 6: Identify Risks and Mitigations

Every project has risks. Proactively identify and plan mitigations.

### Risk Categories

1. **Technical Risks**: Technology limitations, integration challenges
2. **Security Risks**: Vulnerabilities, attack vectors
3. **Performance Risks**: Scalability issues, slow queries
4. **Dependency Risks**: Third-party service outages, library deprecation
5. **Timeline Risks**: Underestimated complexity, feature creep

### Risk Template

```yaml
Risk:
  Description: [What could go wrong]
  Severity: [critical/high/medium/low]
  Likelihood: [high/medium/low]

Mitigation:
  Strategy: [How to prevent or minimize impact]
  Fallback: [What to do if risk materializes]
  Monitoring: [How to detect risk early]
```

### Example Risks

```yaml
Risk 1:
  Description: JWT tokens in localStorage vulnerable to XSS attacks
  Severity: High
  Likelihood: Medium

Mitigation:
  Strategy: |
    Store JWT tokens in httpOnly secure cookies (not localStorage) to prevent
    JavaScript access. NextAuth.js handles this by default. Implement Content
    Security Policy headers for additional XSS protection.
  Fallback: |
    If XSS detected, immediately invalidate all sessions and force re-login.
  Monitoring: |
    Monitor for unusual token refresh patterns or failed auth attempts.

---

Risk 2:
  Description: Database performance degrades with 10,000+ articles
  Severity: Medium
  Likelihood: Medium

Mitigation:
  Strategy: |
    Create database indexes on frequently queried fields (user_id, created_at,
    tag associations). Use pagination with cursor-based approach. Monitor query
    performance with Prisma logging.
  Fallback: |
    Implement database read replicas if query volume exceeds single instance capacity.
  Monitoring: |
    Track P95 query response times, alert if > 500ms.

---

Risk 3:
  Description: OAuth provider (Google, GitHub) outage prevents login
  Severity: Medium
  Likelihood: Low

Mitigation:
  Strategy: |
    Support multiple OAuth providers so users have alternatives. Ensure
    email/password authentication works as fallback. Display clear error
    messages directing users to alternative login methods.
  Fallback: |
    If provider outage detected, disable that OAuth option temporarily and
    show notification to use alternative auth method.
  Monitoring: |
    Monitor OAuth provider status pages, implement circuit breaker pattern.
```

---

## Step 7: Produce Synthesis Artifact

### Output Format

Synthesis must conform to `framework/schemas/orchestrator-plan.schema.json`.

### Required Sections

1. **project_summary**: Name, type, description, goals, tech stack
2. **agents_spawned**: List of agents with artifact paths and metadata
3. **synthesis**:
   - integration_points: Connections between agent outputs
   - recommendations: Key decisions synthesized from all agents
   - conflicts_resolved: How disagreements were handled
   - architecture_overview: Unified system/data/security/performance architecture
   - next_steps: Implementation phases with tasks
   - risks_and_mitigations: Identified risks with mitigation strategies
4. **quality_assessment**: Success metrics for orchestration

---

## Quality Checklist

Before finalizing synthesis:

### Integration
- [ ] All integration points identified and documented
- [ ] Agent outputs connected logically (Research → Implementation, UX → Frontend, etc.)
- [ ] Dependencies between agents noted
- [ ] No integration points missing

### Consistency
- [ ] All conflicts resolved with clear decisions
- [ ] Decisions have rationale and trade-offs documented
- [ ] Technology choices consistent across agents
- [ ] No contradictory recommendations in final plan

### Completeness
- [ ] All project requirements addressed
- [ ] All agent outputs incorporated into synthesis
- [ ] Architecture overview covers system, data flow, security, performance
- [ ] Implementation phases comprehensive and actionable
- [ ] Risks identified across technical, security, performance domains

### Actionability
- [ ] Implementation phases have specific tasks
- [ ] Tasks have owners (frontend/backend/fullstack/qa/devops)
- [ ] Dependencies between tasks clearly stated
- [ ] Success criteria measurable
- [ ] Realistic time estimates provided

### Quality
- [ ] Synthesis is concise (not copying full agent artifacts)
- [ ] Path references used for artifact access
- [ ] No information loss from agent outputs
- [ ] Recommendations prioritized (critical/high/medium/low)
- [ ] Trade-offs acknowledged for major decisions

---

## Anti-Patterns to Avoid

### ❌ Copying Full Artifacts

**Bad**:
```
Research Agent returned:
[Pastes 5000 words of research content verbatim]
```

**Good**:
```
Research Agent (research-20250101.json) recommends NextAuth.js for authentication
based on comparison with Auth0 and Supabase. Key factors: free, open-source,
Next.js integration, strong community support. See artifact for detailed findings.
```

### ❌ Ignoring Conflicts

**Bad**:
```
Recommendations:
- Use Zustand for state management (from Research Agent)
- Use Redux for state management (from Frontend Developer Agent)
# No resolution!
```

**Good**:
```
Conflict Resolved:
  Issue: State management library choice
  Decision: Use Zustand
  Rationale: Project complexity doesn't justify Redux overhead...
  Trade-offs: Team must learn Zustand but gains simplicity...
```

### ❌ Vague Next Steps

**Bad**:
```
Next Steps:
1. Implement the frontend
2. Build the backend
3. Add tests
```

**Good**:
```
Phase 1: Foundation (4-5 days)
- Initialize Next.js 14 project (2 hours, fullstack)
- Configure PostgreSQL + Prisma (3 hours, backend)
- Implement NextAuth.js (6 hours, backend)
[... specific tasks with owners and estimates]
```

### ❌ Missing Integration Points

**Bad**:
```
UX Designer completed wireframes.
Frontend Developer designed components.
# No connection between them!
```

**Good**:
```
Integration Point:
  From: UX Designer → Frontend Developer
  Connection: UX wireframes define Header, ArticleList, CommentThread components.
  Frontend Developer implemented matching React components with same naming.
  Priority: High
```

---

**Synthesis Version**: 1.0.0
**Compatible Schema**: orchestrator-plan.schema.json v1.0.0
**Framework Version**: 1.0.0
