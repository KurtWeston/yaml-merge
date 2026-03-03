"""Tests for YAML merger core functionality."""

import pytest
from yaml_merge.merger import YAMLMerger, ArrayMergeMode
from yaml_merge.strategies import FirstWinsStrategy, LastWinsStrategy, ErrorStrategy


class TestYAMLMerger:
    def test_merge_simple_dicts(self):
        merger = YAMLMerger()
        base = {"a": 1, "b": 2}
        override = {"b": 3, "c": 4}
        result = merger.merge(base, override)
        assert result == {"a": 1, "b": 3, "c": 4}
    
    def test_merge_nested_dicts(self):
        merger = YAMLMerger()
        base = {"config": {"host": "localhost", "port": 8080}}
        override = {"config": {"port": 9000, "ssl": True}}
        result = merger.merge(base, override)
        assert result == {"config": {"host": "localhost", "port": 9000, "ssl": True}}
    
    def test_merge_with_first_wins_strategy(self):
        merger = YAMLMerger(strategy=FirstWinsStrategy())
        base = {"key": "original"}
        override = {"key": "new"}
        result = merger.merge(base, override)
        assert result == {"key": "original"}
    
    def test_merge_arrays_replace_mode(self):
        merger = YAMLMerger(array_mode=ArrayMergeMode.REPLACE)
        base = {"items": [1, 2, 3]}
        override = {"items": [4, 5]}
        result = merger.merge(base, override)
        assert result == {"items": [4, 5]}
    
    def test_merge_arrays_concatenate_mode(self):
        merger = YAMLMerger(array_mode=ArrayMergeMode.CONCATENATE)
        base = {"items": [1, 2]}
        override = {"items": [3, 4]}
        result = merger.merge(base, override)
        assert result == {"items": [1, 2, 3, 4]}
    
    def test_merge_arrays_merge_by_index(self):
        merger = YAMLMerger(array_mode=ArrayMergeMode.MERGE_BY_INDEX)
        base = {"items": [{"id": 1, "name": "a"}, {"id": 2}]}
        override = {"items": [{"name": "b"}, {"id": 3}]}
        result = merger.merge(base, override)
        assert result["items"][0] == {"id": 1, "name": "b"}
        assert result["items"][1] == {"id": 3}
    
    def test_merge_with_max_depth(self):
        merger = YAMLMerger(max_depth=1)
        base = {"a": {"b": {"c": 1}}}
        override = {"a": {"b": {"c": 2}}}
        result = merger.merge(base, override)
        assert result == {"a": {"b": {"c": 2}}}
    
    def test_merge_multiple_documents(self):
        merger = YAMLMerger()
        docs = [{"a": 1}, {"b": 2}, {"c": 3}]
        result = merger.merge_multiple(docs)
        assert result == {"a": 1, "b": 2, "c": 3}
    
    def test_merge_multiple_empty_list(self):
        merger = YAMLMerger()
        result = merger.merge_multiple([])
        assert result == {}
    
    def test_merge_preserves_base_structure(self):
        merger = YAMLMerger()
        base = {"a": 1, "b": 2}
        override = {"c": 3}
        result = merger.merge(base, override)
        assert "a" in result and "b" in result


class TestArrayMergeEdgeCases:
    def test_merge_empty_arrays(self):
        merger = YAMLMerger(array_mode=ArrayMergeMode.CONCATENATE)
        result = merger.merge({"items": []}, {"items": []})
        assert result == {"items": []}
    
    def test_merge_by_index_longer_override(self):
        merger = YAMLMerger(array_mode=ArrayMergeMode.MERGE_BY_INDEX)
        base = {"items": [1]}
        override = {"items": [2, 3, 4]}
        result = merger.merge(base, override)
        assert result == {"items": [2, 3, 4]}


class TestErrorHandling:
    def test_error_strategy_raises_on_conflict(self):
        merger = YAMLMerger(strategy=ErrorStrategy())
        with pytest.raises(ValueError, match="Merge conflict"):
            merger.merge({"key": "val1"}, {"key": "val2"})
    
    def test_merge_non_dict_values(self):
        merger = YAMLMerger()
        result = merger.merge("string", {"key": "value"})
        assert result == {"key": "value"}
