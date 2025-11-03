# Example Delegation: Frontend Developer Agent - Component Architecture

**Project**: Personal Blog Platform
**Agent**: Frontend Developer Agent
**Delegation ID**: frontend-001

---

## 1. Objective (REQUIRED)

Design the frontend architecture for a blog platform using Next.js 14 (App Router), React 18, Tailwind CSS 3, and TypeScript 5. Define component architecture, state management strategy, routing structure, and styling approach for features including article browsing, reading, authoring (with rich text editor), commenting, and user authentication/profiles.

---

## 2. Output Format (REQUIRED)

**Artifact Schema**: `framework/schemas/frontend-artifact.schema.json`

**Expected Contents**:

- **Component Architecture**:
  - **Component List**: All components with names, types (page/layout/feature/ui), responsibilities, props interfaces (TypeScript), state requirements
  - **Component Relationships**: Parent-child composition patterns, data flow between components
  - **Component Examples**:
    - Page: HomePage, ArticleListPage, ArticleDetailPage, ArticleEditorPage, ProfilePage
    - Layout: MainLayout (Header, Footer), AuthenticatedLayout
    - Feature: ArticleCard, ArticleList, CommentThread, RichTextEditor, AuthForm
    - UI: Button, Input, Card, Modal, Badge, Avatar

- **State Management**:
  - **Strategy**: Overall approach (Context API + SWR, Redux, Zustand, etc.)
  - **Global State Structure**: What state is global and why (e.g., authentication state)
  - **Local State Patterns**: Common local state patterns (form state, UI toggles, pagination)
  - **Server State**: Data fetching library (SWR, React Query) with caching strategy
  - **State Update Patterns**: How state changes propagate through the app

- **Routing Structure**:
  - **Framework**: Next.js App Router or Pages Router
  - **Routes**: All routes with paths, page components, layouts, and data fetching strategies:
    - `/` → HomePage (SSG)
    - `/articles` → ArticleListPage (SSG with ISR)
    - `/articles/[slug]` → ArticleDetailPage (SSG with ISR)
    - `/articles/new` → ArticleEditorPage (requires auth, CSR)
    - `/profile/[username]` → ProfilePage (SSG with ISR)
    - `/login`, `/register` → AuthPage (CSR)
  - **Protected Routes**: Which routes require authentication
  - **Data Fetching**: SSR vs SSG vs CSR decisions with rationale

- **Styling Approach**:
  - **Framework**: Tailwind CSS configuration
  - **Conventions**: Utility classes directly in JSX, component variants, responsive patterns
  - **Theme Configuration**: Custom colors, typography, spacing
  - **Component Variants**: Button variants (primary, secondary, outline, ghost), Card variants, etc.
  - **Responsive Strategy**: Mobile-first with Tailwind breakpoints (sm:, md:, lg:, xl:)

---

## 3. Tool Budget (REQUIRED)

**Budget Range**: 10-15 tool calls

**Recommended Tool Usage**:
- **3-4 calls**: Research Next.js 14 App Router patterns, SSR/SSG/ISR best practices
- **2-3 calls**: Investigate state management comparisons (Context API vs Zustand vs Redux)
- **2-3 calls**: Find SWR vs React Query for server state management
- **1-2 calls**: Research rich text editor libraries (Tiptap, Slate, Lexical) for Next.js
- **1-2 calls**: Review Tailwind CSS component pattern libraries (shadcn/ui, Headless UI)
- **1-2 calls**: Find Next.js authentication patterns with NextAuth.js

**Tool Call Guidelines**:
- Focus on Next.js 14 App Router (not Pages Router unless explicitly needed)
- Prioritize TypeScript-first solutions
- Look for production-ready patterns (not experimental approaches)
- Consider bundle size and performance in recommendations

---

## 4. Task Boundaries (REQUIRED)

### In Scope

- **Component Architecture**: Component list, hierarchy, composition patterns, props interfaces
- **State Management**: Global/local state strategy, library selection, state update patterns
- **Routing**: Next.js routing structure, SSR/SSG/CSR decisions, protected routes
- **Data Fetching**: Server-side data fetching patterns, client-side caching with SWR/React Query
- **Styling**: Tailwind CSS configuration, component styling patterns, responsive design
- **TypeScript**: Component props, state typing, utility types
- **Performance**: Code splitting, lazy loading, bundle optimization strategies
- **Forms**: Form libraries (React Hook Form, Formik) and validation patterns (Zod)
- **Rich Text Editor**: Recommendation for editor library with justification
- **Accessibility**: Implementation of accessibility guidelines from UX Designer Agent

### Out of Scope

- **Backend API Implementation**: API routes, database queries (coordinate with Backend Developer Agent)
- **UX Wireframes**: User flows, wireframes already defined by UX Designer Agent (use as reference)
- **Actual Implementation Code**: Detailed React component code, don't write full components
- **Visual Design Details**: Exact colors, typography values (define theme structure only)
- **Deployment**: Vercel configuration, CI/CD, hosting (provide high-level recommendations)
- **Testing Implementation**: Writing actual tests (coordinate with QA Agent for test strategy)
- **Authentication Logic**: Token management, OAuth flows (coordinate with Backend Developer Agent)
- **Database Integration**: Direct database access, ORM setup

### Coordination Points

- **UX Designer Agent**: Use wireframes and component hierarchy as foundation for component architecture
- **Backend Developer Agent**: API endpoints inform data fetching patterns, authentication strategy determines auth state management
- **Research Agent**: Technology recommendations inform library choices (NextAuth.js, SWR, Tailwind)
- **QA Agent**: Component architecture informs testing strategy

---

## Expected Outcome

A comprehensive frontend architecture artifact that enables implementation teams to:
1. Understand complete component structure and relationships
2. Choose appropriate state management for global and local state
3. Implement routing with correct data fetching strategies
4. Configure Tailwind CSS with project-specific theme
5. Build accessible, performant, type-safe React components
6. Integrate with backend API following established contracts

The architecture should be detailed enough to guide implementation but flexible enough to allow for optimization during development.

---

## Success Criteria

- ✅ Component architecture includes all major components with clear responsibilities
- ✅ State management strategy defined with specific libraries and patterns
- ✅ Routing structure complete with SSR/SSG/CSR decisions and rationale
- ✅ Tailwind CSS configuration and conventions specified
- ✅ TypeScript types defined for component props and state
- ✅ Performance optimization strategies included (code splitting, lazy loading)
- ✅ Accessibility implementation approach specified
- ✅ Tool budget stays within 10-15 calls
- ✅ Artifact conforms to `frontend-artifact.schema.json`

---

**Delegation Version**: 1.0.0
**Compatible Agent Definition**: frontend-dev-agent.md v1.0.0
