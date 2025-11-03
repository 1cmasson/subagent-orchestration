#!/usr/bin/env python3
"""
LLM-as-Judge Evaluator
Version: 1.0.0

Evaluates agent artifacts using Claude as a judge across four dimensions:
- Accuracy: Factual correctness and reliability
- Completeness: Schema compliance and deliverable coverage
- Tool Efficiency: Effective tool usage within budget
- Source Quality: Authority and credibility of sources

Usage:
    from llm_judge import LLMJudgeEvaluator

    evaluator = LLMJudgeEvaluator(api_key="your-key")
    result = evaluator.evaluate_artifact(
        artifact_path="artifacts/research-artifact.json",
        delegation=delegation_dict,
        rubrics_dir="framework/evaluation/"
    )
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional, Any, Literal
from dataclasses import dataclass, asdict
import anthropic
from datetime import datetime


@dataclass
class DimensionScore:
    """Score for a single evaluation dimension."""
    score: int  # 1-5
    rationale: str
    confidence: Literal["high", "medium", "low"]
    details: Dict[str, Any]


@dataclass
class ArtifactEvaluation:
    """Complete evaluation result for an artifact."""
    agent_role: str
    artifact_path: str
    timestamp: str

    # Dimension scores
    accuracy: DimensionScore
    completeness: DimensionScore
    tool_efficiency: DimensionScore
    source_quality: DimensionScore

    # Calculated scores
    weighted_score: float
    dimension_weights: Dict[str, float]

    # Metadata
    model_used: str
    evaluation_duration_seconds: float


class LLMJudgeEvaluator:
    """LLM-as-judge evaluator using Claude for artifact assessment."""

    # Dimension weights
    DIMENSION_WEIGHTS = {
        "accuracy": 1.0,
        "completeness": 1.0,
        "tool_efficiency": 0.8,
        "source_quality": 0.9
    }

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "claude-sonnet-4-20250514",
        rubrics_dir: str = "framework/evaluation/"
    ):
        """
        Initialize LLM judge evaluator.

        Args:
            api_key: Anthropic API key (or set ANTHROPIC_API_KEY env var)
            model: Claude model to use for evaluation
            rubrics_dir: Directory containing rubric markdown files
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("Anthropic API key required (set ANTHROPIC_API_KEY or pass api_key)")

        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.model = model
        self.rubrics_dir = Path(rubrics_dir)

        # Load rubrics
        self.rubrics = self._load_rubrics()

    def _load_rubrics(self) -> Dict[str, str]:
        """Load evaluation rubrics from markdown files."""
        rubrics = {}
        rubric_files = {
            "accuracy": "accuracy-rubric.md",
            "completeness": "completeness-rubric.md",
            "tool_efficiency": "tool-efficiency-rubric.md",
            "source_quality": "source-quality-rubric.md"
        }

        for dimension, filename in rubric_files.items():
            rubric_path = self.rubrics_dir / filename
            if not rubric_path.exists():
                raise FileNotFoundError(f"Rubric not found: {rubric_path}")

            with open(rubric_path, 'r', encoding='utf-8') as f:
                rubrics[dimension] = f.read()

        return rubrics

    def evaluate_artifact(
        self,
        artifact_path: str,
        delegation: Dict[str, Any],
        tool_log: Optional[Dict[str, Any]] = None
    ) -> ArtifactEvaluation:
        """
        Evaluate an agent artifact across all dimensions.

        Args:
            artifact_path: Path to artifact JSON file
            delegation: Delegation dict with objective, output, budget, boundaries
            tool_log: Optional tool usage log for efficiency evaluation

        Returns:
            ArtifactEvaluation with scores for all dimensions
        """
        start_time = datetime.now()

        # Load artifact
        with open(artifact_path, 'r', encoding='utf-8') as f:
            artifact = json.load(f)

        agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")

        # Evaluate each dimension
        accuracy_score = self._evaluate_accuracy(artifact, delegation)
        completeness_score = self._evaluate_completeness(artifact, delegation)
        tool_efficiency_score = self._evaluate_tool_efficiency(artifact, delegation, tool_log)
        source_quality_score = self._evaluate_source_quality(artifact, delegation)

        # Calculate weighted score
        weighted_score = self._calculate_weighted_score(
            accuracy_score.score,
            completeness_score.score,
            tool_efficiency_score.score,
            source_quality_score.score
        )

        duration = (datetime.now() - start_time).total_seconds()

        return ArtifactEvaluation(
            agent_role=agent_role,
            artifact_path=artifact_path,
            timestamp=datetime.now().isoformat(),
            accuracy=accuracy_score,
            completeness=completeness_score,
            tool_efficiency=tool_efficiency_score,
            source_quality=source_quality_score,
            weighted_score=weighted_score,
            dimension_weights=self.DIMENSION_WEIGHTS,
            model_used=self.model,
            evaluation_duration_seconds=duration
        )

    def _evaluate_accuracy(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> DimensionScore:
        """Evaluate accuracy dimension using LLM judge."""

        prompt = self._build_accuracy_prompt(artifact, delegation)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse JSON response
        result = self._parse_llm_response(response.content[0].text)

        return DimensionScore(
            score=result["score"],
            rationale=result["rationale"],
            confidence=result["confidence"],
            details={
                "factual_errors_found": result.get("factual_errors_found", []),
                "verified_claims": result.get("verified_claims", [])
            }
        )

    def _evaluate_completeness(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> DimensionScore:
        """Evaluate completeness dimension using LLM judge."""

        prompt = self._build_completeness_prompt(artifact, delegation)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        result = self._parse_llm_response(response.content[0].text)

        return DimensionScore(
            score=result["score"],
            rationale=result["rationale"],
            confidence=result["confidence"],
            details={
                "missing_required_fields": result.get("missing_required_fields", []),
                "missing_deliverables": result.get("missing_deliverables", []),
                "gaps_identified": result.get("gaps_identified", []),
                "strengths": result.get("strengths", [])
            }
        )

    def _evaluate_tool_efficiency(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any],
        tool_log: Optional[Dict[str, Any]]
    ) -> DimensionScore:
        """Evaluate tool efficiency dimension using LLM judge."""

        if not tool_log:
            # If no tool log provided, return N/A or estimate from artifact
            return DimensionScore(
                score=3,
                rationale="Tool log not provided, unable to evaluate efficiency",
                confidence="low",
                details={"note": "Tool log required for accurate efficiency evaluation"}
            )

        prompt = self._build_tool_efficiency_prompt(artifact, delegation, tool_log)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        result = self._parse_llm_response(response.content[0].text)

        return DimensionScore(
            score=result["score"],
            rationale=result["rationale"],
            confidence=result["confidence"],
            details={
                "tool_usage_stats": result.get("tool_usage_stats", {}),
                "inefficiencies_found": result.get("inefficiencies_found", []),
                "efficiency_strengths": result.get("efficiency_strengths", [])
            }
        )

    def _evaluate_source_quality(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> DimensionScore:
        """Evaluate source quality dimension using LLM judge."""

        prompt = self._build_source_quality_prompt(artifact, delegation)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        result = self._parse_llm_response(response.content[0].text)

        return DimensionScore(
            score=result["score"],
            rationale=result["rationale"],
            confidence=result["confidence"],
            details={
                "source_breakdown": result.get("source_breakdown", {}),
                "currency_issues": result.get("currency_issues", []),
                "appropriateness_issues": result.get("appropriateness_issues", []),
                "red_flags": result.get("red_flags", []),
                "strengths": result.get("strengths", [])
            }
        )

    def _build_accuracy_prompt(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> str:
        """Build accuracy evaluation prompt for LLM judge."""

        agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")
        objective = delegation.get("objective", "Not specified")

        # Extract artifact content
        content = json.dumps(artifact.get("content", {}), indent=2)

        prompt = f"""You are evaluating the ACCURACY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {objective}

ARTIFACT CONTENT:
{content}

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

REQUIRED OUTPUT FORMAT (JSON only, no markdown):
{{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "factual_errors_found": [
    "<list any factual errors discovered>"
  ],
  "verified_claims": [
    "<list key claims that were verified as accurate>"
  ],
  "confidence": "<high/medium/low>"
}}

Provide your evaluation as valid JSON:"""

        return prompt

    def _build_completeness_prompt(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> str:
        """Build completeness evaluation prompt for LLM judge."""

        agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")
        objective = delegation.get("objective", "Not specified")
        output_format = delegation.get("output_format", "Not specified")

        content = json.dumps(artifact, indent=2)

        prompt = f"""You are evaluating the COMPLETENESS of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {objective}
Expected Output Format: {output_format}

ARTIFACT CONTENT:
{content}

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

REQUIRED OUTPUT FORMAT (JSON only, no markdown):
{{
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
}}

Provide your evaluation as valid JSON:"""

        return prompt

    def _build_tool_efficiency_prompt(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any],
        tool_log: Dict[str, Any]
    ) -> str:
        """Build tool efficiency evaluation prompt for LLM judge."""

        agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")
        objective = delegation.get("objective", "Not specified")
        tool_budget = delegation.get("tool_budget", "Not specified")

        tool_log_str = json.dumps(tool_log, indent=2)

        prompt = f"""You are evaluating the TOOL EFFICIENCY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {objective}
Tool Budget: {tool_budget}

ACTUAL TOOL USAGE:
{tool_log_str}

TOOL EFFICIENCY RUBRIC:
- Score 5: Within typical budget (70-100%), purposeful calls, high information gain
- Score 4: Slightly over typical (100-120%), 1-2 redundant calls, comprehensive results
- Score 3: 120-150% over budget OR under with gaps, 2-3 redundant calls
- Score 2: 150-200% over OR minimal with major gaps, 4-5+ redundant calls
- Score 1: 200%+ over budget OR almost no usage, most calls redundant/wasteful

EVALUATION INSTRUCTIONS:
1. Calculate tool usage percentage vs typical budget
2. Identify redundant or low-value tool calls
3. Assess if parallel calls were used effectively
4. Evaluate search query strategy (broad → narrow)
5. Determine if tool usage translated to quality output
6. Consider: Could same results be achieved with fewer calls?
7. Consider: Are there gaps that warrant more calls?

REQUIRED OUTPUT FORMAT (JSON only, no markdown):
{{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "tool_usage_stats": {{
    "total_calls": <number>,
    "typical_budget": <number>,
    "percentage_of_typical": <number>,
    "budget_status": "<within/slightly_over/significantly_over/underutilized>"
  }},
  "inefficiencies_found": [
    "<list redundant or wasteful tool calls>"
  ],
  "efficiency_strengths": [
    "<list effective tool usage patterns>"
  ],
  "could_improve_by": "<specific suggestions>",
  "confidence": "<high/medium/low>"
}}

Provide your evaluation as valid JSON:"""

        return prompt

    def _build_source_quality_prompt(
        self,
        artifact: Dict[str, Any],
        delegation: Dict[str, Any]
    ) -> str:
        """Build source quality evaluation prompt for LLM judge."""

        agent_role = artifact.get("metadata", {}).get("agent_role", "unknown")
        objective = delegation.get("objective", "Not specified")

        # Extract sources from artifact
        sources = artifact.get("content", {}).get("sources", [])
        sources_str = json.dumps(sources, indent=2)

        prompt = f"""You are evaluating the SOURCE QUALITY of an agent artifact on a scale of 1-5.

Artifact Type: {agent_role}
Expected Objective: {objective}

ARTIFACT SOURCES:
{sources_str}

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

4. Check for red flags:
   - Hallucinated sources (URLs 404, libraries don't exist)
   - Source cited but claim contradicts source
   - Vague attributions ("experts say" with no source)

REQUIRED OUTPUT FORMAT (JSON only, no markdown):
{{
  "score": <1-5>,
  "rationale": "<explain why this score>",
  "source_breakdown": {{
    "total_sources": <number>,
    "authoritative_primary": <number>,
    "authoritative_secondary": <number>,
    "credible_nonauthoritative": <number>,
    "questionable": <number>,
    "unreliable": <number>
  }},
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
}}

Provide your evaluation as valid JSON:"""

        return prompt

    def _parse_llm_response(self, response_text: str) -> Dict[str, Any]:
        """Parse JSON response from LLM judge."""
        # Remove markdown code blocks if present
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0]
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0]

        try:
            return json.loads(response_text.strip())
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse LLM response as JSON: {e}\nResponse: {response_text}")

    def _calculate_weighted_score(
        self,
        accuracy: int,
        completeness: int,
        tool_efficiency: int,
        source_quality: int
    ) -> float:
        """Calculate weighted score across all dimensions."""
        weighted_sum = (
            accuracy * self.DIMENSION_WEIGHTS["accuracy"] +
            completeness * self.DIMENSION_WEIGHTS["completeness"] +
            tool_efficiency * self.DIMENSION_WEIGHTS["tool_efficiency"] +
            source_quality * self.DIMENSION_WEIGHTS["source_quality"]
        )

        total_weight = sum(self.DIMENSION_WEIGHTS.values())

        return round(weighted_sum / total_weight, 2)

    def evaluation_to_dict(self, evaluation: ArtifactEvaluation) -> Dict[str, Any]:
        """Convert ArtifactEvaluation to dictionary for serialization."""
        return {
            "agent_role": evaluation.agent_role,
            "artifact_path": evaluation.artifact_path,
            "timestamp": evaluation.timestamp,
            "scores": {
                "accuracy": evaluation.accuracy.score,
                "completeness": evaluation.completeness.score,
                "tool_efficiency": evaluation.tool_efficiency.score,
                "source_quality": evaluation.source_quality.score
            },
            "weighted_score": evaluation.weighted_score,
            "dimension_weights": evaluation.dimension_weights,
            "details": {
                "accuracy": asdict(evaluation.accuracy),
                "completeness": asdict(evaluation.completeness),
                "tool_efficiency": asdict(evaluation.tool_efficiency),
                "source_quality": asdict(evaluation.source_quality)
            },
            "model_used": evaluation.model_used,
            "evaluation_duration_seconds": evaluation.evaluation_duration_seconds
        }


# Example usage
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python llm_judge.py <artifact_path>")
        print("Example: python llm_judge.py artifacts/TC-001/research-artifact.json")
        sys.exit(1)

    artifact_path = sys.argv[1]

    # Example delegation (in practice, load from test case)
    delegation = {
        "objective": "Research authentication solutions for Next.js SaaS application",
        "output_format": "research-artifact.schema.json",
        "tool_budget": "8-12 calls"
    }

    evaluator = LLMJudgeEvaluator()
    result = evaluator.evaluate_artifact(artifact_path, delegation)

    print(f"\n{'='*60}")
    print(f"Evaluation Results: {result.agent_role}")
    print(f"{'='*60}")
    print(f"Accuracy:        {result.accuracy.score}/5")
    print(f"Completeness:    {result.completeness.score}/5")
    print(f"Tool Efficiency: {result.tool_efficiency.score}/5")
    print(f"Source Quality:  {result.source_quality.score}/5")
    print(f"\nWeighted Score:  {result.weighted_score}/5.0")
    print(f"{'='*60}\n")

    # Save result to JSON
    output_path = artifact_path.replace(".json", "-evaluation.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(evaluator.evaluation_to_dict(result), f, indent=2)

    print(f"Evaluation saved to: {output_path}")
