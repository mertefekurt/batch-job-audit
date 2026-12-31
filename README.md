# batch-job-audit

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check batch-job-audit`. This repository is archived.

Check batch job configs for retries, checkpoints, and duplicate safety.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `retry-forever` | high | Retry policy is unbounded | Use bounded retries with alerting |
| `missing-checkpoint` | medium | Checkpointing is missing | Add checkpoint or resume behavior |
| `missing-dedupe` | low | Duplicate handling is unclear | Define idempotency or dedupe keys |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/batch-job-audit.git
cd batch-job-audit
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
nightly import retry forever checkpoint none dedupe missing
```

```bash
batch-job-audit examples/sample.txt
```

```text
# batch-job-audit report

- risk level: **high**
- score: `9`
- records scanned: `1`

## Findings

- **high** `retry-forever` in `line:1`: retry policy is unbounded
  - next: Use bounded retries with alerting.
- **medium** `missing-checkpoint` in `line:1`: checkpointing is missing
  - next: Add checkpoint or resume behavior.
- **low** `missing-dedupe` in `line:1`: duplicate handling is unclear
  - next: Define idempotency or dedupe keys.
```

A record that passes every check looks like this:

```text
nightly import retry 3 checkpoint hourly dedupe job_run_id
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/batch_job_audit/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
