# Task 01 Report — Design Architecture

**Program:** SWYNEX Cloud Computing Internship  
**Project:** Demo web deployment (simulated)  
**Task:** Design architecture  
**Prepared:** 18 December 2026  
**Classification:** Fictional practice exercise; not a client or production design

## 1. Objective and acceptance criteria

The Task Brief requires a test architecture showing identity, storage and network boundaries; an architecture diagram; at least three validation cases with expected and observed results plus evidence; and documentation sufficient for reproduction. The Learning Guide additionally requires preserving the original input, creating a separate working copy, and running normal, empty/missing-input, and constraint-violation cases.

## 2. Architecture summary

The diagram is a provider-neutral logical design for a demo web application with a separate local-development boundary and an isolated preview cloud boundary.

### 2.1 Identity and access boundary

- An external identity provider authenticates users using OIDC/OAuth 2.0; MFA is required for privileged users.
- Authorization is enforced through role-based access control and least-privilege permissions.
- Human identities and workload/service identities are distinct. The application receives only scoped permissions to required data services.
- Runtime secrets are delivered through a secrets manager and are not stored in source control.

### 2.2 Network boundary

- The preview environment is isolated in a separate cloud project/account and VPC/VNet; it is not production.
- Public ingress is limited to DNS, a CDN/WAF layer and an HTTPS load balancer/ingress endpoint.
- The application workload runs in a private subnet with no public IP. Inbound traffic is allowed only from the load balancer.
- Data services are reachable through private routes/service endpoints only. Direct public database access is not permitted.
- Local development is a separate workstation/sandbox boundary with loopback/local-only access and synthetic fixtures.

### 2.3 Storage boundary

- Object storage holds static assets and uploads; access is private and granted through workload identity.
- A managed database stores application records in the private data zone and is not directly exposed to the internet.
- Encryption at rest and in transit, backup/versioning and restore testing are design requirements for a real provider implementation.
- Centralized logs, metrics, traces and security audit events are monitored through a restricted observability plane.

## 3. Inputs and observed data profile

The supplied practice data contains **24 records** and five fields: `component`, `environment`, `requests`, `storage_gb` and `unit_cost`.

| Field | Meaning from supplied data dictionary | Handling |
|---|---|---|
| `component` | Fictional component value | Categorical: compute, storage, network |
| `environment` | Fictional environment value | Categorical: local, preview |
| `requests` | Fictional request value | Whole-number, non-negative check |
| `storage_gb` | Fictional storage value in GB | Whole-number, non-negative check |
| `unit_cost` | Fictional unit-cost value | Numeric, non-negative; no currency or billing basis assumed |

Observed component counts: compute 7, network 7, storage 10. Environment counts: local 11, preview 13. Numeric ranges: requests 222–9897; storage_gb 2–10; unit_cost 20–34. Original data has zero blank/missing cells.

The supplied mock JSON and CSV contain the same 24 records and values after numeric normalization. The CSV remains the primary input as directed by the Task Brief.

## 4. Assumptions and decisions

1. Architecture is logical and provider-neutral because no cloud vendor, region, framework, database engine, identity service, target traffic, availability SLO or budget was supplied.
2. `local` and `preview` are practice environment labels; they do not prove any cloud resource exists.
3. Allowed categorical values are restricted to observed values: compute, storage, network and local, preview. New categories require an explicit schema update.
4. `requests` and `storage_gb` must be whole, non-negative numeric values. `unit_cost` must be numeric and non-negative. Missing/blank values are errors and are never silently replaced.
5. At least one data row is required. The empty-case fixture uses a header-only CSV.
6. The negative-request row is synthetic and intentionally invalid; it is not appended to or substituted for the original input.
7. `unit_cost` has no currency, period or formula in the dictionary. No aggregate cloud bill, price forecast or resource sizing is claimed.

Assumptions were recorded in `working/initial-assumptions.md` before validation.

## 5. Original-to-output workflow

1. Preserve supplied files unchanged under `inputs/original/`.
2. Create a separate copy at `working/working-practice-data.csv`.
3. Record assumptions and a dataset profile under `working/`.
4. Keep edge cases in separate files under `validation/test-inputs/`.
5. Run `scripts/validate_inputs.py`.
6. Save results in `validation/validation-results.csv` and `validation/evidence/validation-run.txt`.
7. Deliver the architecture diagram as editable SVG. The original local package also contains PNG/PDF renderings.

## 6. Validation evidence

`PASS` means the validator produced the expected behavior. For T02 and T03, the expected behavior is to reject intentionally invalid inputs.

| Test | Expected result | Observed result | Status |
|---|---|---|---|
| T01 — normal input | Accept 24 rows with zero validation errors | 24 rows read; zero errors | PASS |
| T02 — empty input | Reject header-only input with explicit no-data-rows message | Rejected: `input contains no data rows` | PASS |
| T03 — constraint violation | Reject row with `requests=-1`, identifying field and constraint | Rejected row 2; requests must be non-negative | PASS |
| T04 — CSV/JSON consistency | Confirm both representations contain identical 24 records | CSV and JSON each contain 24 normalized-identical records | PASS |

Evidence: `validation/evidence/validation-run.txt`. Machine-readable test matrix: `validation/validation-results.csv`. Synthetic fixtures are labeled and kept separate from source inputs.

## 7. Setup and reproduction

Requirements: Python 3.9 or newer; no third-party packages.

From repository root:

```bash
python scripts/validate_inputs.py
```

Expected result: four tests pass. The script rewrites the validation matrix and evidence log.

## 8. Limitations and next steps

- This is a design-only task. No cloud service was provisioned or deployed.
- The diagram is a reference pattern, not a selected-provider implementation.
- No application code, domain, traffic profile, region, compliance requirements, RTO/RPO, availability target or budget was included. Capacity, HA, DR and production readiness are not asserted.
- The practice data does not describe a network topology or map usage rows to resource IDs. It is used for schema/input validation, not to infer a live cloud footprint.
- `unit_cost` semantics are unspecified; it is validated as numeric only and is not aggregated.
- Before real deployment, define environment-specific IAM policies, secret rotation, firewall rules, TLS certificates, backup retention, monitoring alerts, infrastructure-as-code, vulnerability scanning and a tested recovery runbook.

## 9. Checklist review

See `SUBMISSION-CHECKLIST-REVIEW.md`. Task artifacts and local validation are complete. The repository URL is published; the intern should perform the portal's requested incognito/private-window access check before portal submission.
