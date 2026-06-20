class DiffEngine:
    def diff(self, a, b, path=""):
        diffs = []
        if type(a) != type(b):
            diffs.append({"path": path or "/", "type": "type_change", "old": type(a).__name__, "new": type(b).__name__})
            return diffs
        if isinstance(a, dict):
            all_keys = set(list(a.keys()) + list(b.keys()))
            for k in sorted(all_keys):
                p = f"{path}.{k}" if path else k
                if k not in a:
                    diffs.append({"path": p, "type": "added", "value": b[k]})
                elif k not in b:
                    diffs.append({"path": p, "type": "removed", "value": a[k]})
                else:
                    diffs.extend(self.diff(a[k], b[k], p))
        elif isinstance(a, list):
            max_len = max(len(a), len(b))
            for i in range(max_len):
                p = f"{path}[{i}]"
                if i >= len(a):
                    diffs.append({"path": p, "type": "added", "value": b[i]})
                elif i >= len(b):
                    diffs.append({"path": p, "type": "removed", "value": a[i]})
                else:
                    diffs.extend(self.diff(a[i], b[i], p))
        elif a != b:
            diffs.append({"path": path or "/", "type": "changed", "old": a, "new": b})
        return diffs

class MergeEngine:
    def merge(self, base, override):
        result = base.copy() if isinstance(base, dict) else base
        if isinstance(base, dict) and isinstance(override, dict):
            for k, v in override.items():
                if k in result and isinstance(result[k], dict) and isinstance(v, dict):
                    result[k] = self.merge(result[k], v)
                else:
                    result[k] = v
        return result

def extract_path(data, path: str):
    parts = path.split(".")
    current = data
    for part in parts:
        if isinstance(current, list):
            current = current[int(part)]
        elif isinstance(current, dict):
            current = current[part]
        else:
            raise KeyError(f"Cannot traverse into {type(current)}")
    return current
