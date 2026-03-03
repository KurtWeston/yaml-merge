"""Core YAML merging logic with deep merge support."""

from enum import Enum
from typing import Any, Optional
from copy import deepcopy

from yaml_merge.strategies import MergeStrategy, LastWinsStrategy


class ArrayMergeMode(Enum):
    """Array handling modes."""
    REPLACE = "replace"
    CONCATENATE = "concatenate"
    MERGE_BY_INDEX = "merge_by_index"


class YAMLMerger:
    """Merge YAML documents with configurable strategies."""
    
    def __init__(
        self,
        strategy: Optional[MergeStrategy] = None,
        array_mode: ArrayMergeMode = ArrayMergeMode.REPLACE,
        max_depth: Optional[int] = None,
    ):
        self.strategy = strategy or LastWinsStrategy()
        self.array_mode = array_mode
        self.max_depth = max_depth
    
    def merge_multiple(self, documents: list[Any]) -> Any:
        """Merge multiple YAML documents."""
        if not documents:
            return {}
        
        result = deepcopy(documents[0])
        for doc in documents[1:]:
            result = self.merge(result, doc)
        return result
    
    def merge(self, base: Any, override: Any, path: str = "", depth: int = 0) -> Any:
        """Deep merge two YAML structures."""
        if self.max_depth is not None and depth >= self.max_depth:
            return self.strategy.resolve(base, override, path)
        
        if not isinstance(base, dict) or not isinstance(override, dict):
            if isinstance(base, list) and isinstance(override, list):
                return self._merge_arrays(base, override, path)
            return self.strategy.resolve(base, override, path)
        
        result = deepcopy(base)
        
        for key, value in override.items():
            current_path = f"{path}.{key}" if path else key
            
            if key not in result:
                result[key] = deepcopy(value)
            elif isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self.merge(result[key], value, current_path, depth + 1)
            elif isinstance(result[key], list) and isinstance(value, list):
                result[key] = self._merge_arrays(result[key], value, current_path)
            else:
                result[key] = self.strategy.resolve(result[key], value, current_path)
        
        return result
    
    def _merge_arrays(self, base: list, override: list, path: str) -> list:
        """Merge arrays based on configured mode."""
        if self.array_mode == ArrayMergeMode.REPLACE:
            return deepcopy(override)
        elif self.array_mode == ArrayMergeMode.CONCATENATE:
            return deepcopy(base) + deepcopy(override)
        elif self.array_mode == ArrayMergeMode.MERGE_BY_INDEX:
            result = deepcopy(base)
            for i, item in enumerate(override):
                if i < len(result):
                    if isinstance(result[i], dict) and isinstance(item, dict):
                        result[i] = self.merge(result[i], item, f"{path}[{i}]")
                    else:
                        result[i] = deepcopy(item)
                else:
                    result.append(deepcopy(item))
            return result
        return deepcopy(override)
