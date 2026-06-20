# JSON Diff 🔍

Compare, diff, merge, and patch JSON files with a powerful CLI.

## Features
- Deep structural diff of JSON files
- Colorized terminal output
- JSON Patch (RFC 6902) generation
- Merge two JSON objects
- Validate JSON syntax
- Pretty-print and minify
- Path-based extraction (JSONPath subset)

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
jsondiff compare a.json b.json                # Show differences
jsondiff patch a.json operations.json          # Apply JSON Patch
jsondiff merge base.json overlay.json          # Deep merge
jsondiff validate data.json                    # Check syntax
jsondiff pretty data.json                      # Pretty-print
jsondiff extract data.json "users.0.name"      # Extract by path
```

## License
MIT
