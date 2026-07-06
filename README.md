# Batch Job Audit

| Detail | Value |
| --- | --- |
| Area | delivery |
| Entry | `batch-job-audit` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## Decision points

- `retry-forever` - retry policy is unbounded (high); Use bounded retries with alerting..
- `missing-checkpoint` - checkpointing is missing (medium); Add checkpoint or resume behavior..
- `missing-dedupe` - duplicate handling is unclear (low); Define idempotency or dedupe keys..

![Batch Job Audit cover](assets/readme-cover.svg)

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Run the sample

```bash
git clone https://github.com/mertefekurt/batch-job-audit.git
cd batch-job-audit
python -m pip install -e ".[dev]"
batch-job-audit examples/sample.txt
```
