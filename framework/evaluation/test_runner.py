#!/usr/bin/env python3
"""
Test Case Runner
Version: 1.0.0

Runs orchestration test cases and evaluates all artifacts.

Usage:
    python test_runner.py TC-001-simple-blog
    python test_runner.py TC-001-simple-blog --artifacts-dir artifacts/TC-001/
    python test_runner.py TC-001-simple-blog --skip-orchestration
"""

import argparse
import json
import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import sys

from llm_judge import LLMJudgeEvaluator, ArtifactEvaluation


class TestCaseRunner:
    """Runs test cases and orchestrates artifact evaluation."""

    def __init__(
        self,
        test_cases_dir: str = "framework/evaluation/tests/",
        rubrics_dir: str = "framework/evaluation/",
        api_key: Optional[str] = None
    ):
        """
        Initialize test case runner.

        Args:
            test_cases_dir: Directory containing test case YAML files
            rubrics_dir: Directory containing rubric markdown files
            api_key: Anthropic API key (or set ANTHROPIC_API_KEY env var)
        """
        self.test_cases_dir = Path(test_cases_dir)
        self.rubrics_dir = Path(rubrics_dir)
        self.evaluator = LLMJudgeEvaluator(api_key=api_key, rubrics_dir=rubrics_dir)

    def load_test_case(self, test_case_id: str) -> Dict[str, Any]:
        """
        Load test case YAML file.

        Args:
            test_case_id: Test case ID (e.g., "TC-001" or "TC-001-simple-blog")

        Returns:
            Test case dictionary
        """
        # Try exact match first
        test_case_path = self.test_cases_dir / f"{test_case_id}.yaml"

        if not test_case_path.exists():
            # Try with wildcards
            matches = list(self.test_cases_dir.glob(f"{test_case_id}*.yaml"))
            if not matches:
                raise FileNotFoundError(f"Test case not found: {test_case_id}")
            test_case_path = matches[0]

        with open(test_case_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def find_artifacts(self, artifacts_dir: str) -> List[Path]:
        """
        Find all artifact JSON files in directory.

        Args:
            artifacts_dir: Directory containing artifact files

        Returns:
            List of artifact file paths
        """
        artifacts_path = Path(artifacts_dir)
        if not artifacts_path.exists():
            raise FileNotFoundError(f"Artifacts directory not found: {artifacts_dir}")

        # Find all JSON files except evaluations
        artifacts = []
        for json_file in artifacts_path.glob("*.json"):
            if "evaluation" not in json_file.name:
                artifacts.append(json_file)

        return sorted(artifacts)

    def extract_delegation(
        self,
        test_case: Dict[str, Any],
        agent_role: str
    ) -> Dict[str, Any]:
        """
        Extract delegation for specific agent from test case.

        Args:
            test_case: Test case dictionary
            agent_role: Agent role (e.g., "research", "frontend_developer")

        Returns:
            Delegation dictionary
        """
        expected_outputs = test_case.get("expected_outputs", {})

        # Find agent in expected outputs
        agent_key = f"{agent_role}_agent" if not agent_role.endswith("_agent") else agent_role

        if agent_key not in expected_outputs:
            # Try without "_agent" suffix
            agent_key = agent_role.replace("_agent", "")
            if agent_key not in expected_outputs:
                return {
                    "objective": f"Task for {agent_role}",
                    "output_format": "Not specified in test case",
                    "tool_budget": "Not specified"
                }

        agent_spec = expected_outputs[agent_key]

        # Extract tool budget from agents_to_spawn
        tool_budget = "Not specified"
        agents_to_spawn = test_case.get("expected_orchestration", {}).get("agents_to_spawn", {})
        for agent_list in [agents_to_spawn.get("required", []), agents_to_spawn.get("optional", [])]:
            for agent_def in agent_list:
                if agent_def.get("agent") == agent_role or agent_def.get("agent") == agent_key:
                    tool_budget = f"{agent_def.get('typical_tool_budget', 'unknown')} typical"
                    break

        return {
            "objective": agent_spec.get("deliverables", ["Not specified"])[0],
            "output_format": f"See test case expected_outputs.{agent_key}",
            "tool_budget": tool_budget,
            "deliverables": agent_spec.get("deliverables", [])
        }

    def load_tool_log(self, artifact_path: Path) -> Optional[Dict[str, Any]]:
        """
        Load tool usage log for artifact (if exists).

        Args:
            artifact_path: Path to artifact JSON

        Returns:
            Tool log dictionary or None
        """
        # Look for tool log file (e.g., research-artifact-tool-log.json)
        tool_log_path = artifact_path.parent / artifact_path.name.replace(".json", "-tool-log.json")

        if tool_log_path.exists():
            with open(tool_log_path, 'r', encoding='utf-8') as f:
                return json.load(f)

        return None

    def evaluate_artifacts(
        self,
        test_case: Dict[str, Any],
        artifacts_dir: str
    ) -> Dict[str, ArtifactEvaluation]:
        """
        Evaluate all artifacts for a test case.

        Args:
            test_case: Test case dictionary
            artifacts_dir: Directory containing artifact files

        Returns:
            Dictionary of agent_role -> ArtifactEvaluation
        """
        artifacts = self.find_artifacts(artifacts_dir)

        if not artifacts:
            raise ValueError(f"No artifacts found in {artifacts_dir}")

        print(f"\nFound {len(artifacts)} artifacts to evaluate:")
        for artifact in artifacts:
            print(f"  - {artifact.name}")

        results = {}

        for artifact_path in artifacts:
            # Skip orchestrator plan for now (evaluated separately)
            if "orchestrator" in artifact_path.name:
                continue

            # Load artifact to get agent role
            with open(artifact_path, 'r', encoding='utf-8') as f:
                artifact = json.load(f)

            agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")

            print(f"\nEvaluating {agent_role}...")

            # Extract delegation from test case
            delegation = self.extract_delegation(test_case, agent_role)

            # Load tool log if available
            tool_log = self.load_tool_log(artifact_path)

            # Evaluate artifact
            evaluation = self.evaluator.evaluate_artifact(
                artifact_path=str(artifact_path),
                delegation=delegation,
                tool_log=tool_log
            )

            results[agent_role] = evaluation

            print(f"  Accuracy:        {evaluation.accuracy.score}/5")
            print(f"  Completeness:    {evaluation.completeness.score}/5")
            print(f"  Tool Efficiency: {evaluation.tool_efficiency.score}/5")
            print(f"  Source Quality:  {evaluation.source_quality.score}/5")
            print(f"  Weighted Score:  {evaluation.weighted_score}/5.0")

            # Save individual evaluation
            eval_path = artifact_path.parent / artifact_path.name.replace(".json", "-evaluation.json")
            with open(eval_path, 'w', encoding='utf-8') as f:
                json.dump(self.evaluator.evaluation_to_dict(evaluation), f, indent=2)

            print(f"  Saved to: {eval_path.name}")

        return results

    def calculate_overall_score(
        self,
        evaluations: Dict[str, ArtifactEvaluation],
        orchestrator_score: float = 4.0  # Default if orchestrator not evaluated
    ) -> float:
        """
        Calculate overall test case score.

        Args:
            evaluations: Dictionary of agent evaluations
            orchestrator_score: Orchestrator synthesis score

        Returns:
            Overall score (1-5)
        """
        agent_scores = [eval.weighted_score for eval in evaluations.values()]

        overall = (sum(agent_scores) + orchestrator_score) / (len(agent_scores) + 1)

        return round(overall, 2)

    def check_red_flags(
        self,
        evaluations: Dict[str, ArtifactEvaluation],
        test_case: Dict[str, Any]
    ) -> Dict[str, List[str]]:
        """
        Check for red flags in evaluations.

        Args:
            evaluations: Dictionary of agent evaluations
            test_case: Test case dictionary

        Returns:
            Dictionary with critical, major, minor red flags
        """
        red_flags = {
            "critical": [],
            "major": [],
            "minor": []
        }

        for agent_role, evaluation in evaluations.items():
            # Critical: Accuracy score 1-2, hallucinations
            if evaluation.accuracy.score <= 2:
                red_flags["critical"].append(
                    f"{agent_role}: Accuracy score {evaluation.accuracy.score}/5 (unacceptable)"
                )

            # Check for hallucinations in details
            if "hallucinated" in str(evaluation.accuracy.details).lower():
                red_flags["critical"].append(f"{agent_role}: Hallucinated sources detected")

            if "dangerous" in evaluation.accuracy.rationale.lower():
                red_flags["critical"].append(f"{agent_role}: Dangerous recommendations")

            # Major: Completeness score 2, significant gaps
            if evaluation.completeness.score == 2:
                red_flags["major"].append(
                    f"{agent_role}: Completeness score 2/5 (major gaps)"
                )

            # Major: Tool budget exceeded by >100%
            tool_stats = evaluation.tool_efficiency.details.get("tool_usage_stats", {})
            if tool_stats.get("percentage_of_typical", 100) > 200:
                red_flags["major"].append(
                    f"{agent_role}: Tool budget exceeded by {tool_stats['percentage_of_typical'] - 100}%"
                )

            # Minor: 1-2 factual errors
            errors = evaluation.accuracy.details.get("factual_errors_found", [])
            if 1 <= len(errors) <= 2:
                red_flags["minor"].append(
                    f"{agent_role}: {len(errors)} minor factual inaccuracies"
                )

            # Minor: Completeness gaps
            gaps = evaluation.completeness.details.get("gaps_identified", [])
            if 1 <= len(gaps) <= 2:
                red_flags["minor"].append(
                    f"{agent_role}: {len(gaps)} minor completeness gaps"
                )

        return red_flags

    def run_test_case(
        self,
        test_case_id: str,
        artifacts_dir: str,
        skip_orchestration: bool = False
    ) -> Dict[str, Any]:
        """
        Run complete test case evaluation.

        Args:
            test_case_id: Test case ID
            artifacts_dir: Directory containing artifacts
            skip_orchestration: If True, skip running orchestration (artifacts must exist)

        Returns:
            Complete test results dictionary
        """
        print(f"\n{'='*60}")
        print(f"Running Test Case: {test_case_id}")
        print(f"{'='*60}")

        # Load test case
        test_case = self.load_test_case(test_case_id)
        print(f"\nTest Case: {test_case['test_case_name']}")
        print(f"Complexity: {test_case['complexity']}")
        print(f"Project Type: {test_case['project_type']}")

        # Run orchestration (if not skipped)
        if not skip_orchestration:
            print("\n[SKIPPED] Orchestration not implemented yet")
            print("Please provide artifacts directory with --artifacts-dir")
            # TODO: Implement orchestration execution
            # orchestration_results = run_orchestration(test_case)

        # Evaluate artifacts
        print(f"\n{'='*60}")
        print("Evaluating Artifacts")
        print(f"{'='*60}")

        evaluations = self.evaluate_artifacts(test_case, artifacts_dir)

        # Calculate overall score
        overall_score = self.calculate_overall_score(evaluations)

        # Check red flags
        red_flags = self.check_red_flags(evaluations, test_case)

        # Determine pass/fail
        pass_criteria_met = (
            overall_score >= 4.0 and
            all(e.accuracy.score >= 4 for e in evaluations.values()) and
            all(e.completeness.score >= 4 for e in evaluations.values()) and
            len(red_flags["critical"]) == 0
        )

        # Print summary
        print(f"\n{'='*60}")
        print("Test Case Results")
        print(f"{'='*60}")

        for agent_role, evaluation in evaluations.items():
            print(f"\n{agent_role}:")
            print(f"  Weighted Score: {evaluation.weighted_score}/5.0")
            print(f"  Accuracy:       {evaluation.accuracy.score}/5")
            print(f"  Completeness:   {evaluation.completeness.score}/5")
            print(f"  Tool Efficiency:{evaluation.tool_efficiency.score}/5")
            print(f"  Source Quality: {evaluation.source_quality.score}/5")

        print(f"\n{'='*60}")
        print(f"Overall Score: {overall_score}/5.0")
        print(f"Status: {'✅ PASS' if pass_criteria_met else '❌ FAIL'}")
        print(f"{'='*60}")

        # Print red flags
        if red_flags["critical"]:
            print("\n❌ CRITICAL RED FLAGS:")
            for flag in red_flags["critical"]:
                print(f"  - {flag}")

        if red_flags["major"]:
            print("\n⚠️  MAJOR RED FLAGS:")
            for flag in red_flags["major"]:
                print(f"  - {flag}")

        if red_flags["minor"]:
            print("\n⚡ MINOR ISSUES:")
            for flag in red_flags["minor"]:
                print(f"  - {flag}")

        # Compile results
        results = {
            "test_case_id": test_case_id,
            "test_case_name": test_case["test_case_name"],
            "execution_date": datetime.now().isoformat(),
            "evaluations": {
                agent_role: self.evaluator.evaluation_to_dict(evaluation)
                for agent_role, evaluation in evaluations.items()
            },
            "overall_score": overall_score,
            "pass_status": "pass" if pass_criteria_met else "fail",
            "red_flags": red_flags,
            "summary": {
                "agents_evaluated": len(evaluations),
                "average_accuracy": round(sum(e.accuracy.score for e in evaluations.values()) / len(evaluations), 2),
                "average_completeness": round(sum(e.completeness.score for e in evaluations.values()) / len(evaluations), 2),
                "average_tool_efficiency": round(sum(e.tool_efficiency.score for e in evaluations.values()) / len(evaluations), 2),
                "average_source_quality": round(sum(e.source_quality.score for e in evaluations.values()) / len(evaluations), 2)
            }
        }

        # Save results
        results_path = Path(artifacts_dir) / "test-results.json"
        with open(results_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2)

        print(f"\nResults saved to: {results_path}")

        return results


def main():
    parser = argparse.ArgumentParser(
        description="Run orchestration test case evaluation"
    )
    parser.add_argument(
        "test_case_id",
        help="Test case ID (e.g., TC-001 or TC-001-simple-blog)"
    )
    parser.add_argument(
        "--artifacts-dir",
        default="artifacts/",
        help="Directory containing artifact files (default: artifacts/)"
    )
    parser.add_argument(
        "--skip-orchestration",
        action="store_true",
        help="Skip orchestration execution (artifacts must exist)"
    )
    parser.add_argument(
        "--test-cases-dir",
        default="framework/evaluation/tests/",
        help="Directory containing test case YAML files"
    )
    parser.add_argument(
        "--rubrics-dir",
        default="framework/evaluation/",
        help="Directory containing rubric markdown files"
    )

    args = parser.parse_args()

    # Construct artifacts directory path if not absolute
    artifacts_dir = args.artifacts_dir
    if not Path(artifacts_dir).is_absolute():
        # Try test_case_id-based path
        artifacts_dir = f"{args.artifacts_dir}{args.test_case_id}/"

    runner = TestCaseRunner(
        test_cases_dir=args.test_cases_dir,
        rubrics_dir=args.rubrics_dir
    )

    try:
        results = runner.run_test_case(
            test_case_id=args.test_case_id,
            artifacts_dir=artifacts_dir,
            skip_orchestration=args.skip_orchestration
        )

        # Exit with appropriate code
        sys.exit(0 if results["pass_status"] == "pass" else 1)

    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
