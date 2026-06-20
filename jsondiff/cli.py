import click
import json
from jsondiff.engine import DiffEngine, MergeEngine, extract_path
from jsondiff.display import render_diff, render_patch
from rich.console import Console

console = Console()

@click.group()
def cli():
    """JSON Diff - Compare, merge, patch JSON files"""
    pass

@cli.command()
@click.argument("file_a", type=click.Path(exists=True))
@click.argument("file_b", type=click.Path(exists=True))
@click.option("--no-color", is_flag=True)
def compare(file_a, file_b, no_color):
    """Compare two JSON files"""
    a = json.loads(open(file_a).read())
    b = json.loads(open(file_b).read())
    engine = DiffEngine()
    diff = engine.diff(a, b)
    if not diff:
        console.print("[green]\u2705 Files are identical[/]")
    else:
        render_diff(console, diff, color=not no_color)
        console.print(f"\n[dim]{len(diff)} difference(s) found[/]")

@cli.command()
@click.argument("file_a", type=click.Path(exists=True))
@click.argument("file_b", type=click.Path(exists=True))
def merge(file_a, file_b):
    """Deep merge two JSON files (b overrides a)"""
    a = json.loads(open(file_a).read())
    b = json.loads(open(file_b).read())
    engine = MergeEngine()
    result = engine.merge(a, b)
    console.print_json(json.dumps(result, indent=2))

@cli.command()
@click.argument("file_a", type=click.Path(exists=True))
@click.argument("patch_file", type=click.Path(exists=True))
def patch(file_a, patch_file):
    """Apply JSON Patch (RFC 6902)"""
    data = json.loads(open(file_a).read())
    ops = json.loads(open(patch_file).read())
    from jsondiff.patch import apply_patch
    result = apply_patch(data, ops)
    console.print_json(json.dumps(result, indent=2))

@cli.command()
@click.argument("file", type=click.Path(exists=True))
def validate(file):
    """Validate JSON syntax"""
    try:
        json.loads(open(file).read())
        console.print("[green]\u2705 Valid JSON[/]")
    except json.JSONDecodeError as e:
        console.print(f"[red]\u274c Invalid JSON: {e}[/]")

@cli.command()
@click.argument("file", type=click.Path(exists=True))
def pretty(file):
    """Pretty-print JSON"""
    data = json.loads(open(file).read())
    console.print_json(json.dumps(data, indent=2))

@cli.command()
@click.argument("file", type=click.Path(exists=True))
@click.argument("path")
def extract(file, path):
    """Extract value by dot-path (e.g. users.0.name)"""
    data = json.loads(open(file).read())
    result = extract_path(data, path)
    if isinstance(result, (dict, list)):
        console.print_json(json.dumps(result, indent=2))
    else:
        console.print(str(result))

if __name__ == "__main__":
    cli()
