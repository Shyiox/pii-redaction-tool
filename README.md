# PII Redaction Tool (offline)

A small **offline** command-line tool to redact common personally identifiable information (PII) from text.

## What it redacts
- Emails → `[REDACTED_EMAIL]`
- Phone numbers → `[REDACTED_PHONE]` (conservative patterns)
- IPv4 addresses → `[REDACTED_IP]`
- IBANs → `[REDACTED_IBAN]`
- URLs (optional) → `[REDACTED_URL]`

## Why this exists
When you work with support tickets, moderation queues, logs, or user reports, you often need to **share** text safely:
- internal debugging
- bug reports
- incident writeups
- documentation

This repo shows a clean baseline approach that runs without API keys.

## Quick start
Requires Python 3.10+.

```bash
python redact.py --in examples/input.txt --print
```

Write an output file:

```bash
python redact.py --in examples/input.txt --out examples/output.txt
```

Also redact URLs and show stats as JSON (printed to stderr):

```bash
python redact.py --in examples/input.txt --out examples/output.txt --urls --json-stats
```

## Notes / limitations
- Regex-based redaction is a **baseline**. It can miss edge cases or sometimes over-redact.
- For production, you can add:
  - country-specific phone patterns
  - IBAN checksum validation
  - Named Entity Recognition (NER)
  - optional LLM-assisted redaction (still keeping secrets out of the repo)

## License
MIT
