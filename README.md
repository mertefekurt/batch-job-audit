# Batch Job Audit

![Batch Job Audit cover](assets/readme-cover.svg)

> Check batch job configs for retries, checkpoints, and duplicate safety

![stack](https://img.shields.io/badge/stack-Python-16a34a?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-dc2626?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-7c3aed?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-0891b2?style=flat-square)

## At a glance

| Area | Detail |
| --- | --- |
| Focus | batch jobs |
| Command | `batch-job-audit` |
| Formats | text, JSON, JSONL, CSV |
| Output | Markdown table or JSON |

## What it checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `retry-forever` | high | retry policy is unbounded |
| `missing-checkpoint` | medium | checkpointing is missing |
| `missing-dedupe` | low | duplicate handling is unclear |

## Try it locally

```bash
python -m pip install -e ".[dev]"
batch-job-audit examples/sample.txt
batch-job-audit examples/sample.txt --json --fail-on medium
```

## Notes from the code

`rules.py` keeps the project policy explicit, while `core.py` handles parsing and report rendering. The CLI stays thin on purpose so the checks are easy to test.

## Verify

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m batch_job_audit --help
```
