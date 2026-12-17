# Access route and ethics check

## 1. How the code reaches the judges

The repository is private. Brief 9.2 asks for code "in a Git repository or zipped bundle with a README" and the dataset in an open format.

| Option | For | Against |
|---|---|---|
| A. Zipped bundle on the shared drive (**proposed**) | No account is needed; judges open a link; the contents are controlled | The NEI steps cannot rebuild from it (see below) |
| B. Repository access | The full rebuild works as it is | Judges need accounts; the repository history still holds the earlier tracked `nei_cleaned.csv` with business names and addresses (layer specification, section 8) |

**Proposal for Joyce's decision:** option A, with a bundle that contains the code, the 17 layer CSV files (the dataset in an open format), the documentation, the figures and this package, and that leaves out `data/raw/` and the NEI interim files. The decision is recorded in the pull request.

### The NEI file

The NEI build reads `data/interim/nei_cleaned_deidentified.csv`, which holds `nei_id` and `objectid` (the build scripts select both). The project rules allow no `nei_id` in any submitted file, so a bundle that follows them cannot include that file. The sector crosswalk, size-band crosswalk and NEI aggregate scripts read it, so `run_all` stops at the layer rebuild when the file is absent, and any test that reads it fails (the validation report says the NEI aggregate check compares counts with the filtered NEI row total). The options are to supply the aggregate layer files and say plainly that the NEI steps need repository access, to give repository access instead, or to include the file with Joyce's written approval under the NEI terms.

### The dataset in an open format

The 4.1 data layer is 17 CSV files in `data/processed/layer/` (`LAYER_RELEASE_NOTES.md`, section 1), so the dataset is already in CSV. The bundle includes that folder.

## 2. Ethics check

| Check | Result |
|---|---|
| No identifying column or value in the layer tables | Covered by the layer tests (business name, address, postal code, website, `nei_id`); passed in the validation run of 2026-10-25 (`validation_report.md`) |
| `models/inputs/model_table.csv` | Read for this check: 1,841 rows and 16 columns, no identifying column names, and no postal-code, email or web-address pattern in any text column |
| No non-public NEI material | The build starts from the public de-identified file and uses no non-public material (`LAYER_RELEASE_NOTES.md`, section 4) |
| `data/interim/nei_cleaned_deidentified.csv` | Contains `nei_id` and `objectid`, so it stays out of the bundle unless Joyce approves otherwise |
| `nei_cleaned.csv` (names and addresses) | Not tracked; never in the bundle |
| Raw files | `data/raw/` is not in the bundle |
| Licences | NEI: Open Government Licence 2.0. Statistics Canada tables: Statistics Canada Open Licence. CFIB: see `references/DATA_LICENSES.md` |
| NEI terms given at onboarding | Held by Joyce; she checks the bundle against them before release |
| No advice to an identifiable business | Applies to the dashboard and the policy brief, which carry their own checks |

### Scan to run on the finished bundle folder

Replace the path with the bundle folder.

```
$bundle = "C:\path\to\bundle"
Get-ChildItem $bundle -Recurse -File | Where-Object { $_.Name -match 'nei_cleaned|OpenData_Consolidated' }
Get-ChildItem $bundle -Recurse -Include *.csv,*.md,*.txt,*.py,*.ps1,*.sh,*.html -File |
  Select-String -Pattern 'nei_id|objectid' -List | Select-Object Path
```

Expected result: no output. Any file listed is removed or explained before the bundle is released. The result of the scan on the final bundle is recorded in the pull request.
