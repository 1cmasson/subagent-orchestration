# Artifact Schemas

This directory contains JSON Schema definitions for agent artifacts. All schemas follow JSON Schema draft-07 standard and define the structure of outputs produced by agents in the multi-agent orchestration framework.

## Overview

Artifacts are structured JSON files produced by agents as outputs. Each artifact must conform to its corresponding JSON Schema to ensure reliable communication between agents and the orchestrator.

## Available Schemas

| Schema | Version | Agent | Description |
|--------|---------|-------|-------------|
| `research-artifact.schema.json` | 1.0.0 | Research Agent | Technology research, best practices, recommendations |
| `ux-artifact.schema.json` | 1.0.0 | UX Designer Agent | User flows, wireframes, component hierarchy, accessibility |
| `frontend-artifact.schema.json` | 1.0.0 | Frontend Developer Agent | Component architecture, state management, routing, styling |
| `backend-artifact.schema.json` | 1.0.0 | Backend Developer Agent | API endpoints, data models, authentication, database design |
| `qa-artifact.schema.json` | 1.0.0 | QA Agent | Test strategy, edge cases, validation criteria |
| `orchestrator-plan.schema.json` | 1.0.0 | Orchestrator Agent | Synthesis of all agent outputs into unified plan |

## Schema Structure

All artifact schemas share a consistent structure:

```json
{
  "metadata": {
    "agent_role": "string",         // Which agent produced this
    "agent_id": "string",            // Agent instance ID
    "schema_version": "string",      // Schema version (semantic versioning)
    "timestamp": "string (ISO 8601)", // When artifact was created
    "project_id": "string",          // Project identifier
    "model_used": "string",          // Claude model used
    "tool_calls_used": "number"      // Tool budget utilization
  },
  "content": {
    // Agent-specific content
    // Different for each agent type
  }
}
```

### Metadata Section

The `metadata` section is **consistent across all schemas** and provides:

- **agent_role**: Identifies which agent type produced this artifact (e.g., "research", "ux_designer")
- **agent_id**: Unique identifier for this agent instance (e.g., "research-001")
- **schema_version**: Version of the schema used for validation (e.g., "1.0.0")
- **timestamp**: ISO 8601 datetime when artifact was created
- **project_id**: Project identifier linking artifacts to a specific project
- **model_used**: Claude model used to generate this artifact (e.g., "claude-sonnet-4-20250514")
- **tool_calls_used** (optional): Number of tool calls used by agent

### Content Section

The `content` section is **agent-specific** and contains the actual output data:

- **Research Agent**: `summary`, `sources`, `recommendations`, `technologies_evaluated`
- **UX Designer Agent**: `user_flows`, `wireframes`, `component_hierarchy`, `accessibility_guidelines`
- **Frontend Developer Agent**: `component_architecture`, `state_management`, `routing_structure`, `styling_approach`
- **Backend Developer Agent**: `api_endpoints`, `data_models`, `authentication_strategy`
- **QA Agent**: `test_strategy`, `edge_cases`, `validation_criteria`
- **Orchestrator**: `project_summary`, `agents_spawned`, `synthesis`

---

## Schema Versioning

Schemas follow **semantic versioning** (MAJOR.MINOR.PATCH) to manage changes over time.

### Version Format

```
MAJOR.MINOR.PATCH
  │     │     │
  │     │     └─ Patch: Non-breaking clarifications, documentation updates
  │     └─────── Minor: Backward-compatible additions (new optional fields)
  └───────────── Major: Breaking changes (removed/renamed required fields, type changes)
```

### Versioning Rules

#### MAJOR Version Increment (Breaking Changes)

Increment MAJOR version when making **breaking changes** that would cause existing artifacts to fail validation:

**Examples**:
- Removing a required field
- Renaming a required field
- Changing field type (e.g., `string` → `number`)
- Making an optional field required
- Changing enum values to incompatible set
- Restructuring nested objects in breaking way

```json
// v1.0.0 → v2.0.0 (BREAKING)
{
  "content": {
    "summary": "string"  // Removed this required field
  }
}
```

**Migration Required**: Agents and artifacts must be updated to comply with new schema.

#### MINOR Version Increment (Backward-Compatible Additions)

Increment MINOR version when adding **new optional fields** or **expanding enums** without breaking existing artifacts:

**Examples**:
- Adding new optional field
- Adding new enum value (if it doesn't conflict with existing logic)
- Adding new optional nested object
- Relaxing validation constraints (e.g., increasing maxLength)

```json
// v1.0.0 → v1.1.0 (backward-compatible)
{
  "content": {
    "summary": "string",
    "extended_summary": "string"  // NEW optional field
  }
}
```

**Migration Not Required**: Existing artifacts remain valid. Agents can optionally adopt new fields.

#### PATCH Version Increment (Non-Breaking Clarifications)

Increment PATCH version for **documentation updates** and **clarifications** that don't change validation behavior:

**Examples**:
- Updating field descriptions
- Adding examples
- Fixing typos in documentation
- Clarifying validation rules without changing them
- Adding code comments in schema

```json
// v1.0.0 → v1.0.1 (documentation only)
{
  "summary": {
    "type": "string",
    "description": "High-level overview..." // Updated description only
  }
}
```

**Migration Not Required**: No changes to validation behavior.

---

## Versioning Workflow

### 1. Proposing Schema Changes

Before modifying a schema:

1. **Identify change type**: Is it MAJOR, MINOR, or PATCH?
2. **Document rationale**: Why is this change needed?
3. **Consider backwards compatibility**: Will existing artifacts break?
4. **Update version number** in schema file:
   ```json
   {
     "version": "2.0.0",  // Update this
     "title": "Research Agent Artifact"
   }
   ```

### 2. Updating Schema Version

When changing a schema:

1. **Update `version` field** in schema JSON:
   ```json
   {
     "$schema": "http://json-schema.org/draft-07/schema#",
     "title": "Research Agent Artifact",
     "version": "1.1.0",  // ← Update here
     ...
   }
   ```

2. **Update schema table** in this README with new version

3. **Update agent definition** to reference new schema version:
   ```markdown
   ## Expected Outputs
   **Artifact Schema**: `framework/schemas/research-artifact.schema.json` (v1.1.0)
   ```

4. **Create migration guide** (for MAJOR changes only):
   - Document breaking changes
   - Provide migration examples
   - Update artifact examples

### 3. Agent Compatibility

Agents must specify which schema version they're using in artifact metadata:

```json
{
  "metadata": {
    "schema_version": "1.1.0"  // Agent declares schema version
  }
}
```

The validation system should:
- Accept artifacts matching the declared schema version
- Validate artifacts against the correct schema version
- Warn if using outdated schema version (not latest)

---

## Schema Validation

### Validation Workflow

1. **Agent produces artifact**: Writes JSON to filesystem
2. **Artifact manager validates**: Checks against JSON Schema
3. **Validation passes**: Artifact is accepted
4. **Validation fails**: Agent output is rejected with error details

### Using the Validation CLI

```bash
# Validate single artifact
validate-artifact \
  --artifact artifacts/my-project/research-001.json \
  --schema framework/schemas/research-artifact.schema.json

# Validate all artifacts in directory
validate-artifact \
  --artifacts artifacts/my-project/ \
  --schemas framework/schemas/

# Validate with specific schema version
validate-artifact \
  --artifact artifacts/my-project/research-001.json \
  --schema framework/schemas/research-artifact.schema.json \
  --version 1.0.0
```

### Validation Errors

Common validation errors and solutions:

| Error | Cause | Solution |
|-------|-------|----------|
| **Missing required field** | Required field not in artifact | Add the missing field to artifact content |
| **Type mismatch** | Field has wrong type (e.g., string instead of number) | Correct field type in artifact |
| **Schema version mismatch** | Artifact declares unsupported schema version | Update agent to use supported schema version |
| **Enum value invalid** | Field value not in allowed enum | Use one of the allowed enum values |
| **String too short/long** | String violates minLength/maxLength | Adjust string length constraints |
| **Array too few/many items** | Array violates minItems/maxItems | Adjust array size |

---

## Examples

All schemas include examples in the `examples/` directory showing valid artifacts:

```
examples/
├── research-artifact-example.json
├── ux-artifact-example.json
├── frontend-artifact-example.json
├── backend-artifact-example.json
├── qa-artifact-example.json
└── orchestrator-plan-example.json
```

These examples demonstrate:
- Correct metadata format
- Complete content structure
- Proper field types
- Realistic data values

Use examples as templates when creating new artifacts.

---

## Schema Development Guidelines

### 1. Consistent Metadata

All schemas MUST use the identical metadata structure:

```json
{
  "metadata": {
    "type": "object",
    "required": ["agent_role", "schema_version", "timestamp", "project_id", "model_used"],
    "properties": {
      "agent_role": { "type": "string", "enum": ["agent_name"] },
      "agent_id": { "type": "string", "pattern": "^agent-[0-9]{3,}$" },
      "schema_version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
      "timestamp": { "type": "string", "format": "date-time" },
      "project_id": { "type": "string", "minLength": 1 },
      "model_used": { "type": "string", "pattern": "^claude-(opus|sonnet|haiku)-[0-9]" },
      "tool_calls_used": { "type": "integer", "minimum": 0, "maximum": 50 }
    },
    "additionalProperties": false
  }
}
```

### 2. Descriptive Field Names

Use clear, self-documenting field names:

✅ **Good**: `user_flows`, `authentication_strategy`, `coverage_targets`
❌ **Bad**: `data`, `info`, `misc`, `temp`

### 3. Validation Constraints

Include appropriate validation:

- **minLength/maxLength** for strings
- **minItems/maxItems** for arrays
- **minimum/maximum** for numbers
- **enum** for fixed value sets
- **pattern** for specific formats (e.g., UUIDs, dates)
- **format** for standard types (e.g., "uri", "email", "date-time")

### 4. Required vs. Optional

Mark fields `required` if:
- Field is essential for agent output to be useful
- Omitting field would make artifact incomplete
- Field is referenced by other agents or orchestrator

Mark fields optional if:
- Field provides supplementary information
- Not all use cases need this field
- Field may not apply to simple projects

### 5. Documentation

Every field should have:
- **description**: What this field contains
- **example**: Realistic example value

```json
{
  "summary": {
    "type": "string",
    "description": "High-level overview of research findings",
    "minLength": 100,
    "maxLength": 2000,
    "example": "Research into authentication solutions for Next.js applications..."
  }
}
```

### 6. Avoid `additionalProperties: true`

Set `"additionalProperties": false` to prevent unexpected fields:

```json
{
  "type": "object",
  "properties": { ... },
  "additionalProperties": false  // ← Enforce strict schema
}
```

This catches typos and ensures agents don't add undocumented fields.

---

## Testing Schemas

### 1. Validate Schema Itself

Ensure schema is valid JSON Schema draft-07:

```bash
# Use online validator: https://www.jsonschemavalidator.net/
# Or CLI tool
ajv compile -s framework/schemas/research-artifact.schema.json
```

### 2. Test with Valid Examples

Create example artifacts that should PASS validation:

```bash
validate-artifact \
  --artifact framework/schemas/examples/research-artifact-example.json \
  --schema framework/schemas/research-artifact.schema.json
# Expected: PASS
```

### 3. Test with Invalid Examples

Create example artifacts that should FAIL validation (to verify constraints work):

```json
// Invalid: missing required field "summary"
{
  "metadata": { ... },
  "content": {
    "sources": []  // Missing "summary" (required field)
  }
}
```

```bash
validate-artifact \
  --artifact invalid-example.json \
  --schema framework/schemas/research-artifact.schema.json
# Expected: FAIL with "Missing required field: summary"
```

---

## Migration Guides

### Migrating to v2.0.0 (Example)

**Breaking Changes**:
- `summary` field renamed to `executive_summary`
- `sources` now requires minimum 5 items (was 3)
- `recommendations.priority` enum changed from `["high", "medium", "low"]` to `["critical", "high", "medium", "low"]`

**Migration Steps**:

1. **Update artifacts**:
   ```json
   // Before (v1.x.x)
   {
     "content": {
       "summary": "...",
       "sources": [{}, {}, {}]  // Min 3
     }
   }

   // After (v2.0.0)
   {
     "content": {
       "executive_summary": "...",  // Renamed
       "sources": [{}, {}, {}, {}, {}]  // Min 5
     }
   }
   ```

2. **Update agent code** to produce v2.0.0 artifacts

3. **Update schema_version** in artifact metadata:
   ```json
   {
     "metadata": {
       "schema_version": "2.0.0"
     }
   }
   ```

---

## FAQ

### Q: Can artifacts use older schema versions?

**A**: Yes, but it's recommended to use the latest schema version. The validation system should support multiple schema versions with graceful degradation.

### Q: What happens if an artifact doesn't specify schema_version?

**A**: The validator should either:
1. Default to latest schema version (with warning)
2. Reject artifact and require explicit schema_version

### Q: How do I add a new optional field without breaking changes?

**A**: Increment MINOR version, add field to schema as optional, update examples to show new field.

### Q: Can I remove deprecated optional fields?

**A**: Yes, but only in MAJOR version increment. Document removal in migration guide.

### Q: Should I validate artifacts during agent execution or after?

**A**: Both:
- **During**: Agent can validate before saving to catch errors early
- **After**: Orchestrator validates when reading to ensure correctness

---

## Contributing

When adding or modifying schemas:

1. Follow semantic versioning strictly
2. Update this README with version changes
3. Add examples for new fields
4. Test validation with valid and invalid examples
5. Update agent definitions to reference new schema version
6. Create migration guide for MAJOR changes

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for detailed contribution guidelines.

---

**Schema Standards**: JSON Schema draft-07
**Current Version**: All schemas at v1.0.0
**Last Updated**: 2025-01-01
