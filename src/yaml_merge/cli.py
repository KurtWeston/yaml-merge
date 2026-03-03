"""CLI interface for YAML merge tool."""

import sys
from pathlib import Path
from typing import Optional

import click
from ruamel.yaml import YAML

from yaml_merge.merger import YAMLMerger, ArrayMergeMode
from yaml_merge.strategies import (
    FirstWinsStrategy,
    LastWinsStrategy,
    ErrorStrategy,
)


@click.command()
@click.argument("files", nargs=-1, required=True, type=click.Path(exists=True))
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Output file (default: stdout)",
)
@click.option(
    "-s",
    "--strategy",
    type=click.Choice(["first", "last", "error"]),
    default="last",
    help="Conflict resolution strategy",
)
@click.option(
    "-a",
    "--array-mode",
    type=click.Choice(["replace", "concat", "merge"]),
    default="replace",
    help="Array handling mode",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Preview merge without writing output",
)
@click.option(
    "--max-depth",
    type=int,
    default=None,
    help="Maximum merge depth (default: unlimited)",
)
def main(
    files: tuple[str, ...],
    output: Optional[str],
    strategy: str,
    array_mode: str,
    dry_run: bool,
    max_depth: Optional[int],
) -> None:
    """Merge multiple YAML files with intelligent conflict resolution."""
    strategy_map = {
        "first": FirstWinsStrategy(),
        "last": LastWinsStrategy(),
        "error": ErrorStrategy(),
    }
    
    array_mode_map = {
        "replace": ArrayMergeMode.REPLACE,
        "concat": ArrayMergeMode.CONCATENATE,
        "merge": ArrayMergeMode.MERGE_BY_INDEX,
    }
    
    merger = YAMLMerger(
        strategy=strategy_map[strategy],
        array_mode=array_mode_map[array_mode],
        max_depth=max_depth,
    )
    
    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.default_flow_style = False
    
    try:
        documents = []
        for file_path in files:
            with open(file_path, "r") as f:
                doc = yaml.load(f)
                if doc is not None:
                    documents.append(doc)
        
        if not documents:
            click.echo("Error: No valid YAML documents found", err=True)
            sys.exit(1)
        
        result = merger.merge_multiple(documents)
        
        if dry_run:
            click.echo("Dry run - merge preview:", err=True)
        
        if output and not dry_run:
            with open(output, "w") as f:
                yaml.dump(result, f)
            click.echo(f"Merged YAML written to {output}", err=True)
        else:
            yaml.dump(result, sys.stdout)
    
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
