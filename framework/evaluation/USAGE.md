# Evaluation Framework Usage Guide

**Version**: 1.0.0

Quick guide for using the LLM-as-judge evaluation system.

---

## Installation

### 1. Install Python Dependencies

```bash
cd framework/evaluation/
pip install -r requirements.txt
```

### 2. Set API Key

```bash
export ANTHROPIC_API_KEY="your-api-key"
```

Or create a `.env` file:
```bash
echo "ANTHROPIC_API_KEY=your-api-key" > .env
```

---

## Quick Start

### Evaluate a Single Artifact

```bash
python llm_judge.py artifacts/TC-001/research-artifact.json
```

**Output**:
```
============================================================
Evaluation Results: research
============================================================
Accuracy:        5/5
Completeness:    5/5
Tool Efficiency: 5/5
Source Quality:  5/5

Weighted Score:  5.0/5.0
============================================================

Evaluation saved to: artifacts/TC-001/research-artifact-evaluation.json
```

---

### Run Complete Test Case

```bash
python test_runner.py TC-001 --artifacts-dir artifacts/TC-001/
```

**Output**:
```
============================================================
Running Test Case: TC-001
============================================================

Test Case: Simple Blog Platform
Complexity: simple
Project Type: web_application

============================================================
Evaluating Artifacts
============================================================

Found 5 artifacts to evaluate:
  - research-artifact.json
  - ux-artifact.json
  - frontend-artifact.json
  - backend-artifact.json
  - qa-artifact.json

Evaluating research...
  Accuracy:        5/5
  Completeness:    5/5
  Tool Efficiency: 5/5
  Source Quality:  5/5
  Weighted Score:  5.0/5.0
  Saved to: research-artifact-evaluation.json

[... other agents ...]

============================================================
Test Case Results
============================================================

research:
  Weighted Score: 5.0/5.0
  Accuracy:       5/5
  Completeness:   5/5
  Tool Efficiency:5/5
  Source Quality: 5/5

[... other agents ...]

============================================================
Overall Score: 4.63/5.0
Status: ✅ PASS
============================================================

Results saved to: artifacts/TC-001/test-results.json
```

---

### Generate Report

```bash
python report_generator.py artifacts/TC-001/test-results.json
```

**Output**:
```
Report saved to: artifacts/TC-001/evaluation-report.md
```

Or generate HTML report:
```bash
python report_generator.py artifacts/TC-001/test-results.json --format html
```

---

## Detailed Usage

### 1. LLM Judge (`llm_judge.py`)

Evaluates individual artifacts using Claude as a judge.

**Basic Usage**:
```bash
python llm_judge.py <artifact_path>
```

**Example**:
```bash
python llm_judge.py artifacts/TC-001/research-artifact.json
```

**Python API**:
```python
from llm_judge import LLMJudgeEvaluator

evaluator = LLMJudgeEvaluator(api_key="your-key")

delegation = {
    "objective": "Research authentication solutions",
    "output_format": "research-artifact.schema.json",
    "tool_budget": "8-12 calls"
}

result = evaluator.evaluate_artifact(
    artifact_path="artifacts/research-artifact.json",
    delegation=delegation
)

print(f"Overall Score: {result.weighted_score}/5.0")
print(f"Accuracy: {result.accuracy.score}/5")
print(f"Completeness: {result.completeness.score}/5")
```

**Output**: Creates `<artifact>-evaluation.json` with detailed scores.

---

### 2. Test Runner (`test_runner.py`)

Runs complete test case evaluation across all artifacts.

**Basic Usage**:
```bash
python test_runner.py <test_case_id> --artifacts-dir <path>
```

**Examples**:
```bash
# Run TC-001 with artifacts in default location
python test_runner.py TC-001 --artifacts-dir artifacts/TC-001/

# Run TC-002 with custom artifacts directory
python test_runner.py TC-002-moderate-ecommerce --artifacts-dir /path/to/artifacts/

# Skip orchestration (artifacts already exist)
python test_runner.py TC-001 --artifacts-dir artifacts/TC-001/ --skip-orchestration
```

**Arguments**:
- `test_case_id`: Test case ID (TC-001, TC-002, etc.)
- `--artifacts-dir`: Directory containing artifact JSON files
- `--skip-orchestration`: Skip orchestration execution (artifacts must exist)
- `--test-cases-dir`: Custom test cases directory (default: framework/evaluation/tests/)
- `--rubrics-dir`: Custom rubrics directory (default: framework/evaluation/)

**Output**:
- Individual artifact evaluations: `<artifact>-evaluation.json`
- Test results: `test-results.json`
- Console summary with scores and red flags

**Exit Codes**:
- `0`: Test passed (overall score >= 4.0, no critical issues)
- `1`: Test failed or error

---

### 3. Report Generator (`report_generator.py`)

Generates human-readable evaluation reports.

**Basic Usage**:
```bash
python report_generator.py <results_path>
```

**Examples**:
```bash
# Generate markdown report (default)
python report_generator.py artifacts/TC-001/test-results.json

# Generate HTML report
python report_generator.py artifacts/TC-001/test-results.json --format html

# Custom output path
python report_generator.py artifacts/TC-001/test-results.json --output custom-report.md
```

**Arguments**:
- `results_path`: Path to test-results.json file
- `--format`: Report format (markdown or html, default: markdown)
- `--output` / `-o`: Output file path (default: auto-generated)

**Output**: Evaluation report with:
- Executive summary
- Agent-by-agent analysis
- Red flags and issues
- Recommendations
- Pass/fail determination

---

## Typical Workflow

### Step 1: Prepare Test Case

```bash
# Load test case YAML
cat framework/evaluation/tests/TC-001-simple-blog.yaml
```

### Step 2: Run Orchestration

```bash
# (Not implemented yet - placeholder)
# orchestrate --test-case TC-001 --output artifacts/TC-001/
```

For now, manually prepare artifacts in expected structure:
```
artifacts/TC-001/
├── research-artifact.json
├── ux-artifact.json
├── frontend-artifact.json
├── backend-artifact.json
├── qa-artifact.json
└── orchestrator-plan.json
```

### Step 3: Run Evaluation

```bash
python test_runner.py TC-001 --artifacts-dir artifacts/TC-001/ --skip-orchestration
```

**Wait time**: ~2-5 minutes for 5 agents (depends on artifact size and Claude API latency)

### Step 4: Generate Report

```bash
python report_generator.py artifacts/TC-001/test-results.json
```

### Step 5: Review Results

```bash
# View markdown report
cat artifacts/TC-001/evaluation-report.md

# Or open HTML report in browser
open artifacts/TC-001/evaluation-report.html
```

### Step 6: Act on Results

**If Test Passed (Score >= 4.0)**:
- ✅ Accept artifacts for implementation
- Document successful patterns
- Use as quality benchmark

**If Test Failed (Score < 4.0 or Critical Issues)**:
- ❌ Review red flags
- Identify root causes (agent model, delegation, hallucinations)
- Re-run orchestration with fixes
- Consider refining prompts or upgrading models

---

## Configuration

### Custom Model

Use a different Claude model for evaluation:

```python
evaluator = LLMJudgeEvaluator(
    api_key="your-key",
    model="claude-opus-4-20250514"  # Upgrade to Opus for complex evaluations
)
```

### Custom Rubrics

Place custom rubrics in a directory and point to it:

```bash
python test_runner.py TC-001 \
  --artifacts-dir artifacts/TC-001/ \
  --rubrics-dir custom-rubrics/
```

Rubric files must be named:
- `accuracy-rubric.md`
- `completeness-rubric.md`
- `tool-efficiency-rubric.md`
- `source-quality-rubric.md`

---

## Output Files

### Artifact Evaluation JSON

**File**: `<artifact>-evaluation.json`

**Structure**:
```json
{
  "agent_role": "research",
  "artifact_path": "artifacts/TC-001/research-artifact.json",
  "timestamp": "2025-01-15T10:30:00Z",
  "scores": {
    "accuracy": 5,
    "completeness": 5,
    "tool_efficiency": 5,
    "source_quality": 5
  },
  "weighted_score": 5.0,
  "details": {
    "accuracy": {
      "score": 5,
      "rationale": "...",
      "confidence": "high",
      "details": {
        "factual_errors_found": [],
        "verified_claims": [...]
      }
    },
    ...
  }
}
```

### Test Results JSON

**File**: `test-results.json`

**Structure**:
```json
{
  "test_case_id": "TC-001",
  "test_case_name": "Simple Blog Platform",
  "execution_date": "2025-01-15T10:45:00Z",
  "evaluations": {
    "research": { ... },
    "ux_designer": { ... },
    ...
  },
  "overall_score": 4.63,
  "pass_status": "pass",
  "red_flags": {
    "critical": [],
    "major": [],
    "minor": [...]
  },
  "summary": {
    "agents_evaluated": 5,
    "average_accuracy": 4.8,
    ...
  }
}
```

---

## Troubleshooting

### Error: "Anthropic API key required"

**Solution**: Set `ANTHROPIC_API_KEY` environment variable:
```bash
export ANTHROPIC_API_KEY="your-key"
```

### Error: "Rubric not found"

**Solution**: Ensure rubrics are in correct directory:
```bash
ls framework/evaluation/accuracy-rubric.md
ls framework/evaluation/completeness-rubric.md
ls framework/evaluation/tool-efficiency-rubric.md
ls framework/evaluation/source-quality-rubric.md
```

### Error: "Test case not found"

**Solution**: Check test case YAML exists:
```bash
ls framework/evaluation/tests/TC-001*.yaml
```

### Error: "No artifacts found"

**Solution**: Verify artifacts directory contains JSON files:
```bash
ls artifacts/TC-001/*.json
```

Artifacts must match pattern: `*-artifact.json`

### Error: "Failed to parse LLM response as JSON"

**Cause**: Claude response not valid JSON

**Solution**:
1. Check Claude model (use Sonnet 4 or higher)
2. Verify rubric prompt templates are correct
3. Check artifact content is not malformed

---

## Best Practices

### 1. Start Small

Evaluate 1-2 artifacts first to verify setup:
```bash
python llm_judge.py artifacts/TC-001/research-artifact.json
```

Once working, scale to full test case.

### 2. Use Appropriate Model

- **Haiku**: Not recommended (may miss nuances)
- **Sonnet 4**: Good for most evaluations ✅
- **Sonnet 4.5**: Better for complex artifacts
- **Opus 4**: Best for critical evaluations (higher cost)

### 3. Spot-Check LLM Evaluations

Review 10-20% of LLM evaluations manually, especially:
- Low-confidence scores
- Critical red flags
- Edge cases

### 4. Iterate on Rubrics

After 5-10 test cases, refine rubric criteria based on:
- Ambiguous scores
- Evaluator uncertainty
- Human disagreements

### 5. Track Metrics Over Time

```bash
# Run multiple test cases
python test_runner.py TC-001 --artifacts-dir artifacts/TC-001/
python test_runner.py TC-002 --artifacts-dir artifacts/TC-002/
python test_runner.py TC-003 --artifacts-dir artifacts/TC-003/

# Aggregate results (custom script)
# python aggregate_results.py artifacts/*/test-results.json
```

---

## Advanced Usage

### Batch Evaluation

Evaluate multiple test cases:

```bash
#!/bin/bash
for test_case in TC-001 TC-002 TC-003; do
  echo "Running $test_case..."
  python test_runner.py $test_case --artifacts-dir artifacts/$test_case/
done
```

### Custom Delegation

Override delegation from Python API:

```python
custom_delegation = {
    "objective": "Custom research objective",
    "output_format": "custom-schema.json",
    "tool_budget": "15-20 calls",
    "deliverables": [
        "Deliverable 1",
        "Deliverable 2"
    ]
}

result = evaluator.evaluate_artifact(
    artifact_path="artifact.json",
    delegation=custom_delegation
)
```

### Parallel Evaluation

Evaluate multiple artifacts in parallel (requires additional setup):

```python
from concurrent.futures import ThreadPoolExecutor

def evaluate_agent(artifact_path, delegation):
    evaluator = LLMJudgeEvaluator()
    return evaluator.evaluate_artifact(artifact_path, delegation)

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [
        executor.submit(evaluate_agent, artifact, delegation)
        for artifact, delegation in artifacts_and_delegations
    ]
    results = [f.result() for f in futures]
```

---

## Integration with CI/CD

### GitHub Actions Example

```yaml
name: Evaluate Orchestration

on:
  push:
    paths:
      - 'artifacts/**'

jobs:
  evaluate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: Install dependencies
        run: |
          cd framework/evaluation/
          pip install -r requirements.txt

      - name: Run evaluation
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          python framework/evaluation/test_runner.py TC-001 \
            --artifacts-dir artifacts/TC-001/

      - name: Generate report
        run: |
          python framework/evaluation/report_generator.py \
            artifacts/TC-001/test-results.json

      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: evaluation-results
          path: artifacts/TC-001/evaluation-report.md
```

---

## Support

For issues or questions:
1. Check [README.md](./README.md) for framework overview
2. Review rubrics for scoring criteria
3. Check test case YAML for expected outputs
4. Open issue at project repository

---

**Usage Guide Version**: 1.0.0
**Last Updated**: 2025-01-01
**Compatible Framework Version**: 1.0.0
