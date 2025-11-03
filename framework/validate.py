#!/usr/bin/env python3
"""
Framework Validation Script
Version: 1.0.0

Validates framework components for correctness and consistency.

Usage:
    python framework/validate.py --all
    python framework/validate.py --artifacts artifacts/TC-001/
    python framework/validate.py --schemas
    python framework/validate.py --agents
    python framework/validate.py --test-cases
"""

import argparse
import json
import yaml
from pathlib import Path
from typing import Dict, List, Any, Tuple
import sys
import re


class FrameworkValidator:
    """Validates framework components."""

    def __init__(self, framework_dir: str = "framework"):
        self.framework_dir = Path(framework_dir)
        self.errors = []
        self.warnings = []

    def validate_all(self) -> bool:
        """Run all validations."""
        print("="*60)
        print("Framework Validation")
        print("="*60)

        success = True

        print("\n1. Validating Schemas...")
        if not self.validate_schemas():
            success = False

        print("\n2. Validating Agent Definitions...")
        if not self.validate_agents():
            success = False

        print("\n3. Validating Test Cases...")
        if not self.validate_test_cases():
            success = False

        print("\n4. Validating Configuration...")
        if not self.validate_config():
            success = False

        self._print_summary()

        return success

    def validate_schemas(self) -> bool:
        """Validate JSON schemas are valid and consistent."""
        schemas_dir = self.framework_dir / "schemas"

        if not schemas_dir.exists():
            self.errors.append("Schemas directory not found")
            return False

        required_schemas = [
            "research-artifact.schema.json",
            "ux-artifact.schema.json",
            "frontend-artifact.schema.json",
            "backend-artifact.schema.json",
            "qa-artifact.schema.json",
            "orchestrator-plan.schema.json"
        ]

        success = True

        for schema_file in required_schemas:
            schema_path = schemas_dir / schema_file

            if not schema_path.exists():
                self.errors.append(f"Missing schema: {schema_file}")
                success = False
                continue

            try:
                with open(schema_path, 'r', encoding='utf-8') as f:
                    schema = json.load(f)

                # Validate schema structure
                if "$schema" not in schema:
                    self.warnings.append(f"{schema_file}: Missing $schema field")

                if "required" not in schema:
                    self.warnings.append(f"{schema_file}: No required fields defined")

                # Check for metadata section
                if "properties" in schema and "metadata" in schema["properties"]:
                    metadata = schema["properties"]["metadata"]
                    required_metadata_fields = [
                        "agent_role", "schema_version", "timestamp",
                        "project_id", "model_used"
                    ]

                    if "required" in metadata:
                        missing = set(required_metadata_fields) - set(metadata["required"])
                        if missing:
                            self.warnings.append(
                                f"{schema_file}: metadata missing required fields: {missing}"
                            )

                print(f"  ✓ {schema_file}")

            except json.JSONDecodeError as e:
                self.errors.append(f"{schema_file}: Invalid JSON - {e}")
                success = False
            except Exception as e:
                self.errors.append(f"{schema_file}: Validation error - {e}")
                success = False

        return success

    def validate_agents(self) -> bool:
        """Validate agent definitions are complete."""
        agents_dir = self.framework_dir / "agents"

        if not agents_dir.exists():
            self.errors.append("Agents directory not found")
            return False

        required_agents = [
            "research-agent.md",
            "ux-designer-agent.md",
            "frontend-dev-agent.md",
            "backend-dev-agent.md",
            "qa-agent.md",
            "orchestrator.md"
        ]

        success = True

        for agent_file in required_agents:
            agent_path = agents_dir / agent_file

            if not agent_path.exists():
                self.errors.append(f"Missing agent definition: {agent_file}")
                success = False
                continue

            try:
                with open(agent_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Check for required sections
                required_sections = [
                    "Role Summary",
                    "Responsibilities",
                    "Expected Outputs",
                    "Tool Budget",
                    "Scope Boundaries"
                ]

                missing_sections = []
                for section in required_sections:
                    # Case-insensitive search with ## or ### heading
                    if not re.search(rf"##+ {section}", content, re.IGNORECASE):
                        missing_sections.append(section)

                if missing_sections:
                    self.warnings.append(
                        f"{agent_file}: Missing sections: {', '.join(missing_sections)}"
                    )

                print(f"  ✓ {agent_file}")

            except Exception as e:
                self.errors.append(f"{agent_file}: Validation error - {e}")
                success = False

        return success

    def validate_artifacts(self, artifacts_dir: str) -> bool:
        """Validate artifacts against schemas."""
        artifacts_path = Path(artifacts_dir)

        if not artifacts_path.exists():
            self.errors.append(f"Artifacts directory not found: {artifacts_dir}")
            return False

        artifacts = list(artifacts_path.glob("*-artifact.json"))

        if not artifacts:
            self.warnings.append(f"No artifacts found in {artifacts_dir}")
            return True

        print(f"\nValidating {len(artifacts)} artifacts...")

        success = True

        for artifact_path in artifacts:
            try:
                with open(artifact_path, 'r', encoding='utf-8') as f:
                    artifact = json.load(f)

                # Validate metadata
                if "metadata" not in artifact:
                    self.errors.append(f"{artifact_path.name}: Missing metadata")
                    success = False
                    continue

                metadata = artifact["metadata"]
                required_metadata = [
                    "agent_role", "schema_version", "timestamp",
                    "project_id", "model_used"
                ]

                for field in required_metadata:
                    if field not in metadata:
                        self.errors.append(
                            f"{artifact_path.name}: metadata missing {field}"
                        )
                        success = False

                # Validate content section
                if "content" not in artifact:
                    self.errors.append(f"{artifact_path.name}: Missing content")
                    success = False

                # Load corresponding schema
                agent_role = metadata.get("agent_role", "unknown")
                schema_path = self.framework_dir / "schemas" / f"{agent_role}-artifact.schema.json"

                if schema_path.exists():
                    with open(schema_path, 'r', encoding='utf-8') as f:
                        schema = json.load(f)

                    # Basic validation (can be enhanced with jsonschema library)
                    if "properties" in schema and "content" in schema["properties"]:
                        content_schema = schema["properties"]["content"]
                        if "required" in content_schema:
                            content = artifact.get("content", {})
                            missing_fields = [
                                field for field in content_schema["required"]
                                if field not in content
                            ]
                            if missing_fields:
                                self.errors.append(
                                    f"{artifact_path.name}: content missing required fields: {missing_fields}"
                                )
                                success = False

                print(f"  ✓ {artifact_path.name}")

            except json.JSONDecodeError as e:
                self.errors.append(f"{artifact_path.name}: Invalid JSON - {e}")
                success = False
            except Exception as e:
                self.errors.append(f"{artifact_path.name}: Validation error - {e}")
                success = False

        return success

    def validate_test_cases(self) -> bool:
        """Validate test case YAML files."""
        test_cases_dir = self.framework_dir / "evaluation" / "tests"

        if not test_cases_dir.exists():
            self.errors.append("Test cases directory not found")
            return False

        test_cases = list(test_cases_dir.glob("TC-*.yaml"))

        if not test_cases:
            self.warnings.append("No test cases found")
            return True

        success = True

        for test_case_path in test_cases:
            try:
                with open(test_case_path, 'r', encoding='utf-8') as f:
                    test_case = yaml.safe_load(f)

                # Validate required top-level fields
                required_fields = [
                    "test_case_id",
                    "test_case_name",
                    "complexity",
                    "project_type",
                    "project_description",
                    "expected_orchestration",
                    "expected_outputs",
                    "evaluation_criteria"
                ]

                missing_fields = [
                    field for field in required_fields
                    if field not in test_case
                ]

                if missing_fields:
                    self.errors.append(
                        f"{test_case_path.name}: Missing required fields: {missing_fields}"
                    )
                    success = False

                # Validate complexity value
                if test_case.get("complexity") not in ["simple", "moderate", "complex"]:
                    self.errors.append(
                        f"{test_case_path.name}: Invalid complexity (must be simple/moderate/complex)"
                    )
                    success = False

                # Validate expected_orchestration structure
                expected_orch = test_case.get("expected_orchestration", {})
                if "agents_to_spawn" not in expected_orch:
                    self.errors.append(
                        f"{test_case_path.name}: expected_orchestration missing agents_to_spawn"
                    )
                    success = False

                print(f"  ✓ {test_case_path.name}")

            except yaml.YAMLError as e:
                self.errors.append(f"{test_case_path.name}: Invalid YAML - {e}")
                success = False
            except Exception as e:
                self.errors.append(f"{test_case_path.name}: Validation error - {e}")
                success = False

        return success

    def validate_config(self) -> bool:
        """Validate configuration files."""
        config_dir = self.framework_dir / "config"

        if not config_dir.exists():
            self.errors.append("Config directory not found")
            return False

        success = True

        # Validate models.yaml
        models_path = config_dir / "models.yaml"
        if models_path.exists():
            try:
                with open(models_path, 'r', encoding='utf-8') as f:
                    models_config = yaml.safe_load(f)

                if "default_models" not in models_config:
                    self.errors.append("models.yaml: Missing default_models")
                    success = False
                else:
                    required_agents = [
                        "orchestrator", "research_agent", "ux_designer_agent",
                        "frontend_dev_agent", "backend_dev_agent", "qa_agent"
                    ]

                    missing_defaults = [
                        agent for agent in required_agents
                        if agent not in models_config["default_models"]
                    ]

                    if missing_defaults:
                        self.errors.append(
                            f"models.yaml: Missing default models for: {missing_defaults}"
                        )
                        success = False

                print("  ✓ models.yaml")

            except yaml.YAMLError as e:
                self.errors.append(f"models.yaml: Invalid YAML - {e}")
                success = False
        else:
            self.warnings.append("models.yaml not found")

        # Validate api.yaml
        api_path = config_dir / "api.yaml"
        if api_path.exists():
            try:
                with open(api_path, 'r', encoding='utf-8') as f:
                    api_config = yaml.safe_load(f)

                if "anthropic" not in api_config:
                    self.warnings.append("api.yaml: Missing anthropic section")

                print("  ✓ api.yaml")

            except yaml.YAMLError as e:
                self.errors.append(f"api.yaml: Invalid YAML - {e}")
                success = False
        else:
            self.warnings.append("api.yaml not found")

        return success

    def _print_summary(self):
        """Print validation summary."""
        print("\n" + "="*60)
        print("Validation Summary")
        print("="*60)

        if self.errors:
            print(f"\n❌ {len(self.errors)} Error(s):")
            for error in self.errors:
                print(f"  - {error}")

        if self.warnings:
            print(f"\n⚠️  {len(self.warnings)} Warning(s):")
            for warning in self.warnings:
                print(f"  - {warning}")

        if not self.errors and not self.warnings:
            print("\n✅ All validations passed!")
        elif not self.errors:
            print("\n✅ No errors found (warnings can be addressed)")
        else:
            print("\n❌ Validation failed")


def main():
    parser = argparse.ArgumentParser(
        description="Validate framework components"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Run all validations (default)"
    )
    parser.add_argument(
        "--schemas",
        action="store_true",
        help="Validate JSON schemas only"
    )
    parser.add_argument(
        "--agents",
        action="store_true",
        help="Validate agent definitions only"
    )
    parser.add_argument(
        "--artifacts",
        metavar="DIR",
        help="Validate artifacts in directory"
    )
    parser.add_argument(
        "--test-cases",
        action="store_true",
        help="Validate test case YAML files only"
    )
    parser.add_argument(
        "--config",
        action="store_true",
        help="Validate configuration files only"
    )
    parser.add_argument(
        "--framework-dir",
        default="framework",
        help="Framework directory (default: framework)"
    )

    args = parser.parse_args()

    validator = FrameworkValidator(framework_dir=args.framework_dir)

    # If no specific validation selected, run all
    if not any([args.schemas, args.agents, args.artifacts, args.test_cases, args.config]):
        args.all = True

    success = True

    if args.all:
        success = validator.validate_all()
    else:
        if args.schemas:
            print("Validating Schemas...")
            if not validator.validate_schemas():
                success = False

        if args.agents:
            print("Validating Agent Definitions...")
            if not validator.validate_agents():
                success = False

        if args.artifacts:
            print(f"Validating Artifacts in {args.artifacts}...")
            if not validator.validate_artifacts(args.artifacts):
                success = False

        if args.test_cases:
            print("Validating Test Cases...")
            if not validator.validate_test_cases():
                success = False

        if args.config:
            print("Validating Configuration...")
            if not validator.validate_config():
                success = False

        validator._print_summary()

    sys.exit(0 if success and not validator.errors else 1)


if __name__ == "__main__":
    main()
