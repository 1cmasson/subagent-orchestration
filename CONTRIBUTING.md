# Contributing to Multi-Agent Orchestration Framework

Thank you for your interest in contributing! This document provides guidelines for contributing to the framework.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How to Contribute](#how-to-contribute)
3. [Development Setup](#development-setup)
4. [Contribution Types](#contribution-types)
5. [Pull Request Process](#pull-request-process)
6. [Style Guidelines](#style-guidelines)
7. [Testing Requirements](#testing-requirements)
8. [Documentation Standards](#documentation-standards)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please treat all contributors with respect and professionalism.

### Expected Behavior

- Use welcoming and inclusive language
- Be respectful of differing viewpoints and experiences
- Gracefully accept constructive criticism
- Focus on what is best for the community
- Show empathy towards other community members

### Unacceptable Behavior

- Trolling, insulting/derogatory comments, personal or political attacks
- Public or private harassment
- Publishing others' private information without permission
- Other conduct which could reasonably be considered inappropriate

---

## How to Contribute

### Reporting Bugs

**Before creating an issue**:
1. Check existing issues to avoid duplicates
2. Verify the bug with the latest version
3. Collect relevant information (error messages, logs, environment)

**Bug Report Template**:
```markdown
## Bug Description
[Clear, concise description of the bug]

## Steps to Reproduce
1. Step 1
2. Step 2
3. ...

## Expected Behavior
[What should happen]

## Actual Behavior
[What actually happened]

## Environment
- Framework Version: 1.0.0
- Python Version: 3.10.x
- OS: macOS / Linux / Windows

## Additional Context
[Screenshots, logs, error messages]
```

---

### Suggesting Enhancements

**Enhancement Request Template**:
```markdown
## Feature Description
[Clear description of the proposed feature]

## Use Case
[Why is this needed? What problem does it solve?]

## Proposed Solution
[How should this work?]

## Alternatives Considered
[Other approaches you've thought about]

## Additional Context
[Mockups, examples from other frameworks]
```

---

### Contributing Code

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes** following style guidelines
4. **Test your changes** (see Testing Requirements)
5. **Commit with clear messages**: `git commit -m "Add: feature description"`
6. **Push to your fork**: `git push origin feature/your-feature-name`
7. **Open a Pull Request**

---

## Development Setup

### Prerequisites

- Python 3.9+
- Git
- Anthropic API key (for evaluation scripts)

### Setup Steps

```bash
# 1. Fork and clone repository
git clone https://github.com/YOUR-USERNAME/subagent-orchestration.git
cd subagent-orchestration

# 2. Install dependencies
cd framework/evaluation/
pip install -r requirements.txt

# 3. Set up API key
export ANTHROPIC_API_KEY="your-key"

# 4. Run validation
python framework/validate.py --all

# 5. Run example test
python framework/evaluation/test_runner.py TC-001 \
  --artifacts-dir artifacts/TC-001/ \
  --skip-orchestration
```

---

## Contribution Types

### 1. Adding New Agents

**When to add**:
- Framework lacks agent for common domain (e.g., Mobile Developer, DevOps Engineer)
- Agent would be reusable across multiple project types

**Process**:

1. **Create agent definition** (`framework/agents/your-agent.md`):
```markdown
# Your Agent Name

**Version**: 1.0.0
**Agent Type**: your_agent

## Role Summary
[One-sentence role description]

## Responsibilities
- Responsibility 1
- Responsibility 2
- ...

## Expected Outputs
[What artifacts does this agent produce?]

## Tool Budget
- Minimum: X calls
- Typical: Y calls
- Maximum: Z calls

## Scope Boundaries
### In Scope
- ...

### Out of Scope
- ...

## Example Delegations
[3 example delegations]
```

2. **Create artifact schema** (`framework/schemas/your-agent-artifact.schema.json`):
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["metadata", "content"],
  "properties": {
    "metadata": { ... },
    "content": {
      "type": "object",
      "required": ["field1", "field2"],
      "properties": { ... }
    }
  }
}
```

3. **Add to orchestrator decision tree** (`framework/prompts/orchestrator-coordination.md`)

4. **Create example delegation** (`framework/prompts/examples/your-agent-delegation.md`)

5. **Update documentation** (`framework/agents/README.md`)

6. **Validate**:
```bash
python framework/validate.py --agents --schemas
```

---

### 2. Improving Rubrics

**When to improve**:
- Rubric criteria are ambiguous after 5-10 test cases
- LLM-as-judge produces inconsistent scores
- New edge cases discovered

**Process**:

1. **Identify issue**: Document ambiguity or inconsistency
2. **Propose clarification**: Update rubric with clearer criteria
3. **Add examples**: Show how updated criteria apply
4. **Increment version**: Update version number (see VERSIONING.md)
5. **Test**: Re-evaluate 3-5 artifacts to verify improvement

**Example Change**:
```markdown
# Before (ambiguous)
Score 4: Mostly accurate

# After (specific)
Score 4: Mostly accurate with 1-2 minor inaccuracies that don't affect
overall validity (e.g., library version slightly off but features correct)
```

---

### 3. Adding Test Cases

**When to add**:
- Testing new project type (mobile app, CLI tool, data pipeline)
- Testing edge case scenario (agent gaps, complex integrations)
- Expanding framework coverage

**Process**:

1. **Copy template**:
```bash
cp framework/evaluation/tests/test-case-template.yaml \
   framework/evaluation/tests/TC-XXX-your-test.yaml
```

2. **Fill in all sections**:
   - Project description
   - Expected orchestration (agents, phases, tool budgets)
   - Expected outputs per agent
   - Evaluation criteria
   - Known challenges and edge cases

3. **Validate**:
```bash
python framework/validate.py --test-cases
```

4. **Run test** (if artifacts available):
```bash
python framework/evaluation/test_runner.py TC-XXX \
  --artifacts-dir artifacts/TC-XXX/
```

---

### 4. Improving Documentation

**Always welcome**:
- Fixing typos or unclear explanations
- Adding examples
- Updating outdated references
- Improving structure or readability

**Process**:
1. Identify documentation gap or error
2. Make improvements
3. Test code examples (if applicable)
4. Submit pull request

---

## Pull Request Process

### Before Submitting

- [ ] Code follows style guidelines
- [ ] All tests pass (`python framework/validate.py --all`)
- [ ] Documentation updated (if applicable)
- [ ] Commit messages are clear and descriptive
- [ ] Branch is up to date with main

### PR Template

```markdown
## Description
[Clear description of changes]

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Rubric improvement
- [ ] Test case addition
- [ ] Other: [specify]

## Testing
[How did you test this?]

## Checklist
- [ ] Code follows style guidelines
- [ ] Validation passes
- [ ] Documentation updated
- [ ] No breaking changes (or documented if yes)

## Related Issues
Closes #[issue number]
```

### Review Process

1. **Automated Checks**: Validation script runs automatically
2. **Code Review**: Maintainer reviews changes
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, PR will be merged
5. **Release**: Changes included in next version

---

## Style Guidelines

### Python Code

**Follow PEP 8** with these specifics:

```python
# Imports: stdlib, third-party, local
import json
import sys
from pathlib import Path

import anthropic
import yaml

from framework.evaluation.llm_judge import LLMJudgeEvaluator

# Functions: descriptive names, docstrings
def evaluate_artifact(artifact_path: str, delegation: Dict[str, Any]) -> ArtifactEvaluation:
    """
    Evaluate artifact using LLM judge.

    Args:
        artifact_path: Path to artifact JSON file
        delegation: Delegation dictionary

    Returns:
        ArtifactEvaluation with scores
    """
    # Implementation...

# Classes: CamelCase, docstrings
class FrameworkValidator:
    """Validates framework components."""

    def __init__(self, framework_dir: str = "framework"):
        """Initialize validator."""
        self.framework_dir = Path(framework_dir)

# Type hints: Always use for public APIs
def process_results(results: List[Dict[str, Any]]) -> float:
    ...
```

---

### Markdown Documentation

```markdown
# Main Heading (H1) - Only one per file

## Section Heading (H2)

### Subsection Heading (H3)

**Bold** for emphasis
*Italic* for terms
`code` for inline code

```code-block
Multi-line code
```

- Bullet lists for items
- Start with capital letter
- End without period (unless sentence)

1. Numbered lists for sequences
2. Step-by-step instructions
3. Use numbered for order matters
```

---

### YAML Configuration

```yaml
# Comments explain intent
project_name: "Example Project"

# Group related fields
metadata:
  version: "1.0.0"
  created_date: "2025-01-01"

# Use descriptive keys
agent_configuration:
  tool_budget:
    minimum: 5
    typical: 10
    maximum: 15

# Lists: consistent style
features:
  - "Feature 1 description"
  - "Feature 2 description"
```

---

### JSON Schemas

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Descriptive Schema Name",
  "description": "Clear description of schema purpose",
  "type": "object",
  "required": ["field1", "field2"],
  "properties": {
    "field1": {
      "type": "string",
      "description": "Field purpose and constraints"
    },
    "field2": {
      "type": "number",
      "minimum": 0,
      "description": "Field purpose"
    }
  }
}
```

---

## Testing Requirements

### Validation Tests

**All contributions must pass**:

```bash
# Run all validations
python framework/validate.py --all

# Validate specific components
python framework/validate.py --schemas
python framework/validate.py --agents
python framework/validate.py --test-cases
```

### Manual Testing

**For code changes**:
1. Test with example artifacts
2. Verify error handling
3. Check edge cases

**For agent definitions**:
1. Create example delegation
2. Test with LLM (if possible)
3. Validate artifact schema compatibility

**For rubrics**:
1. Re-evaluate 3-5 existing artifacts
2. Verify score consistency
3. Check edge case handling

---

## Documentation Standards

### All Documentation Must Include

1. **Clear Purpose**: What does this document/code do?
2. **Usage Examples**: How do I use this?
3. **Version Information**: What version is this?
4. **Last Updated Date**: When was this updated?

### Code Documentation

```python
def complex_function(param1: str, param2: int) -> Dict[str, Any]:
    """
    One-line summary of what function does.

    Longer description explaining purpose, algorithm, or important details.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When param2 < 0
        FileNotFoundError: When file not found

    Example:
        >>> result = complex_function("test", 42)
        >>> print(result['key'])
        'value'
    """
    # Implementation...
```

---

## Versioning

Follow **Semantic Versioning (SemVer)**:

- **MAJOR**: Incompatible API changes (e.g., 1.0.0 → 2.0.0)
- **MINOR**: Backwards-compatible new features (e.g., 1.0.0 → 1.1.0)
- **PATCH**: Backwards-compatible bug fixes (e.g., 1.0.0 → 1.0.1)

See [VERSIONING.md](VERSIONING.md) for detailed guidelines.

---

## Getting Help

- **Documentation**: Check DOCUMENTATION.md, QUICKSTART.md
- **Examples**: See projects/example-blog/ and framework/evaluation/tests/
- **Issues**: Search existing issues or create new one
- **Discussions**: Use GitHub Discussions for questions

---

## Recognition

Contributors are recognized in:
- CHANGELOG.md (per release)
- README.md contributors section
- Git commit history

Thank you for contributing! 🎉

---

**Contributing Guidelines Version**: 1.0.0
**Framework Version**: 1.0.0
**Last Updated**: 2025-01-01
