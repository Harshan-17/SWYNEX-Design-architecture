#!/usr/bin/env python3
"""Validate the supplied SWYNEX Task 01 practice inputs (standard library only)."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["component", "environment", "requests", "storage_gb", "unit_cost"]
ALLOWED_COMPONENTS = {"compute", "storage", "network"}
ALLOWED_ENVIRONMENTS = {"local", "preview"}


def validate_rows(rows, fieldnames):
    errors = []
    if fieldnames != FIELDS:
        errors.append(f"header mismatch: expected {FIELDS}, got {fieldnames}")
        return errors
    if not rows:
        errors.append("input contains no data rows")
        return errors
    for row_num, row in enumerate(rows, start=2):
        missing = [field for field in FIELDS if row.get(field) is None or str(row.get(field)).strip() == ""]
        if missing:
            errors.extend(f"row {row_num}: missing/blank field '{field}'" for field in missing)
            continue
        if row.get("component") not in ALLOWED_COMPONENTS:
            errors.append(f"row {row_num}: component must be one of {sorted(ALLOWED_COMPONENTS)}")
        if row.get("environment") not in ALLOWED_ENVIRONMENTS:
            errors.append(f"row {row_num}: environment must be one of {sorted(ALLOWED_ENVIRONMENTS)}")
        for field in ("requests", "storage_gb", "unit_cost"):
            try:
                number = float(row[field])
            except (ValueError, TypeError):
                errors.append(f"row {row_num}: '{field}' must be numeric")
                continue
            if number < 0:
                errors.append(f"row {row_num}: '{field}' must be non-negative (got {row[field]})")
            if field in ("requests", "storage_gb") and not number.is_integer():
                errors.append(f"row {row_num}: '{field}' must be a whole number (got {row[field]})")
    return errors


def load_csv(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def build_result(test_id, case, expected, observed, passed, evidence):
    return {
        "test_id": test_id,
        "test_case": case,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence,
    }


def main():
    original = ROOT / "inputs/original/practice-data.csv"
    mock_json = ROOT / "inputs/original/mock-input.json"
    empty = ROOT / "validation/test-inputs/empty-input.csv"
    bad = ROOT / "validation/test-inputs/constraint-violation.csv"
    output_dir = ROOT / "validation"
    results, log = [], []

    headers, rows = load_csv(original)
    errors = validate_rows(rows, headers)
    observed = f"Read {len(rows)} records; {len(errors)} validation error(s)."
    results.append(build_result(
        "T01", "Normal supplied CSV input",
        "Accept all 24 rows with zero validation errors.", observed,
        len(rows) == 24 and not errors,
        "validation/evidence/validation-run.txt (T01)",
    ))
    log.append(f"T01: {observed}")
    log.extend(f"  ERROR: {error}" for error in errors)

    empty_headers, empty_rows = load_csv(empty)
    empty_errors = validate_rows(empty_rows, empty_headers)
    empty_observed = f"Rejected input: {empty_errors[0] if empty_errors else 'no error returned'}"
    results.append(build_result(
        "T02", "Empty/header-only input",
        "Reject input with an explicit no-data-rows validation message.", empty_observed,
        bool(empty_errors) and "no data rows" in empty_errors[0],
        "validation/test-inputs/empty-input.csv; validation/evidence/validation-run.txt (T02)",
    ))
    log.append(f"T02: {empty_observed}")

    bad_headers, bad_rows = load_csv(bad)
    bad_errors = validate_rows(bad_rows, bad_headers)
    bad_observed = f"Rejected input: {'; '.join(bad_errors)}"
    constraint_passed = any("requests" in error and "non-negative" in error for error in bad_errors)
    results.append(build_result(
        "T03", "Negative requests constraint violation",
        "Reject the synthetic row and identify requests as non-negative constraint violation.",
        bad_observed, constraint_passed,
        "validation/test-inputs/constraint-violation.csv; validation/evidence/validation-run.txt (T03)",
    ))
    log.append(f"T03: {bad_observed}")

    with mock_json.open(encoding="utf-8") as handle:
        json_rows = json.load(handle)
    normalized_csv = [
        {
            "component": row["component"],
            "environment": row["environment"],
            "requests": int(row["requests"]),
            "storage_gb": int(row["storage_gb"]),
            "unit_cost": int(row["unit_cost"]) if row["unit_cost"].isdigit() else float(row["unit_cost"]),
        }
        for row in rows
    ]
    identical = normalized_csv == json_rows
    json_observed = (
        f"CSV rows={len(normalized_csv)}; JSON rows={len(json_rows)}; "
        f"normalized records identical={identical}."
    )
    results.append(build_result(
        "T04", "CSV and mock JSON consistency",
        "Both supplied representations contain the same 24 records and field values.",
        json_observed, len(normalized_csv) == 24 and len(json_rows) == 24 and identical,
        "inputs/original/practice-data.csv; inputs/original/mock-input.json; validation/evidence/validation-run.txt (T04)",
    ))
    log.append(f"T04: {json_observed}")

    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "validation-results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"],
        )
        writer.writeheader()
        writer.writerows(results)

    passed = sum(item["pass_fail"] == "PASS" for item in results)
    log.extend([
        f"SUMMARY: {passed}/{len(results)} tests passed.",
        "Interpretation: PASS means the validator behaved as expected; T02 and T03 intentionally reject their synthetic test inputs.",
    ])
    evidence_dir = output_dir / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    (evidence_dir / "validation-run.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
