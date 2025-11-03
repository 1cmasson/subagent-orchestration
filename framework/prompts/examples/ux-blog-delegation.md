# Example Delegation: UX Designer Agent - Blog Platform UI

**Project**: Personal Blog Platform
**Agent**: UX Designer Agent
**Delegation ID**: ux-001

---

## 1. Objective (REQUIRED)

Design the user experience for a blog platform covering user registration/login, article browsing and reading, article creation and editing (for authenticated authors), commenting on articles, and user profile viewing. Create user flows, wireframes, component hierarchy, and accessibility guidelines compliant with WCAG 2.1 AA.

---

## 2. Output Format (REQUIRED)

**Artifact Schema**: `framework/schemas/ux-artifact.schema.json`

**Expected Contents**:

- **User Flows**: Define flows for:
  - User registration and email verification
  - Login (email/password and OAuth)
  - Anonymous user browsing articles (homepage → article list → article detail)
  - Authenticated author creating and publishing article
  - Reader commenting on article
  - User viewing and editing their profile

  Each flow should include steps, actors, decision points (e.g., "If email already registered → show error"), and success criteria.

- **Wireframes**: Create wireframe specifications for:
  - Homepage (hero section, featured articles, recent articles)
  - Article List page (with filtering by tag, search, pagination)
  - Article Detail page (title, author info, content, comments)
  - Article Editor page (for authors - draft/publish states)
  - User Profile page (author info, published articles, bio)
  - Login/Register forms

  Each wireframe should specify layout structure, component placement, interactions, and responsive behavior (mobile, tablet, desktop).

- **Component Hierarchy**: Define relationships between components:
  - Page components (Homepage, ArticleList, ArticleDetail, ArticleEditor, ProfilePage)
  - Layout components (Header with navigation, Footer, Sidebar)
  - Feature components (ArticleCard, CommentThread, AuthForm, UserAvatar)
  - UI components (Button, Input, Modal, Card, Badge)

  Identify reusable components used across multiple screens.

- **Accessibility Guidelines**: Specify WCAG 2.1 AA requirements:
  - Keyboard navigation for all interactive elements
  - Screen reader support with proper ARIA labels
  - Focus indicators for keyboard navigation
  - Color contrast requirements
  - Form error announcements
  - Heading hierarchy (H1-H6 structure)

---

## 3. Tool Budget (REQUIRED)

**Budget Range**: 5-10 tool calls

**Recommended Tool Usage**:
- **2-3 calls**: Research blog platform UX patterns and best practices (Medium, Substack, Ghost)
- **1-2 calls**: Find article editor UX examples (rich text editing, draft/publish patterns)
- **1-2 calls**: Investigate comment thread UI patterns (nested replies, sorting)
- **1-2 calls**: Review WCAG 2.1 AA accessibility guidelines for content platforms
- **1 call**: Find responsive design patterns for blog layouts

**Tool Call Guidelines**:
- Focus on modern blog platforms (not 2010-era WordPress patterns)
- Prioritize accessibility from the start (not as an afterthought)
- Consider mobile-first responsive design
- Look for evidence-based UX patterns (user research, A/B tests)

---

## 4. Task Boundaries (REQUIRED)

### In Scope

- **User Flows**: Journey mapping from entry points to completion goals
- **Wireframes**: Structural layout of screens showing component placement
- **Component Hierarchy**: Organization and relationships of UI elements
- **Interaction Patterns**: Click, hover, form submission, navigation behaviors
- **Accessibility**: WCAG 2.1 AA compliance including keyboard navigation, screen readers, ARIA
- **Responsive Design**: Mobile-first approach with tablet/desktop breakpoints
- **Information Architecture**: Content organization, navigation structure
- **Error States**: Validation feedback, error messages, loading states
- **User Personas** (if helpful): Author vs Reader personas to clarify design decisions

### Out of Scope

- **Visual Design**: Colors, typography, imagery, spacing values (coordinate with Frontend Developer Agent)
- **Branding**: Logo design, brand identity, style guides
- **High-Fidelity Mockups**: Pixel-perfect designs with exact colors and fonts
- **Interactive Prototypes**: Animated transitions, clickable prototypes
- **Implementation Code**: React components, CSS, JavaScript (coordinate with Frontend Developer Agent)
- **Backend API Design**: Endpoint structure, data models (coordinate with Backend Developer Agent)
- **Rich Text Editor Selection**: Choosing specific editor library (coordinate with Frontend Developer Agent)
- **Performance Optimization**: Page load optimization, bundle sizes

### Coordination Points

- **Frontend Developer Agent**: Will implement components based on wireframes and hierarchy
- **Backend Developer Agent**: User flows inform API requirements (e.g., draft/publish article states)
- **QA Agent**: User flows become test scenarios

---

## Expected Outcome

A comprehensive UX design artifact that enables the Frontend Developer Agent to:
1. Understand all user journeys through the application
2. Implement component structure matching UX hierarchy
3. Build responsive layouts following wireframe specifications
4. Meet accessibility requirements for WCAG 2.1 AA compliance
5. Create intuitive interactions for all user types (authors, readers, anonymous)

The UX design should be detailed enough to guide implementation but flexible enough to allow technical optimization by the Frontend Developer Agent.

---

## Success Criteria

- ✅ User flows cover all major features (auth, browsing, authoring, commenting, profile)
- ✅ Wireframes include all main screens with component placement and interactions
- ✅ Component hierarchy shows clear parent-child relationships and reusability
- ✅ Accessibility guidelines address keyboard navigation, screen readers, WCAG 2.1 AA
- ✅ Responsive behavior specified for mobile, tablet, desktop
- ✅ Tool budget stays within 5-10 calls
- ✅ Artifact conforms to `ux-artifact.schema.json`

---

**Delegation Version**: 1.0.0
**Compatible Agent Definition**: ux-designer-agent.md v1.0.0
