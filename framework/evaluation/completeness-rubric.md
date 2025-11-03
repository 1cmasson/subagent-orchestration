# Completeness Evaluation Rubric

**Dimension**: Completeness
**Weight**: 1.0
**Version**: 1.0.0
**Purpose**: Evaluate whether agent artifacts contain all required elements from schema and delegation

---

## Overview

Completeness measures whether the agent's output includes all required components defined in:
- The artifact schema (metadata, required fields, structure)
- The delegation objective (specific deliverables requested)
- Agent role expectations (typical outputs for that agent type)

This includes:
- All required schema fields populated
- All delegation deliverables addressed
- Sufficient detail for downstream use
- No critical omissions or gaps

---

## Scoring Scale (1-5)

### Score: 5 (Excellent)

**Criteria**:
- All required schema fields present and properly populated
- Every delegation objective deliverable addressed comprehensively
- Metadata complete (agent_role, schema_version, timestamp, project_id, model_used)
- Content sections fully developed with appropriate depth
- All coordination points with other agents identified
- No gaps in coverage of the assigned scope
- Output is immediately usable by downstream consumers (orchestrator, other agents, implementation teams)

**Example** (Research Agent):
```
Delegation: Research authentication solutions for Next.js SaaS with JWT, RBAC, OAuth
Expected: Summary, 3+ sources, recommendations with pros/cons

Artifact Contains:
✅ Metadata: All 5 required fields present
✅ Summary: 280 words covering JWT, RBAC, OAuth
✅ Sources: 6 authoritative sources (NextAuth.js docs, OWASP, Auth0 comparison)
✅ Recommendations: 3 options with detailed pros/cons/costs
✅ Additional: Security considerations (not required but valuable)
✅ Additional: Implementation complexity estimates

Score: 5 - Exceeds all requirements, comprehensive coverage
```

---

### Score: 4 (Good)

**Criteria**:
- All required schema fields present
- All major delegation deliverables addressed
- Metadata complete
- Content sections developed with good detail
- 1-2 minor omissions that don't significantly impact usability
- Output is usable with minimal clarification needed
- Core requirements met, some desirable elements missing

**Example** (Frontend Developer Agent):
```
Delegation: Design component architecture, state management, routing, styling

Artifact Contains:
✅ Metadata: All required fields present
✅ Component Architecture: 25 components with clear hierarchy
✅ State Management: Strategy defined (Context API + SWR)
✅ Routing: All routes with SSR/SSG/CSR decisions
⚠️ Styling: Tailwind config present but missing responsive patterns detail
⚠️ TypeScript: Props interfaces for main components only (not all)

Score: 4 - All major deliverables present, minor gaps in styling/types
```

---

### Score: 3 (Acceptable)

**Criteria**:
- Most required schema fields present (1-2 may be missing or incomplete)
- Major delegation deliverables addressed but some lack sufficient detail
- Metadata mostly complete (may be missing project_id or have generic values)
- Content sections present but underdeveloped
- 2-3 notable gaps that require follow-up or clarification
- Output requires some rework before use by downstream consumers

**Example** (Backend Developer Agent):
```
Delegation: Design API endpoints, data models, authentication, database schema

Artifact Contains:
✅ Metadata: Present but project_id is generic "project-001"
✅ API Endpoints: 8 endpoints defined with methods and paths
⚠️ Data Models: Models listed but relationships not fully defined
⚠️ Authentication: Strategy mentioned (JWT) but token management details missing
❌ Database Schema: High-level entities only, no field types or constraints
⚠️ Security: Basic mentions but no comprehensive security strategy

Score: 3 - Core deliverables present but insufficient detail for implementation
```

---

### Score: 2 (Poor)

**Criteria**:
- Multiple required schema fields missing or improperly populated (3-4 gaps)
- Several delegation deliverables missing or severely underdeveloped
- Metadata incomplete (missing 2+ required fields)
- Content sections sparse or generic
- 3-5 significant gaps that prevent downstream use
- Output requires substantial rework and re-delegation

**Example** (UX Designer Agent):
```
Delegation: Create user flows, wireframes, component hierarchy, accessibility guidelines

Artifact Contains:
⚠️ Metadata: Missing project_id and timestamp
✅ User Flows: 3 flows defined (login, create article, comment)
❌ Wireframes: Not provided, only textual descriptions
⚠️ Component Hierarchy: Basic hierarchy but missing component relationships
❌ Accessibility: Not addressed at all
❌ Coordination: No mention of integration with Frontend Developer

Score: 2 - Major deliverables missing (wireframes, accessibility)
```

---

### Score: 1 (Unacceptable)

**Criteria**:
- Majority of required schema fields missing or invalid (5+ gaps)
- Most delegation deliverables not addressed
- Metadata severely incomplete or absent
- Content sections mostly empty or placeholder text
- 6+ critical gaps making output unusable
- Output does not fulfill delegation purpose
- Requires complete re-delegation

**Example** (QA Agent):
```
Delegation: Create test strategy, identify edge cases, define validation criteria

Artifact Contains:
❌ Metadata: Only agent_role present, all other fields missing
⚠️ Test Strategy: Generic statement "We should test the application"
❌ Edge Cases: Not identified
❌ Validation Criteria: Not defined
❌ Test Types: No breakdown of unit/integration/e2e tests
❌ Coverage Targets: Not specified

Score: 1 - Does not fulfill delegation objectives, unusable output
```

---

## LLM-as-Judge Evaluation Prompt

Use this prompt template when evaluating artifacts with an LLM judge:

```
You are evaluating the COMPLETENESS of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {delegation_objective}
Schema Reference: {schema_path}

ARTIFACT CONTENT:
{artifact_content}

SCHEMA REQUIREMENTS:
{required_fields_list}

COMPLETENESS RUBRIC:
- Score 5: All required fields present, all deliverables addressed comprehensively
- Score 4: All required fields present, 1-2 minor omissions
- Score 3: Most fields present, 2-3 notable gaps requiring clarification
- Score 2: Multiple fields missing (3-4), several deliverables underdeveloped
- Score 1: Majority of fields missing (5+), most deliverables not addressed

EVALUATION INSTRUCTIONS:
1. Check all required schema fields against artifact
2. Verify all delegation deliverables are addressed
3. Assess depth and detail of each section
4. Identify any critical omissions
5. Determine if output is usable by downstream consumers
6. Count gaps: minor (lack detail) vs major (completely missing)

REQUIRED OUTPUT FORMAT:
{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "missing_required_fields": [
    "<list schema fields that are missing or incomplete>"
  ],
  "missing_deliverables": [
    "<list delegation objectives not addressed>"
  ],
  "gaps_identified": [
    "<list notable gaps that affect usability>"
  ],
  "strengths": [
    "<list what was done well>"
  ],
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

---

## Example Evaluations

### Example 1: Research Agent - Authentication (Score: 5)

**Delegation Objective**:
Research authentication solutions for Next.js SaaS application requiring JWT-based auth, RBAC, and OAuth providers (Google, GitHub). Compare 3+ alternatives. Output: Summary, 3+ sources, recommendations with pros/cons.

**Schema Requirements**:
- metadata: agent_role, schema_version, timestamp, project_id, model_used
- content: summary, sources (3+), recommendations, pros_cons

**Evaluation**:
```json
{
  "score": 5,
  "rationale": "Artifact exceeds all requirements. Metadata complete with all 5 fields. Summary comprehensive (280 words) covering JWT, RBAC, OAuth. 6 authoritative sources provided (required 3+). Recommendations include 3 alternatives (NextAuth.js, Auth0, Supabase) with detailed pros/cons, pricing, and implementation complexity. Additional security considerations provided. No gaps identified.",
  "missing_required_fields": [],
  "missing_deliverables": [],
  "gaps_identified": [],
  "strengths": [
    "All required metadata fields present",
    "Summary exceeds minimum length with comprehensive coverage",
    "Double the required number of sources (6 vs 3)",
    "Detailed pros/cons for each recommendation",
    "Additional security considerations (bonus)",
    "Implementation complexity estimates (bonus)"
  ],
  "confidence": "high"
}
```

---

### Example 2: Frontend Agent - Component Architecture (Score: 4)

**Delegation Objective**:
Design frontend architecture for blog platform: component architecture, state management strategy, routing structure, styling approach. Define TypeScript types for all components.

**Schema Requirements**:
- metadata: agent_role, schema_version, timestamp, project_id, model_used
- content: component_architecture, state_management, routing, styling

**Evaluation**:
```json
{
  "score": 4,
  "rationale": "All major deliverables present and well-developed. Metadata complete. Component architecture comprehensive with 25 components and clear hierarchy. State management strategy defined (Context API + SWR) with rationale. Routing structure complete with SSR/SSG/CSR decisions. Minor gaps: styling section missing detailed responsive patterns, TypeScript props interfaces provided for main components only (not all 25).",
  "missing_required_fields": [],
  "missing_deliverables": [],
  "gaps_identified": [
    "Responsive design patterns not detailed in styling section",
    "TypeScript props interfaces incomplete (main components only)"
  ],
  "strengths": [
    "Complete metadata",
    "Comprehensive component architecture (25 components)",
    "Clear state management strategy with rationale",
    "Detailed routing with SSR/SSG/CSR justification",
    "Performance optimization strategies included"
  ],
  "confidence": "high"
}
```

---

### Example 3: Backend Agent - API Design (Score: 3)

**Delegation Objective**:
Design backend architecture: API endpoints, data models with relationships, authentication strategy, database schema with field types and constraints, security strategy.

**Schema Requirements**:
- metadata: agent_role, schema_version, timestamp, project_id, model_used
- content: api_endpoints, data_models, authentication, database_schema, security

**Evaluation**:
```json
{
  "score": 3,
  "rationale": "Core deliverables present but several lack sufficient detail. Metadata present but project_id is generic placeholder. API endpoints defined (8 endpoints) with methods and paths. Data models listed but relationships not fully defined. Authentication strategy mentioned (JWT) but token management, refresh strategy, and session handling details missing. Database schema provides high-level entities only without field types, constraints, or indexes. Security section has basic mentions but no comprehensive strategy.",
  "missing_required_fields": [
    "project_id is generic placeholder, not actual project ID"
  ],
  "missing_deliverables": [],
  "gaps_identified": [
    "Data model relationships incomplete",
    "Authentication token management details missing",
    "Database schema lacks field types and constraints",
    "Security strategy not comprehensive",
    "No database indexes or performance considerations"
  ],
  "strengths": [
    "All major sections present",
    "API endpoints clearly defined",
    "Data models identified",
    "Basic authentication approach specified"
  ],
  "confidence": "high"
}
```

---

### Example 4: UX Designer Agent - Blog UI (Score: 2)

**Delegation Objective**:
Design UX for blog platform: user flows for key actions, wireframes for main pages, component hierarchy, accessibility guidelines (WCAG 2.1 AA), responsive considerations.

**Schema Requirements**:
- metadata: agent_role, schema_version, timestamp, project_id, model_used
- content: user_flows, wireframes, component_hierarchy, accessibility_guidelines, responsive_considerations

**Evaluation**:
```json
{
  "score": 2,
  "rationale": "Multiple critical gaps prevent downstream use. Metadata incomplete (missing project_id and timestamp). User flows provided for 3 scenarios (good). Wireframes completely missing - only textual descriptions provided instead of actual wireframe specifications. Component hierarchy is basic without component relationships or interaction patterns. Accessibility guidelines not addressed at all (critical omission given WCAG 2.1 AA requirement). No coordination points with Frontend Developer mentioned.",
  "missing_required_fields": [
    "metadata.project_id",
    "metadata.timestamp"
  ],
  "missing_deliverables": [
    "Wireframes (only text descriptions provided)",
    "Accessibility guidelines (WCAG 2.1 AA)"
  ],
  "gaps_identified": [
    "Wireframes missing entirely",
    "Accessibility not addressed (required by delegation)",
    "Component relationships incomplete",
    "No coordination with Frontend Developer",
    "Responsive considerations mentioned but not detailed"
  ],
  "strengths": [
    "User flows defined for 3 key scenarios",
    "Basic component hierarchy present"
  ],
  "confidence": "high"
}
```

---

## Common Completeness Issues by Agent Type

### Research Agent
- **Sources insufficient**: Fewer than 3 authoritative sources
- **Recommendations missing rationale**: Suggestions without pros/cons
- **Comparison incomplete**: Not comparing 3+ alternatives as requested
- **Security omitted**: Security considerations not addressed

### UX Designer Agent
- **Wireframes missing**: Text descriptions instead of wireframe specs
- **Accessibility ignored**: WCAG guidelines not provided
- **User flows incomplete**: Missing critical user journeys
- **Responsive considerations absent**: Mobile/tablet/desktop not addressed

### Frontend Developer Agent
- **TypeScript types incomplete**: Props interfaces missing for many components
- **State management vague**: Strategy mentioned but patterns not detailed
- **Routing incomplete**: Some routes missing SSR/SSG/CSR decisions
- **Performance optimization absent**: No bundle optimization or lazy loading strategy

### Backend Developer Agent
- **Database schema shallow**: Entities listed without field types/constraints
- **Authentication incomplete**: Strategy mentioned but token management missing
- **API contracts incomplete**: Endpoints listed without full request/response schemas
- **Error handling missing**: No comprehensive error handling strategy

### QA Agent
- **Edge cases insufficient**: Generic cases, not project-specific
- **Test types not broken down**: No unit/integration/e2e distinction
- **Coverage targets missing**: No specific coverage percentage goals
- **Test data strategy absent**: No approach for test data management

---

## Validation Checklist

When evaluating completeness, verify:

**Schema Compliance**:
- [ ] All required metadata fields present (agent_role, schema_version, timestamp, project_id, model_used)
- [ ] Metadata values are specific (not placeholders or generic values)
- [ ] All required content sections present per schema
- [ ] Content sections have substantive content (not placeholders)
- [ ] Schema structure followed correctly (nested objects, arrays)

**Delegation Compliance**:
- [ ] Every deliverable from delegation objective addressed
- [ ] Delegation scope boundaries respected
- [ ] Tool budget not significantly exceeded
- [ ] Output format matches delegation specification
- [ ] Coordination points with other agents identified

**Output Usability**:
- [ ] Sufficient detail for downstream consumers to act
- [ ] No critical information gaps requiring re-delegation
- [ ] Clear relationships between components/elements
- [ ] Rationale provided for key decisions
- [ ] Examples or illustrations included where helpful

---

## Improvement Recommendations by Score

### Score 1-2: Major Completeness Issues
**Actions**:
1. Reject artifact, request re-generation with explicit gaps listed
2. Provide missing requirements checklist to agent
3. Consider if delegation was unclear or scope too broad
4. If repeated issues, consider upgrading agent model
5. Add missing fields to delegation template for clarity

**Example Remediation**:
"UX Designer Agent artifact missing wireframes and accessibility guidelines. Please regenerate with:
- Wireframe specifications for all 5 main pages (not text descriptions)
- WCAG 2.1 AA compliance guidelines for forms, navigation, content
- Component interaction patterns
- Complete metadata with actual project_id and timestamp"

---

### Score 3: Acceptable but Needs Enhancement
**Actions**:
1. Accept artifact but flag specific gaps for manual completion
2. Consider targeted follow-up delegation for missing details
3. Document gaps in orchestrator synthesis for team awareness
4. Use as learning signal to refine delegation templates
5. May be acceptable depending on project phase (early planning vs. implementation-ready)

**Example Remediation**:
"Backend Developer artifact accepted with noted gaps:
- Database schema needs field types and constraints (implementation team will define)
- Authentication token management details to be specified during implementation
- Consider follow-up delegation for comprehensive security strategy"

---

### Score 4-5: High Completeness
**Actions**:
1. Accept artifact as-is
2. Use as quality benchmark for future evaluations
3. Document successful delegation pattern for reuse
4. Note any bonus content provided (may inform future delegation templates)
5. Proceed to next orchestration phase

---

## Relationship to Other Dimensions

Completeness interacts with other evaluation dimensions:

**Completeness + Accuracy**:
- Artifact can be complete but inaccurate (all fields present but wrong)
- Ideal: Complete AND accurate (both high scores)
- Watch for: Filled fields with hallucinated content

**Completeness + Tool Efficiency**:
- May trade off: Comprehensive coverage vs. tool budget
- Agent that exceeds budget for completeness may still be valuable
- Efficient agent that omits key sections is not truly efficient

**Completeness + Source Quality**:
- Complete artifact should cite high-quality sources
- Missing sources reduces both completeness and source quality scores
- Complete artifact with low-quality sources: different failure mode

**Scoring Philosophy**:
Evaluate each dimension independently, then consider interactions during overall quality assessment.

---

## Edge Cases

### Case 1: Artifact Exceeds Requirements
**Scenario**: Agent provides more than requested (e.g., 10 sources when 3 required)

**Evaluation**: Score 5 if excess content is valuable and on-topic. Do not penalize for over-delivery unless it indicates scope creep or misunderstanding.

**Example**: Research Agent provides security deep-dive when not explicitly requested but highly relevant → Score: 5

---

### Case 2: Required Field Present but Generic
**Scenario**: project_id is "project-001" (placeholder) instead of actual project ID

**Evaluation**: Score 3-4 (minor gap). Field is present but not properly populated. Reduces usability slightly.

**Example**: Metadata has placeholder values → Score: 4 (not 5)

---

### Case 3: Delegation Ambiguous
**Scenario**: Delegation says "design API" without specifying if this means endpoints, contracts, or full architecture

**Evaluation**: Give agent benefit of doubt if reasonable interpretation. Note delegation clarity issue in evaluation metadata.

**Example**: Agent provides endpoints only (one valid interpretation) → Score: 4-5, note delegation could be clearer

---

### Case 4: Optional Fields Missing
**Scenario**: Schema has optional fields (examples, metadata.notes) that are not present

**Evaluation**: Do not penalize for missing optional fields unless delegation specifically requested them.

**Example**: research_approach (optional) not provided → No penalty, still Score: 5 possible

---

## Automation Considerations

For automated completeness evaluation:

**Automatable Checks**:
- ✅ Required schema fields present (JSON Schema validation)
- ✅ Field types correct (string, number, array, object)
- ✅ Minimum array lengths (sources >= 3)
- ✅ Minimum string lengths (summary >= 100 words)
- ✅ Metadata completeness

**Requires LLM Judge**:
- ❌ Deliverable addressed sufficiently (semantic understanding)
- ❌ Content depth appropriate (quality assessment)
- ❌ Gaps that affect downstream usability (impact evaluation)
- ❌ Rationale provided for decisions (reasoning assessment)

**Hybrid Approach**:
1. Run automated schema validation first (fail fast for structural issues)
2. If schema valid, use LLM judge for semantic completeness
3. Combine scores: automated (structure) + LLM (content depth)

---

**Rubric Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
