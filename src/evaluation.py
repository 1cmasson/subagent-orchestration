"""LLM-as-judge evaluation system."""

import json
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from anthropic import Anthropic
import aiofiles


class LLMJudge:
    """Evaluates agent artifacts using LLM-as-judge with 4-dimension rubrics.

    Implements separate evaluations per dimension (accuracy, completeness,
    tool efficiency, source quality) for consistency and reliability.
    """

    def __init__(
        self,
        api_key: str,
        rubrics_path: str = "./framework/evaluation",
        model: str = "claude-sonnet-4-20250514"
    ):
        """Initialize LLM judge.

        Args:
            api_key: Anthropic API key
            rubrics_path: Path to evaluation rubrics directory
            model: Claude model to use for evaluation
        """
        self.client = Anthropic(api_key=api_key)
        self.rubrics_path = Path(rubrics_path)
        self.model = model
        self.rubrics = {}

    async def load_rubrics(self) -> Dict[str, str]:
        """Load evaluation rubrics from Markdown files.

        Returns:
            Dictionary mapping dimension to rubric content
        """
        rubric_files = {
            'accuracy': 'accuracy-rubric.md',
            'completeness': 'completeness-rubric.md',
            'tool_efficiency': 'tool-efficiency-rubric.md',
            'source_quality': 'source-quality-rubric.md'
        }

        for dimension, filename in rubric_files.items():
            filepath = self.rubrics_path / filename
            if filepath.exists():
                async with aiofiles.open(filepath, 'r') as f:
                    self.rubrics[dimension] = await f.read()
            else:
                print(f"[Warning] Rubric not found: {filepath}")

        return self.rubrics

    async def evaluate_artifact(
        self,
        artifact: Dict[str, Any],
        expected_objective: str
    ) -> Dict[str, Any]:
        """Evaluate single artifact across 4 dimensions.

        Args:
            artifact: Artifact to evaluate
            expected_objective: Expected objective for the agent

        Returns:
            Evaluation results with scores per dimension
        """
        if not self.rubrics:
            await self.load_rubrics()

        scores = {}
        rationales = {}

        # Evaluate each dimension separately
        for dimension in ['accuracy', 'completeness', 'tool_efficiency', 'source_quality']:
            score, rationale = await self._evaluate_dimension(
                artifact,
                dimension,
                expected_objective
            )
            scores[dimension] = score
            rationales[dimension] = rationale

        return {
            'scores': scores,
            'rationales': rationales,
            'average_score': self.aggregate_scores(scores),
            'pass': self.aggregate_scores(scores) >= 4.0
        }

    async def _evaluate_dimension(
        self,
        artifact: Dict[str, Any],
        dimension: str,
        expected_objective: str
    ) -> Tuple[float, str]:
        """Evaluate artifact on single dimension.

        Args:
            artifact: Artifact to evaluate
            dimension: Dimension to evaluate
            expected_objective: Expected objective

        Returns:
            Tuple of (score, rationale)
        """
        rubric = self.rubrics.get(dimension, '')
        if not rubric:
            return 0.0, "Rubric not found"

        # Build evaluation prompt
        prompt = self._build_evaluation_prompt(
            artifact,
            dimension,
            rubric,
            expected_objective
        )

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )

            content = response.content[0].text
            score, rationale = self._parse_evaluation_response(content)
            return score, rationale

        except Exception as e:
            return 0.0, f"Evaluation error: {str(e)}"

    def _build_evaluation_prompt(
        self,
        artifact: Dict[str, Any],
        dimension: str,
        rubric: str,
        expected_objective: str
    ) -> str:
        """Build evaluation prompt for LLM judge.

        Args:
            artifact: Artifact to evaluate
            dimension: Dimension being evaluated
            rubric: Rubric content
            expected_objective: Expected objective

        Returns:
            Formatted evaluation prompt
        """
        artifact_json = json.dumps(artifact, indent=2)

        prompt = f"""You are an expert evaluator assessing agent performance using structured rubrics.

**Dimension**: {dimension}

**Rubric**:
{rubric}

**Expected Objective**:
{expected_objective}

**Agent Output**:
```json
{artifact_json}
```

**Task**: Evaluate the agent output on the {dimension} dimension according to the rubric. Provide:
1. A score from 1-5 based on the rubric criteria
2. A brief rationale (2-3 sentences) explaining your score

**Format your response as**:
Score: [1-5]
Rationale: [Your explanation]
"""

        return prompt

    def _parse_evaluation_response(self, content: str) -> Tuple[float, str]:
        """Parse evaluation response from LLM.

        Args:
            content: Response content

        Returns:
            Tuple of (score, rationale)
        """
        score = 0.0
        rationale = ""

        lines = content.strip().split('\n')
        for line in lines:
            if line.startswith('Score:'):
                try:
                    score_str = line.split(':', 1)[1].strip()
                    # Extract first number found
                    import re
                    match = re.search(r'(\d+(?:\.\d+)?)', score_str)
                    if match:
                        score = float(match.group(1))
                except (ValueError, IndexError):
                    pass
            elif line.startswith('Rationale:'):
                rationale = line.split(':', 1)[1].strip()

        # If rationale is empty, capture remaining lines
        if not rationale:
            rationale_start = content.find('Rationale:')
            if rationale_start != -1:
                rationale = content[rationale_start + len('Rationale:'):].strip()

        return score, rationale

    def aggregate_scores(self, scores: Dict[str, float]) -> float:
        """Aggregate scores across dimensions.

        Args:
            scores: Dictionary of dimension scores

        Returns:
            Average score
        """
        if not scores:
            return 0.0

        valid_scores = [s for s in scores.values() if s > 0]
        return sum(valid_scores) / len(valid_scores) if valid_scores else 0.0

    def generate_report(
        self,
        evaluation_results: Dict[str, Any],
        output_format: str = 'json'
    ) -> str:
        """Generate evaluation report.

        Args:
            evaluation_results: Results from evaluate_artifact
            output_format: 'json' or 'markdown'

        Returns:
            Formatted report string
        """
        if output_format == 'json':
            return json.dumps(evaluation_results, indent=2)

        elif output_format == 'markdown':
            report = ["# Evaluation Report\n"]

            report.append(f"**Overall Score**: {evaluation_results['average_score']:.1f}/5.0")
            report.append(f"**Pass/Fail**: {'✅ PASS' if evaluation_results['pass'] else '❌ FAIL'}\n")

            report.append("## Scores by Dimension\n")
            for dimension, score in evaluation_results['scores'].items():
                report.append(f"- **{dimension.replace('_', ' ').title()}**: {score:.1f}/5.0")

            report.append("\n## Rationales\n")
            for dimension, rationale in evaluation_results['rationales'].items():
                report.append(f"### {dimension.replace('_', ' ').title()}")
                report.append(f"{rationale}\n")

            return "\n".join(report)

        return str(evaluation_results)

    async def create_summary_report(
        self,
        artifact_evaluations: List[Dict[str, Any]],
        output_path: Path
    ) -> Path:
        """Create summary report for multiple artifact evaluations.

        Args:
            artifact_evaluations: List of evaluation results
            output_path: Path to save report

        Returns:
            Path to saved report
        """
        total_artifacts = len(artifact_evaluations)
        passed = sum(1 for e in artifact_evaluations if e.get('pass', False))
        failed = total_artifacts - passed

        avg_scores = {}
        for dimension in ['accuracy', 'completeness', 'tool_efficiency', 'source_quality']:
            scores = [e['scores'].get(dimension, 0) for e in artifact_evaluations]
            avg_scores[dimension] = sum(scores) / len(scores) if scores else 0

        overall_avg = sum(avg_scores.values()) / len(avg_scores) if avg_scores else 0

        # Generate Markdown report
        report = ["# Multi-Agent Evaluation Summary\n"]
        report.append(f"**Total Artifacts**: {total_artifacts}")
        report.append(f"**Passed**: {passed} ({passed/total_artifacts*100:.1f}%)")
        report.append(f"**Failed**: {failed} ({failed/total_artifacts*100:.1f}%)")
        report.append(f"**Overall Average**: {overall_avg:.2f}/5.0\n")

        report.append("## Average Scores by Dimension\n")
        report.append("| Dimension | Score |")
        report.append("|-----------|-------|")
        for dimension, score in avg_scores.items():
            report.append(f"| {dimension.replace('_', ' ').title()} | {score:.2f} |")

        report.append("\n## Per-Agent Results\n")
        for i, eval_result in enumerate(artifact_evaluations, 1):
            agent_id = eval_result.get('agent_id', f'Agent {i}')
            status = '✅ PASS' if eval_result.get('pass') else '❌ FAIL'
            avg = eval_result.get('average_score', 0)

            report.append(f"### {agent_id} - {status} ({avg:.1f}/5.0)\n")

            for dimension, score in eval_result.get('scores', {}).items():
                report.append(f"- **{dimension.replace('_', ' ').title()}**: {score:.1f}/5.0")

            report.append("")

        report.append("\n## Recommendations\n")
        if overall_avg >= 4.0:
            report.append("✅ All agents meet quality thresholds. Ready for deployment.")
        else:
            report.append("⚠️ Some agents below quality threshold (4.0). Review failing dimensions:")
            for dimension, score in avg_scores.items():
                if score < 4.0:
                    report.append(f"- {dimension.replace('_', ' ').title()}: {score:.2f}/5.0 - Needs improvement")

        # Save report
        output_path.parent.mkdir(parents=True, exist_ok=True)
        async with aiofiles.open(output_path, 'w') as f:
            await f.write("\n".join(report))

        # Also save JSON version
        json_path = output_path.with_suffix('.json')
        async with aiofiles.open(json_path, 'w') as f:
            await f.write(json.dumps({
                'summary': {
                    'total': total_artifacts,
                    'passed': passed,
                    'failed': failed,
                    'overall_average': overall_avg
                },
                'average_scores': avg_scores,
                'evaluations': artifact_evaluations
            }, indent=2))

        print(f"[Evaluation] Reports saved to {output_path} and {json_path}")
        return output_path
