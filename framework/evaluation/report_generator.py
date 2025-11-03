#!/usr/bin/env python3
"""
Evaluation Report Generator
Version: 1.0.0

Generates human-readable evaluation reports from test results.

Usage:
    python report_generator.py artifacts/TC-001/test-results.json
    python report_generator.py artifacts/TC-001/test-results.json --format html
    python report_generator.py artifacts/TC-001/test-results.json --output report.md
"""

import argparse
import json
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime


class ReportGenerator:
    """Generates evaluation reports in various formats."""

    def __init__(self):
        pass

    def load_results(self, results_path: str) -> Dict[str, Any]:
        """Load test results JSON file."""
        with open(results_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def generate_markdown_report(self, results: Dict[str, Any]) -> str:
        """
        Generate markdown evaluation report.

        Args:
            results: Test results dictionary

        Returns:
            Markdown report string
        """
        test_case_id = results["test_case_id"]
        test_case_name = results["test_case_name"]
        execution_date = results["execution_date"]
        overall_score = results["overall_score"]
        pass_status = results["pass_status"]

        report = []

        # Header
        report.append(f"# Evaluation Report: {test_case_name}")
        report.append("")
        report.append(f"**Test Case ID**: {test_case_id}")
        report.append(f"**Execution Date**: {execution_date}")
        report.append(f"**Overall Score**: {overall_score}/5.0")
        report.append(f"**Status**: {'✅ PASS' if pass_status == 'pass' else '❌ FAIL'}")
        report.append("")
        report.append("---")
        report.append("")

        # Executive Summary
        report.append("## Executive Summary")
        report.append("")

        summary = results["summary"]
        report.append(f"- **Agents Evaluated**: {summary['agents_evaluated']}")
        report.append(f"- **Average Accuracy**: {summary['average_accuracy']}/5")
        report.append(f"- **Average Completeness**: {summary['average_completeness']}/5")
        report.append(f"- **Average Tool Efficiency**: {summary['average_tool_efficiency']}/5")
        report.append(f"- **Average Source Quality**: {summary['average_source_quality']}/5")
        report.append("")

        # Red Flags
        red_flags = results["red_flags"]
        if red_flags["critical"] or red_flags["major"] or red_flags["minor"]:
            report.append("### Issues Identified")
            report.append("")

            if red_flags["critical"]:
                report.append("**❌ Critical Issues**:")
                report.append("")
                for flag in red_flags["critical"]:
                    report.append(f"- {flag}")
                report.append("")

            if red_flags["major"]:
                report.append("**⚠️ Major Issues**:")
                report.append("")
                for flag in red_flags["major"]:
                    report.append(f"- {flag}")
                report.append("")

            if red_flags["minor"]:
                report.append("**⚡ Minor Issues**:")
                report.append("")
                for flag in red_flags["minor"]:
                    report.append(f"- {flag}")
                report.append("")
        else:
            report.append("✅ **No critical, major, or minor issues identified.**")
            report.append("")

        report.append("---")
        report.append("")

        # Agent Evaluations
        report.append("## Agent Evaluations")
        report.append("")

        evaluations = results["evaluations"]

        for agent_role, evaluation in evaluations.items():
            report.append(f"### {agent_role.replace('_', ' ').title()}")
            report.append("")

            scores = evaluation["scores"]
            weighted_score = evaluation["weighted_score"]

            report.append(f"**Weighted Score**: {weighted_score}/5.0")
            report.append("")

            report.append("| Dimension | Score | Weight |")
            report.append("|-----------|-------|--------|")
            report.append(f"| Accuracy | {scores['accuracy']}/5 | 1.0 |")
            report.append(f"| Completeness | {scores['completeness']}/5 | 1.0 |")
            report.append(f"| Tool Efficiency | {scores['tool_efficiency']}/5 | 0.8 |")
            report.append(f"| Source Quality | {scores['source_quality']}/5 | 0.9 |")
            report.append("")

            # Detailed analysis
            details = evaluation["details"]

            # Accuracy details
            accuracy = details["accuracy"]
            report.append("#### Accuracy Analysis")
            report.append("")
            report.append(f"**Score**: {accuracy['score']}/5 ({accuracy['confidence']} confidence)")
            report.append("")
            report.append(f"**Rationale**: {accuracy['rationale']}")
            report.append("")

            if accuracy["details"].get("factual_errors_found"):
                report.append("**Factual Errors Found**:")
                for error in accuracy["details"]["factual_errors_found"]:
                    report.append(f"- {error}")
                report.append("")

            if accuracy["details"].get("verified_claims"):
                report.append("**Verified Claims**:")
                for claim in accuracy["details"]["verified_claims"][:3]:  # Show top 3
                    report.append(f"- {claim}")
                if len(accuracy["details"]["verified_claims"]) > 3:
                    report.append(f"- ... and {len(accuracy['details']['verified_claims']) - 3} more")
                report.append("")

            # Completeness details
            completeness = details["completeness"]
            report.append("#### Completeness Analysis")
            report.append("")
            report.append(f"**Score**: {completeness['score']}/5 ({completeness['confidence']} confidence)")
            report.append("")
            report.append(f"**Rationale**: {completeness['rationale']}")
            report.append("")

            if completeness["details"].get("missing_required_fields"):
                report.append("**Missing Required Fields**:")
                for field in completeness["details"]["missing_required_fields"]:
                    report.append(f"- {field}")
                report.append("")

            if completeness["details"].get("gaps_identified"):
                report.append("**Gaps Identified**:")
                for gap in completeness["details"]["gaps_identified"]:
                    report.append(f"- {gap}")
                report.append("")

            if completeness["details"].get("strengths"):
                report.append("**Strengths**:")
                for strength in completeness["details"]["strengths"][:3]:
                    report.append(f"- {strength}")
                report.append("")

            # Tool efficiency details
            tool_efficiency = details["tool_efficiency"]
            report.append("#### Tool Efficiency Analysis")
            report.append("")
            report.append(f"**Score**: {tool_efficiency['score']}/5 ({tool_efficiency['confidence']} confidence)")
            report.append("")
            report.append(f"**Rationale**: {tool_efficiency['rationale']}")
            report.append("")

            tool_stats = tool_efficiency["details"].get("tool_usage_stats", {})
            if tool_stats:
                report.append("**Tool Usage Statistics**:")
                report.append(f"- Total Calls: {tool_stats.get('total_calls', 'N/A')}")
                report.append(f"- Typical Budget: {tool_stats.get('typical_budget', 'N/A')}")
                report.append(f"- Percentage of Budget: {tool_stats.get('percentage_of_typical', 'N/A')}%")
                report.append(f"- Status: {tool_stats.get('budget_status', 'N/A')}")
                report.append("")

            if tool_efficiency["details"].get("inefficiencies_found"):
                report.append("**Inefficiencies Found**:")
                for ineff in tool_efficiency["details"]["inefficiencies_found"]:
                    report.append(f"- {ineff}")
                report.append("")

            # Source quality details
            source_quality = details["source_quality"]
            report.append("#### Source Quality Analysis")
            report.append("")
            report.append(f"**Score**: {source_quality['score']}/5 ({source_quality['confidence']} confidence)")
            report.append("")
            report.append(f"**Rationale**: {source_quality['rationale']}")
            report.append("")

            source_breakdown = source_quality["details"].get("source_breakdown", {})
            if source_breakdown:
                report.append("**Source Breakdown**:")
                report.append(f"- Total Sources: {source_breakdown.get('total_sources', 0)}")
                report.append(f"- Authoritative Primary: {source_breakdown.get('authoritative_primary', 0)}")
                report.append(f"- Authoritative Secondary: {source_breakdown.get('authoritative_secondary', 0)}")
                report.append(f"- Credible Non-Authoritative: {source_breakdown.get('credible_nonauthoritative', 0)}")
                report.append(f"- Questionable: {source_breakdown.get('questionable', 0)}")
                report.append(f"- Unreliable: {source_breakdown.get('unreliable', 0)}")
                report.append("")

            if source_quality["details"].get("red_flags"):
                report.append("**Source Red Flags**:")
                for flag in source_quality["details"]["red_flags"]:
                    report.append(f"- {flag}")
                report.append("")

            report.append("---")
            report.append("")

        # Recommendations
        report.append("## Recommendations")
        report.append("")

        if pass_status == "pass":
            report.append("✅ **Test case PASSED with acceptable quality.**")
            report.append("")
            report.append("### Actions:")
            report.append("- Accept artifacts for implementation")
            report.append("- Use this test case as quality benchmark")
            report.append("- Document successful patterns for future orchestrations")

            if red_flags["minor"]:
                report.append("")
                report.append("### Minor Improvements:")
                report.append("Consider addressing minor issues in future orchestrations:")
                for flag in red_flags["minor"]:
                    report.append(f"- {flag}")
        else:
            report.append("❌ **Test case FAILED. Artifacts require review and potential re-delegation.**")
            report.append("")
            report.append("### Required Actions:")

            if red_flags["critical"]:
                report.append("")
                report.append("**Critical Issues** (must fix immediately):")
                for flag in red_flags["critical"]:
                    report.append(f"- {flag}")
                report.append("")
                report.append("Recommended actions:")
                report.append("- Reject artifacts")
                report.append("- Investigate root cause (agent model, delegation clarity, hallucinations)")
                report.append("- Re-run orchestration with fixes applied")

            if red_flags["major"]:
                report.append("")
                report.append("**Major Issues** (should fix):")
                for flag in red_flags["major"]:
                    report.append(f"- {flag}")
                report.append("")
                report.append("Recommended actions:")
                report.append("- Review artifacts for specific gaps")
                report.append("- Consider targeted follow-up delegations")
                report.append("- Refine delegation templates or agent prompts")

        report.append("")
        report.append("---")
        report.append("")

        # Footer
        report.append("## Report Metadata")
        report.append("")
        report.append(f"- **Generated**: {datetime.now().isoformat()}")
        report.append(f"- **Evaluation Framework Version**: 1.0.0")
        report.append(f"- **Model Used**: {evaluations[list(evaluations.keys())[0]]['model_used']}")
        report.append("")

        return "\n".join(report)

    def generate_html_report(self, results: Dict[str, Any]) -> str:
        """
        Generate HTML evaluation report.

        Args:
            results: Test results dictionary

        Returns:
            HTML report string
        """
        # Convert markdown to HTML (basic implementation)
        markdown_report = self.generate_markdown_report(results)

        # Simple markdown to HTML conversion
        html_lines = []
        html_lines.append("<!DOCTYPE html>")
        html_lines.append("<html>")
        html_lines.append("<head>")
        html_lines.append("<meta charset='UTF-8'>")
        html_lines.append(f"<title>Evaluation Report: {results['test_case_name']}</title>")
        html_lines.append("<style>")
        html_lines.append(self._get_html_styles())
        html_lines.append("</style>")
        html_lines.append("</head>")
        html_lines.append("<body>")
        html_lines.append("<div class='container'>")

        # Convert markdown to HTML (simplified)
        for line in markdown_report.split("\n"):
            if line.startswith("# "):
                html_lines.append(f"<h1>{line[2:]}</h1>")
            elif line.startswith("## "):
                html_lines.append(f"<h2>{line[3:]}</h2>")
            elif line.startswith("### "):
                html_lines.append(f"<h3>{line[4:]}</h3>")
            elif line.startswith("#### "):
                html_lines.append(f"<h4>{line[5:]}</h4>")
            elif line.startswith("- "):
                html_lines.append(f"<li>{line[2:]}</li>")
            elif line.startswith("**") and line.endswith("**"):
                html_lines.append(f"<p><strong>{line[2:-2]}</strong></p>")
            elif line.startswith("|"):
                # Table row
                html_lines.append("<table>")
                html_lines.append(f"<tr>{''.join(f'<td>{cell.strip()}</td>' for cell in line.split('|')[1:-1])}</tr>")
            elif line.strip() == "---":
                html_lines.append("<hr>")
            elif line.strip():
                html_lines.append(f"<p>{line}</p>")

        html_lines.append("</div>")
        html_lines.append("</body>")
        html_lines.append("</html>")

        return "\n".join(html_lines)

    def _get_html_styles(self) -> str:
        """Get CSS styles for HTML report."""
        return """
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica', 'Arial', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #34495e;
            margin-top: 30px;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 8px;
        }
        h3 {
            color: #7f8c8d;
            margin-top: 20px;
        }
        h4 {
            color: #95a5a6;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }
        table td, table th {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        table th {
            background-color: #3498db;
            color: white;
        }
        table tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        hr {
            border: none;
            border-top: 2px solid #ecf0f1;
            margin: 30px 0;
        }
        li {
            margin: 8px 0;
        }
        strong {
            color: #2c3e50;
        }
        """

    def generate_report(
        self,
        results_path: str,
        output_format: str = "markdown",
        output_path: Optional[str] = None
    ) -> str:
        """
        Generate evaluation report.

        Args:
            results_path: Path to test results JSON
            output_format: Format (markdown or html)
            output_path: Optional output file path

        Returns:
            Report string
        """
        results = self.load_results(results_path)

        if output_format == "markdown":
            report = self.generate_markdown_report(results)
            ext = ".md"
        elif output_format == "html":
            report = self.generate_html_report(results)
            ext = ".html"
        else:
            raise ValueError(f"Unsupported format: {output_format}")

        # Save to file if output_path specified
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"Report saved to: {output_path}")
        else:
            # Auto-generate output path
            results_file = Path(results_path)
            output_path = results_file.parent / f"evaluation-report{ext}"
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"Report saved to: {output_path}")

        return report


def main():
    parser = argparse.ArgumentParser(
        description="Generate evaluation report from test results"
    )
    parser.add_argument(
        "results_path",
        help="Path to test results JSON file"
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "html"],
        default="markdown",
        help="Report format (default: markdown)"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Output file path (default: auto-generated in artifacts dir)"
    )

    args = parser.parse_args()

    generator = ReportGenerator()

    try:
        report = generator.generate_report(
            results_path=args.results_path,
            output_format=args.format,
            output_path=args.output
        )

        print("\nReport generated successfully!")

    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    import sys
    main()
