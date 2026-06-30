from __future__ import annotations

from batch_job_audit.models import Rule

PROJECT_NAME = 'batch-job-audit'
SUMMARY = 'Check batch job configs for retries, checkpoints, and duplicate safety.'
SAMPLE_RISK = 'nightly import retry forever checkpoint none dedupe missing'
SAMPLE_CLEAN = 'nightly import retry 3 checkpoint hourly dedupe job_run_id'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='retry-forever',
        severity='high',
        pattern='\\bretry forever|retries\\s*unlimited\\b',
        message='retry policy is unbounded',
        recommendation='Use bounded retries with alerting.',
    ),
    Rule(
        code='missing-checkpoint',
        severity='medium',
        pattern='\\bcheckpoint\\s*(none|missing|null)\\b',
        message='checkpointing is missing',
        recommendation='Add checkpoint or resume behavior.',
    ),
    Rule(
        code='missing-dedupe',
        severity='low',
        pattern='\\bdedupe\\s*(missing|none|null)\\b',
        message='duplicate handling is unclear',
        recommendation='Define idempotency or dedupe keys.',
    ),
)
