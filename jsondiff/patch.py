def apply_patch(data, operations):
    import copy
    result = copy.deepcopy(data)
    for op in operations:
        action = op.get("op")
        path = op.get("path", "").lstrip("/").split("/")
        if action == "add":
            _set_nested(result, path, op["value"])
        elif action == "remove":
            _remove_nested(result, path)
        elif action == "replace":
            _set_nested(result, path, op["value"])
    return result

def _set_nested(data, keys, value):
    current = data
    for key in keys[:-1]:
        current = current[int(key) if isinstance(current, list) else key]
    last = keys[-1]
    if isinstance(current, list):
        current.insert(int(last), value)
    else:
        current[last] = value

def _remove_nested(data, keys):
    current = data
    for key in keys[:-1]:
        current = current[int(key) if isinstance(current, list) else key]
    last = keys[-1]
    if isinstance(current, list):
        current.pop(int(last))
    else:
        del current[last]
