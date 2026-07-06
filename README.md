![Batch Job Audit cover](assets/readme-cover.svg)

# Batch Job Audit

> Check batch job configs for retries, checkpoints, and duplicate safety

This is a review desk for batch jobs. The useful part is not a dashboard; it is the tiny repeatable moment where vague records become specific findings.

## Finding catalog for `batch-job-audit`

| Finding | Level | Why it matters |
| --- | --- | --- |
| `retry-forever` | high | retry policy is unbounded |
| `missing-checkpoint` | medium | checkpointing is missing |
| `missing-dedupe` | low | duplicate handling is unclear |

## Try the sample

```bash
git clone https://github.com/mertefekurt/batch-job-audit.git
cd batch-job-audit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

```bash
batch-job-audit examples/sample.txt
batch-job-audit examples/sample.txt --json
```

## Reading the output

- Markdown is meant for humans reviewing a change.
- JSON is meant for CI, scripts, or saved reports.
- `--fail-on` lets the repo decide how strict a gate should be.
