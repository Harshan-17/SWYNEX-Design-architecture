# SWYNEX Cloud Computing Internship — Task 01

**Assignment:** Design Architecture  
**Intern ID:** SWX-2026-007933  
**Project:** Demo web deployment (simulated)

## Deliverables

- `architecture/architecture.png` — architecture diagram (PNG)
- `architecture/architecture.svg` — editable vector diagram
- `architecture/architecture.pdf` — printable diagram
- `reports/TASK-01-REPORT.pdf` — final report
- `reports/TASK-01-REPORT.md` — editable report source
- `validation/validation-results.csv` — validation matrix with expected/observed results
- `validation/evidence/validation-run.txt` — captured validator output
- `scripts/validate_inputs.py` — reproducible input validator
- `inputs/original/` — supplied source files preserved unchanged
- `working/` — separate working copy, assumptions and summary
- `validation/test-inputs/` — synthetic negative test cases
- `reference/` — task brief, learning guide and submission checklist

## Reproduce

Requirements: Python 3.9+; standard library only.

Run:

```bash
python scripts/validate_inputs.py inputs/original/practice-data.csv
python scripts/validate_inputs.py validation/test-inputs/empty-input.csv
python scripts/validate_inputs.py validation/test-inputs/constraint-violation.csv
```

The mock JSON is included for source comparison. All supplied inputs are fictional practice material. The negative test inputs are explicitly synthetic.

## Architecture overview

The architecture is provider-neutral and simulated. It separates client access, an identity boundary, a network boundary, and data storage boundaries. No real cloud account, production system, credential, or external service was accessed.

## Assumptions and limitations

The task specifies a simulated demo deployment but does not mandate a cloud vendor, framework, region, authentication provider, network CIDRs, retention policy, or pricing unit. The diagram therefore describes logical boundaries rather than a deployable vendor-specific configuration. The practice CSV fields (`component`, `environment`, `requests`, `storage_gb`, `unit_cost`) are retained as provided; `unit_cost` is not interpreted as a currency amount because no unit is specified.

See the report and checklist review for design decisions, validations, evidence and limitations.
