# Example Project: Personal Blog Platform

**Version**: 1.0.0

This is an example project demonstrating how to use the multi-agent orchestration framework for a standard web application.

---

## Project Overview

**Type**: Web Application (Blogging)
**Complexity**: Simple
**Estimated Orchestration Time**: ~40 minutes
**Estimated Implementation Time**: 2-3 weeks (single developer)

A personal blog platform with authentication, article authoring (rich text editor), comments, tags, and user profiles. Prioritizes clean UX, performance, and accessibility (WCAG 2.1 AA).

---

## Key Features

1. **User Authentication**: Registration, login, profile management
2. **Article Authoring**: Rich text editor, draft/publish workflow, tags
3. **Article Browsing**: List view, filtering, search, detail pages
4. **Comments**: Threaded comments with moderation
5. **User Profiles**: Author bio, articles list, avatar
6. **Tags**: Categorization and discovery

---

## Technical Stack

### Frontend
- **Framework**: Next.js 14 (App Router)
- **UI**: React 18 + TypeScript 5
- **Styling**: Tailwind CSS 3
- **State**: Context API + SWR
- **Forms**: React Hook Form + Zod
- **Editor**: Tiptap (recommended by research agent)

### Backend
- **Runtime**: Node.js 20+
- **Language**: TypeScript 5
- **ORM**: Prisma
- **Database**: PostgreSQL 15+
- **Auth**: NextAuth.js

### Testing
- **Unit**: Jest + React Testing Library
- **Integration**: Supertest
- **E2E**: Playwright

---

## Orchestration Configuration

### Agents Required

| Agent | Purpose | Tool Budget |
|-------|---------|-------------|
| **Research** | Auth solutions, rich text editors, security | 10 calls |
| **UX Designer** | User flows, wireframes, accessibility | 7 calls |
| **Frontend Dev** | Next.js architecture, components, state | 12 calls |
| **Backend Dev** | API design, database, authentication | 12 calls |
| **QA** | Test strategy, edge cases | 8 calls |

**Total**: 5 agents, ~50 tool calls, ~40 minutes

### Parallel Execution Strategy

```
Phase 1: Research (12 min)
   └─> Compare NextAuth.js, Auth0, Supabase
   └─> Compare Tiptap, Slate, Lexical
   └─> OWASP security best practices

Phase 2: Development (15 min, parallel)
   ├─> UX: User flows, wireframes, accessibility
   ├─> Frontend: Components, state, routing, Tailwind
   └─> Backend: API, database schema, JWT auth

Phase 3: QA (10 min)
   └─> Test strategy, edge cases (XSS, comments, search)

Total: ~37 minutes
```

---

## Model Configuration

**Using Framework Defaults** (Sonnet 4):
- Orchestrator: Sonnet 4.5 (framework default)
- All agents: Sonnet 4 (framework default)

**Custom Override** (see `models.yaml`):
- Research Agent: Upgraded to Sonnet 4.5
- Rationale: Authentication research is security-critical

**Cost Estimate**: ~$3-4 (with Research upgrade)

---

## Expected Deliverables

### Research Agent
- Authentication comparison (NextAuth.js ✅, Auth0, Supabase)
- Rich text editor comparison (Tiptap ✅, Slate, Lexical)
- Security best practices (OWASP, XSS prevention, CSRF)

### UX Designer Agent
- User flows: Authoring, browsing, commenting
- Wireframes: 6 main pages (homepage, list, detail, editor, profile, login)
- Component hierarchy
- WCAG 2.1 AA guidelines

### Frontend Developer Agent
- 25+ React components with hierarchy
- State management: Context API for auth, SWR for server data
- Routing: SSG for articles, CSR for editor/profile
- Tailwind config with custom theme
- TypeScript types for all components

### Backend Developer Agent
- API endpoints: 8+ (auth, articles, comments, tags, users)
- Data models: User, Article, Comment, Tag (with relationships)
- Prisma schema with indexes
- JWT authentication (15min access, 7day refresh, httpOnly cookies)
- Security: XSS prevention (DOMPurify), CSRF protection, input validation

### QA Agent
- Test strategy: Unit (80% coverage), Integration (all APIs), E2E (critical paths)
- Edge cases: XSS injection, nested comments (10+ levels), slug conflicts, spam
- Validation criteria: WCAG compliance, performance targets, security scan

### Orchestrator
- Unified architecture combining all agent outputs
- Integration points identified (Research → Backend, UX → Frontend, etc.)
- Implementation phases (4 phases, 16-20 days)
- Risks & mitigations (XSS, performance, bundle size, spam)

---

## Success Criteria

**User Experience**:
- Users can publish article in < 30 seconds
- Mobile conversion >= desktop
- Accessibility audit passes (axe-core)

**Performance**:
- Lighthouse score >= 90
- LCP < 2.5s, FID < 100ms, CLS < 0.1
- Article list loads in < 2s

**Quality**:
- Zero critical security vulnerabilities (OWASP scan)
- 80%+ code coverage
- All API endpoints integration tested

---

## Implementation Phases

### Phase 1: Foundation (4-5 days)
- Initialize Next.js 14 + TypeScript
- Configure Prisma + PostgreSQL
- Implement NextAuth.js auth
- Set up Tailwind CSS

**Success**: Users can register and login

### Phase 2: Core Features (5-6 days)
- Article CRUD with Tiptap editor
- Article list/detail pages (SSG)
- Tag system
- User profiles

**Success**: Users can publish articles with tags

### Phase 3: Engagement (4-5 days)
- Comment system with threading
- Comment moderation
- Article search

**Success**: Users can comment and search

### Phase 4: Polish & Launch (3-4 days)
- Comprehensive testing (QA strategy)
- Performance optimization
- Accessibility fixes
- Deploy to production

**Success**: All tests pass, WCAG compliant, deployed

---

## How to Use This Project

### 1. Run Orchestration

```bash
# (Orchestration system not implemented yet)
# orchestrate --project projects/example-blog/project.yaml \
#             --output artifacts/example-blog/
```

### 2. Evaluate Artifacts

```bash
python framework/evaluation/test_runner.py example-blog \
  --artifacts-dir artifacts/example-blog/
```

### 3. Review Outputs

```bash
# View generated plan
cat artifacts/example-blog/orchestrator-plan.json

# View evaluation report
cat artifacts/example-blog/evaluation-report.md
```

### 4. Implement Based on Architecture

Use agent artifacts to guide implementation:
- Frontend architecture → Build React components
- Backend architecture → Implement API endpoints
- QA strategy → Write tests

---

## Files in This Directory

```
projects/example-blog/
├── README.md           # This file
├── project.yaml        # Project configuration (orchestrator input)
└── models.yaml         # Model overrides (upgrade Research to Sonnet 4.5)
```

---

## Related Resources

- **Test Case**: `framework/evaluation/tests/TC-001-simple-blog.yaml`
- **Framework Docs**: `DOCUMENTATION.md`
- **Quickstart**: `QUICKSTART.md`

---

**Project Version**: 1.0.0
**Framework Version**: 1.0.0
**Last Updated**: 2025-01-01
