#!/usr/bin/env python3
"""
PII Redaction Tool (offline)

Redacts common personally identifiable information (PII) from text:
- Email addresses
- Phone numbers (conservative patterns)
- IPv4 addresses
- IBANs (basic validation pattern)
- URLs (optional)

Usage examples (Windows):
  py redact.py --in examples/input.txt --print --urls
  Get-Content -Raw examples/input.txt | py redact.py --stdin --print --urls

Notes:
- This is intentionally a baseline, fully offline tool (no API keys).
- Patterns are conservative to reduce false positives.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Pattern, Tuple


@dataclass(frozen=True)
class Rule:
    name: str
    pattern: Pattern[str]
    replacement: str


def compile_rules(redact_urls: bool = False) -> Tuple[Rule, ...]:
    # Email (RFC-ish, practical)
    email = Rule(
        "email",
        re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
        "[REDACTED_EMAIL]",
    )

    # IPv4 (simple; does not enforce 0-255 per octet to keep it readable)
    ipv4 = Rule(
        "ipv4",
        re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "[REDACTED_IP]",
    )

    # Phone numbers (conservative; aims to catch common formats without eating random numbers)
    # Examples it should catch:
    #   +49 176 12345678
    #   0176-12345678
    #   (030) 1234567
    phone = Rule(
        "phone",
        re.compile(
            r"""
            (?<!\w)                                      # left boundary (avoid words)
            (?:\+?\d{1,3}[\s\-]?)?                     # optional country code
            (?:\(?\d{2,5}\)?[\s\-]?)                  # area code
            \d{3,}                                        # subscriber
            (?:[\s\-]?\d{2,}){0,3}                      # optional extra groups
            (?!\w)                                        # right boundary
            """,
            re.VERBOSE,
        ),
        "[REDACTED_PHONE]",
    )

    # IBAN (basic pattern; real validation is out of scope for a simple demo)
    iban = Rule(
        "iban",
        re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b", re.IGNORECASE),
        "[REDACTED_IBAN]",
    )

    rules: Tuple[Rule, ...] = (email, ipv4, phone, iban)

    if redact_urls:
        url = Rule(
            "url",
            re.compile(r"\bhttps?://[^\s)\]]+\b", re.IGNORECASE),
            "[REDACTED_URL]",
        )
        rules = rules + (url,)

    return rules


def redact_text(text: str, rules: Iterable[Rule]) -> Tuple[str, Dict[str, int]]:
    stats: Dict[str, int] = {}
    out = text

    for rule in rules:
        out, n = rule.pattern.subn(rule.replacement, out)
        stats[rule.name] = stats.get(rule.name, 0) + n

    stats["total"] = sum(v for k, v in stats.items() if k != "total")
    return out, stats


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Offline PII redaction tool.")

    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--in", dest="inp", help="Input text file path.")
    src.add_argument("--stdin", dest="stdin", action="store_true", help="Read input text from STDIN.")

    p.add_argument("--out", dest="out", default="", help="Output file path (optional).")
    p.add_argument("--print", dest="print_out", action="store_true", help="Print redacted text to stdout.")
    p.add_argument("--urls", dest="urls", action="store_true", help="Also redact URLs.")
    p.add_argument("--json-stats", dest="json_stats", action="store_true", help="Print stats as JSON to stderr.")
    return p.parse_args()


def main() -> int:
    args = parse_args()

    if args.stdin:
        text = sys.stdin.read()
        source_label = "<stdin>"
    else:
        inp_path = Path(args.inp)
        if not inp_path.exists():
            print(f"ERROR: input file not found: {inp_path}", file=sys.stderr)
            return 2
        text = inp_path.read_text(encoding="utf-8", errors="replace")
        source_label = str(inp_path)

    rules = compile_rules(redact_urls=args.urls)
    redacted, stats = redact_text(text, rules)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(redacted, encoding="utf-8")
        print(f"Wrote redacted output to: {out_path} (source: {source_label})")

    if args.print_out or not args.out:
        # If no --out provided, default to printing
        print(redacted)

    if args.json_stats:
        print(json.dumps(stats, ensure_ascii=False, indent=2), file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
