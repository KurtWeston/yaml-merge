"""Conflict resolution strategies for YAML merging."""

from abc import ABC, abstractmethod
from typing import Any


class MergeStrategy(ABC):
    """Base class for merge conflict resolution strategies."""
    
    @abstractmethod
    def resolve(self, base: Any, override: Any, path: str) -> Any:
        """Resolve conflict between base and override values."""
        pass


class FirstWinsStrategy(MergeStrategy):
    """Keep the first (base) value in conflicts."""
    
    def resolve(self, base: Any, override: Any, path: str) -> Any:
        return base


class LastWinsStrategy(MergeStrategy):
    """Keep the last (override) value in conflicts."""
    
    def resolve(self, base: Any, override: Any, path: str) -> Any:
        return override


class ErrorStrategy(MergeStrategy):
    """Raise error on conflicts."""
    
    def resolve(self, base: Any, override: Any, path: str) -> Any:
        raise ValueError(
            f"Merge conflict at '{path}': {base!r} vs {override!r}"
        )


class CustomStrategy(MergeStrategy):
    """Custom resolution using a user-provided function."""
    
    def __init__(self, resolver_fn):
        self.resolver_fn = resolver_fn
    
    def resolve(self, base: Any, override: Any, path: str) -> Any:
        return self.resolver_fn(base, override, path)
