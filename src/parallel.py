"""Parallel agent execution with rate limiting."""

import asyncio
from typing import Dict, Any, List
from anthropic import AsyncAnthropic


class ParallelOrchestrator:
    """Manages parallel execution of Claude agents with rate limiting.

    Implements semaphore-based concurrency control to respect Anthropic API
    rate limits while maximizing parallelization (5-12 concurrent requests).
    """

    def __init__(self, api_key: str, max_concurrent: int = 5):
        """Initialize parallel orchestrator.

        Args:
            api_key: Anthropic API key
            max_concurrent: Maximum concurrent API requests (default: 5, max: 12)
        """
        self.client = AsyncAnthropic(api_key=api_key)
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.max_concurrent = max_concurrent

    async def run_subagent(
        self,
        agent_def: Dict[str, Any],
        task_spec: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Run a single subagent with rate limiting.

        Args:
            agent_def: Agent definition with system prompt
            task_spec: Task specification with model, objective, output path

        Returns:
            Response from Claude API
        """
        async with self.semaphore:
            try:
                response = await self.client.messages.create(
                    model=task_spec.get('model', 'claude-sonnet-4-20250514'),
                    max_tokens=4000,
                    system=agent_def['system_prompt'],
                    messages=[{
                        "role": "user",
                        "content": self._build_task_prompt(task_spec)
                    }]
                )
                return {
                    "success": True,
                    "response": response,
                    "agent_role": agent_def.get('role'),
                    "model_used": task_spec.get('model')
                }
            except Exception as e:
                return {
                    "success": False,
                    "error": str(e),
                    "agent_role": agent_def.get('role'),
                    "model_used": task_spec.get('model')
                }

    async def orchestrate(self, agent_specs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run multiple agents in parallel.

        Args:
            agent_specs: List of dicts with 'agent' and 'task' keys

        Returns:
            List of responses from all agents
        """
        tasks = [
            self.run_subagent(spec['agent'], spec['task'])
            for spec in agent_specs
        ]
        return await asyncio.gather(*tasks)

    def _build_task_prompt(self, task_spec: Dict[str, Any]) -> str:
        """Build prompt for subagent task.

        Args:
            task_spec: Task specification with objective, output, budget, boundaries

        Returns:
            Formatted prompt string
        """
        prompt_parts = []

        if 'objective' in task_spec:
            prompt_parts.append(f"Objective: {task_spec['objective']}")

        if 'output_format' in task_spec:
            prompt_parts.append(f"\nOutput Format: {task_spec['output_format']}")

        if 'output_path' in task_spec:
            prompt_parts.append(f"\nOutput Path: {task_spec['output_path']}")

        if 'tool_budget' in task_spec:
            prompt_parts.append(f"\nTool Budget: {task_spec['tool_budget']} calls")

        if 'boundaries' in task_spec:
            prompt_parts.append(f"\nBoundaries:\n{task_spec['boundaries']}")

        return "\n".join(prompt_parts)
