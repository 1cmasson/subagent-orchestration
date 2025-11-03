# Example Delegation: Research Agent - Authentication Libraries

**Project**: Personal Blog Platform
**Agent**: Research Agent
**Delegation ID**: research-001

---

## 1. Objective (REQUIRED)

Research authentication and authorization solutions for a Next.js SaaS blog platform that requires user authentication, role-based access control (RBAC) for authors and readers, and social login via OAuth providers (Google, GitHub).

---

## 2. Output Format (REQUIRED)

**Artifact Schema**: `framework/schemas/research-artifact.schema.json`

**Expected Contents**:
- **Summary**: High-level overview of authentication approaches (JWT, session-based, OAuth 2.0) with recommendation for this project (100-300 words)
- **Sources**: Minimum 3 authoritative sources comparing:
  - NextAuth.js documentation and features
  - Auth0 capabilities and pricing
  - Supabase Auth features
  - JWT vs session-based security considerations
  - RBAC implementation patterns
- **Recommendations**: Prioritized list including:
  - Primary authentication library recommendation with rationale
  - Session management strategy (JWT vs database sessions)
  - OAuth provider setup approach
  - RBAC implementation pattern
  - Password hashing algorithm and parameters
- **Technologies Evaluated** (optional): Comparison matrix showing pros/cons of NextAuth.js, Auth0, Supabase Auth, Clerk

---

## 3. Tool Budget (REQUIRED)

**Budget Range**: 8-12 tool calls

**Recommended Tool Usage**:
- **2-3 calls**: Search for NextAuth.js official documentation, tutorials, and setup guides
- **2-3 calls**: Research Auth0 vs Supabase Auth feature comparisons and pricing
- **2-3 calls**: Investigate JWT vs session-based authentication security best practices
- **1-2 calls**: Find RBAC implementation patterns for Next.js applications
- **1-2 calls**: Research OAuth provider configuration and security considerations

**Tool Call Guidelines**:
- Prioritize official documentation over blog posts
- Cross-reference security recommendations from multiple authoritative sources (OWASP, Auth0 blog, official Next.js docs)
- Avoid outdated sources (prefer content from last 2 years for fast-moving auth landscape)
- Focus on production-ready solutions with active community support

---

## 4. Task Boundaries (REQUIRED)

### In Scope

- **Authentication Library Comparison**: NextAuth.js, Auth0, Supabase Auth, Clerk
- **Authentication Methods**: JWT tokens, session-based auth, OAuth 2.0 flows
- **Security Best Practices**: Password hashing (bcrypt, argon2), token storage (httpOnly cookies vs localStorage), CSRF protection, XSS prevention
- **RBAC Patterns**: Role assignment, permission checking, middleware implementation
- **OAuth Provider Setup**: Google and GitHub OAuth integration approaches
- **Session Management**: Token expiration strategies, refresh token patterns
- **Documentation Quality**: Evaluate quality of docs and community support for each solution

### Out of Scope

- **Implementation Code**: Do not write actual authentication code, API routes, or middleware
- **Specific Provider Configuration**: Do not provide step-by-step OAuth provider dashboard setup instructions
- **Database Schema Design**: Database schema for users and roles is Backend Developer Agent's responsibility
- **UI/UX for Login Forms**: Login form design is UX Designer Agent's responsibility
- **Frontend Auth State Management**: How to manage auth state in React is Frontend Developer Agent's responsibility
- **Testing Strategies**: Authentication testing approaches are QA Agent's responsibility

---

## Expected Outcome

A comprehensive research artifact that enables the Backend Developer Agent to:
1. Choose an authentication library confidently (NextAuth.js, Auth0, or Supabase Auth)
2. Implement secure authentication following industry best practices
3. Configure OAuth providers correctly
4. Implement RBAC with clear role/permission patterns
5. Avoid common security pitfalls (XSS, CSRF, password storage)

The research should provide enough detail to make informed decisions but defer implementation specifics to the Backend Developer Agent.

---

## Success Criteria

- ✅ Artifact includes 3+ authoritative sources with proper citations
- ✅ Clear recommendation for authentication library with pros/cons
- ✅ Security considerations address JWT storage, password hashing, OAuth security
- ✅ RBAC implementation pattern is described clearly
- ✅ Tool budget stays within 8-12 calls
- ✅ Artifact conforms to `research-artifact.schema.json`

---

**Delegation Version**: 1.0.0
**Compatible Agent Definition**: research-agent.md v1.0.0
