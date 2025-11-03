"""Artifact management with versioning and validation."""

import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, List
import aiofiles
import jsonschema


class ArtifactManager:
    """Manages artifact storage, versioning, and validation.

    Implements content-hash versioning with 'latest' symlinks for easy access.
    All artifacts are stored as JSON with metadata and validated against schemas.
    """

    def __init__(self, base_path: str = "./artifacts"):
        """Initialize artifact manager.

        Args:
            base_path: Base directory for artifact storage
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    async def save_artifact(
        self,
        agent_id: str,
        artifact_type: str,
        content: Dict[str, Any],
        project_id: str
    ) -> Path:
        """Save artifact with versioning and 'latest' symlink.

        Args:
            agent_id: Agent identifier (e.g., 'research', 'frontend')
            artifact_type: Type of artifact (e.g., 'research-findings', 'component-plan')
            content: Artifact content as dictionary
            project_id: Project identifier

        Returns:
            Path to saved artifact file
        """
        # Create project directory
        project_dir = self.base_path / project_id
        project_dir.mkdir(parents=True, exist_ok=True)

        # Generate versioned filename
        timestamp = datetime.now().isoformat()
        content_hash = hashlib.md5(
            json.dumps(content, sort_keys=True).encode()
        ).hexdigest()[:8]

        filename = f"{artifact_type}_{timestamp}_{content_hash}.json"
        filepath = project_dir / filename

        # Add metadata
        artifact = {
            "metadata": {
                "agent_id": agent_id,
                "artifact_type": artifact_type,
                "project_id": project_id,
                "timestamp": timestamp,
                "content_hash": content_hash
            },
            "content": content
        }

        # Save artifact
        async with aiofiles.open(filepath, 'w') as f:
            await f.write(json.dumps(artifact, indent=2))

        # Update 'latest' symlink
        latest_link = project_dir / f"{artifact_type}_latest.json"
        if latest_link.exists() or latest_link.is_symlink():
            latest_link.unlink()
        latest_link.symlink_to(filename)

        return filepath

    async def load_artifact(
        self,
        project_id: str,
        artifact_type: str,
        version: Optional[str] = None
    ) -> Dict[str, Any]:
        """Load artifact by type and optional version.

        Args:
            project_id: Project identifier
            artifact_type: Type of artifact to load
            version: Specific version (timestamp_hash) or None for latest

        Returns:
            Artifact content as dictionary
        """
        project_dir = self.base_path / project_id

        if version is None:
            # Load latest via symlink
            filepath = project_dir / f"{artifact_type}_latest.json"
        else:
            # Load specific version
            filepath = project_dir / f"{artifact_type}_{version}.json"

        if not filepath.exists():
            raise FileNotFoundError(f"Artifact not found: {filepath}")

        async with aiofiles.open(filepath, 'r') as f:
            content = await f.read()
            return json.loads(content)

    async def validate_artifact(
        self,
        artifact: Dict[str, Any],
        schema_path: Path
    ) -> tuple[bool, Optional[str]]:
        """Validate artifact against JSON Schema.

        Args:
            artifact: Artifact to validate
            schema_path: Path to JSON Schema file

        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            async with aiofiles.open(schema_path, 'r') as f:
                schema_content = await f.read()
                schema = json.loads(schema_content)

            jsonschema.validate(artifact, schema)
            return True, None
        except jsonschema.ValidationError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Schema validation error: {str(e)}"

    def list_artifacts(
        self,
        project_id: str,
        artifact_type: Optional[str] = None
    ) -> List[Path]:
        """List all artifacts for a project.

        Args:
            project_id: Project identifier
            artifact_type: Optional filter by artifact type

        Returns:
            List of artifact file paths
        """
        project_dir = self.base_path / project_id

        if not project_dir.exists():
            return []

        if artifact_type:
            pattern = f"{artifact_type}_*.json"
        else:
            pattern = "*.json"

        # Exclude symlinks (latest links)
        artifacts = [
            p for p in project_dir.glob(pattern)
            if not p.is_symlink()
        ]

        return sorted(artifacts, key=lambda p: p.stat().st_mtime, reverse=True)
