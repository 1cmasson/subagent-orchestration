# Framework Versioning Guide

**Version**: 1.0.0

Guidelines for versioning framework components using Semantic Versioning (SemVer).

---

## Table of Contents

1. [Semantic Versioning Overview](#semantic-versioning-overview)
2. [Framework Versioning](#framework-versioning)
3. [Component Versioning](#component-versioning)
4. [Version Compatibility](#version-compatibility)
5. [Changelog Requirements](#changelog-requirements)
6. [Migration Guides](#migration-guides)

---

## Semantic Versioning Overview

**Format**: `MAJOR.MINOR.PATCH` (e.g., `1.0.0`)

### MAJOR Version

**Increment when**: Making incompatible API changes

**Examples**:
- Changing artifact schema in breaking ways (removing required fields)
- Changing agent role names or responsibilities
- Removing orchestrator decision tree branches
- Changing evaluation scoring scale (1-5 → 1-10)

**Impact**: **Breaking** - Users must update their code/configs

---

### MINOR Version

**Increment when**: Adding backwards-compatible functionality

**Examples**:
- Adding new agents (Mobile Developer, DevOps Engineer)
- Adding new artifact schema fields (optional)
- Adding new test cases
- Enhancing rubric criteria (clarifications, examples)
- Adding new orchestration patterns

**Impact**: **Compatible** - Users can upgrade without changes

---

### PATCH Version

**Increment when**: Making backwards-compatible bug fixes

**Examples**:
- Fixing typos in documentation
- Correcting rubric examples
- Fixing validation script bugs
- Updating dependencies (security patches)
- Clarifying unclear instructions

**Impact**: **Compatible** - Users should upgrade immediately

---

## Framework Versioning

### Overall Framework Version

**File**: `framework/VERSION` or in each component's metadata

**Current**: `1.0.0`

**Increment Rules**:
- **MAJOR**: Any component has breaking change
- **MINOR**: Any component adds new backwards-compatible feature
- **PATCH**: Only bug fixes across all components

**Example**:
```
# 1.0.0 → 1.1.0 (MINOR)
- Added DevOps Engineer agent definition (new feature)
- Added 2 new test cases (new feature)
- Fixed typo in orchestrator-coordination.md (bug fix)

# 1.1.0 → 2.0.0 (MAJOR)
- Changed artifact schema: removed optional "notes" field (breaking)
- Renamed "frontend_dev_agent" to "frontend_developer_agent" (breaking)
```

---

## Component Versioning

### 1. Agent Definitions

**File**: `framework/agents/*.md`

**Version Location**: Front matter or metadata section

**Example**:
```markdown
# Research Agent

**Version**: 1.0.0
**Agent Type**: research
...
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Change responsibilities (remove) | MAJOR | Remove "security research" from responsibilities |
| Change tool budget (reduce max) | MAJOR | Max budget 15 → 10 calls |
| Add responsibilities | MINOR | Add "performance benchmarking" |
| Increase tool budget (max) | MINOR | Max budget 15 → 20 calls |
| Clarify existing responsibility | PATCH | Rephrase "compare 3+ alternatives" for clarity |
| Fix typo | PATCH | "reserach" → "research" |

---

### 2. Artifact Schemas

**File**: `framework/schemas/*.schema.json`

**Version Location**: `metadata.schema_version` or root `version` field

**Example**:
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Research Artifact Schema",
  "version": "1.0.0",
  ...
}
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Remove required field | MAJOR | Remove `metadata.project_id` |
| Change field type | MAJOR | `timestamp` from string → number |
| Add required field | MAJOR | Add new required `metadata.user_id` |
| Remove optional field | MINOR | Remove `content.notes` (optional) |
| Add optional field | MINOR | Add `content.implementation_notes` |
| Change description/docs | PATCH | Clarify field purpose in description |

**Schema Evolution Best Practice**:
- **Favor additions over removals**: Add new optional fields instead of removing
- **Deprecation period**: Mark fields as deprecated before removal in next MAJOR
- **Migration path**: Provide scripts to migrate old schemas to new

---

### 3. Orchestrator Prompts

**File**: `framework/prompts/*.md`

**Version Location**: Front matter

**Example**:
```markdown
# Orchestrator Coordination Logic

**Version**: 1.0.0
**Purpose**: Master coordination for multi-agent workflows
...
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Remove project type from decision tree | MAJOR | Remove `mobile_app` support |
| Change delegation pattern (remove component) | MAJOR | 4-component → 3-component pattern |
| Add project type to decision tree | MINOR | Add `cli_tool` support |
| Add delegation example | MINOR | Add ML pipeline delegation example |
| Clarify existing pattern | PATCH | Explain parallel strategy more clearly |

---

### 4. Evaluation Rubrics

**File**: `framework/evaluation/*-rubric.md`

**Version Location**: Front matter

**Example**:
```markdown
# Accuracy Evaluation Rubric

**Version**: 1.0.0
**Dimension**: Accuracy
...
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Change scoring scale | MAJOR | 1-5 scale → 1-10 scale |
| Change score criteria (meaning) | MAJOR | Score 3 was "acceptable" now means "poor" |
| Add clarifying examples | MINOR | Add example evaluation for Score 3 |
| Add new validation checklist item | MINOR | Add "Check for hallucinations" to checklist |
| Fix typo or unclear wording | PATCH | Clarify "authoritative sources" definition |

**Rubric Evolution Best Practice**:
- **Extensive testing**: Re-evaluate 10+ artifacts before publishing new version
- **Document changes**: Clearly explain what changed and why
- **Version history**: Keep old rubric versions for reference

---

### 5. Test Cases

**File**: `framework/evaluation/tests/TC-*.yaml`

**Version Location**: `version` field

**Example**:
```yaml
test_case_id: "TC-001"
version: "1.0.0"
...
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Change expected outputs (remove) | MAJOR | Remove QA agent from required |
| Change evaluation criteria (stricter) | MAJOR | Accuracy minimum 3 → 4 |
| Add new expected output | MINOR | Add DevOps agent to optional |
| Add edge case | MINOR | Add new edge case to test |
| Update project description | PATCH | Clarify feature requirements |

---

### 6. Python Scripts

**File**: `framework/evaluation/*.py`

**Version Location**: Module docstring

**Example**:
```python
"""
LLM-as-Judge Evaluator
Version: 1.0.0

Evaluates agent artifacts using Claude as a judge.
"""
```

**Versioning Rules**:

| Change Type | Version Impact | Example |
|-------------|----------------|---------|
| Remove public function | MAJOR | Remove `evaluate_all()` function |
| Change function signature | MAJOR | Add required parameter to `evaluate_artifact()` |
| Add new public function | MINOR | Add `batch_evaluate()` function |
| Add optional parameter | MINOR | Add optional `timeout` parameter |
| Fix bug | PATCH | Fix JSON parsing error |

---

## Version Compatibility

### Compatibility Matrix

| Component | Framework 1.0.x | Framework 1.1.x | Framework 2.0.x |
|-----------|----------------|----------------|----------------|
| Agents 1.0.x | ✅ Compatible | ✅ Compatible | ❌ Incompatible |
| Agents 1.1.x | ✅ Compatible | ✅ Compatible | ❌ Incompatible |
| Schemas 1.0.x | ✅ Compatible | ✅ Compatible | ❌ Incompatible |
| Schemas 2.0.x | ❌ Incompatible | ❌ Incompatible | ✅ Compatible |

### Compatibility Rules

1. **Same MAJOR version**: Fully compatible
2. **Different MINOR version (same MAJOR)**: Backwards compatible
3. **Different MAJOR version**: Not compatible (migration required)

### Checking Compatibility

```python
# In each component, check compatible_framework_versions
{
  "version": "1.2.0",
  "compatible_framework_versions": ["1.0.0", "1.1.0", "1.2.0"]
}
```

---

## Changelog Requirements

### CHANGELOG.md Format

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- DevOps Engineer agent definition
- TC-004 test case for microservices architecture

### Changed
- Updated accuracy rubric with hallucination detection examples

### Deprecated
- None

### Removed
- None

### Fixed
- Typo in orchestrator-coordination.md

### Security
- Updated anthropic library to 0.19.0 (CVE-2024-XXXXX)

## [1.1.0] - 2025-02-01

### Added
- Mobile Developer agent definition (#42)
- 2 new test cases: TC-006, TC-007 (#45)
- Source quality tier classification system (#48)

### Changed
- Enhanced completeness rubric with automation guidance (#50)

### Fixed
- LLM judge JSON parsing error (#52)
- Validation script false positives (#54)

## [1.0.0] - 2025-01-01

Initial release

### Added
- 5 core agents (Research, UX, Frontend, Backend, QA)
- Orchestrator coordination patterns
- 6 artifact schemas
- LLM-as-judge evaluation system (4 rubrics)
- 3 test cases (simple, moderate, complex)
- Comprehensive documentation
```

---

## Migration Guides

### When to Write Migration Guide

**Always provide migration guide for MAJOR version changes**

### Migration Guide Template

```markdown
# Migration Guide: 1.x → 2.0

## Overview

Version 2.0 introduces breaking changes to artifact schemas and agent definitions.
This guide helps you migrate from 1.x to 2.0.

## Breaking Changes

### 1. Artifact Schema Changes

**What changed**: Removed optional `notes` field, added required `user_id` in metadata

**Before (1.x)**:
```json
{
  "metadata": {
    "agent_role": "research",
    "project_id": "blog-001"
  },
  "content": {
    "notes": "Optional notes"
  }
}
```

**After (2.0)**:
```json
{
  "metadata": {
    "agent_role": "research",
    "project_id": "blog-001",
    "user_id": "user-123"  // NEW REQUIRED
  },
  "content": {
    // "notes" field removed
  }
}
```

**Migration Script**:
```python
# migrate_artifacts_1x_to_2x.py
def migrate_artifact(old_artifact):
    new_artifact = old_artifact.copy()

    # Add required user_id
    new_artifact["metadata"]["user_id"] = "default-user"

    # Remove notes if present
    if "notes" in new_artifact.get("content", {}):
        del new_artifact["content"]["notes"]

    return new_artifact
```

### 2. Agent Definition Changes

**What changed**: Renamed `frontend_dev_agent` → `frontend_developer_agent`

**Action Required**:
- Update `models.yaml` files
- Update orchestrator decision tree references
- Update test cases

**Before (1.x)**:
```yaml
default_models:
  frontend_dev_agent: claude-sonnet-4-20250514
```

**After (2.0)**:
```yaml
default_models:
  frontend_developer_agent: claude-sonnet-4-20250514
```

## Automated Migration

Run migration script:
```bash
python scripts/migrate_1x_to_2x.py --input artifacts/ --output artifacts-migrated/
```

## Manual Steps

1. Update project configuration files
2. Re-run validation
3. Test with example orchestration

## Support

If you encounter migration issues, open an issue with:
- Current version
- Error message
- Steps to reproduce
```

---

## Version Update Checklist

When updating component version:

- [ ] Determine version increment (MAJOR/MINOR/PATCH)
- [ ] Update version number in component
- [ ] Update compatible_framework_versions list
- [ ] Add entry to CHANGELOG.md
- [ ] Update documentation (if needed)
- [ ] Write migration guide (if MAJOR)
- [ ] Update test cases (if needed)
- [ ] Run validation script
- [ ] Test with existing artifacts (regression)
- [ ] Commit with descriptive message: `chore: bump [component] to v[X.Y.Z]`

---

## Deprecation Process

### How to Deprecate Feature

1. **Mark as deprecated** (in current MINOR version):
```markdown
## Field: notes (DEPRECATED)

**Deprecated in**: 1.5.0
**Will be removed in**: 2.0.0
**Use instead**: metadata.implementation_notes
```

2. **Add deprecation warning** in code:
```python
import warnings

def old_function():
    warnings.warn(
        "old_function is deprecated and will be removed in 2.0.0. Use new_function instead.",
        DeprecationWarning
    )
    # Implementation...
```

3. **Document in CHANGELOG**:
```markdown
### Deprecated
- `old_function` will be removed in 2.0.0. Use `new_function` instead.
```

4. **Remove in next MAJOR version** (e.g., 2.0.0)

---

**Versioning Guide Version**: 1.0.0
**Framework Version**: 1.0.0
**Last Updated**: 2025-01-01
