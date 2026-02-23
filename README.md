# PII Redaction Tool (offline)

A small **offline** command-line tool that redacts common personally identifiable information (PII) from text.

This is a practical baseline for safely sharing:
- support tickets
- user reports
- logs / incident writeups
- documentation snippets

No API keys. No external services.

---

## What it redacts

- Emails → `[REDACTED_EMAIL]`
- Phone numbers → `[REDACTED_PHONE]` (conservative patterns)
- IPv4 addresses → `[REDACTED_IP]`
- IBANs → `[REDACTED_IBAN]`
- URLs (optional) → `[REDACTED_URL]`

---

## Quick start

### Windows (recommended)
Use the Python Launcher:

```bash
py --version
py redact.py --in examples/input.txt --print --urls
```

### macOS / Linux
If `python3` is available:

```bash
python3 --version
python3 redact.py --in examples/input.txt --print --urls
```

---

## Usage

Print redacted text to stdout:

```bash
py redact.py --in examples/input.txt --print --urls
```

Write output to a file:

```bash
py redact.py --in examples/input.txt --out examples/output.txt --urls
```

Show stats as JSON (printed to stderr):

```bash
py redact.py --in examples/input.txt --out examples/output.txt --urls --json-stats
```

Arguments:
- `--in` (required): input text file path
- `--out` (optional): output path to write the redacted text
- `--print`: print redacted text to stdout
- `--urls`: also redact URLs
- `--json-stats`: print redaction counts as JSON to stderr

---

## Example output

Command:

```bash
py redact.py --in examples/input.txt --print --urls
```

Output:

```text
Ticket #42 — Login issue

User says: "I can't login since this morning. Please help ASAP."
Contact: [REDACTED_EMAIL]
Phone: [REDACTED_PHONE]
Office: [REDACTED_PHONE]
IP seen in logs: [REDACTED_IP]
Possible IBAN mentioned: [REDACTED_IBAN]
Link: [REDACTED_URL]

Additional text:
- Another email: [REDACTED_EMAIL]
- Another IP: [REDACTED_IP]
```

---

## Why this matters (real-world context)

Even when you’re not publishing raw user data, it’s common to paste snippets into:
- internal tickets
- bug reports
- chat messages
- incident retrospectives

This tool helps you quickly remove obvious PII before sharing.

---

## Notes / limitations

This is a **regex-based baseline**:
- It can miss edge cases (false negatives).
- It can sometimes redact too much (false positives).

For production hardening you could add:
- stricter country-specific phone patterns
- IBAN checksum validation
- Named Entity Recognition (NER) for names/locations
- optional LLM-assisted redaction (still keeping secrets out of the repo)

---

## License

MIT
