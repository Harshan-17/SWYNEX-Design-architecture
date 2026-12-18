# Initial input assumptions — recorded before validation

- Assignment: SWYNEX Cloud Computing Internship, Task 01 — Design architecture.
- Context: simulated demo web deployment; fictional practice case, not a real client engagement.
- Primary source: `inputs/original/practice-data.csv` (preserved unchanged).
- Companion files: data dictionary, mock JSON and validation template.
- Expected practice CSV: 24 records and fields in this order: `component`, `environment`, `requests`, `storage_gb`, `unit_cost`.
- `component` is categorical; supplied values are compute, storage and network.
- `environment` is categorical; supplied values are local and preview.
- `requests`, `storage_gb` and `unit_cost` are numeric practice values. No currency, billing period, rate or formula is defined for unit_cost; no cloud-cost total is inferred.
- Validation constraints: required fields present/non-blank; categorical values from observed categories; numeric values parseable and non-negative; requests and storage_gb whole numbers; at least one data row.
- Original values are not corrected or overwritten. Synthetic edge cases are separate under `validation/test-inputs/`.
- Architecture is provider-neutral because no cloud vendor, region, runtime, database engine, identity provider or availability target was specified.
- Only local/sandbox validation is performed; no cloud account, real identity provider, public endpoint or production environment is accessed.
