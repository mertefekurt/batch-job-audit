# batch-job-audit

**Audit Card.** Check batch job configs for retries, checkpoints, and duplicate safety.

## What It Catches

Batch jobs fail badly when they cannot resume or dedupe. This CLI audits job plans before they are scheduled.

## One-Minute Start

`batch-job-audit` accepts batch job config or runbook notes in text, JSON, JSONL, or CSV form.

## Output

```bash
python -m pip install -e ".[dev]"
batch-job-audit examples/sample.txt
batch-job-audit examples/sample.txt --json --fail-on medium
```

## Architecture

| Rule | Severity | Meaning |
|---|---:|---|
| `retry-forever` | high | retry policy is unbounded |
| `missing-checkpoint` | medium | checkpointing is missing |
| `missing-dedupe` | low | duplicate handling is unclear |

## Maintenance

```bash
ruff check .
pytest
python -m batch_job_audit --help
```

License: MIT

### Example Input

```text
nightly import retry forever checkpoint none dedupe missing
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the batch-job-audit policy surface explicit.
