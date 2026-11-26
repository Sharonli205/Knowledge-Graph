#!/usr/bin/env python3
"""Unified read-only KDS pipeline check."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = NEW_ROOT / "05-scripts"


def run(args):
    return subprocess.run([sys.executable] + args, cwd=str(NEW_ROOT), capture_output=True, text=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check KDS mechanical gates.")
    parser.add_argument("--semantic", action="store_true", help="also fail on pending claim/relation reviews")
    parser.add_argument("--transcription", action="store_true", help="also check source paths exist")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    report = {}
    failures = []

    v = run([str(SCRIPTS / "validate.py"), "--quiet"])
    report["validate"] = v.returncode
    if v.returncode:
        failures.append("validate.py")

    s = run([str(SCRIPTS / "status.py"), "--check", "--quiet"])
    report["status"] = s.returncode
    if s.returncode:
        failures.append("status.py --check")

    required = [
        "03-knowledge/units/_index.json",
        "03-knowledge/relations.json",
        "03-knowledge/graph.json",
        "03-knowledge/structure/_index.json",
    ]
    for rel in required:
        if not (NEW_ROOT / rel).exists():
            failures.append(f"missing {rel}")

    if args.semantic:
        pending_claims = 0
        claims = NEW_ROOT / "03-knowledge/evidence/_claim_reviews.jsonl"
        if claims.exists():
            for line in claims.read_text(encoding="utf-8").splitlines():
                if line.strip() and json.loads(line).get("outcome") == "pending":
                    pending_claims += 1
        pending_rels = 0
        rels = NEW_ROOT / "03-knowledge/evidence/_relation_reviews.jsonl"
        if rels.exists():
            for line in rels.read_text(encoding="utf-8").splitlines():
                if line.strip() and not json.loads(line).get("reviewed"):
                    pending_rels += 1
        report["pending_claims"] = pending_claims
        report["pending_relations"] = pending_rels
        if pending_claims or pending_rels:
            failures.append("semantic review pending")

    if args.transcription:
        missing = []
        reg = NEW_ROOT / "02-sources/registry.yml"
        if reg.exists():
            for line in reg.read_text(encoding="utf-8").splitlines():
                stripped = line.strip()
                if stripped.startswith("path:"):
                    path = stripped.split(":", 1)[1].strip().strip('"')
                    if path and path != "—" and not Path(path).exists():
                        missing.append(path)
        report["missing_sources"] = len(missing)
        if missing:
            failures.append("missing source paths")

    report["failures"] = failures
    if not args.quiet:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
