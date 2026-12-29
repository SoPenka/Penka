---
name: penka-data-studio
description: "Work with spreadsheets, Google Sheets, Apps Script, Power BI and data migration."
---
# penka-data-studio

Profile schema and types before edits. Preserve identifiers, formulas, locale, time zones, precision and permissions. Validate a representative sample and reconcile row counts, nulls, duplicates and totals before and after transfer. Use native connectors where available and never expose credentials. Back up or version consequential edits, use incremental checkpoints and report failed rows and validation evidence.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

For local CSVs, run scripts/profile_csv.py with an authorized file and optional delimiter. It returns counts, duplicate headers, malformed rows and truncation without emitting source rows. It is not a replacement for reconciliation, spreadsheet formula checks or database validation.

Run `python3 scripts/reconcile.py before.csv after.xlsx --key OrderId --amount Amount --target-sheet Orders` on trusted snapshots (openpyxl for XLSX). Strict text equality, row order independent. Preserve leading zeros as text. Use a single currency, up to 6 decimals, no grouping separators. Exit 1 for differences. Reject duplicate or blank IDs, formulas and workbook errors. Check the same snapshot timestamp, row filters and Excel date formats. Stage imports in a new tab, reconcile before switching readers and retain the prior version for rollback.

For Sheets use assets/audit.gs in a reviewed bound script on the intended active sheet. First row is header. Display values can differ from raw values. In Power BI load Orders at one row per order, map OrderId to text, Amount to fixed decimal and Status to text. Add each measure from assets/orders.dax separately. Validate filters with paid 30 and pending 70 (share 30%), then zero total (blank). Verify row-level permissions with a viewer account before sharing.

Run python3 scripts/stage.py source.csv NEW.sqlite --key OrderId for an isolated text staging table and full round-trip verification. XLSX supports --sheet. Preserve the existing destination and review types before a separate import.

For a digit-only conversion request load only scripts/normalize_digits.py. Keep the value as text. Test Persian and Arabic digits, leading zeros, blank input, mixed scripts, punctuation and internal spaces. Do not mix generic text cleanup or database migration instructions into the prompt for this narrow task.

In a dedicated test model import assets/orders.csv as Orders and add the three measures from assets/orders.dax. Use python scripts/powerbi.py DATASET_UUID only with an authorized dataset, Execute Queries enabled and a short-lived read-only access token injected via PENKA_POWERBI_TOKEN. The script sends a fixed aggregate DAX query to the Microsoft Power BI endpoint, does not create tables, and prints only status. Expected distinct orders 2, paid 30 and share 0.30. A simulated response test does not execute DAX.

Run node scripts/test_sheet.cjs for an offline SpreadsheetApp contract test of audit.gs. For live spreadsheet validation use synthetic orders in a new private spreadsheet, keep IDs as text and compare COUNTA, SUMIF and paid share to 2, 30 and 30%. A formula check does not establish Apps Script execution.

For live checks, local drills and deployment limits, consult [verification instructions](../penka-benchmark/VALIDATION-10.3.md).

For collaborative editing, offline queueing and conflict tests consult the [live application lab](../penka-realtime-engineering/lab/README.md).
