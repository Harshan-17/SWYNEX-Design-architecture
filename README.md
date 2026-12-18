# SWYNEX Cloud Computing Internship — Task 01

**Assignment:** Design Architecture  
**Intern ID:** SWX-2026-007933  
**Project:** Demo web deployment (simulated)  
**Status:** Published submission — local validation: 4/4 passed

## Deliverables

- [Architecture diagram (editable SVG)](architecture/architecture.svg)
- [Technical report](reports/TASK-01-REPORT.md)
- [Submission checklist review](SUBMISSION-CHECKLIST-REVIEW.md)
- [Validation matrix](validation/validation-results.csv)
- [Validation evidence log](validation/evidence/validation-run.txt)
- [Input validator](scripts/validate_inputs.py)

## Repository layout

- `inputs/original/` — supplied practice CSV, data dictionary, mock JSON and validation template.
- `working/` — separate working copy, assumptions and dataset summary.
- `validation/` — results, evidence and synthetic edge-case inputs.
- `architecture/` — architecture diagram source.
- `reports/` — final report.
- `scripts/` — reproducible validation script.

## Reproduce

Requires Python 3.9+ and the standard library only. From the repository root:

```bash
python scripts/validate_inputs.py
```

The script reads the preserved source inputs and synthetic negative-test fixtures, then writes the validation matrix and evidence log. T02 and T03 are expected to reject their intentionally invalid test inputs.

## Architecture overview

Provider-neutral logical design with explicit identity/access, public-edge/network ingress, private application, private data/storage and local-sandbox boundaries. This is a design exercise; no cloud resources were provisioned and no production system was accessed.

## Assumptions and limitations

No cloud vendor, region, framework, database engine, IAM provider, CIDR plan, availability target or budget was specified. The architecture is therefore logical rather than a deployable provider-specific configuration. The supplied `unit_cost` field has no currency or billing basis, so no monetary total is inferred. All records are fictional practice data; synthetic invalid fixtures are kept separate from original inputs.

See the technical report and checklist review for details.
