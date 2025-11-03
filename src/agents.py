"""Agent definition parsing and registry."""

import re
from pathlib import Path
from typing import Dict, Any, List, Optional
import yaml


class AgentRegistry:
    """Manages agent definitions loaded from Markdown files.

    Parses Markdown-based agent definitions into structured data that can be
    used to configure Claude API calls with appropriate system prompts.
    """

    def __init__(self, agents_path: str = "./framework/agents"):
        """Initialize agent registry.

        Args:
            agents_path: Path to directory containing agent definition Markdown files
        """
        self.agents_path = Path(agents_path)
        self.agents: Dict[str, Dict[str, Any]] = {}

    def load_agent_definitions(self) -> Dict[str, Dict[str, Any]]:
        """Load all agent definitions from Markdown files.

        Returns:
            Dictionary mapping agent role to agent definition
        """
        if not self.agents_path.exists():
            raise FileNotFoundError(f"Agents path not found: {self.agents_path}")

        for md_file in self.agents_path.glob("*.md"):
            if md_file.name == "README.md":
                continue

            agent_role = md_file.stem  # e.g., 'research-agent' from 'research-agent.md'
            agent_def = self._parse_agent_definition(md_file)
            self.agents[agent_role] = agent_def

        return self.agents

    def get_agent_by_role(self, role: str) -> Optional[Dict[str, Any]]:
        """Get agent definition by role name.

        Args:
            role: Agent role identifier (e.g., 'research-agent')

        Returns:
            Agent definition dictionary or None if not found
        """
        if not self.agents:
            self.load_agent_definitions()

        return self.agents.get(role)

    def extract_system_prompt(self, agent_def: Dict[str, Any]) -> str:
        """Convert agent definition to Claude system prompt.

        Args:
            agent_def: Agent definition dictionary

        Returns:
            Formatted system prompt string
        """
        prompt_parts = []

        # Role and purpose
        if 'role' in agent_def:
            prompt_parts.append(f"# Agent Role: {agent_def['role']}")

        if 'purpose' in agent_def:
            prompt_parts.append(f"\n{agent_def['purpose']}")

        # Responsibilities
        if 'responsibilities' in agent_def:
            prompt_parts.append("\n## Responsibilities")
            for resp in agent_def['responsibilities']:
                prompt_parts.append(f"- {resp}")

        # Expected outputs
        if 'expected_outputs' in agent_def:
            prompt_parts.append("\n## Expected Outputs")
            outputs = agent_def['expected_outputs']
            if 'format' in outputs:
                prompt_parts.append(f"Format: {outputs['format']}")
            if 'schema' in outputs:
                prompt_parts.append(f"Schema: {outputs['schema']}")
            if 'location' in outputs:
                prompt_parts.append(f"Location: {outputs['location']}")

        # Tool budget
        if 'tool_budget' in agent_def:
            prompt_parts.append("\n## Tool Budget")
            budget = agent_def['tool_budget']
            if 'minimum' in budget:
                prompt_parts.append(f"Minimum: {budget['minimum']} calls")
            if 'typical' in budget:
                prompt_parts.append(f"Typical: {budget['typical']} calls")
            if 'maximum' in budget:
                prompt_parts.append(f"Maximum: {budget['maximum']} calls")

        # Scope boundaries
        if 'scope' in agent_def:
            prompt_parts.append("\n## Scope")
            scope = agent_def['scope']
            if 'in_scope' in scope:
                prompt_parts.append("\nIn-Scope:")
                for item in scope['in_scope']:
                    prompt_parts.append(f"- {item}")
            if 'out_of_scope' in scope:
                prompt_parts.append("\nOut-of-Scope:")
                for item in scope['out_of_scope']:
                    prompt_parts.append(f"- {item}")

        return "\n".join(prompt_parts)

    def validate_agent_definition(self, agent_def: Dict[str, Any]) -> tuple[bool, List[str]]:
        """Validate agent definition has 4 required components.

        Args:
            agent_def: Agent definition to validate

        Returns:
            Tuple of (is_valid, list_of_missing_components)
        """
        required_components = []

        # 1. Objective/Responsibility
        if not agent_def.get('responsibilities') and not agent_def.get('purpose'):
            required_components.append("objective/responsibility")

        # 2. Expected output format
        if not agent_def.get('expected_outputs'):
            required_components.append("expected outputs")

        # 3. Tool budget guidelines
        if not agent_def.get('tool_budget'):
            required_components.append("tool budget")

        # 4. Task scope boundaries
        if not agent_def.get('scope'):
            required_components.append("scope boundaries")

        is_valid = len(required_components) == 0
        return is_valid, required_components

    def _parse_agent_definition(self, md_path: Path) -> Dict[str, Any]:
        """Parse Markdown agent definition file.

        Args:
            md_path: Path to Markdown file

        Returns:
            Agent definition dictionary
        """
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()

        agent_def = {
            'role': md_path.stem,
            'source_file': str(md_path)
        }

        # Extract sections using regex
        sections = self._split_markdown_sections(content)

        for section_title, section_content in sections.items():
            section_lower = section_title.lower()

            if 'purpose' in section_lower or 'summary' in section_lower:
                agent_def['purpose'] = section_content.strip()

            elif 'responsibilit' in section_lower:
                agent_def['responsibilities'] = self._parse_list(section_content)

            elif 'output' in section_lower:
                agent_def['expected_outputs'] = self._parse_outputs(section_content)

            elif 'budget' in section_lower:
                agent_def['tool_budget'] = self._parse_budget(section_content)

            elif 'scope' in section_lower or 'boundaries' in section_lower:
                agent_def['scope'] = self._parse_scope(section_content)

            elif 'example' in section_lower:
                agent_def['examples'] = section_content.strip()

        return agent_def

    def _split_markdown_sections(self, content: str) -> Dict[str, str]:
        """Split Markdown content into sections by headers.

        Args:
            content: Markdown content

        Returns:
            Dictionary mapping section title to content
        """
        sections = {}
        current_section = None
        current_content = []

        for line in content.split('\n'):
            if line.startswith('# ') or line.startswith('## '):
                if current_section:
                    sections[current_section] = '\n'.join(current_content)
                current_section = line.lstrip('#').strip()
                current_content = []
            else:
                current_content.append(line)

        if current_section:
            sections[current_section] = '\n'.join(current_content)

        return sections

    def _parse_list(self, content: str) -> List[str]:
        """Parse Markdown list items.

        Args:
            content: Section content

        Returns:
            List of items
        """
        items = []
        for line in content.split('\n'):
            line = line.strip()
            if line.startswith('- ') or line.startswith('* '):
                items.append(line[2:].strip())
        return items

    def _parse_outputs(self, content: str) -> Dict[str, str]:
        """Parse expected outputs section.

        Args:
            content: Section content

        Returns:
            Dictionary with format, schema, location
        """
        outputs = {}
        for line in content.split('\n'):
            line = line.strip()
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip().lower().replace(' ', '_').replace('-', '_')
                outputs[key] = value.strip()
        return outputs

    def _parse_budget(self, content: str) -> Dict[str, int]:
        """Parse tool budget section.

        Args:
            content: Section content

        Returns:
            Dictionary with minimum, typical, maximum
        """
        budget = {}
        for line in content.split('\n'):
            line = line.strip().lower()
            if 'minimum' in line:
                budget['minimum'] = self._extract_number(line)
            elif 'typical' in line or 'range' in line:
                numbers = self._extract_number_range(line)
                if numbers:
                    budget['typical'] = f"{numbers[0]}-{numbers[1]}"
            elif 'maximum' in line:
                budget['maximum'] = self._extract_number(line)
        return budget

    def _parse_scope(self, content: str) -> Dict[str, List[str]]:
        """Parse scope boundaries section.

        Args:
            content: Section content

        Returns:
            Dictionary with in_scope and out_of_scope lists
        """
        scope = {'in_scope': [], 'out_of_scope': []}
        current_category = None

        for line in content.split('\n'):
            line_lower = line.lower().strip()

            if 'in-scope' in line_lower or 'in scope' in line_lower:
                current_category = 'in_scope'
            elif 'out-of-scope' in line_lower or 'out of scope' in line_lower:
                current_category = 'out_of_scope'
            elif current_category and (line.strip().startswith('- ') or line.strip().startswith('* ')):
                scope[current_category].append(line.strip()[2:].strip())

        return scope

    def _extract_number(self, text: str) -> Optional[int]:
        """Extract first number from text.

        Args:
            text: Text containing number

        Returns:
            Extracted number or None
        """
        match = re.search(r'\d+', text)
        return int(match.group()) if match else None

    def _extract_number_range(self, text: str) -> Optional[tuple[int, int]]:
        """Extract number range from text.

        Args:
            text: Text containing range like '5-10' or '5 to 10'

        Returns:
            Tuple of (min, max) or None
        """
        match = re.search(r'(\d+)[-to\s]+(\d+)', text)
        if match:
            return int(match.group(1)), int(match.group(2))
        return None
