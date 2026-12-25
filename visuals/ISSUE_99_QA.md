# Issue #99 - Figure QA Record

## Scope

QA record for G06-G10 trend and correlation figures and the G11 model diagnostics plan.

No files in `data/` or `src/` were modified for this work.

## 1. Build and output checks

| Figure | Script | PNG | PDF | Data CSV | Build |
|---|---|---|---|---|---|
| G06 | `fig_G06_ontario_entry_exit_rates.py` | `G06_ontario_entry_exit_rates.png` | `G06_ontario_entry_exit_rates.pdf` | `G06_ontario_entry_exit_rates.csv` | Passed |
| G07 | `fig_G07_ontario_exit_rates_by_sector.py` | `G07_ontario_exit_rates_by_sector.png` | `G07_ontario_exit_rates_by_sector.pdf` | `G07_ontario_exit_rates_by_sector.csv` | Passed |
| G08 | `fig_G08_ontario_exit_rates_by_size.py` | `G08_ontario_exit_rates_by_firm_size.png` | `G08_ontario_exit_rates_by_firm_size.pdf` | `G08_ontario_exit_rates_by_firm_size.csv` | Passed |
| G09 | `fig_G09_nei_turnover_proxy.py` | `G09_nei_turnover_proxy_by_year_pair.png` | `G09_nei_turnover_proxy_by_year_pair.pdf` | `G09_nei_turnover_proxy_by_year_pair.csv` | Passed |
| G10 | `fig_G10_age_business_mix_correlation.py` | `G10_age_business_mix_correlation.png` | `G10_age_business_mix_correlation.pdf` | `G10_age_business_mix_correlation.csv` | Passed |

## 2. Data and evidence checks

- G06-G08 are Ontario benchmarks and are labelled `benchmark_not_niagara`.
- G09 is an NEI listing-status proxy. Newly listed and became closed or vacant records are not treated as confirmed openings, closures, or succession.
- G09 small-cell records are not individually interpreted.
- G10 contains 12 named municipalities, with no duplicate municipality keys or unmatched municipalities in the joined inputs.
- G10 Census age measure is 2021 context data; CBC micro-business measure is January 2026 proxy data.
- G10 Spearman rho: -0.4203.
- G10 bootstrap 95% interval: [-0.8819, 0.2541], based on 10,000 valid draws with seed 42.
- G10 interpretation: No clear relationship across the 12 municipalities.
- G10 caveat: 12 municipalities only. Correlation is not causation. Population age is not owner age. The two measures are from different years (2021 and 2026).

## 3. Visual and policy review

- G06-G08 use grey styling and identify the figures as Ontario benchmarks, not Niagara results.
- G09 uses hatched proxy styling.
- G10 identifies the two evidence types as context and proxy.
- G10 includes the required limitations and non-causal interpretation.
- Visual review was completed for G06-G10. The user reported the reviewed figures passed the visual checks.
- Avoid claims of risk ranking, predicted business closure, or causal relationships.

## 4. Reproducibility

All five scripts were run twice. PNG, PDF, and CSV outputs matched their respective baseline SHA-256 hashes on the second run.

| Figure | PNG SHA-256 | PDF SHA-256 | CSV SHA-256 |
|---|---|---|---|
| G06 | `D31FB914998C84EB284C2EA0142BFEC52B4670B116FC1FEFF6D924FBD6F0BA6D` | `8F6E683F6B622BE0C2B59F50C48914FA555FBC5794CD5602AE67614A0E18A59F` | `A40600E4FB4B004FF8BC4D3A02946161A509FCE4CD5443D539922198C86CF782` |
| G07 | `B5CED7D32E998D66C6FFFCC39E9C7CC0BCDEB67180D96C1E31C00EE7A98BE391` | `A1C435101CA9D56A646D2A005B7FF2A297EA667D59EE6283F855EAA9A0A2BACB` | `5FDF86542E1791890885A7457126ED24A6F49A020F036E4DA80344329315AAF4` |
| G08 | `5B9AFDBF3A3840DA30BD4A0544153C847A6252BF64C4B53E6F38E6BADEF818F8` | `1F756A16740BA06BAE932A1F31352D10741EBBA53B5FCC1672767BE90B5CACE8` | `85FBDA8AC3F14E4EA2D393841FD6BFF08E6BF2D02ED8CDA35F96833AACC8B57E` |
| G09 | `91208365367D93A09656CA5C6CF3AACB8F4DC3163422A3CBE274643CDFC17575` | `B7976132C82C33A179BF2FDD6B8160975F0E7A4FE31911C76CA3AC7D5D425F1F` | `1F15F71D22AE1A1827BB3CAC436799591558A8B62091094CED8821AE28F7A928` |
| G10 | `D7C2C6E8DAD3211C197AD603FAFF405B5A1CA58A8CD8BD1A58405FD66A4A2959` | `40822588B28506DBE5BCA0EDCE52689776642F6D022648F34F06E3294EBEC6BE` | `633AF7137D9203769865E3C596149CD0928A95DC135F3A3ED96CC59731817116` |

## 5. G11 status and outstanding decisions

- G11 is not built.
- The inspected repository paths `notebooks/05_modelling/`, `notebooks/06_evaluation/`, and `models/` contained README files only; no validated model artifacts or evaluation outputs were found in those paths during inspection.
- No placeholder diagnostics were created.
- G11 remains pending confirmation from Joyce regarding Decision 3 and deliverable 4.5.
- G10's CBC source is labelled `proxy`, while the issue specification calls for `observed_niagara`. The figure and register retain the source evidence label `proxy` pending Joyce's clarification. The source evidence must not be relabelled without confirmation.

## 6. Current status

- G06-G10: built.
- G11: not built; confirmation required.
- Reproducibility: passed for all 15 PNG, PDF, and CSV outputs.
- No staging, commit, or push is performed by this QA record.
