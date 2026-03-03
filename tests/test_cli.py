"""Tests for CLI interface."""

import pytest
from click.testing import CliRunner
from pathlib import Path
import tempfile
import os
from yaml_merge.cli import main


@pytest.fixture
def temp_yaml_files():
    with tempfile.TemporaryDirectory() as tmpdir:
        file1 = Path(tmpdir) / "file1.yaml"
        file2 = Path(tmpdir) / "file2.yaml"
        output = Path(tmpdir) / "output.yaml"
        
        file1.write_text("a: 1\nb: 2\n")
        file2.write_text("b: 3\nc: 4\n")
        
        yield str(file1), str(file2), str(output)


class TestCLI:
    def test_merge_two_files_stdout(self, temp_yaml_files):
        file1, file2, _ = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2])
        assert result.exit_code == 0
        assert "a: 1" in result.output or "a:" in result.output
    
    def test_merge_with_output_file(self, temp_yaml_files):
        file1, file2, output = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "-o", output])
        assert result.exit_code == 0
        assert Path(output).exists()
    
    def test_first_wins_strategy(self, temp_yaml_files):
        file1, file2, _ = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "-s", "first"])
        assert result.exit_code == 0
    
    def test_error_strategy_with_conflict(self, temp_yaml_files):
        file1, file2, _ = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "-s", "error"])
        assert result.exit_code == 1
    
    def test_array_concat_mode(self, temp_yaml_files):
        file1, file2, _ = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "-a", "concat"])
        assert result.exit_code == 0
    
    def test_dry_run_mode(self, temp_yaml_files):
        file1, file2, output = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "-o", output, "--dry-run"])
        assert result.exit_code == 0
        assert not Path(output).exists()
    
    def test_max_depth_option(self, temp_yaml_files):
        file1, file2, _ = temp_yaml_files
        runner = CliRunner()
        result = runner.invoke(main, [file1, file2, "--max-depth", "2"])
        assert result.exit_code == 0
    
    def test_nonexistent_file_error(self):
        runner = CliRunner()
        result = runner.invoke(main, ["nonexistent.yaml"])
        assert result.exit_code != 0
    
    def test_no_files_provided(self):
        runner = CliRunner()
        result = runner.invoke(main, [])
        assert result.exit_code != 0
