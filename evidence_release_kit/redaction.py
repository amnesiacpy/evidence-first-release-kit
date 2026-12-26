"""Conservative text redaction detectors. Never return the matched secret."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import re

DEFAULT_EXTENSIONS = {".md", ".txt", ".py", ".ps1", ".yml", ".yaml", ".json", ".jsonl", ".conf", ".sh", ".toml"}
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".pytest_cache", "evidence", "secrets", ".ssh"}
RULES = {
    "profile-path": re.compile(r"(?i)\b[A-Z]:\\Users\\(?!<)[^\\\s\"']+"),
    "non-noreply-email": re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
    "github-token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "aws-access-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private-key-header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
}
@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str

def files_under(root: Path, extensions=None):
    exts = set(extensions or DEFAULT_EXTENSIONS)
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in exts and not any(part in SKIP_DIRS for part in path.parts):
            yield path

def scan_text(root: Path, extra_literals: list[str] | None = None, allowed_emails: tuple[str, ...] = ("users.noreply.github.com",), extensions=None) -> list[Finding]:
    root = root.resolve(); findings = []
    for path in files_under(root, extensions):
        rel = path.relative_to(root).as_posix()
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for rule, regex in RULES.items():
                for match in regex.finditer(line):
                    if rule == "non-noreply-email" and any(match.group(0).lower().endswith("@" + ok) for ok in allowed_emails):
                        continue
                    findings.append(Finding(rel, number, rule))
            for index, literal in enumerate(extra_literals or []):
                if literal and literal.casefold() in line.casefold():
                    findings.append(Finding(rel, number, f"private-literal-{index + 1}"))
    return findings
