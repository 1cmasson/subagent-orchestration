"""Command-line interface for orchestration framework."""

import asyncio
import click
import os
import json
from pathlib import Path

from src.orchestrator import MultiAgentOrchestrator
from src.artifacts import ArtifactManager
from src.evaluation import LLMJudge


@click.group()
def cli():
    """Subagent Orchestration Framework CLI"""
    pass


@cli.command()
@click.option('--project', required=True, type=click.Path(exists=True), help='Path to project.yaml')
@click.option('--output', default='./artifacts', help='Path to artifacts output directory')
@click.option('--max-concurrent', default=5, type=int, help='Maximum concurrent agents (5-12)')
@click.option('--orchestrator-model', default='claude-sonnet-4.5-20241022', help='Model for orchestrator')
def orchestrate(project, output, max_concurrent, orchestrator_model):
    """Run multi-agent orchestration for a project."""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        click.echo("Error: ANTHROPIC_API_KEY environment variable not set", err=True)
        return 1

    click.echo(f"🚀 Starting orchestration...")
    click.echo(f"   Project: {project}")
    click.echo(f"   Output: {output}")
    click.echo(f"   Max Concurrent: {max_concurrent}")

    orchestrator = MultiAgentOrchestrator(
        api_key=api_key,
        max_concurrent=max_concurrent,
        artifacts_path=output
    )

    try:
        results = asyncio.run(orchestrator.orchestrate(project))

        click.echo("\n✅ Orchestration complete!")
        click.echo(f"   Project ID: {results['project_id']}")
        click.echo(f"   Agents Spawned: {len(results['agents_spawned'])}")
        click.echo(f"   Artifacts: {len(results['artifacts'])}")
        click.echo(f"   Final Plan: {results['final_plan_path']}")

        return 0

    except Exception as e:
        click.echo(f"❌ Orchestration failed: {e}", err=True)
        return 1


@cli.command()
@click.option('--artifacts', required=True, type=click.Path(exists=True), help='Path to artifacts directory')
@click.option('--schemas', required=True, type=click.Path(exists=True), help='Path to schemas directory')
def validate(artifacts, schemas):
    """Validate artifacts against JSON schemas."""
    click.echo(f"🔍 Validating artifacts...")
    click.echo(f"   Artifacts: {artifacts}")
    click.echo(f"   Schemas: {schemas}")

    artifacts_path = Path(artifacts)
    schemas_path = Path(schemas)

    artifact_manager = ArtifactManager(str(artifacts_path.parent))

    # Find all artifact files
    artifact_files = list(artifacts_path.glob("*.json"))
    if not artifact_files:
        click.echo("⚠️  No artifacts found", err=True)
        return 1

    valid_count = 0
    invalid_count = 0

    for artifact_file in artifact_files:
        # Skip symlinks (latest links)
        if artifact_file.is_symlink():
            continue

        click.echo(f"\n  Checking: {artifact_file.name}")

        try:
            with open(artifact_file, 'r') as f:
                artifact = json.load(f)

            # Determine schema based on artifact metadata
            agent_role = artifact.get('metadata', {}).get('agent_id', 'unknown')
            schema_file = schemas_path / f"{agent_role}-artifact.schema.json"

            if not schema_file.exists():
                click.echo(f"    ⚠️  Schema not found: {schema_file.name}")
                continue

            is_valid, error = asyncio.run(
                artifact_manager.validate_artifact(artifact, schema_file)
            )

            if is_valid:
                click.echo(f"    ✅ Valid")
                valid_count += 1
            else:
                click.echo(f"    ❌ Invalid: {error}")
                invalid_count += 1

        except Exception as e:
            click.echo(f"    ❌ Error: {e}")
            invalid_count += 1

    click.echo(f"\n📊 Validation Summary:")
    click.echo(f"   Valid: {valid_count}")
    click.echo(f"   Invalid: {invalid_count}")

    return 0 if invalid_count == 0 else 1


@cli.command()
@click.option('--artifacts', required=True, type=click.Path(exists=True), help='Path to artifacts directory')
@click.option('--rubrics', default='./framework/evaluation', help='Path to evaluation rubrics')
@click.option('--output', default='./evaluation-report.md', help='Path to output report')
@click.option('--verbose', is_flag=True, help='Show detailed per-dimension rationales')
def evaluate(artifacts, rubrics, output, verbose):
    """Evaluate artifacts using LLM-as-judge."""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        click.echo("Error: ANTHROPIC_API_KEY environment variable not set", err=True)
        return 1

    click.echo(f"📊 Evaluating artifacts with LLM-as-judge...")
    click.echo(f"   Artifacts: {artifacts}")
    click.echo(f"   Rubrics: {rubrics}")
    click.echo(f"   Output: {output}")

    judge = LLMJudge(api_key=api_key, rubrics_path=rubrics)

    artifacts_path = Path(artifacts)
    artifact_files = [f for f in artifacts_path.glob("*.json") if not f.is_symlink()]

    if not artifact_files:
        click.echo("⚠️  No artifacts found", err=True)
        return 1

    async def run_evaluation():
        evaluations = []

        for artifact_file in artifact_files:
            click.echo(f"\n  Evaluating: {artifact_file.name}")

            try:
                with open(artifact_file, 'r') as f:
                    artifact = json.load(f)

                # Extract expected objective from metadata if available
                expected_objective = artifact.get('metadata', {}).get('objective', 'Complete assigned task')

                result = await judge.evaluate_artifact(artifact, expected_objective)
                result['agent_id'] = artifact_file.stem
                evaluations.append(result)

                avg_score = result['average_score']
                status = '✅ PASS' if result['pass'] else '❌ FAIL'
                click.echo(f"    Score: {avg_score:.1f}/5.0 {status}")

                if verbose:
                    for dimension, score in result['scores'].items():
                        click.echo(f"      {dimension}: {score:.1f}/5.0")

            except Exception as e:
                click.echo(f"    ❌ Error: {e}")

        # Generate summary report
        output_path = Path(output)
        await judge.create_summary_report(evaluations, output_path)

        return evaluations

    evaluations = asyncio.run(run_evaluation())

    passed = sum(1 for e in evaluations if e.get('pass', False))
    total = len(evaluations)

    click.echo(f"\n📈 Evaluation Summary:")
    click.echo(f"   Total: {total}")
    click.echo(f"   Passed: {passed} ({passed/total*100:.1f}%)")
    click.echo(f"   Failed: {total-passed}")
    click.echo(f"   Report: {output}")

    return 0 if passed == total else 1


if __name__ == '__main__':
    cli()
