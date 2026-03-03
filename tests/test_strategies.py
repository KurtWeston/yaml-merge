"""Tests for merge strategies."""

import pytest
from yaml_merge.strategies import (
    FirstWinsStrategy,
    LastWinsStrategy,
    ErrorStrategy,
    CustomStrategy,
)


class TestFirstWinsStrategy:
    def test_resolve_keeps_base_value(self):
        strategy = FirstWinsStrategy()
        result = strategy.resolve("base", "override", "path")
        assert result == "base"
    
    def test_resolve_with_different_types(self):
        strategy = FirstWinsStrategy()
        result = strategy.resolve([1, 2], {"key": "value"}, "path")
        assert result == [1, 2]


class TestLastWinsStrategy:
    def test_resolve_keeps_override_value(self):
        strategy = LastWinsStrategy()
        result = strategy.resolve("base", "override", "path")
        assert result == "override"
    
    def test_resolve_with_none_values(self):
        strategy = LastWinsStrategy()
        result = strategy.resolve(None, "value", "path")
        assert result == "value"


class TestErrorStrategy:
    def test_resolve_raises_error(self):
        strategy = ErrorStrategy()
        with pytest.raises(ValueError, match="Merge conflict at 'test.path'"):
            strategy.resolve("base", "override", "test.path")
    
    def test_error_message_contains_values(self):
        strategy = ErrorStrategy()
        with pytest.raises(ValueError, match="'base' vs 'override'"):
            strategy.resolve("base", "override", "path")


class TestCustomStrategy:
    def test_custom_function_called(self):
        def custom_fn(base, override, path):
            return f"{base}-{override}"
        
        strategy = CustomStrategy(custom_fn)
        result = strategy.resolve("a", "b", "path")
        assert result == "a-b"
    
    def test_custom_function_receives_path(self):
        paths = []
        def custom_fn(base, override, path):
            paths.append(path)
            return override
        
        strategy = CustomStrategy(custom_fn)
        strategy.resolve(1, 2, "test.path")
        assert paths == ["test.path"]
