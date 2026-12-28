# Penka 10.2 validation notes

## Actual model trial
One paired local run using Qwen2.5-Coder-0.5B-Instruct Q4_K_M via node-llama-cpp 3.22.5 on CPU. Temperature 0, seed 77, 220 generated tokens maximum, 2048 context, four threads and a new process per arm. The task was to write a Python clean(text) function to trim surrounding spaces and convert Persian and Arabic digits to ASCII while preserving leading zeros, inner spaces and string type. Both outputs compiled. Each was inspected before executing the eight assertions in penka-data-studio/scripts/test_digits.py on the generated function.

| Input | Assertions passed | Driver seconds |
|---|---:|---:|
| Prompt only | 2/8 | 10.41 |
| Prompt plus the bundled normalize_digits.py reference | 8/8 | 10.29 |

The reference contains a solution. This measures a narrow example of code reuse, not general model quality, latency improvement or a full host installation. An earlier exploratory treatment using long generic documentation hit the output limit. Costs and token usage were not measured. Keep unrelated instructions out of short tasks.

## Integration coverage
- Live local engines with synthetic data: MySQL 8.4, MongoDB 7.0.14 and Redis 8.0.2. The MySQL reader returned two tables, one foreign key and one missing primary key. MongoDB returned two collections with three indexes. Redis returned a positive memory count.
- Google Sheets converted an isolated synthetic workbook and evaluated order count, paid amount and share as 2, 30 and 30%. Apps Script logic was checked separately with a local fixture.
- ClamAV 1.4.6 rejected a harmless test PNG marked by a custom SHA-256 signature and admitted a different image. Full production signature freshness was not verified.
- AWS KMS adapter tested with Moto only. Power BI HTTP contract tested with simulated responses only. No live cloud IAM, DAX execution or service billing verification.
