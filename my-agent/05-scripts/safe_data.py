"""Fail-closed reader for the repository's documented YAML subset; no dependencies.
Supports indented mappings/sequences, quoted/plain scalars and inline scalar lists.
Rejects duplicate keys, aliases, tags, multiline scalars and unsupported flow maps.
Install PyYAML for other projects; do not silently interpret unsupported syntax here.
"""
import ast
import json
import re

def scalar(s):
    s = s.strip()
    if not s:
        return None
    if s.startswith(("&", "*", "!", "|", ">", "{")):
        raise ValueError("Unsupported YAML construct: " + s[:60])
    if s.startswith('"'):
        return json.loads(s)
    if s.startswith("'"):
        if not s.endswith("'"):
            raise ValueError("Unclosed YAML quote")
        return s[1:-1].replace("''", "'")
    if s.startswith("["):
        if not s.endswith("]"):
            raise ValueError("Unclosed inline list")
        # Scalar lists only; commas inside quotes are kept.
        parts = re.split(r""",(?=(?:[^"']|"[^"]*"|'[^']*')*$)""", s[1:-1])
        return [scalar(x) for x in parts if x.strip()]
    s = re.split(r"\s+#", s, maxsplit=1)[0].rstrip()
    if s.lower() in ("true", "false"):
        return s.lower() == "true"
    if s.lower() in ("null", "~"):
        return None
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s

def load(text):
    if text.lstrip().startswith(("{", "[")):
        return json.loads(text, object_pairs_hook=unique)
    rows = []
    for no, line in enumerate(text.splitlines(), 1):
        if "\t" in line:
            raise ValueError(f"YAML tab at line {no}")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        rows.append((len(line)-len(line.lstrip()), line.strip(), no))
    if not rows:
        return {}
    def mapping_item(s, no):
        m = re.match(r"([^:#]+):(?:\s+(.*)|$)", s)
        if not m:
            raise ValueError(f"Unsupported YAML at line {no}: {s}")
        return m[1].strip(), (m[2] or "").strip()
    def block(i, indent):
        sequence = rows[i][1].startswith("- ") or rows[i][1] == "-"
        result = [] if sequence else {}
        while i < len(rows) and rows[i][0] == indent:
            _, s, no = rows[i]
            if sequence:
                if not (s.startswith("- ") or s == "-"):
                    raise ValueError(f"Mixed YAML collection at {no}")
                tail = s[1:].strip()
                i += 1
                if re.match(r"[^:#]+:(?:\s|$)", tail):
                    key, value = mapping_item(tail, no)
                    item = {}
                    if value:
                        item[key] = scalar(value)
                    elif i < len(rows) and rows[i][0] > indent+2:
                        item[key], i = block(i, rows[i][0])
                    else:
                        item[key] = None
                    if i < len(rows) and rows[i][0] > indent:
                        more, i = block(i, rows[i][0])
                        if not isinstance(more, dict) or set(item) & set(more):
                            raise ValueError(f"Invalid sequence mapping at {no}")
                        item.update(more)
                    result.append(item)
                elif tail:
                    result.append(scalar(tail))
                elif i < len(rows) and rows[i][0] > indent:
                    value, i = block(i, rows[i][0])
                    result.append(value)
                else:
                    result.append(None)
            else:
                key, value = mapping_item(s, no)
                if key in result:
                    raise ValueError(f"Duplicate YAML key {key} at {no}")
                i += 1
                if value:
                    result[key] = scalar(value)
                elif i < len(rows) and rows[i][0] > indent:
                    result[key], i = block(i, rows[i][0])
                else:
                    result[key] = None
        return result, i
    result, end = block(0, rows[0][0])
    if end != len(rows):
        raise ValueError(f"Invalid indentation at line {rows[end][2]}")
    return result

def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("Duplicate key: " + k)
        result[k] = v
    return result
