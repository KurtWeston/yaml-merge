"""YAML merge tool with intelligent conflict resolution."""

__version__ = "0.1.0"

from yaml_merge.merger import YAMLMerger
from yaml_merge.strategies import (
    MergeStrategy,
    FirstWinsStrategy,
    LastWinsStrategy,
    ErrorStrategy,
)

__all__ = [
    "YAMLMerger",
    "MergeStrategy",
    "FirstWinsStrategy",
    "LastWinsStrategy",
    "ErrorStrategy",
]
