"""Validate versioned JSON Lines evidence without trusting or publishing it."""
from __future__ import annotations
from dataclasses import dataclass
import json
from pathlib import Path
import re
UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?Z$")
@dataclass(frozen=True)
class Violation:
    line: int
    message: str
def validate_jsonl(path: Path, schema: str, required: tuple[str, ...] = ("schema", "timestamp", "runId", "outcome")) -> list[Violation]:
    out = []; seen = set()
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip(): continue
        try: obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            out.append(Violation(number, f"invalid JSON: {exc.msg}")); continue
        if not isinstance(obj, dict): out.append(Violation(number, "row is not an object")); continue
        if obj.get("schema") != schema: out.append(Violation(number, f"schema must be {schema}"))
        for field in required:
            if field not in obj or obj[field] in (None, ""): out.append(Violation(number, f"missing/empty {field}"))
        if "timestamp" in obj and not (isinstance(obj["timestamp"], str) and UTC.match(obj["timestamp"])):
            out.append(Violation(number, "timestamp must be UTC ending in Z"))
        if "runId" in obj:
            seen.add(str(obj["runId"]))
    if not out and not seen: out.append(Violation(0, "no evidence rows found"))
    return out
