"""Release-gate CLI: file presence, redaction scan, evidence shape, optional literals."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import sys
from . import __version__
from .redaction import scan_text
from .evidence import validate_jsonl

def main(argv=None):
    ap=argparse.ArgumentParser(prog="evidence-release-gate", description="Local-first release QC; never commits, posts or modifies artifacts.")
    ap.add_argument("--version", action="version", version=__version__)
    ap.add_argument("--root", required=True)
    ap.add_argument("--config", required=True, help="JSON gate configuration")
    ap.add_argument("--private-patterns", help="local newline-delimited literals; never commit")
    a=ap.parse_args(argv); root=Path(a.root).resolve(); conf=json.loads(Path(a.config).read_text(encoding="utf-8")); failed=0
    def result(ok,label):
        nonlocal failed
        print(("[PASS] " if ok else "[FAIL] ")+label)
        if not ok: failed+=1
    for rel in conf.get("required_files",[]): result((root/rel).is_file(),f"required file: {rel}")
    for rel in conf.get("forbidden_paths",[]): result(not (root/rel).exists(),f"forbidden path absent: {rel}")
    literals=[]
    if a.private_patterns:
        p=Path(a.private_patterns)
        if not p.is_file(): result(False,"private pattern file exists"); literals=[]
        else: literals=[x.strip() for x in p.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]
    findings=scan_text(root,literals,tuple(conf.get("allowed_email_domains",["users.noreply.github.com"])))
    result(not findings,"redaction scan: "+str(len(findings))+" finding(s)")
    for f in findings: print(f"  {f.path}:{f.line} {f.rule}")
    for rel in conf.get("evidence_examples",[]):
        path=root/rel
        if not path.is_file(): result(False,f"evidence example present: {rel}"); continue
        violations=validate_jsonl(path,conf.get("schema","evidence.v1"))
        result(not violations,f"evidence shape: {rel} ({len(violations)} violation(s))")
        for v in violations[:10]: print(f"  line {v.line}: {v.message}")
    print(f"RELEASE GATE {'PASSED' if failed==0 else 'FAILED'} failures={failed}"); return 0 if failed==0 else 1
