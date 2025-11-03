"""Setup configuration for subagent-orchestration package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="subagent-orchestration",
    version="1.0.0",
    author="Subagent Orchestration Contributors",
    description="Multi-agent orchestration framework for building advanced web applications",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/subagent-orchestration",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        "anthropic>=0.18.0",
        "aiofiles>=23.0.0",
        "pyyaml>=6.0",
        "jsonschema>=4.17.0",
        "click>=8.1.0",
    ],
    entry_points={
        "console_scripts": [
            "orchestrate=src.cli:orchestrate",
            "validate-artifact=src.cli:validate",
            "evaluate=src.cli:evaluate",
        ],
    },
)
