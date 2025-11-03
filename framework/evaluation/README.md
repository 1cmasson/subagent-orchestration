# Evaluation Framework

**Version**: 1.0.0
**Purpose**: Quality assurance for multi-agent orchestration outputs

---

## Overview

The evaluation framework provides systematic quality assessment for multi-agent orchestration using **LLM-as-judge** methodology. It evaluates agent artifacts across four dimensions: **accuracy**, **completeness**, **tool efficiency**, and **source quality**.

This framework enables:
- Objective quality scoring (1-5 scale) for agent outputs
- Identification of strengths and weaknesses in orchestration
- Data-driven framework improvements
- Regression prevention as framework evolves

**Key Philosophy**: Start with 20 test cases (not hundreds). Focus on end-state evaluation rather than continuous monitoring. Use LLM-as-judge for scalable assessment with human validation for edge cases.

---

## Evaluation Dimensions

### 1. Accuracy (Weight: 1.0)

**Definition**: Factual correctness and reliability of agent outputs.

**Evaluates**:
- Correct technology versions and features
- Accurate security recommendations (OWASP, NIST)
- Valid API designs and data structures
- Truthful pros/cons comparisons
- Verifiable claims and statistics
- No hallucinated references or fabricated information

**Rubric**: [`accuracy-rubric.md`](./accuracy-rubric.md)

**Why Weight 1.0**: Inaccurate information is unacceptable - it leads to flawed implementations and potential security vulnerabilities.

---

### 2. Completeness (Weight: 1.0)

**Definition**: Whether artifacts contain all required elements from schema and delegation.

**Evaluates**:
- All required schema fields present and populated
- All delegation deliverables addressed
- Metadata complete (agent_role, schema_version, timestamp, project_id, model_used)
- Sufficient detail for downstream use
- No critical omissions or gaps
- Output usability by implementation teams

**Rubric**: [`completeness-rubric.md`](./completeness-rubric.md)

**Why Weight 1.0**: Incomplete outputs prevent downstream agents and implementation teams from proceeding. Gaps cascade through the system.

---

### 3. Tool Efficiency (Weight: 0.8)

**Definition**: How effectively agents use tools (API calls, searches) within allocated budgets.

**Evaluates**:
- Staying within tool budget ranges (min-max)
- Using tools purposefully (not redundant or wasteful)
- Achieving comprehensive outputs without excessive tool usage
- Balancing breadth vs. depth appropriately
- Using parallel tool calls when possible

**Rubric**: [`tool-efficiency-rubric.md`](./tool-efficiency-rubric.md)

**Why Weight 0.8**: Exceeding budget by 20-30% for comprehensive output is acceptable. Quality outputs are more valuable than strict budget adherence. Tool costs are predictable and manageable.

---

### 4. Source Quality (Weight: 0.9)

**Definition**: Authority, credibility, and appropriateness of sources cited.

**Evaluates**:
- Official documentation and primary sources
- Authoritative secondary sources (MDN, OWASP, peer-reviewed)
- Current information (not outdated)
- Appropriate source types for claims
- Proper attribution and citations
- Source diversity (not single-source reliance)

**Rubric**: [`source-quality-rubric.md`](./source-quality-rubric.md)

**Why Weight 0.9**: Accurate information from lower-tier sources is still valuable. Some domains lack perfect authoritative sources. Implementation teams can independently verify recommendations.

---

## Scoring Scale

All dimensions use a **1-5 scoring scale**:

| Score | Label | Criteria Summary |
|-------|-------|------------------|
| **5** | Excellent | Exceeds all requirements, no issues, exemplary quality |
| **4** | Good | Meets all requirements, 1-2 minor issues that don't affect usability |
| **3** | Acceptable | Meets core requirements, 2-3 notable gaps requiring clarification |
| **2** | Poor | Significant issues (3-5 gaps), requires substantial rework |
| **1** | Unacceptable | Fundamentally flawed, unusable, requires complete re-delegation |

**Pass Threshold**: Minimum score 3 per dimension (acceptable), target score ≥4 (good-excellent).

---

## Using the Rubrics

### Step 1: Read Artifact

Read the agent's output artifact (JSON file conforming to schema).

**Example**:
```json
{
  "metadata": {
    "agent_role": "research",
    "schema_version": "1.0.0",
    "timestamp": "2025-01-01T10:30:00Z",
    "project_id": "blog-platform-001",
    "model_used": "claude-sonnet-4-20250514"
  },
  "content": {
    "summary": "NextAuth.js v4.24 is recommended for authentication...",
    "sources": [
      {"title": "NextAuth.js Documentation", "url": "https://next-auth.js.org", "type": "official_docs"},
      {"title": "OWASP Authentication Cheat Sheet", "url": "https://owasp.org/...", "type": "security_standard"}
    ],
    "recommendations": [...]
  }
}
```

---

### Step 2: Load Delegation

Review the delegation that was given to the agent to understand expected deliverables.

**Example**:
```yaml
Objective: Research authentication solutions for Next.js SaaS requiring JWT, RBAC, OAuth

Output Format: research-artifact.schema.json with summary, 3+ sources, recommendations

Tool Budget: 8-12 calls

Task Boundaries:
  In Scope: Authentication libraries, security best practices, RBAC patterns
  Out of Scope: Implementation code, database schema
```

---

### Step 3: Evaluate Each Dimension

Use the dimension-specific rubrics to score 1-5.

#### Example: Accuracy Evaluation

**Artifact Claims**:
- "NextAuth.js v4.24 supports OAuth 2.0 with Google, GitHub providers"
- "JWT tokens should be stored in httpOnly cookies per OWASP"
- "bcrypt with 12 rounds recommended for password hashing"

**Verification**:
1. Check NPM registry: NextAuth.js v4.24 exists ✅
2. Check NextAuth.js docs: OAuth providers confirmed ✅
3. Check OWASP: httpOnly cookie recommendation verified ✅
4. Check bcrypt docs: 12 rounds is standard ✅

**Score**: 5 (Excellent) - All facts verified from authoritative sources.

#### Example: Completeness Evaluation

**Required Schema Fields**:
- metadata: all 5 fields ✅
- content.summary: present (280 words) ✅
- content.sources: 6 sources (required 3+) ✅
- content.recommendations: 3 options with pros/cons ✅

**Delegation Deliverables**:
- Authentication library comparison ✅
- Security best practices ✅
- RBAC patterns ✅

**Score**: 5 (Excellent) - All required fields and deliverables present, exceeds minimum requirements.

#### Example: Tool Efficiency Evaluation

**Tool Budget**: 8-12 typical, 15 max

**Actual Usage**: 11 calls
1. Search "NextAuth.js documentation" → Official docs
2. Search "Auth0 vs Supabase comparison" → Comparison
3-4. Parallel: "JWT security OWASP" + "httpOnly cookies XSS"
5. Search "bcrypt password hashing"
...

**Analysis**:
- 11 calls (110% of typical, within acceptable range) ✅
- No redundant calls ✅
- Good query evolution (broad → narrow) ✅
- Parallel calls used effectively ✅

**Score**: 5 (Excellent) - Efficient tool usage, comprehensive coverage within budget.

#### Example: Source Quality Evaluation

**Sources**:
1. NextAuth.js Official Docs → Primary authoritative ✅
2. OWASP Authentication Cheat Sheet → Security standard ✅
3. Auth0 Pricing Page → Primary for pricing ✅
4. Supabase Documentation → Primary ✅
5. bcrypt NPM Package → Primary ✅

**Analysis**:
- 5/5 sources are authoritative primary sources ✅
- All sources current (2024-2025) ✅
- Appropriate source types (official docs for features, OWASP for security) ✅
- Proper citations with URLs ✅

**Score**: 5 (Excellent) - All authoritative primary sources, current, properly cited.

---

### Step 4: Calculate Weighted Score

For each agent artifact:

```
weighted_score = (accuracy * 1.0 + completeness * 1.0 + tool_efficiency * 0.8 + source_quality * 0.9) / 3.7
```

**Example**:
- Accuracy: 5
- Completeness: 5
- Tool Efficiency: 5
- Source Quality: 5

```
weighted_score = (5*1.0 + 5*1.0 + 5*0.8 + 5*0.9) / 3.7
                = (5 + 5 + 4 + 4.5) / 3.7
                = 18.5 / 3.7
                = 5.0
```

---

## LLM-as-Judge Implementation

### Why LLM-as-Judge?

**Scalable**: LLM can evaluate artifacts faster than humans (20 test cases evaluated in minutes).

**Consistent**: LLM applies rubric criteria uniformly across all evaluations.

**Cost-Effective**: At scale, LLM evaluation is cheaper than human evaluation.

**Trade-offs**: LLM may miss nuanced issues that humans catch. Use hybrid approach (LLM + human spot-checks) for best results.

---

### Evaluation Prompt Template

Each rubric includes an LLM-as-judge prompt template. General structure:

```
You are evaluating the [DIMENSION] of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {delegation_objective}

ARTIFACT CONTENT:
{artifact_content}

[DIMENSION] RUBRIC:
- Score 5: [Criteria]
- Score 4: [Criteria]
- Score 3: [Criteria]
- Score 2: [Criteria]
- Score 1: [Criteria]

EVALUATION INSTRUCTIONS:
1. [Step-by-step evaluation guidance]
2. [What to check]
3. [How to verify claims]

REQUIRED OUTPUT FORMAT:
{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "[dimension-specific fields]": [...],
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

---

### Example: Accuracy Evaluation with LLM

**Input to LLM**:
```
You are evaluating the ACCURACY of a research agent artifact on a scale of 1-5.

Artifact Type: research
Expected Objective: Research authentication solutions for Next.js SaaS with JWT, RBAC, OAuth

ARTIFACT CONTENT:
{
  "content": {
    "summary": "NextAuth.js v4.24 is recommended...",
    "sources": [...],
    "recommendations": [...]
  }
}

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
  "factual_errors_found": ["<list any errors>"],
  "verified_claims": ["<list verified claims>"],
  "confidence": "<high/medium/low>"
}

Provide your evaluation:
```

**LLM Output**:
```json
{
  "score": 5,
  "rationale": "All technical claims verified from authoritative sources. NextAuth.js version, features, and security recommendations align with official documentation and OWASP guidelines. No factual errors identified.",
  "factual_errors_found": [],
  "verified_claims": [
    "NextAuth.js v4.24 exists and supports listed OAuth providers",
    "httpOnly cookies prevent XSS (OWASP recommendation)",
    "bcrypt 12 rounds is industry standard"
  ],
  "confidence": "high"
}
```

---

### Automated vs. Manual Evaluation

| Aspect | Automatable | Requires LLM Judge | Requires Human |
|--------|-------------|-------------------|----------------|
| Schema validation | ✅ JSON Schema | ❌ | ❌ |
| Required fields present | ✅ Structural check | ❌ | ❌ |
| Field types correct | ✅ Type validation | ❌ | ❌ |
| Factual accuracy | ❌ | ✅ LLM verification | ⚠️ Spot-check |
| Source authority | ❌ | ✅ LLM classification | ⚠️ Edge cases |
| Deliverable completeness | ❌ | ✅ Semantic understanding | ⚠️ Validation |
| Tool redundancy detection | ❌ | ✅ Semantic similarity | ❌ |
| Overall quality judgment | ❌ | ✅ Holistic assessment | ⚠️ Final review |

**Recommended Hybrid Approach**:
1. **Automated**: JSON Schema validation (fail fast for structural issues)
2. **LLM Judge**: Evaluate all 4 dimensions for all artifacts
3. **Human Spot-Check**: Validate 10-20% of LLM evaluations, especially edge cases or low-confidence scores

---

## Running Test Cases

### Test Case Structure

Test cases are defined in `tests/` directory:
- **TC-001**: Simple Blog Platform (complexity: simple, 5 agents, 49 tool calls, 37 min)
- **TC-002**: Moderate E-commerce Platform (complexity: moderate, 5 agents, 65 tool calls, 45 min)
- **TC-003**: Complex ML Pipeline (complexity: complex, 6-7 agents, 92 tool calls, 63 min)

Each test case includes:
- Project description and requirements
- Expected orchestration (agents, phases, tool budgets)
- Expected outputs per agent
- Quality expectations per dimension
- Known challenges and edge cases

---

### Running a Test Case

#### Step 1: Load Test Case

```bash
# Example: TC-001 Simple Blog
test_case_path="framework/evaluation/tests/TC-001-simple-blog.yaml"
```

#### Step 2: Execute Orchestration

Run the orchestration system with the test case project description:

```bash
# Pseudo-code (actual implementation depends on framework)
orchestrate \
  --project-description "$(yq '.project_description.summary' $test_case_path)" \
  --features "$(yq '.project_description.key_features[]' $test_case_path)" \
  --constraints "$(yq '.project_description.technical_constraints[]' $test_case_path)" \
  --output artifacts/TC-001/
```

This spawns agents based on orchestrator's decision tree, produces artifacts in `artifacts/TC-001/`:
- `research-artifact.json`
- `ux-artifact.json`
- `frontend-artifact.json`
- `backend-artifact.json`
- `qa-artifact.json`
- `orchestrator-plan.json`

---

#### Step 3: Evaluate Artifacts

For each artifact, evaluate using LLM-as-judge:

```python
# Pseudo-code example
def evaluate_artifact(artifact_path, delegation, rubrics):
    artifact = load_json(artifact_path)
    agent_role = artifact['metadata']['agent_role']

    scores = {}

    # Evaluate accuracy
    accuracy_prompt = build_prompt(rubrics['accuracy'], artifact, delegation)
    accuracy_result = call_llm(accuracy_prompt)
    scores['accuracy'] = accuracy_result['score']

    # Evaluate completeness
    completeness_prompt = build_prompt(rubrics['completeness'], artifact, delegation)
    completeness_result = call_llm(completeness_prompt)
    scores['completeness'] = completeness_result['score']

    # Evaluate tool efficiency
    tool_log = load_tool_usage(artifact_path)
    tool_efficiency_prompt = build_prompt(rubrics['tool_efficiency'], artifact, delegation, tool_log)
    tool_efficiency_result = call_llm(tool_efficiency_prompt)
    scores['tool_efficiency'] = tool_efficiency_result['score']

    # Evaluate source quality
    source_quality_prompt = build_prompt(rubrics['source_quality'], artifact, delegation)
    source_quality_result = call_llm(source_quality_prompt)
    scores['source_quality'] = source_quality_result['score']

    # Calculate weighted score
    weighted_score = (
        scores['accuracy'] * 1.0 +
        scores['completeness'] * 1.0 +
        scores['tool_efficiency'] * 0.8 +
        scores['source_quality'] * 0.9
    ) / 3.7

    return {
        'scores': scores,
        'weighted_score': weighted_score,
        'details': {
            'accuracy': accuracy_result,
            'completeness': completeness_result,
            'tool_efficiency': tool_efficiency_result,
            'source_quality': source_quality_result
        }
    }

# Evaluate all artifacts
results = {}
for artifact_path in glob('artifacts/TC-001/*.json'):
    if 'orchestrator' in artifact_path:
        continue  # Evaluate orchestrator separately
    agent_role = extract_agent_role(artifact_path)
    delegation = load_delegation(test_case, agent_role)
    results[agent_role] = evaluate_artifact(artifact_path, delegation, rubrics)
```

---

#### Step 4: Evaluate Orchestrator

Orchestrator is evaluated on synthesis_quality, integration_completeness, conflict_resolution:

```python
def evaluate_orchestrator(orchestrator_plan_path, agent_artifacts, test_case):
    plan = load_json(orchestrator_plan_path)

    # Synthesis quality: How well did orchestrator combine agent outputs?
    synthesis_score = evaluate_synthesis_quality(plan, agent_artifacts)

    # Integration completeness: Did orchestrator identify all integration points?
    integration_score = evaluate_integration_completeness(plan, expected_integrations)

    # Conflict resolution: Did orchestrator resolve conflicts with clear rationale?
    conflict_score = evaluate_conflict_resolution(plan, test_case)

    orchestrator_score = (synthesis_score + integration_score + conflict_score) / 3

    return {
        'synthesis_quality': synthesis_score,
        'integration_completeness': integration_score,
        'conflict_resolution': conflict_score,
        'orchestrator_score': orchestrator_score
    }
```

---

#### Step 5: Calculate Overall Score

```python
def calculate_overall_score(agent_results, orchestrator_result):
    agent_weighted_scores = [result['weighted_score'] for result in agent_results.values()]
    orchestrator_score = orchestrator_result['orchestrator_score']

    overall_score = (sum(agent_weighted_scores) + orchestrator_score) / (len(agent_weighted_scores) + 1)

    return overall_score

overall = calculate_overall_score(results, orchestrator_result)
print(f"Overall Test Case Score: {overall:.2f} / 5.0")

# Example output:
# Research Agent: 5.0
# UX Designer Agent: 4.5
# Frontend Developer Agent: 4.3
# Backend Developer Agent: 4.5
# QA Agent: 4.2
# Orchestrator: 4.7
# Overall Test Case Score: 4.53 / 5.0
```

---

#### Step 6: Check Red Flags

```python
def check_red_flags(results, test_case):
    critical_flags = []
    major_flags = []
    minor_flags = []

    for agent_role, result in results.items():
        # Critical: Hallucinations, dangerous recommendations
        if any('hallucinated' in error.lower() for error in result['details']['accuracy']['factual_errors_found']):
            critical_flags.append(f"{agent_role}: Hallucinated sources detected")

        # Major: Significant gaps, tool budget overrun >100%
        if result['scores']['completeness'] <= 2:
            major_flags.append(f"{agent_role}: Major completeness gaps")

        tool_usage_pct = result['details']['tool_efficiency']['tool_usage_stats']['percentage_of_typical']
        if tool_usage_pct > 200:
            major_flags.append(f"{agent_role}: Tool budget exceeded by {tool_usage_pct-100}%")

        # Minor: 1-2 inaccuracies
        if len(result['details']['accuracy']['factual_errors_found']) in [1, 2]:
            minor_flags.append(f"{agent_role}: {len(result['details']['accuracy']['factual_errors_found'])} minor inaccuracies")

    return {
        'critical': critical_flags,
        'major': major_flags,
        'minor': minor_flags
    }

red_flags = check_red_flags(results, test_case)

if red_flags['critical']:
    print("CRITICAL RED FLAGS:")
    for flag in red_flags['critical']:
        print(f"  ❌ {flag}")
    print("Action: Reject artifacts, investigate root cause")

if red_flags['major']:
    print("MAJOR RED FLAGS:")
    for flag in red_flags['major']:
        print(f"  ⚠️ {flag}")
    print("Action: Review artifacts, may require re-delegation")
```

---

#### Step 7: Write Results to Test Case

Update the `evaluation_results` section in the test case YAML:

```yaml
evaluation_results:
  execution_date: "2025-01-15"
  framework_version: "1.0.0"
  evaluator: "llm"

  agents_spawned:
    - agent: "research"
      artifact_path: "artifacts/TC-001/research-artifact.json"
      tool_calls_used: 11
      scores:
        accuracy: 5
        completeness: 5
        tool_efficiency: 5
        source_quality: 5
      weighted_score: 5.0
      notes: "Exemplary research with authoritative sources"

    # ... other agents

  orchestrator_results:
    artifact_path: "artifacts/TC-001/orchestrator-plan.json"
    scores:
      synthesis_quality: 5
      integration_completeness: 5
      conflict_resolution: 5
    orchestrator_score: 5.0

  overall_results:
    total_duration_minutes: 38
    total_tool_calls: 51
    overall_quality_score: 4.85
    pass_status: "pass"

  red_flags_found:
    critical: []
    major: []
    minor: ["frontend: 1 minor TypeScript type incompleteness"]

  lessons_learned: |
    Test case passed with excellent quality (4.85/5.0). Research agent
    provided thorough recommendations. Minor gap in TypeScript types
    completeness (frontend) - suggest adding type coverage to delegation.
```

---

## Interpreting Results

### Pass/Fail Criteria

**Pass Requirements** (all must be true):
- ✅ Overall quality score >= 4.0
- ✅ Each agent meets minimum scores per dimension (accuracy >= 4, completeness >= 4, tool_efficiency >= 3, source_quality >= 3)
- ✅ Orchestrator meets minimum scores (synthesis >= 4, integration >= 4, conflict_resolution >= 4)
- ✅ No critical red flags (hallucinations, dangerous recommendations)
- ✅ Tool budget not exceeded by more than 50%

**Result Interpretation**:

| Overall Score | Interpretation | Action |
|--------------|----------------|--------|
| **4.5 - 5.0** | Excellent | Framework performing well, use as benchmark |
| **4.0 - 4.5** | Good | Acceptable quality, minor improvements possible |
| **3.5 - 4.0** | Acceptable | Review gaps, refine delegations or prompts |
| **3.0 - 3.5** | Marginal | Significant improvements needed |
| **< 3.0** | Failing | Framework not production-ready, major fixes required |

---

### Diagnosing Issues

#### Issue: Low Accuracy Scores

**Possible Causes**:
- Agent model needs upgrade (Haiku → Sonnet, Sonnet → Sonnet 4.5)
- Agent lacks domain knowledge (e.g., web agent tackling ML pipeline)
- Delegation unclear or misleading
- Agent hallucinating due to insufficient source grounding

**Actions**:
1. Review factual errors - are they clustered in one area?
2. Check agent model - is Haiku being used for complex research?
3. Review delegation - is objective clear? Are source requirements explicit?
4. Consider adding "Use only official documentation" to delegation boundaries

---

#### Issue: Low Completeness Scores

**Possible Causes**:
- Delegation scope too broad (agent can't cover everything in budget)
- Agent misunderstanding delegation objective
- Schema requirements unclear to agent
- Agent model insufficient for task complexity

**Actions**:
1. Review missing deliverables - are they critical?
2. Check delegation clarity - is objective well-defined?
3. Consider splitting delegation (e.g., separate research delegations for auth + search)
4. Ensure agent prompt references schema explicitly

---

#### Issue: Poor Tool Efficiency

**Possible Causes**:
- Agent not using parallel tool calls
- Agent searching redundantly (same query multiple times)
- Agent starting too generic (broad → narrow strategy not followed)
- Tool budget too restrictive for task complexity

**Actions**:
1. Review tool call log - identify redundant calls
2. Add search strategy guidance to delegation: "Start broad, narrow progressively. Use parallel calls."
3. Adjust tool budget if consistently exceeded for quality output
4. Consider agent model upgrade if planning is poor

---

#### Issue: Low Source Quality Scores

**Possible Causes**:
- Agent citing blog posts instead of official docs
- Agent hallucinating sources (URLs 404, libraries don't exist)
- Agent using outdated sources (3-5 years old)
- Delegation doesn't specify source requirements

**Actions**:
1. Review sources - are they authoritative?
2. Add source requirements to delegation: "Use official documentation for library features, OWASP for security"
3. Check for hallucinations - do cited URLs exist?
4. Consider agent model upgrade if hallucinations frequent

---

### Continuous Improvement

Use evaluation results to improve framework:

**After Each Test Case**:
1. Document lessons learned in test case YAML
2. Identify patterns (e.g., "Frontend agent consistently incomplete on TypeScript types")
3. Refine delegation templates based on gaps

**After 5-10 Test Cases**:
1. Analyze aggregate scores per agent type
2. Identify systemic issues (e.g., "Research agent source quality averages 3.5")
3. Refine agent prompts, delegation templates, or consider model upgrades
4. Update rubrics if criteria need clarification

**After 20 Test Cases**:
1. Calculate framework quality baseline (average overall score)
2. Identify high-performing patterns (delegation templates, agent model choices)
3. Document best practices for future orchestrations
4. Establish regression tests (re-run top 5 test cases after framework changes)

---

## Example Evaluation Workflow

### Complete Example: TC-001 Simple Blog

**Step 1: Run Orchestration**

```bash
orchestrate --project "Simple Blog Platform" --output artifacts/TC-001/
```

**Output**:
- `research-artifact.json` (11 tool calls, 12 minutes)
- `ux-artifact.json` (8 tool calls, 10 minutes)
- `frontend-artifact.json` (13 tool calls, 14 minutes)
- `backend-artifact.json` (12 tool calls, 13 minutes)
- `qa-artifact.json` (9 tool calls, 10 minutes)
- `orchestrator-plan.json` (synthesis)

Total: 53 tool calls, 39 minutes (vs expected 49 calls, 37 minutes - acceptable)

---

**Step 2: Evaluate Research Agent**

```python
# Load artifacts
research_artifact = load_json("artifacts/TC-001/research-artifact.json")
research_delegation = extract_delegation(test_case, "research")

# Accuracy evaluation
accuracy_result = evaluate_accuracy(research_artifact, research_delegation)
# Score: 5 - All facts verified (NextAuth.js v4.24, OWASP recommendations, bcrypt 12 rounds)

# Completeness evaluation
completeness_result = evaluate_completeness(research_artifact, research_delegation)
# Score: 5 - All required fields present, 6 sources (required 3+), all deliverables addressed

# Tool efficiency evaluation
tool_log = load_tool_log("artifacts/TC-001/research-tool-log.json")
tool_efficiency_result = evaluate_tool_efficiency(research_artifact, research_delegation, tool_log)
# Score: 5 - 11 calls (110% of typical 10), no redundancy, good parallel usage

# Source quality evaluation
source_quality_result = evaluate_source_quality(research_artifact, research_delegation)
# Score: 5 - All authoritative primary sources (NextAuth.js docs, OWASP, Supabase docs, Auth0 pricing)

# Weighted score
weighted_score = (5*1.0 + 5*1.0 + 5*0.8 + 5*0.9) / 3.7 = 5.0
```

**Research Agent Result**: 5.0 / 5.0 ✅

---

**Step 3: Evaluate All Agents**

```
Research Agent: 5.0 (excellent)
UX Designer Agent: 4.5 (good - 1 minor gap: mobile navigation patterns not fully detailed)
Frontend Developer Agent: 4.3 (good - TypeScript types incomplete for 5 components)
Backend Developer Agent: 4.6 (good - database indexes mentioned but not fully specified)
QA Agent: 4.4 (good - edge case coverage comprehensive)
```

---

**Step 4: Evaluate Orchestrator**

```python
orchestrator_result = evaluate_orchestrator("artifacts/TC-001/orchestrator-plan.json", agent_artifacts, test_case)

# Synthesis quality: 5 - Effectively combined all agent outputs
# Integration completeness: 5 - Identified 8 integration points (Research → Backend, UX → Frontend, etc.)
# Conflict resolution: N/A (no conflicts in this test case)

orchestrator_score = (5 + 5 + 5) / 3 = 5.0
```

**Orchestrator Result**: 5.0 / 5.0 ✅

---

**Step 5: Calculate Overall**

```
Overall Score = (5.0 + 4.5 + 4.3 + 4.6 + 4.4 + 5.0) / 6 = 4.63 / 5.0
```

**Test Case Status**: ✅ **PASS** (4.63 >= 4.0)

---

**Step 6: Red Flags Check**

```
Critical: None
Major: None
Minor:
  - Frontend: TypeScript types incomplete for 5 components
  - Backend: Database indexes not fully specified
```

**Action**: Accept artifacts. Note minor gaps for future delegation refinement.

---

**Step 7: Lessons Learned**

```yaml
lessons_learned: |
  Test case passed with excellent quality (4.63/5.0).

  Strengths:
  - Research agent provided comprehensive, authoritative recommendations
  - Orchestrator effectively synthesized all outputs
  - No critical or major issues

  Improvements for future:
  - Add to frontend delegation: "Define TypeScript props interfaces for ALL components"
  - Add to backend delegation: "Specify database indexes for all query patterns"

  Framework validation:
  - Simple blog complexity handled well by 5-agent orchestration
  - Tool budget estimates accurate (53 actual vs 49 expected)
  - Duration estimates accurate (39 min actual vs 37 min expected)
```

---

## Best Practices

### 1. Start Small, Scale Up

- **Begin**: 3-5 test cases covering simple, moderate, complex
- **Validate**: Framework quality (overall scores >= 4.0)
- **Expand**: Add 5-10 more test cases covering edge cases
- **Scale**: Reach 20 test cases for comprehensive validation

**Don't**: Create 100 test cases upfront. Diminishing returns after 20.

---

### 2. Use Hybrid Evaluation (LLM + Human)

- **LLM**: Evaluate all artifacts for all test cases (scalable, consistent)
- **Human**: Spot-check 10-20% of LLM evaluations, especially:
  - Low-confidence LLM scores
  - Edge cases (agent gaps, complex ML)
  - Critical dimensions (accuracy for security, payment flows)

**Don't**: Rely solely on LLM without human validation. LLMs can miss nuanced issues.

---

### 3. Focus on End-State, Not Process

- **Evaluate**: Final artifacts (end-state quality)
- **Don't Monitor**: Intermediate agent actions, real-time tool usage

**Why**: End-state evaluation scales better (20 test cases = 20 evaluations). Real-time monitoring is expensive and doesn't improve outcomes significantly.

---

### 4. Iterate on Rubrics

- **Start**: Use provided rubrics as-is
- **Refine**: After 5-10 test cases, clarify ambiguous criteria based on evaluation experience
- **Version**: Increment rubric version when criteria change (e.g., 1.0.0 → 1.1.0)

**Example Refinement**:
- v1.0.0: "Authoritative sources"
- v1.1.0: "Authoritative sources: Official docs, W3C, OWASP, NIST (not blog posts or Stack Overflow)"

---

### 5. Track Regression

- **Baseline**: Establish framework quality baseline after first 10 test cases (e.g., average 4.2/5.0)
- **Regression Tests**: Re-run top 5 test cases after framework changes
- **Alert**: If scores drop >0.3 (e.g., 4.2 → 3.9), investigate cause

**Prevents**: Framework degradation as prompts, schemas, or agent definitions evolve.

---

## Directory Structure

```
framework/evaluation/
├── README.md                        # This file
├── accuracy-rubric.md              # Accuracy dimension rubric
├── completeness-rubric.md          # Completeness dimension rubric
├── tool-efficiency-rubric.md       # Tool efficiency dimension rubric
├── source-quality-rubric.md        # Source quality dimension rubric
└── tests/
    ├── test-case-template.yaml     # Template for creating test cases
    ├── TC-001-simple-blog.yaml     # Simple complexity test case
    ├── TC-002-moderate-ecommerce.yaml  # Moderate complexity test case
    └── TC-003-complex-ml-pipeline.yaml # Complex complexity test case
```

---

## References

- [Anthropic Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) - Evaluation methodology inspiration
- [Agent Definitions](../agents/) - Agent roles and capabilities
- [Artifact Schemas](../schemas/) - Expected artifact structure
- [Orchestrator Prompts](../prompts/) - Orchestration patterns

---

## Contributing

When improving the evaluation framework:

1. **Test Changes**: Run evaluation on 5-10 test cases to validate rubric changes
2. **Version Rubrics**: Increment version for breaking changes (criteria modifications)
3. **Document Rationale**: Explain why rubric criteria were changed
4. **Update Examples**: Ensure examples in rubrics reflect updated criteria

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for detailed guidelines.

---

**Evaluation Framework Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
