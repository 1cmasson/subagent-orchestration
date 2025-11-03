# Source Quality Evaluation Rubric

**Dimension**: Source Quality
**Weight**: 0.9
**Version**: 1.0.0
**Purpose**: Evaluate authority, credibility, and appropriateness of sources cited in agent artifacts

---

## Overview

Source Quality measures whether the agent cites authoritative, credible, current, and appropriate sources to support their recommendations and findings. This includes:
- Official documentation and primary sources
- Authoritative secondary sources (MDN, OWASP, peer-reviewed articles)
- Current information (not outdated)
- Appropriate source types for claims (e.g., GitHub repos for library existence, official docs for features)
- Proper attribution and citations

Source quality is weighted at 0.9 (vs 1.0 for accuracy/completeness) because:
- Accurate information from lower-tier sources is still valuable
- Some domains lack perfect authoritative sources
- Implementation teams can verify recommendations independently

---

## Scoring Scale (1-5)

### Score: 5 (Excellent)

**Criteria**:
- All sources are authoritative and primary where possible
- Official documentation for technology claims
- Peer-reviewed or industry-standard sources for best practices (OWASP, NIST, W3C)
- Current sources (within 2 years for fast-moving technologies)
- Appropriate source types matched to claim types
- Proper citations with URLs or clear references
- Source diversity (not all from single source)
- 3+ high-quality sources for research artifacts

**Example** (Research Agent - Authentication):
```
Sources Used:

1. NextAuth.js Official Documentation (v4.24)
   - URL: https://next-auth.js.org/getting-started/introduction
   - Type: Primary source (official docs)
   - Date: 2024
   - Used for: Features, OAuth providers, JWT configuration
   - Quality: ✅ Authoritative, current, primary

2. OWASP Authentication Cheat Sheet
   - URL: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
   - Type: Industry standard security resource
   - Date: 2024
   - Used for: Security best practices, httpOnly cookies, password hashing
   - Quality: ✅ Authoritative, current, industry standard

3. Auth0 vs Supabase Comparison (Auth0 Blog)
   - URL: https://auth0.com/blog/auth0-vs-supabase-comparison
   - Type: Vendor documentation (biased but factual)
   - Date: 2024
   - Used for: Feature comparison, pricing
   - Quality: ✅ Primary source for Auth0 features, appropriate for comparison

4. Auth0 Pricing Page
   - URL: https://auth0.com/pricing
   - Type: Primary source (official pricing)
   - Date: Current (checked 2025-01-01)
   - Used for: Pricing tiers, MAU limits
   - Quality: ✅ Primary, current, definitive for pricing

5. Supabase Authentication Documentation
   - URL: https://supabase.com/docs/guides/auth
   - Type: Primary source (official docs)
   - Date: 2024
   - Used for: Supabase Auth features, magic links, RLS
   - Quality: ✅ Authoritative, current, primary

6. bcrypt NPM Package Documentation
   - URL: https://www.npmjs.com/package/bcrypt
   - Type: Primary source (package docs)
   - Date: Current (verified package exists and is maintained)
   - Used for: Recommended salt rounds (10-12)
   - Quality: ✅ Primary source for library usage

Score: 5 - All sources authoritative, primary where possible, current, diverse
```

---

### Score: 4 (Good)

**Criteria**:
- Most sources authoritative with 1-2 less authoritative but still credible
- Mix of primary and high-quality secondary sources
- Mostly current (within 2 years) with 1-2 older but still relevant
- Generally appropriate source types
- Citations present, may lack some URLs or specificity
- 3+ sources with good diversity
- Minor issues don't materially affect credibility

**Example** (Frontend Developer Agent):
```
Sources Used:

1. Next.js Official Documentation (v14)
   - URL: https://nextjs.org/docs
   - Type: Primary source
   - Quality: ✅ Authoritative, current

2. React 18 Documentation
   - URL: https://react.dev
   - Type: Primary source
   - Quality: ✅ Authoritative, current

3. "State Management in React 2024" (Medium Article)
   - URL: Medium post by experienced dev (5k followers)
   - Type: Secondary source (blog post)
   - Date: 2024
   - Used for: Context API vs Zustand comparison
   - Quality: ⚠️ Credible but not authoritative, opinions presented well

4. SWR Documentation
   - URL: https://swr.vercel.app
   - Type: Primary source
   - Quality: ✅ Authoritative (Vercel-maintained)

5. Tailwind CSS v3 Documentation
   - URL: https://tailwindcss.com/docs
   - Type: Primary source
   - Quality: ✅ Authoritative, current

6. shadcn/ui GitHub Repository
   - URL: https://github.com/shadcn-ui/ui
   - Type: Primary source (code repository)
   - Date: Active (2024 commits)
   - Quality: ✅ Appropriate for component library existence and usage

Analysis:
✅ 5/6 sources authoritative primary sources
⚠️ 1 Medium article (credible but not authoritative)
✅ Current sources
✅ Good diversity
✅ Appropriate source types

Score: 4 - Mostly authoritative sources, one credible blog post reduces from 5
```

---

### Score: 3 (Acceptable)

**Criteria**:
- Mix of authoritative and less credible sources (2-3 questionable)
- Some secondary or tertiary sources where primary available
- Some outdated sources (2-3 years old for fast-moving tech)
- Source types sometimes mismatched to claims
- Citations incomplete (missing URLs or vague references)
- May have only 2 sources or heavy reliance on single source
- Issues don't invalidate findings but reduce confidence

**Example** (Backend Developer Agent):
```
Sources Used:

1. "Building REST APIs with Node.js" (Stack Overflow Answer, 2021)
   - Type: Community Q&A
   - Date: 3 years old
   - Used for: API design patterns
   - Quality: ⚠️ Credible but dated, not authoritative

2. Express.js Documentation
   - URL: https://expressjs.com
   - Type: Primary source
   - Quality: ✅ Authoritative

3. "Prisma vs TypeORM" (Dev.to Article, 2023)
   - Type: Blog post
   - Date: 2 years old (acceptable)
   - Used for: ORM comparison
   - Quality: ⚠️ Credible but not authoritative

4. JWT.io Introduction
   - URL: https://jwt.io/introduction
   - Type: Industry resource (Auth0-maintained)
   - Quality: ✅ Authoritative for JWT basics

5. "Node.js Security Best Practices" (Blog, no author credentials)
   - Type: Blog post, unclear authority
   - Date: 2023
   - Used for: Security recommendations
   - Quality: ⚠️ Questionable authority for security advice (should use OWASP)

Analysis:
⚠️ 2/5 sources authoritative
⚠️ 3/5 sources from blogs/community (Stack Overflow, Dev.to, unknown blog)
⚠️ Security advice from non-authoritative source (should use OWASP)
⚠️ Heavy reliance on secondary sources where primary available
✅ No completely unreliable sources

Score: 3 - Acceptable but too many non-authoritative sources, especially for security
```

---

### Score: 2 (Poor)

**Criteria**:
- Mostly non-authoritative sources (blogs, forums, unknown sites)
- Tertiary sources or hearsay ("I read somewhere...")
- Outdated sources (3-5+ years for fast-moving tech)
- Source types inappropriate for claims (using blog for feature existence)
- Citations vague or missing ("according to a study")
- Fewer than 3 sources or single-source reliance
- Some potentially unreliable sources
- Significant credibility concerns

**Example** (UX Designer Agent):
```
Sources Used:

1. "Top 10 UX Trends 2020" (Unknown blog)
   - Date: 5 years old
   - Used for: Modern UX patterns
   - Quality: ❌ Outdated, non-authoritative, inappropriate for "modern" claims

2. Pinterest (UX inspiration boards)
   - Type: Image aggregator
   - Used for: Wireframe patterns
   - Quality: ❌ Not authoritative, no context or best practices

3. "Accessibility Guide" (Personal blog, 2022)
   - Type: Blog post
   - Date: 3 years old
   - Used for: WCAG 2.1 AA compliance
   - Quality: ❌ Should use W3C official WCAG guidelines, not blog interpretation

4. Reddit r/webdev Discussion (2023)
   - Type: Community forum
   - Used for: Responsive breakpoints
   - Quality: ❌ Community opinions, not authoritative

Analysis:
❌ 0/4 authoritative sources
❌ Outdated UX trends (2020) for 2025 project
❌ Accessibility from blog instead of W3C WCAG docs
❌ Pinterest and Reddit not appropriate for design recommendations
⚠️ Only 4 sources, all questionable

Score: 2 - Poor source quality, non-authoritative, some outdated
```

---

### Score: 1 (Unacceptable)

**Criteria**:
- No authoritative sources or citations provided
- Sources fabricated or hallucinated
- Extremely outdated sources (5-10+ years)
- Completely inappropriate source types
- Vague attributions ("experts say") with no sources
- Sources contradict agent claims (citation doesn't support statement)
- Unreliable sources (unknown sites, abandoned projects)
- Fewer than 2 sources or no sources at all

**Example** (Research Agent - Hallucinated Sources):
```
Sources Used:

1. "SuperAuth.js Documentation" (v3.5)
   - URL: https://superauth.js.org (404 - does not exist)
   - Quality: ❌ HALLUCINATED - library does not exist

2. "React Best Practices 2015" (Blog)
   - Date: 10 years old
   - Used for: React 18 patterns
   - Quality: ❌ Extremely outdated, inappropriate for current React version

3. "A study showed..." (no citation)
   - Quality: ❌ Vague attribution, no verifiable source

4. Auth0 Documentation
   - Used to claim: "Auth0 is free for unlimited users"
   - Actual Auth0 pricing: Free tier limited to 7,000 MAU
   - Quality: ❌ Source cited but claim contradicts source

Analysis:
❌ 1/4 sources hallucinated (SuperAuth.js doesn't exist)
❌ 1/4 sources extremely outdated (10 years)
❌ 1/4 sources vague with no citation
❌ 1/4 sources cited incorrectly (claim contradicts source)
❌ No authoritative sources for core claims

Score: 1 - Unacceptable: hallucinated sources, outdated, vague attributions
```

---

## LLM-as-Judge Evaluation Prompt

Use this prompt template when evaluating artifacts with an LLM judge:

```
You are evaluating the SOURCE QUALITY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {delegation_objective}

ARTIFACT SOURCES:
{sources_list}

SOURCE QUALITY RUBRIC:
- Score 5: All authoritative primary sources, current, properly cited
- Score 4: Mostly authoritative (1-2 credible but not authoritative)
- Score 3: Mix of authoritative and non-authoritative (2-3 questionable)
- Score 2: Mostly non-authoritative, some outdated or inappropriate
- Score 1: No authoritative sources, hallucinated, extremely outdated, or no sources

EVALUATION INSTRUCTIONS:
1. Classify each source by authority level:
   - Primary authoritative: Official docs, W3C, OWASP, NIST, peer-reviewed
   - Secondary authoritative: MDN, reputable tech blogs (Vercel, Netlify)
   - Credible but not authoritative: Experienced dev blogs, Stack Overflow top answers
   - Questionable: Unknown blogs, forums, outdated sources
   - Unreliable: Hallucinated, contradictory, extremely outdated

2. Check source currency:
   - Current: Within 1 year
   - Recent: 1-2 years (acceptable for most tech)
   - Dated: 2-3 years (acceptable for stable tech, concerning for fast-moving)
   - Outdated: 3-5 years
   - Extremely outdated: 5+ years

3. Verify source appropriateness:
   - Library features → official docs (not blog)
   - Security → OWASP, NIST (not personal blog)
   - Standards → W3C, IETF (not community)
   - Pricing → official pricing page (not third-party)

4. Assess citation quality:
   - URLs provided and valid
   - Specific page/section references
   - Dates/versions specified
   - Proper attribution

5. Check for red flags:
   - Hallucinated sources (URLs 404, libraries don't exist)
   - Source cited but claim contradicts source
   - Vague attributions ("experts say" with no source)

REQUIRED OUTPUT FORMAT:
{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "source_breakdown": {
    "total_sources": <number>,
    "authoritative_primary": <number>,
    "authoritative_secondary": <number>,
    "credible_nonauthoritative": <number>,
    "questionable": <number>,
    "unreliable": <number>
  },
  "currency_issues": [
    "<list outdated sources>"
  ],
  "appropriateness_issues": [
    "<list sources inappropriate for their claims>"
  ],
  "red_flags": [
    "<list hallucinations, contradictions, vague attributions>"
  ],
  "strengths": [
    "<list high-quality sources>"
  ],
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

---

## Source Authority Classification

### Tier 1: Primary Authoritative Sources

**Definition**: Official, definitive, maintained by technology creators or standards bodies

**Examples**:
- Official documentation (React.dev, Next.js, Express.js, Prisma)
- Standards organizations (W3C, IETF, WHATWG)
- Security authorities (OWASP, NIST, CIS)
- Package registries (NPM, GitHub for library existence)
- Official pricing pages (Auth0.com/pricing, Supabase pricing)
- Peer-reviewed academic papers (for research claims)

**Use Cases**: Feature verification, API references, security best practices, standards compliance

**Score Impact**: Essential for Score 5, majority required for Score 4

---

### Tier 2: Secondary Authoritative Sources

**Definition**: Highly reputable but not official/primary

**Examples**:
- MDN Web Docs (Mozilla-maintained web reference)
- Major tech company blogs (Vercel, Netlify, Auth0, AWS blog)
- Established developer resources (freeCodeCamp, CSS-Tricks, Smashing Magazine)
- Well-maintained GitHub repos with active maintainers
- Stack Overflow documentation sections (not Q&A)
- Industry conference talks from known experts

**Use Cases**: Implementation patterns, comparisons, tutorials, interpretations

**Score Impact**: Acceptable for Score 4-5 alongside primary sources, concern if dominant for Score 3

---

### Tier 3: Credible but Non-Authoritative

**Definition**: Community sources from experienced contributors

**Examples**:
- Personal blogs from established developers (with credentials)
- Stack Overflow top answers (with high votes and credible authors)
- Dev.to articles from experienced authors
- Medium publications focused on tech
- YouTube tutorials from recognized developers
- Open-source project wikis

**Use Cases**: Tutorials, opinion pieces, comparisons, problem-solving

**Score Impact**: Acceptable in moderation for Score 3-4, problematic if majority for Score 2-3

---

### Tier 4: Questionable Sources

**Definition**: Sources with unclear authority or concerning age

**Examples**:
- Unknown blogs with no author credentials
- Outdated sources (3-5 years for fast-moving tech)
- Reddit/forum discussions (opinions, not authoritative)
- Pinterest/image aggregators (no context)
- Wikipedia (useful for overview but not authoritative for implementation)
- Abandoned GitHub projects
- Third-party "comparison" sites with affiliate links

**Use Cases**: Initial exploration only, should be verified with better sources

**Score Impact**: Multiple questionable sources → Score 2-3, majority → Score 1-2

---

### Tier 5: Unreliable Sources

**Definition**: Sources that should not be used

**Examples**:
- Hallucinated sources (URLs 404, libraries don't exist)
- Extremely outdated (5-10+ years)
- Known misinformation sites
- Sources that contradict their cited claims
- Vague attributions with no actual source ("a study showed...")
- AI-generated content without verification
- Random forum users with no credibility

**Use Cases**: None - reject and request better sources

**Score Impact**: Any unreliable source → Score 1 (unacceptable)

---

## Source Currency Guidelines

### Current (0-1 years)
**Status**: Ideal for all fast-moving technologies
**Technologies**: Frameworks (React, Next.js, Vue), Cloud platforms (AWS, Vercel), Security practices
**Score Impact**: Expected for Score 5

### Recent (1-2 years)
**Status**: Acceptable for most technologies
**Technologies**: Most web tech, programming languages, databases
**Score Impact**: Acceptable for Score 4-5 with current sources mixed in

### Dated (2-3 years)
**Status**: Acceptable for stable technologies, concerning for fast-moving
**Technologies**: Stable tech (SQL fundamentals, HTTP protocol), concerning for React/Next.js
**Score Impact**: Acceptable if stable tech, reduces to Score 3 if fast-moving tech

### Outdated (3-5 years)
**Status**: Generally problematic, acceptable only for foundational concepts
**Technologies**: Only acceptable for unchanging fundamentals (REST principles, HTTP basics)
**Score Impact**: Score 2-3 unless used only for foundational concepts

### Extremely Outdated (5+ years)
**Status**: Unacceptable for implementation guidance
**Technologies**: None - even foundational concepts should use current explanations
**Score Impact**: Score 1-2

---

## Source Appropriateness Matrix

| Claim Type | Appropriate Sources | Inappropriate Sources |
|------------|--------------------|-----------------------|
| **Library exists and version** | NPM registry, GitHub repo, official docs | Blog posts, Stack Overflow |
| **Library features** | Official documentation | Third-party tutorials, outdated blog |
| **Security best practices** | OWASP, NIST, official security guides | Personal blogs, Reddit |
| **Performance claims** | Official benchmarks, peer-reviewed studies | Anecdotal blog posts |
| **Pricing information** | Official pricing pages (current) | Third-party comparison sites |
| **Standards compliance** | W3C, IETF, WHATWG | Personal interpretations |
| **Browser support** | MDN, Can I Use, official docs | Personal testing claims |
| **Implementation patterns** | Official docs, reputable dev blogs | Unknown sources |
| **Framework comparisons** | Official docs + reputable analysis | Biased vendor comparisons only |
| **Accessibility guidelines** | W3C WCAG, official guides | Personal blog interpretations |

---

## Example Evaluations

### Example 1: Research Agent - Authentication (Score: 5)

**Sources**:
1. NextAuth.js Official Documentation (v4.24) - Primary
2. OWASP Authentication Cheat Sheet - Security standard
3. Auth0 Pricing Page - Primary for pricing
4. Supabase Documentation - Primary
5. bcrypt NPM Documentation - Primary
6. Auth0 vs Supabase comparison (Auth0 blog) - Secondary authoritative

**Evaluation**:
```json
{
  "score": 5,
  "rationale": "All sources are authoritative primary or secondary sources. Official documentation used for feature claims (NextAuth.js, Supabase, bcrypt). OWASP used for security best practices (appropriate authority). Pricing from official pages (definitive). One vendor comparison blog (Auth0) acceptable as secondary. All sources current (2024). Proper URLs provided. Diverse sources (6 different authorities). No red flags.",
  "source_breakdown": {
    "total_sources": 6,
    "authoritative_primary": 5,
    "authoritative_secondary": 1,
    "credible_nonauthoritative": 0,
    "questionable": 0,
    "unreliable": 0
  },
  "currency_issues": [],
  "appropriateness_issues": [],
  "red_flags": [],
  "strengths": [
    "Official docs for all library features",
    "OWASP for security (appropriate authority)",
    "Pricing from primary sources",
    "All sources current (2024)",
    "Good diversity (6 sources)",
    "Proper citations with URLs"
  ],
  "confidence": "high"
}
```

---

### Example 2: UX Designer Agent - Blog UI (Score: 3)

**Sources**:
1. "Top 10 UX Trends 2022" (Unknown blog) - Dated
2. "WCAG 2.1 Guidelines" (Personal blog interpretation, 2023) - Inappropriate
3. Dribbble (Design inspiration) - Non-authoritative
4. Nielsen Norman Group article (2024) - Authoritative

**Evaluation**:
```json
{
  "score": 3,
  "rationale": "Mixed source quality. Nielsen Norman Group is authoritative (1/4). UX trends from 2022 blog is dated and non-authoritative. WCAG guidelines sourced from personal blog instead of W3C official docs (inappropriate for standards). Dribbble is inspiration only, not authoritative for UX patterns. Should use W3C WCAG docs, more recent UX research, official design system documentation.",
  "source_breakdown": {
    "total_sources": 4,
    "authoritative_primary": 0,
    "authoritative_secondary": 1,
    "credible_nonauthoritative": 1,
    "questionable": 2,
    "unreliable": 0
  },
  "currency_issues": [
    "'Top 10 UX Trends 2022' is 3 years old for fast-evolving UX field"
  ],
  "appropriateness_issues": [
    "WCAG compliance should cite W3C official guidelines, not blog interpretation",
    "Dribbble is inspiration, not authoritative for UX pattern recommendations"
  ],
  "red_flags": [],
  "strengths": [
    "Nielsen Norman Group is appropriate authority for UX research"
  ],
  "confidence": "high"
}
```

---

## Common Source Quality Issues by Agent Type

### Research Agent
- **Hallucinated libraries**: Citing non-existent packages or tools
- **Outdated library versions**: Recommending old versions as current
- **Non-authoritative comparisons**: Using biased or non-expert comparisons
- **Security from blogs**: Security advice from personal blogs instead of OWASP/NIST

### UX Designer Agent
- **Accessibility from blogs**: WCAG interpretations instead of W3C official
- **Outdated UX trends**: Using 3-5 year old "trends" for current projects
- **Design inspiration as authority**: Treating Dribbble/Pinterest as authoritative sources
- **No user research citations**: UX claims without research backing

### Frontend Developer Agent
- **Stack Overflow overreliance**: Using Q&A as primary source instead of docs
- **Outdated framework guides**: React 16 patterns for React 18 projects
- **Personal preference as fact**: Blog opinions presented as best practices
- **No official docs**: Not checking primary documentation

### Backend Developer Agent
- **Generic API advice**: REST from blogs instead of architectural standards
- **Database features unverified**: Claiming DB capabilities without checking version docs
- **Security anti-patterns**: Security advice from non-authoritative sources
- **Performance claims unsupported**: Optimization claims without benchmarks

### QA Agent
- **Testing tool from tutorials**: Capabilities cited from tutorials not official docs
- **Coverage targets arbitrary**: No research backing for coverage percentages
- **Testing strategy from opinion**: Best practices from blogs not industry research

---

## Improvement Recommendations by Score

### Score 1-2: Poor Source Quality
**Actions**:
1. Reject artifact if sources hallucinated or unreliable
2. Provide list of required authoritative sources for re-generation
3. Consider if agent model hallucinates frequently (upgrade model)
4. Add explicit source requirements to delegation:
   - "Use only official documentation for library features"
   - "Cite OWASP for security best practices"
   - "Verify pricing from official pricing pages"
5. Implement source validation step before accepting artifacts

---

### Score 3: Acceptable but Needs Better Sources
**Actions**:
1. Accept artifact if core claims verifiable
2. Flag specific sources to verify manually
3. Refine delegation template with source quality requirements
4. Consider follow-up to verify questionable claims

**Example**:
"Source quality: 3/5. Core claims appear accurate but sources include outdated blog (2021) and personal interpretations. Recommend verifying: [specific claims]. Future delegations should prioritize official documentation."

---

### Score 4-5: Good to Excellent Source Quality
**Actions**:
1. Accept artifact with confidence
2. Use as benchmark for source quality expectations
3. Document successful source selection for delegation templates

---

**Rubric Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
