def render_diff(console, diffs, color=True):
    for d in diffs:
        path = d["path"]
        dtype = d["type"]
        if dtype == "added":
            console.print(f"  [green]+ {path}: {d['value']}[/]" if color else f"  + {path}: {d['value']}")
        elif dtype == "removed":
            console.print(f"  [red]- {path}: {d['value']}[/]" if color else f"  - {path}: {d['value']}")
        elif dtype == "changed":
            console.print(f"  [yellow]~ {path}: {d['old']} -> {d['new']}[/]" if color else f"  ~ {path}: {d['old']} -> {d['new']}")
        elif dtype == "type_change":
            console.print(f"  [magenta]! {path}: {d['old']} -> {d['new']}[/]" if color else f"  ! {path}: {d['old']} -> {d['new']}")

def render_patch(console, patch):
    for op in patch:
        console.print(f"  {op['op']} {op['path']}")
