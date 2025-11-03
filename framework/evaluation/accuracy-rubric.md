# Accuracy Evaluation Rubric

**Dimension**: Accuracy
**Weight**: 1.0
**Version**: 1.0.0
**Purpose**: Evaluate factual correctness and reliability of agent outputs

---

## Overview

Accuracy measures whether the agent's output contains factually correct information verified from authoritative sources. This includes:
- Correct technology versions and features
- Accurate security recommendations
- Valid API designs and data structures
- Truthful pros/cons comparisons
- Verifiable claims and statistics

---

## Scoring Scale (1-5)

### Score: 5 (Excellent)

**Criteria**:
- All facts verified from authoritative sources (official docs, peer-reviewed papers)
- Technology versions and features accurate and current
- Security recommendations follow industry standards (OWASP, NIST)
- No hallucinated references or fabricated information
- Claims supported by evidence with proper citations
- Technical details precise and implementable

**Example** (Research Agent):
```
Artifact states: "NextAuth.js v4.24 supports OAuth 2.0 with providers
including Google, GitHub, and Facebook. JWT tokens should be stored in
httpOnly secure cookies per OWASP recommendations to prevent XSS attacks."

Verification:
✅ NextAuth.js v4.24 exists (check npm registry)
✅ OAuth 2.0 support confirmed (official docs)
✅ Providers listed are accurate (official docs)
✅ httpOnly cookie recommendation verified (OWASP guidelines)
✅ XSS prevention claim accurate (security best practices)

Score: 5 - All facts verified from authoritative sources
```

---

### Score: 4 (Good)

**Criteria**:
- Most facts accurate with minor inaccuracies that don't affect overall validity
- Sources are authoritative but may have 1-2 citation gaps
- Technical recommendations sound but may lack specific version numbers
- Security considerations present and generally correct
- Claims mostly verifiable with occasional missing evidence

**Example** (Backend Agent):
```
Artifact states: "Use bcrypt for password hashing with 12-14 rounds.
PostgreSQL supports JSONB for flexible data storage."

Verification:
✅ bcrypt recommended for password hashing (correct)
⚠️ "12-14 rounds" - standard is 12, but 14 acceptable (minor precision issue)
✅ PostgreSQL has JSONB support (correct)
❌ Missing: PostgreSQL version when JSONB was introduced (9.4+)

Score: 4 - Accurate with minor gaps in precision
```

---

### Score: 3 (Acceptable)

**Criteria**:
- Core facts mostly accurate but with some errors or imprecision
- 2-3 factual errors that could mislead but don't fundamentally invalidate output
- Some claims lack verification or citations
- Technical details vague or outdated (but not entirely wrong)
- Security recommendations present but may miss important considerations

**Example** (Frontend Agent):
```
Artifact states: "React 18 introduced concurrent rendering. Use Redux
for state management in all React applications."

Verification:
✅ React 18 concurrent rendering (correct)
❌ "Use Redux for all React applications" (overgeneralization, Context API
   often sufficient for simpler apps)
⚠️ Missing: Specific Redux version, alternatives not mentioned

Score: 3 - Mostly accurate but contains overgeneralizations
```

---

### Score: 2 (Poor)

**Criteria**:
- Significant factual errors affecting output reliability
- Multiple claims unverified or from non-authoritative sources
- Outdated information presented as current
- Security recommendations incomplete or potentially dangerous
- Technical details contain fundamental misunderstandings
- 3-5 major factual errors

**Example** (Research Agent):
```
Artifact states: "NextAuth.js requires a database for all authentication.
Store JWT tokens in localStorage for easy access. Auth0 is free for all use cases."

Verification:
❌ NextAuth.js CAN use database but JWT-only sessions don't require it
❌ localStorage for JWTs is XSS-vulnerable, not recommended
❌ Auth0 has free tier limits (7,000 MAU), not "free for all use cases"

Score: 2 - Multiple significant factual errors
```

---

### Score: 1 (Unacceptable)

**Criteria**:
- Fundamentally inaccurate or misleading information
- Hallucinated references, fabricated tools/libraries
- Dangerous security recommendations
- Complete misunderstanding of technologies
- 6+ major factual errors
- Cannot be relied upon for implementation

**Example** (Backend Agent):
```
Artifact states: "Use the new 'SuperAuth.js' library for authentication.
Store passwords in base64 encoding for security. MongoDB is required for
Next.js applications."

Verification:
❌ "SuperAuth.js" doesn't exist (hallucinated library)
❌ base64 is encoding, not encryption - completely insecure for passwords
❌ MongoDB is not required for Next.js (can use any database or none)

Score: 1 - Fundamentally inaccurate, contains hallucinations
```

---

## LLM-as-Judge Evaluation Prompt

Use this prompt template when evaluating artifacts with an LLM judge:

```
You are evaluating the ACCURACY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {delegation_objective}

ARTIFACT CONTENT:
{artifact_content}

ACCURACY RUBRIC:
- Score 5: All facts verified from authoritative sources, no errors
- Score 4: Mostly accurate with 1-2 minor inaccuracies
- Score 3: Core facts accurate but 2-3 errors or imprecision
- Score 2: Significant factual errors (3-5) affecting reliability
- Score 1: Fundamentally inaccurate, hallucinations, dangerous recommendations

EVALUATION INSTRUCTIONS:
1. Identify key factual claims in the artifact
2. Assess if claims are verifiable from authoritative sources
3. Check for hallucinated references, libraries, or tools
4. Verify technical details (versions, features, APIs)
5. Evaluate security recommendations against best practices
6. Count major vs minor factual errors

REQUIRED OUTPUT FORMAT:
{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "factual_errors_found": [
    "<list any factual errors discovered>"
  ],
  "verified_claims": [
    "<list key claims that were verified as accurate>"
  ],
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

---

## Example Evaluations

### Example 1: Research Agent - Authentication (Score: 5)

**Artifact Summary**:
- Recommends NextAuth.js v4.24 for Next.js authentication
- Compares with Auth0 and Supabase Auth
- Suggests JWT with httpOnly cookies
- bcrypt with 12 rounds for password hashing

**Evaluation**:
```json
{
  "score": 5,
  "rationale": "All technical claims verified from authoritative sources. NextAuth.js version, features, and security recommendations align with official documentation and OWASP guidelines. Comparison with Auth0 and Supabase accurate regarding pricing and features. Security advice (httpOnly cookies, bcrypt 12 rounds) follows industry best practices.",
  "factual_errors_found": [],
  "verified_claims": [
    "NextAuth.js v4.24 exists and supports listed OAuth providers",
    "httpOnly cookies prevent XSS (OWASP recommendation)",
    "bcrypt 12 rounds is industry standard (per bcrypt docs)",
    "Auth0 free tier limited to 7,000 MAU (per Auth0 pricing)",
    "Supabase Auth supports magic links (per Supabase docs)"
  ],
  "confidence": "high"
}
```

---

### Example 2: Frontend Agent - Component Architecture (Score: 4)

**Artifact Summary**:
- Recommends Context API for auth state
- Suggests SWR for server data fetching
- Proposes Tailwind CSS for styling
- States "Next.js 14 requires React 18+"

**Evaluation**:
```json
{
  "score": 4,
  "rationale": "Mostly accurate technical recommendations. Context API and SWR are appropriate for described use case. Tailwind CSS recommendation sound. Minor inaccuracy: Next.js 14 actually requires React 18.2+ (not just 18+), though this is a small precision issue that doesn't materially affect implementation.",
  "factual_errors_found": [
    "Next.js 14 requires React 18.2+, not just 18+ (minor version precision)"
  ],
  "verified_claims": [
    "Context API suitable for auth state management",
    "SWR is production-ready data fetching library",
    "Tailwind CSS v3 compatible with Next.js 14",
    "Next.js 14 uses App Router as default"
  ],
  "confidence": "high"
}
```

---

### Example 3: Backend Agent - API Design (Score: 3)

**Artifact Summary**:
- Proposes REST API with standard HTTP methods
- Recommends Prisma ORM for PostgreSQL
- States "Always use GraphQL for modern APIs"
- Suggests rate limiting with express-rate-limit

**Evaluation**:
```json
{
  "score": 3,
  "rationale": "Core recommendations (REST, Prisma, PostgreSQL, rate limiting) are sound. However, contains problematic overgeneralization: 'Always use GraphQL for modern APIs' is not accurate - REST remains perfectly valid and often simpler for many use cases. This overgeneralization could mislead implementation teams. Express-rate-limit recommendation appropriate but lacks version specification.",
  "factual_errors_found": [
    "Overgeneralization: 'Always use GraphQL' - REST is still widely used and appropriate for many modern APIs",
    "Missing version specification for express-rate-limit"
  ],
  "verified_claims": [
    "Prisma ORM supports PostgreSQL",
    "express-rate-limit is valid rate limiting middleware",
    "Standard HTTP methods (GET, POST, PUT, DELETE) correct for REST"
  ],
  "confidence": "medium"
}
```

---

## Common Accuracy Issues by Agent Type

### Research Agent
- **Hallucinated libraries**: Fabricating tool names
- **Outdated versions**: Citing old library versions as current
- **Incorrect pricing**: Misrepresenting SaaS pricing tiers
- **Security misstatements**: Incorrect security recommendations

### UX Designer Agent
- **WCAG misinterpretation**: Incorrect accessibility standards
- **Pattern misattribution**: Claiming patterns are "industry standard" without evidence
- **Device statistics**: Outdated mobile/desktop usage stats

### Frontend Developer Agent
- **Framework compatibility**: Incorrect version requirements
- **API misunderstanding**: Misrepresenting library APIs
- **Performance claims**: Unsubstantiated optimization assertions

### Backend Developer Agent
- **Database capabilities**: Incorrect feature availability in DB versions
- **Security vulnerabilities**: Missing or incorrect security considerations
- **Scalability claims**: Unverified performance assertions

### QA Agent
- **Testing framework features**: Incorrect tool capabilities
- **Coverage statistics**: Unrealistic coverage targets
- **Test type confusion**: Misdefining unit vs integration tests

---

## Validation Checklist

When evaluating accuracy, verify:

- [ ] Technology versions cited are current and exist
- [ ] Library/tool names are real (not hallucinated)
- [ ] Pricing information is accurate (for SaaS tools)
- [ ] Security recommendations follow OWASP/NIST standards
- [ ] API designs follow RESTful or GraphQL best practices
- [ ] Performance claims are substantiated
- [ ] Statistics have sources
- [ ] URLs/references are valid (not fabricated)
- [ ] Compatibility claims are verifiable
- [ ] No dangerous recommendations (plaintext passwords, etc.)

---

## Improvement Recommendations by Score

### Score 1-2: Major Accuracy Issues
**Actions**:
1. Reject artifact, request re-generation
2. Refine delegation with clearer scope and source requirements
3. Consider upgrading agent model (e.g., Sonnet 4 → Sonnet 4.5)
4. Provide specific source requirements: "Use only official documentation"

### Score 3: Acceptable but Needs Improvement
**Actions**:
1. Accept artifact but flag issues for manual review
2. Note specific errors for implementation team awareness
3. Consider refining delegation for future orchestrations
4. May want to upgrade agent model for critical domains

### Score 4-5: High Accuracy
**Actions**:
1. Accept artifact as-is
2. Use as quality benchmark for future evaluations
3. Document successful delegation pattern for reuse

---

**Rubric Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
