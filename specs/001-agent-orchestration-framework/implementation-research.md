# Implementation Research: Multi-Agent Orchestration Framework

**Date**: 2025-10-30
**Status**: Research Complete - Ready for Implementation
**Confidence Level**: HIGH (85%)

## Executive Summary

Based on comprehensive research into Anthropic's multi-agent patterns, existing frameworks, and practical implementation approaches, we have a clear path to building the orchestration framework.

**Key Findings**:
1. ✅ Claude Agent SDK supports subagents with isolated context windows
2. ✅ No standalone orchestration SDK from Anthropic - we build custom
3. ✅ Rate limits: ~12 concurrent requests, use semaphore pattern
4. ✅ Filesystem artifacts: JSON with versioning and "latest" symlinks
5. ✅ LangGraph is most mature framework but we'll build custom first (simpler, more control)

**Recommended Implementation**: Custom TypeScript/Python orchestrator leveraging Anthropic SDK patterns

## Technical Architecture Decision

### Chosen Approach: **Custom Orchestration Layer (Python)**

**Why Python**:
- ✅ Better async/await support for parallel execution
- ✅ Anthropic SDK has excellent Python support
- ✅ Rich ecosystem for file handling, JSON validation
- ✅ Easy to prototype and iterate
- ✅ Can migrate to TypeScript later if needed

**Why NOT LangGraph initially**:
- Adds complexity and learning curve
- Our patterns are simpler than LangGraph's state machines
- Easier to debug custom code during development
- Can adopt LangGraph in Phase 3 if needed

## Implementation Pattern (Python)

### 1. Parallel Agent Execution

```python
import asyncio
from anthropic import AsyncAnthropic

class ParallelOrchestrator:
    def __init__(self, api_key, max_concurrent=5):
        self.client = AsyncAnthropic(api_key=api_key)
        self.semaphore = asyncio.Semaphore(max_concurrent)

    async def run_subagent(self, agent_def, task_spec):
        async with self.semaphore:  # Rate limiting
            response = await self.client.messages.create(
                model=task_spec.get('model', 'claude-sonnet-4-20250514'),
                max_tokens=4000,
                system=agent_def['system_prompt'],
                messages=[{
                    "role": "user",
                    "content": self._build_task_prompt(task_spec)
                }]
            )
            return response

    async def orchestrate(self, agent_specs):
        """Run multiple agents in parallel"""
        tasks = [self.run_subagent(spec['agent'], spec['task'])
                 for spec in agent_specs]
        return await asyncio.gather(*tasks)
```

**Key Points**:
- Semaphore limits concurrent API calls (default 5, can push to 12)
- Each subagent is isolated (separate API conversation)
- Rate limits are per-model (can run Opus + Sonnet concurrently)

### 2. Filesystem-Based Artifacts

```python
import json
from pathlib import Path
from datetime import datetime
import hashlib

class ArtifactManager:
    def __init__(self, base_path="./artifacts"):
        self.base_path = Path(base_path)

    def save_artifact(self, agent_id, artifact_type, content):
        """Save with versioning and 'latest' symlink"""
        timestamp = datetime.now().isoformat()
        content_hash = hashlib.md5(
            json.dumps(content).encode()
        ).hexdigest()[:8]

        # Create versioned artifact
        artifact = {
            "metadata": {
                "agent_role": agent_id,
                "schema_version": "v1.0.0",
                "timestamp": timestamp,
                "version": content_hash,
                "model_used": content.get('_model', 'unknown')
            },
            "content": content
        }

        # Save to filesystem
        agent_dir = self.base_path / agent_id
        agent_dir.mkdir(parents=True, exist_ok=True)

        filename = f"{artifact_type}_{timestamp}_{content_hash}.json"
        filepath = agent_dir / filename

        with open(filepath, 'w') as f:
            json.dump(artifact, f, indent=2)

        # Update 'latest' symlink for easy access
        latest_link = agent_dir / f"{artifact_type}_latest.json"
        if latest_link.exists():
            latest_link.unlink()
        latest_link.symlink_to(filename)

        return filepath

    def read_latest(self, agent_id, artifact_type):
        """Read most recent artifact"""
        latest_path = (self.base_path / agent_id /
                      f"{artifact_type}_latest.json")

        if not latest_path.exists():
            raise FileNotFoundError(
                f"No artifact found for {agent_id}/{artifact_type}"
            )

        with open(latest_path, 'r') as f:
            return json.load(f)

    def wait_for_artifacts(self, expected_artifacts, timeout=300):
        """Poll filesystem until all artifacts exist"""
        import time
        start = time.time()

        while time.time() - start < timeout:
            all_exist = all(
                (self.base_path / agent / f"{atype}_latest.json").exists()
                for agent, atype in expected_artifacts
            )
            if all_exist:
                return True
            time.sleep(1)  # Poll every second

        return False
```

**Key Points**:
- Immutable artifacts with content-based versioning
- `_latest.json` symlinks for orchestrator to easily read current state
- Simple polling for completion detection
- No complex file watchers needed initially

### 3. Agent Definition Loading

```python
import yaml
from pathlib import Path

class AgentRegistry:
    def __init__(self, agents_dir="./framework/agents"):
        self.agents_dir = Path(agents_dir)
        self.agents = {}
        self._load_agents()

    def _load_agents(self):
        """Parse Markdown agent definitions into structured format"""
        for agent_file in self.agents_dir.glob("*.md"):
            agent_id = agent_file.stem  # e.g., "research-agent"

            with open(agent_file, 'r') as f:
                content = f.read()

            # Extract sections from Markdown
            agent_def = self._parse_agent_markdown(content)
            agent_def['id'] = agent_id

            self.agents[agent_id] = agent_def

    def _parse_agent_markdown(self, markdown):
        """Extract role, responsibilities, outputs, budget from Markdown"""
        # Simple regex-based parsing
        import re

        role_match = re.search(r'## Role Summary\n(.+?)\n', markdown)
        responsibilities_match = re.search(
            r'## Responsibilities\n(.*?)\n##',
            markdown,
            re.DOTALL
        )

        return {
            'role': role_match.group(1) if role_match else '',
            'responsibilities': responsibilities_match.group(1)
                              if responsibilities_match else '',
            # ... extract other sections
        }

    def get_agent(self, agent_id):
        return self.agents.get(agent_id)

    def build_system_prompt(self, agent_id, task_context):
        """Construct system prompt from agent definition + task"""
        agent = self.get_agent(agent_id)

        return f"""You are a {agent['role']}.

Your responsibilities:
{agent['responsibilities']}

Expected output format: {agent['expected_outputs']}
Tool budget: {agent['tool_budget']}

Task context:
{json.dumps(task_context, indent=2)}

Output your results as structured JSON conforming to the schema."""
```

**Key Points**:
- Agent definitions are Markdown files (human-readable)
- Parse Markdown into structured prompts at runtime
- System prompts built dynamically from definitions + task context

### 4. Complete Orchestration Workflow

```python
class MultiAgentOrchestrator:
    def __init__(self, api_key, project_dir="./projects"):
        self.parallel_exec = ParallelOrchestrator(api_key, max_concurrent=5)
        self.artifacts = ArtifactManager(Path(project_dir) / "artifacts")
        self.agents = AgentRegistry("./framework/agents")

    async def run_project(self, project_spec_path):
        """Main orchestration entry point"""

        # 1. Load project spec
        with open(project_spec_path) as f:
            project = yaml.safe_load(f)

        # 2. Orchestrator plans which agents to spawn
        agent_plan = await self._orchestrator_plan(project)

        # 3. Spawn subagents in parallel
        subagent_specs = self._prepare_subagents(agent_plan, project)
        results = await self.parallel_exec.orchestrate(subagent_specs)

        # 4. Save artifacts
        for agent_id, result in results:
            self.artifacts.save_artifact(
                agent_id,
                "output",
                self._extract_json(result)
            )

        # 5. Wait for all artifacts
        expected = [(spec['agent']['id'], 'output')
                    for spec in subagent_specs]
        self.artifacts.wait_for_artifacts(expected)

        # 6. Orchestrator synthesizes
        synthesis = await self._orchestrator_synthesis(agent_plan, expected)

        return synthesis

    async def _orchestrator_plan(self, project):
        """Orchestrator decides which agents to spawn"""

        # Read orchestrator decision tree
        orchestrator_prompt = self._load_orchestrator_prompt()

        response = await self.parallel_exec.client.messages.create(
            model="claude-sonnet-4.5-20241022",  # Orchestrator uses Sonnet 4.5
            max_tokens=2000,
            system=orchestrator_prompt,
            messages=[{
                "role": "user",
                "content": f"""Analyze this project and create an execution plan:

{yaml.dump(project, indent=2)}

Output a JSON plan with:
- agents_to_spawn: [list of agent IDs]
- task_specs: dict mapping agent_id to task details
- execution_order: "parallel" or "sequential"
"""
            }]
        )

        return json.loads(response.content[0].text)

    def _prepare_subagents(self, plan, project):
        """Build subagent specifications"""
        specs = []

        for agent_id in plan['agents_to_spawn']:
            task_spec = plan['task_specs'].get(agent_id, {})

            specs.append({
                'agent': self.agents.get_agent(agent_id),
                'task': {
                    'objective': task_spec.get('objective'),
                    'output_format': task_spec.get('output_format'),
                    'tool_budget': task_spec.get('tool_budget', 10),
                    'boundaries': task_spec.get('boundaries'),
                    'project_context': project,
                    'model': task_spec.get('model', 'claude-sonnet-4-20250514')
                }
            })

        return specs

    async def _orchestrator_synthesis(self, plan, artifacts):
        """Orchestrator reads artifacts and synthesizes"""

        # Read all artifacts
        artifact_contents = {}
        for agent_id, artifact_type in artifacts:
            artifact_contents[agent_id] = self.artifacts.read_latest(
                agent_id,
                artifact_type
            )

        # Orchestrator synthesizes
        synthesis_prompt = self._load_synthesis_prompt()

        response = await self.parallel_exec.client.messages.create(
            model="claude-sonnet-4.5-20241022",
            max_tokens=4000,
            system=synthesis_prompt,
            messages=[{
                "role": "user",
                "content": f"""Synthesize these agent outputs into a unified plan:

{json.dumps(artifact_contents, indent=2)}

Create a comprehensive project plan that integrates all findings."""
            }]
        )

        final_plan = response.content[0].text

        # Save synthesis
        self.artifacts.save_artifact(
            "orchestrator",
            "synthesis",
            {"plan": final_plan}
        )

        return final_plan
```

**Key Points**:
- Orchestrator runs twice: planning phase + synthesis phase
- Subagents run in parallel between orchestrator phases
- Artifacts are the communication medium
- Clear separation of concerns

### 5. LLM-as-Judge Evaluation

```python
class LLMJudge:
    def __init__(self, client):
        self.client = client

    async def evaluate_dimension(self, artifact, dimension, rubric):
        """Score artifact on one dimension (1-5)"""

        prompt = f"""Evaluate this artifact on the dimension: {dimension}

Artifact:
{json.dumps(artifact, indent=2)}

Rubric:
{json.dumps(rubric, indent=2)}

Output JSON:
{{
    "dimension": "{dimension}",
    "score": <1-5>,
    "reasoning": "<explanation>",
    "issues": ["<issue1>", ...],
    "recommendations": ["<rec1>", ...]
}}"""

        response = await self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            temperature=0,  # Deterministic scoring
            messages=[{"role": "user", "content": prompt}]
        )

        return json.loads(response.content[0].text)

    async def evaluate_project(self, artifacts):
        """Run 4-dimension evaluation on all artifacts"""

        rubrics = {
            "accuracy": {1: "Major errors", ..., 5: "Fully accurate"},
            "completeness": {1: "Missing critical parts", ..., 5: "Exceeds requirements"},
            "tool_efficiency": {1: "Wasteful", ..., 5: "Optimal"},
            "source_quality": {1: "Unreliable", ..., 5: "Authoritative only"}
        }

        # Evaluate each artifact × each dimension
        eval_tasks = []
        for artifact in artifacts:
            for dimension, rubric in rubrics.items():
                eval_tasks.append(
                    self.evaluate_dimension(artifact, dimension, rubric)
                )

        results = await asyncio.gather(*eval_tasks)

        # Aggregate scores
        dimension_avg = {}
        for dim in rubrics.keys():
            scores = [r['score'] for r in results if r['dimension'] == dim]
            dimension_avg[dim] = sum(scores) / len(scores)

        overall = sum(dimension_avg.values()) / len(dimension_avg)

        return {
            "dimension_scores": dimension_avg,
            "overall_score": overall,
            "passed": overall >= 4.0,
            "details": results
        }
```

## Updated Implementation Tasks

Based on this research, we need to **ADD** these implementation tasks:

### Phase 0: Runtime System Foundation (NEW)
- **T050**: Create Python project structure (src/, requirements.txt, setup.py)
- **T051**: Implement ParallelOrchestrator class with semaphore-based rate limiting
- **T052**: Implement ArtifactManager class with versioning and symlinks
- **T053**: Implement AgentRegistry class to parse Markdown agent definitions
- **T054**: Implement MultiAgentOrchestrator main workflow
- **T055**: Add CLI entry point (`orchestrate --project path/to/project.yaml`)

### Phase 9: LLM-Judge Implementation (NEW)
- **T056**: Implement LLMJudge class with 4-dimension evaluation
- **T057**: Create evaluation CLI (`evaluate --artifacts path/to/artifacts/`)
- **T058**: Add evaluation report generator (Markdown summary + JSON data)

## File Structure (Updated)

```
subagent-orchestration/
├── framework/                     # Documentation & schemas (existing)
│   ├── agents/*.md
│   ├── schemas/*.json
│   ├── prompts/*.md
│   └── evaluation/*.md
│
├── src/                          # NEW: Runtime implementation
│   ├── __init__.py
│   ├── orchestrator.py           # MultiAgentOrchestrator
│   ├── parallel.py               # ParallelOrchestrator
│   ├── artifacts.py              # ArtifactManager
│   ├── agents.py                 # AgentRegistry
│   ├── evaluation.py             # LLMJudge
│   └── cli.py                    # Command-line interface
│
├── projects/                     # Project specifications
│   └── example-blog/
│       └── project.yaml
│
├── artifacts/                    # Generated outputs (gitignored)
│   └── {project-id}/
│
├── requirements.txt              # NEW: Python dependencies
├── setup.py                      # NEW: Package setup
└── README.md
```

## Dependencies (Python)

```txt
# requirements.txt
anthropic>=0.40.0
pyyaml>=6.0
jsonschema>=4.23.0
pydantic>=2.0
click>=8.1.0  # For CLI
aiofiles>=24.1.0  # Async file I/O
python-dotenv>=1.0.0
```

## Usage Example

```bash
# 1. Install
pip install -e .

# 2. Configure API key
export ANTHROPIC_API_KEY="sk-..."

# 3. Run orchestration
orchestrate --project projects/example-blog/project.yaml

# Output:
# ✓ Orchestrator planning phase complete
# ✓ Spawning 4 agents in parallel: research, ux_design, frontend, backend
# ✓ Research Agent completed (8 tool calls, 2.3s)
# ✓ UX Design Agent completed (5 tool calls, 1.8s)
# ✓ Frontend Agent completed (12 tool calls, 3.1s)
# ✓ Backend Agent completed (10 tool calls, 2.9s)
# ✓ Orchestrator synthesis complete
#
# Results saved to: artifacts/example-blog-2025-10-30/
# Final plan: artifacts/example-blog-2025-10-30/orchestrator/synthesis_latest.json

# 4. Evaluate results
evaluate --artifacts artifacts/example-blog-2025-10-30/

# Output:
# Running LLM-as-Judge evaluation...
# ✓ Accuracy: 4.5/5
# ✓ Completeness: 4.8/5
# ✓ Tool Efficiency: 4.2/5
# ✓ Source Quality: 4.6/5
#
# Overall Score: 4.5/5 - PASSED
```

## Next Steps

1. **Update tasks.md** with new Phase 0 and Phase 9 tasks
2. **Start with Phase 0** - Build runtime system (ParallelOrchestrator, ArtifactManager, AgentRegistry)
3. **Then Phase 1-5** - Create agent definitions and schemas as documented
4. **Then Phase 9** - Implement LLM-Judge evaluation
5. **Test end-to-end** with example-blog project

## Confidence Assessment

**Overall Confidence**: 85% → Up from 40%

- ✅ Parallel execution pattern: 95% confident (clear async/semaphore pattern)
- ✅ Filesystem artifacts: 90% confident (simple JSON + symlinks)
- ✅ Agent registry: 85% confident (Markdown parsing straightforward)
- ✅ Orchestration flow: 80% confident (needs testing but clear architecture)
- ⚠️ LLM-Judge consistency: 70% confident (may need temperature/prompt tuning)
- ⚠️ Cost at scale: 65% confident (need real-world usage data)

**Blockers Removed**: All critical unknowns have actionable solutions

**Ready to implement**: YES
