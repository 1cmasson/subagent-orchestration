"""Multi-agent orchestrator main workflow."""

import asyncio
import yaml
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from src.parallel import ParallelOrchestrator
from src.artifacts import ArtifactManager
from src.agents import AgentRegistry


class MultiAgentOrchestrator:
    """Coordinates multi-agent workflows for web application development.

    Implements the orchestrator-worker pattern with filesystem-based
    artifact communication and parallel agent execution.
    """

    def __init__(
        self,
        api_key: str,
        max_concurrent: int = 5,
        agents_path: str = "./framework/agents",
        artifacts_path: str = "./artifacts",
        config_path: str = "./framework/config"
    ):
        """Initialize multi-agent orchestrator.

        Args:
            api_key: Anthropic API key
            max_concurrent: Maximum concurrent agent executions
            agents_path: Path to agent definitions
            artifacts_path: Path to artifact storage
            config_path: Path to configuration files
        """
        self.parallel = ParallelOrchestrator(api_key, max_concurrent)
        self.artifacts = ArtifactManager(artifacts_path)
        self.agents = AgentRegistry(agents_path)
        self.config_path = Path(config_path)

        # Load configurations
        self.model_config = self._load_model_config()

    async def orchestrate(self, project_spec_path: str) -> Dict[str, Any]:
        """Execute full multi-agent orchestration workflow.

        Args:
            project_spec_path: Path to project specification YAML

        Returns:
            Orchestration results with artifact paths and synthesis
        """
        # Phase 1: Load project specification
        project_spec = self.load_project_spec(project_spec_path)
        project_id = project_spec.get('project', {}).get('name', 'default').lower().replace(' ', '-')

        print(f"[Orchestrator] Starting orchestration for project: {project_id}")

        # Phase 2: Determine which agents to spawn
        agents_to_spawn = self.determine_agents_to_spawn(project_spec)
        print(f"[Orchestrator] Spawning {len(agents_to_spawn)} agents: {', '.join(agents_to_spawn)}")

        # Phase 3: Create delegations for each agent
        delegations = self.create_delegations(agents_to_spawn, project_spec, project_id)

        # Phase 4: Spawn agents in parallel
        results = await self.spawn_parallel_agents(delegations)

        # Phase 5: Poll for artifacts (agents write directly to filesystem)
        artifact_paths = await self.poll_for_artifacts(project_id, agents_to_spawn)

        # Phase 6: Synthesize results
        synthesis = await self.synthesize_results(artifact_paths, project_spec)

        # Phase 7: Output final plan
        final_plan = self.output_final_plan(synthesis, project_id)

        return {
            "project_id": project_id,
            "agents_spawned": agents_to_spawn,
            "artifacts": artifact_paths,
            "synthesis": synthesis,
            "final_plan_path": final_plan
        }

    def load_project_spec(self, spec_path: str) -> Dict[str, Any]:
        """Load project specification from YAML file.

        Args:
            spec_path: Path to project.yaml

        Returns:
            Project specification dictionary
        """
        with open(spec_path, 'r') as f:
            return yaml.safe_load(f)

    def determine_agents_to_spawn(self, project_spec: Dict[str, Any]) -> List[str]:
        """Determine which agents to spawn based on project type.

        Args:
            project_spec: Project specification

        Returns:
            List of agent role identifiers
        """
        project_type = project_spec.get('project', {}).get('type', 'web_application')

        # Decision tree based on project type
        agent_mapping = {
            'web_application': ['research-agent', 'ux-designer-agent', 'frontend-dev-agent', 'backend-dev-agent'],
            'api_service': ['research-agent', 'backend-dev-agent', 'qa-agent'],
            'ml_pipeline': ['research-agent', 'backend-dev-agent', 'qa-agent'],
        }

        agents = agent_mapping.get(project_type, ['research-agent', 'frontend-dev-agent', 'backend-dev-agent'])

        # Add QA agent for complex projects
        requirements = project_spec.get('project', {}).get('requirements', [])
        if len(requirements) > 5:
            if 'qa-agent' not in agents:
                agents.append('qa-agent')

        return agents

    def create_delegations(
        self,
        agents_to_spawn: List[str],
        project_spec: Dict[str, Any],
        project_id: str
    ) -> List[Dict[str, Any]]:
        """Create delegation specifications for each agent.

        Each delegation includes: objective, output format, tool budget, boundaries.

        Args:
            agents_to_spawn: List of agent roles
            project_spec: Project specification
            project_id: Project identifier

        Returns:
            List of delegation specifications
        """
        delegations = []
        project_desc = project_spec.get('project', {}).get('description', '')
        requirements = project_spec.get('project', {}).get('requirements', [])

        for agent_role in agents_to_spawn:
            agent_def = self.agents.get_agent_by_role(agent_role)
            if not agent_def:
                print(f"[Warning] Agent definition not found: {agent_role}")
                continue

            # Build delegation with 4 required components
            delegation = {
                'agent': {
                    'role': agent_role,
                    'system_prompt': self.agents.extract_system_prompt(agent_def)
                },
                'task': {
                    'objective': self._build_objective(agent_role, project_desc, requirements),
                    'output_format': 'JSON',
                    'output_path': f"artifacts/{project_id}/{agent_role}-output.json",
                    'tool_budget': self._get_tool_budget(agent_def),
                    'boundaries': self._build_boundaries(agent_def),
                    'model': self._get_model_for_agent(agent_role)
                }
            }

            delegations.append(delegation)

        return delegations

    async def spawn_parallel_agents(self, delegations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Spawn all agents in parallel.

        Args:
            delegations: List of delegation specifications

        Returns:
            List of agent execution results
        """
        print(f"[Orchestrator] Spawning {len(delegations)} agents in parallel...")
        results = await self.parallel.orchestrate(delegations)

        success_count = sum(1 for r in results if r.get('success'))
        print(f"[Orchestrator] Completed: {success_count}/{len(results)} successful")

        # Save agent responses to artifacts
        await self._save_agent_responses(results, delegations)

        return results

    async def poll_for_artifacts(
        self,
        project_id: str,
        agent_roles: List[str],
        timeout: int = 300,
        interval: int = 1
    ) -> Dict[str, Path]:
        """Poll for artifact completion with timeout.

        Args:
            project_id: Project identifier
            agent_roles: List of expected agent roles
            timeout: Polling timeout in seconds
            interval: Polling interval in seconds

        Returns:
            Dictionary mapping agent role to artifact path
        """
        print(f"[Orchestrator] Polling for artifacts (timeout: {timeout}s)...")

        artifact_paths = {}
        start_time = asyncio.get_event_loop().time()

        while len(artifact_paths) < len(agent_roles):
            elapsed = asyncio.get_event_loop().time() - start_time
            if elapsed > timeout:
                print(f"[Warning] Timeout waiting for artifacts. Got {len(artifact_paths)}/{len(agent_roles)}")
                break

            for agent_role in agent_roles:
                if agent_role in artifact_paths:
                    continue

                # Check if artifact exists via 'latest' symlink
                try:
                    artifact = await self.artifacts.load_artifact(
                        project_id,
                        f"{agent_role}-output"
                    )
                    artifact_paths[agent_role] = f"artifacts/{project_id}/{agent_role}-output_latest.json"
                    print(f"[Orchestrator] ✓ Received artifact from {agent_role}")
                except FileNotFoundError:
                    pass

            await asyncio.sleep(interval)

        return artifact_paths

    async def synthesize_results(
        self,
        artifact_paths: Dict[str, Path],
        project_spec: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Synthesize results from all agent artifacts.

        Args:
            artifact_paths: Mapping of agent role to artifact path
            project_spec: Original project specification

        Returns:
            Synthesized results
        """
        print(f"[Orchestrator] Synthesizing results from {len(artifact_paths)} artifacts...")

        synthesis = {
            'project_summary': project_spec.get('project', {}).get('description', ''),
            'agents_consulted': list(artifact_paths.keys()),
            'integration_points': [],
            'recommendations': [],
            'next_steps': []
        }

        # Load all artifacts
        artifacts_content = {}
        for agent_role, path in artifact_paths.items():
            try:
                artifact = await self.artifacts.load_artifact(
                    project_spec.get('project', {}).get('name', 'default').lower().replace(' ', '-'),
                    f"{agent_role}-output"
                )
                artifacts_content[agent_role] = artifact
            except Exception as e:
                print(f"[Warning] Failed to load artifact {agent_role}: {e}")

        # Identify integration points
        if 'frontend-dev-agent' in artifacts_content and 'backend-dev-agent' in artifacts_content:
            synthesis['integration_points'].append({
                'type': 'frontend-backend',
                'description': 'API integration between frontend components and backend endpoints'
            })

        if 'ux-designer-agent' in artifacts_content and 'frontend-dev-agent' in artifacts_content:
            synthesis['integration_points'].append({
                'type': 'ux-frontend',
                'description': 'Implementation of UX flows in React components'
            })

        # Extract recommendations from artifacts
        for agent_role, artifact in artifacts_content.items():
            content = artifact.get('content', {})
            if 'recommendations' in content:
                for rec in content['recommendations']:
                    synthesis['recommendations'].append({
                        'source': agent_role,
                        'recommendation': rec
                    })

        # Generate next steps
        synthesis['next_steps'] = [
            'Review agent recommendations and finalize technology selections',
            'Set up development environment with chosen stack',
            'Implement core features following agent specifications',
            'Conduct integration testing across frontend and backend',
            'Deploy to staging environment for user acceptance testing'
        ]

        return synthesis

    def output_final_plan(self, synthesis: Dict[str, Any], project_id: str) -> Path:
        """Output final synthesized plan to artifact storage.

        Args:
            synthesis: Synthesized results
            project_id: Project identifier

        Returns:
            Path to final plan artifact
        """
        output_path = Path(f"artifacts/{project_id}/orchestrator-synthesis.md")
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w') as f:
            f.write(f"# Multi-Agent Orchestration Plan: {project_id}\n\n")
            f.write(f"**Generated**: {datetime.now().isoformat()}\n\n")

            f.write("## Project Summary\n\n")
            f.write(f"{synthesis['project_summary']}\n\n")

            f.write("## Agents Consulted\n\n")
            for agent in synthesis['agents_consulted']:
                f.write(f"- {agent}\n")
            f.write("\n")

            f.write("## Integration Points\n\n")
            for point in synthesis['integration_points']:
                f.write(f"### {point['type']}\n")
                f.write(f"{point['description']}\n\n")

            f.write("## Recommendations\n\n")
            for rec in synthesis['recommendations']:
                f.write(f"**{rec['source']}**: {rec.get('recommendation', '')}\n\n")

            f.write("## Next Steps\n\n")
            for i, step in enumerate(synthesis['next_steps'], 1):
                f.write(f"{i}. {step}\n")

        print(f"[Orchestrator] ✓ Final plan written to {output_path}")
        return output_path

    def _load_model_config(self) -> Dict[str, Any]:
        """Load model configuration from YAML."""
        models_path = self.config_path / "models.yaml"
        if models_path.exists():
            with open(models_path, 'r') as f:
                return yaml.safe_load(f)
        return {}

    def _get_model_for_agent(self, agent_role: str) -> str:
        """Get configured model for agent role."""
        defaults = self.model_config.get('defaults', {})
        return defaults.get(agent_role, 'claude-sonnet-4-20250514')

    def _build_objective(self, agent_role: str, project_desc: str, requirements: List[str]) -> str:
        """Build objective for agent based on role and project."""
        objectives = {
            'research-agent': f"Research technologies and best practices for: {project_desc}. Requirements: {', '.join(requirements)}",
            'ux-designer-agent': f"Design user flows and wireframes for: {project_desc}",
            'frontend-dev-agent': f"Plan React/Next.js component architecture for: {project_desc}",
            'backend-dev-agent': f"Design API endpoints and data models for: {project_desc}",
            'qa-agent': f"Create test strategy and edge cases for: {project_desc}"
        }
        return objectives.get(agent_role, project_desc)

    def _get_tool_budget(self, agent_def: Dict[str, Any]) -> str:
        """Extract tool budget from agent definition."""
        budget = agent_def.get('tool_budget', {})
        return budget.get('typical', '5-10 calls')

    def _build_boundaries(self, agent_def: Dict[str, Any]) -> str:
        """Build boundaries string from agent definition."""
        scope = agent_def.get('scope', {})
        boundaries = []

        if scope.get('in_scope'):
            boundaries.append("In-Scope: " + ", ".join(scope['in_scope']))
        if scope.get('out_of_scope'):
            boundaries.append("Out-of-Scope: " + ", ".join(scope['out_of_scope']))

        return " | ".join(boundaries)

    async def _save_agent_responses(
        self,
        results: List[Dict[str, Any]],
        delegations: List[Dict[str, Any]]
    ) -> None:
        """Save agent responses to filesystem artifacts.

        Args:
            results: List of agent execution results
            delegations: Original delegation specifications
        """
        import json as json_module

        for result, delegation in zip(results, delegations):
            if not result.get('success'):
                print(f"[Warning] Skipping artifact save for failed agent: {result.get('agent_role')}")
                continue

            agent_role = result.get('agent_role')
            response = result.get('response')

            if not response:
                continue

            # Extract text content from Anthropic response
            response_text = ""
            if hasattr(response, 'content'):
                # Response is an Anthropic Message object
                for block in response.content:
                    if hasattr(block, 'text'):
                        response_text += block.text

            # Try to parse as JSON, otherwise wrap in a content object
            try:
                content = json_module.loads(response_text)
            except (json_module.JSONDecodeError, ValueError):
                # If not valid JSON, wrap the text content
                content = {
                    "raw_response": response_text,
                    "note": "Agent response was not valid JSON, stored as raw text"
                }

            # Extract project_id from delegation output path
            output_path = delegation['task'].get('output_path', '')
            project_id = output_path.split('/')[1] if '/' in output_path else 'default'

            # Save artifact
            try:
                artifact_type = f"{agent_role}-output"
                await self.artifacts.save_artifact(
                    agent_id=agent_role,
                    artifact_type=artifact_type,
                    content=content,
                    project_id=project_id
                )
                print(f"[Orchestrator] ✓ Saved artifact for {agent_role}")
            except Exception as e:
                print(f"[Warning] Failed to save artifact for {agent_role}: {e}")
