# 05. Findings: succession context and benchmarks

**Author:** Adeleye Theophilus
**Date:** 2026-10-28
**Status:** draft

## Purpose

This section shows what the data layer can say about succession when no source measures succession for Niagara businesses. It reports Niagara context, Ontario benchmarks and one Canada benchmark. Each is labelled, and each is described with what it does not show.

## Body

### What this section can and cannot show

No source in the data layer gives the age of Niagara business owners, their retirement intentions, whether a business has a named successor, or why a business closed. What follows is context and benchmarks. None of it is a measured Niagara succession rate.

- **Niagara context** describes Niagara's population and workforce. It is background, and it is not about business owners.
- A **benchmark** is a figure for a larger area. Ontario figures are labelled "Ontario benchmark, not a Niagara result". The Canada figures are labelled "Canada benchmark, not a Niagara or Ontario result".
- The two kinds of evidence are never combined in one table or chart.

### Niagara context: population age

The Census is the count of the whole population that Statistics Canada carries out every five years. In this section, Niagara means the Niagara census division. Every share below is a share of all Niagara residents, of every age.

In 2021, 23.3% of Niagara's residents were aged 65 or over: 111,350 of 477,940 people (Niagara context, Census 2021). In 2016 the share was 21.4%: 95,845 of 447,890 people (Niagara context, Census 2016). The share rose by 1.9 percentage points between the two Censuses (Niagara context). Residents aged 55 to 64 made up 15.1% of the population in 2016 and 15.4% in 2021, a rise of 0.2 percentage points (Niagara context; the change is calculated from unrounded shares, so it differs slightly from subtracting the rounded figures). The median age, which splits residents into two equal halves, moved from 45.6 years to 46.0 years (Niagara context).

These figures suggest that older residents are a growing part of Niagara's population. They give background for communities where support for business succession may become relevant.

They do not show the age of business owners. Population age is not owner age: these figures count residents. They say nothing about whether any owner plans to retire, or whether any business will be sold, transferred or closed.

**Table 1. Niagara population by age, Census 2016 and 2021. Niagara context: this is population age, not the age of business owners.**

| Measure | 2016 | 2021 | Change, 2016 to 2021 |
|---|---|---|---|
| Residents, all ages | 447,890 | 477,940 | not given in the layer |
| Residents aged 65 or over | 95,845 | 111,350 | not given in the layer |
| Share of residents aged 65 or over | 21.4% | 23.3% | +1.9 percentage points |
| Residents aged 55 to 64 | 67,710 | 73,410 | not given in the layer |
| Share of residents aged 55 to 64 | 15.1% | 15.4% | +0.2 percentage points |
| Median age (years) | 45.6 | 46.0 | +0.4 years |

Source: context_census_age_municipality.csv, geography_level = niagara_cd, measures total_population, population_65_plus, share_65_plus, population_55_64, share_55_64, median_age and change_share_65_plus_pp, change_share_55_64_pp, change_median_age_years (Statistics Canada Census, table 98-10-0022-01).

### Niagara context: self-employment

Self-employment means working for oneself and not for an employer. The measure here counts self-employed people among employed people, excluding unpaid family workers, in the 2021 Census (a 25% sample of households) for the Niagara census division (Niagara context).

Self-employment is not business ownership. The data do not show which self-employed people own a business, or how many businesses they own.

The nine age groups in the table add up to 29,055 self-employed people in Niagara in 2021 (Niagara context, Census 2021). Of these, 12,015 were aged 55 or over, which is 41.4% of all self-employed people (Niagara context; a share of self-employed people, not of residents or of businesses). The largest age group was 55 to 64, with 7,460 people, followed by 45 to 54 with 6,410 and 35 to 44 with 5,695 (Niagara context). By sector (using NAICS, the North American Industry Classification System), the five with the most self-employed people were Construction, Professional, scientific and technical services, Health care and social assistance, Retail trade, and Administrative and support, waste management and remediation services. Together they hold 56.6% of the all-industries total (Niagara context). These are counts of people, not a ranking of succession risk.

**Table 2. Self-employed people by age group, Niagara, Census 2021 (25% sample). Niagara context: self-employment is not business ownership. Unpaid family workers are excluded.**

| Age group | Self-employed people |
|---|---|
| 15 to 19 years | 190 |
| 20 to 24 years | 710 |
| 25 to 29 years | 1,505 |
| 30 to 34 years | 2,530 |
| 35 to 44 years | 5,695 |
| 45 to 54 years | 6,410 |
| 55 to 64 years | 7,460 |
| 65 to 74 years | 3,610 |
| 75 years and over | 945 |
| All ages (sum of the nine cells) | 29,055 |

Source: context_selfemployment_niagara.csv, value, naics_sector_code = ALL, by age_group (Statistics Canada Census, table 98-10-0592-01, 2021).

**Table 3. The five sectors with the most self-employed people, Niagara, Census 2021. Niagara context: counts of people, not a ranking of succession risk.**

| Sector (NAICS code) | Self-employed people |
|---|---|
| Construction (23) | 4,615 |
| Professional, scientific and technical services (54) | 4,020 |
| Health care and social assistance (62) | 2,840 |
| Retail trade (44-45) | 2,505 |
| Administrative and support, waste management and remediation services (56) | 2,470 |

Source: context_selfemployment_niagara.csv, value, summed over age_group for each naics_sector_code (Statistics Canada Census, table 98-10-0592-01, 2021). None of these five sectors has a not-available age cell. Sector counts are sums of the age-group cells, so they can differ by a few people from the Census's published sector totals (TO CONFIRM). Sector counts are sums of the age-group cells, so they can differ by a few people from the Census's published sector totals (TO CONFIRM).

The data have limits. They cover Niagara as a whole, with no split by municipality. They come from a 25% sample, and counts are randomly rounded, so sums of cells can differ slightly from published totals (TO CONFIRM). Some cells are not available, and these are not zero: 41 of the table's 189 cells are not available (Niagara context). Public administration has no value in any of its nine age groups. Mining, quarrying, and oil and gas extraction, Utilities, and Management of companies and enterprises have 8 of 9 age groups not available, so they have no usable sector total and are not interpreted. The published sector cells add up to 29,025, which is 30 fewer than the all-industries total of 29,055. The cause of the difference is TO CONFIRM.

### Ontario benchmark: entry and exit

Business dynamics counts how many employer businesses appear and disappear each year. An entry is a new employer business. An exit is an employer business that is no longer active as an employer. An exit is not a closure: it can include a sale, a merger or a business that stops having employees, and the data do not say why. The figures are for Ontario, from Statistics Canada tables 33-10-0087-01 (by sector) and 33-10-0088-01 (by firm size), for 2012 to 2023, using the 2012 edition of NAICS. They cover private-sector employer businesses only. A rate is a count as a percentage of the average number of active businesses in the previous and the current year.

Across all Ontario sectors (Ontario benchmark, not a Niagara result), the average entry rate was 14.1% a year and the average exit rate was 12.3%. Yearly entry rates ranged from 12.4% to 16.2%, highest in 2019, and yearly exit rates from 11.6% to 15.2%, highest in 2020. In 2023 in Ontario (Ontario benchmark, not a Niagara result) there were 470,330 active employer businesses, 63,270 entries and 60,660 exits (counts are reported in units of 10).

Table 4 gives the average and the range for each sector. Utilities, Educational services, Health care and social assistance, and Public administration are not in the source, so they have no benchmark and none is filled in. Counts are rounded, so small sectors have noisy rates, and unclassified businesses are left out.

**Table 4. Ontario entry and exit rates by sector, 2012 to 2023: average (lowest year to highest year), per cent. Ontario benchmark, not a Niagara result. An exit is not a closure or a succession.**

| Sector (NAICS code) | Entry rate | Exit rate |
|---|---|---|
| All sectors (ALL) | 14.1% (12.4% to 16.2%) | 12.3% (11.6% to 15.2%) |
| Agriculture, forestry, fishing and hunting (11) | 9.2% (7.6% to 10.3%) | 9.5% (8.4% to 10.4%) |
| Mining, quarrying, and oil and gas extraction (21) | 15.3% (12.5% to 22.4%) | 15.4% (11.0% to 18.8%) |
| Construction (23) | 13.5% (11.4% to 15.2%) | 11.4% (10.2% to 14.6%) |
| Manufacturing (31-33) | 7.8% (7.1% to 8.7%) | 7.5% (6.6% to 9.2%) |
| Wholesale trade (41) | 7.1% (6.1% to 8.8%) | 8.1% (7.0% to 9.8%) |
| Retail trade (44-45) | 10.9% (9.6% to 13.0%) | 10.2% (8.7% to 12.8%) |
| Transportation and warehousing (48-49) | 17.1% (14.4% to 21.7%) | 11.0% (8.7% to 16.3%) |
| Information and cultural industries (51) | 13.6% (12.0% to 15.5%) | 12.6% (11.1% to 14.6%) |
| Finance and insurance (52) | 13.9% (12.3% to 15.8%) | 13.9% (12.5% to 16.6%) |
| Real estate and rental and leasing (53) | 15.0% (12.4% to 24.7%) | 13.6% (11.3% to 16.5%) |
| Professional, scientific and technical services (54) | 15.0% (13.2% to 16.1%) | 12.7% (11.8% to 15.1%) |
| Management of companies and enterprises (55) | 9.9% (8.2% to 12.8%) | 14.1% (11.8% to 17.4%) |
| Administrative and support, waste management and remediation services (56) | 12.8% (10.8% to 15.0%) | 11.5% (10.7% to 14.7%) |
| Arts, entertainment and recreation (71) | 12.1% (8.4% to 13.9%) | 11.3% (9.2% to 15.1%) |
| Accommodation and food services (72) | 13.1% (10.2% to 14.5%) | 11.3% (8.9% to 13.4%) |
| Other services (except public administration) (81) | 9.9% (8.7% to 11.9%) | 10.9% (9.2% to 13.3%) |

Source: benchmark_ontario_dynamics_sector.csv, measures entry_rate_avg_2012_2023, entry_rate_min_2012_2023, entry_rate_max_2012_2023, exit_rate_avg_2012_2023, exit_rate_min_2012_2023 and exit_rate_max_2012_2023 (Statistics Canada 33-10-0087-01).

Table 5 shows the same measures by firm size (Ontario benchmark, not a Niagara result). The smallest group, firms with fewer than 5 employees, had an average entry rate of 17.6% and an average exit rate of 15.5%. For firms with 50 employees or more the rates were 0.4% and 0.3%. These rates are derived: the source publishes counts for size groups, and the layer calculates the rates (see 03_methods.md). Size groups are based on Average Labour Units and do not match the NEI and CBC size bands.

**Table 5. Ontario entry and exit rates by firm size, 2012 to 2023: derived average (lowest year to highest year), per cent. Ontario benchmark, not a Niagara result. An exit is not a closure or a succession.**

| Firm size | Entry rate (derived) | Exit rate (derived) |
|---|---|---|
| Less than 5 employees | 17.6% (15.6% to 20.3%) | 15.5% (14.5% to 18.9%) |
| 5 to less than 20 employees | 2.7% (2.2% to 3.1%) | 2.3% (1.8% to 3.0%) |
| 20 to less than 50 employees | 0.9% (0.6% to 1.2%) | 0.8% (0.6% to 1.1%) |
| 50 employees or more | 0.4% (0.2% to 0.6%) | 0.3% (0.2% to 0.4%) |

Source: benchmark_ontario_dynamics_size.csv, measures entry_rate_derived_avg_2012_2023, entry_rate_derived_min_2012_2023, entry_rate_derived_max_2012_2023, exit_rate_derived_avg_2012_2023, exit_rate_derived_min_2012_2023 and exit_rate_derived_max_2012_2023 (Statistics Canada 33-10-0088-01; rates derived in the layer build).

These are Ontario rates, not Niagara rates, and an exit does not show a closure or a succession.

### Ontario benchmark: succession intentions

Statistics Canada's 2026 survey (table 33-10-1196-01) asked Ontario businesses about their "intentions for businesses to sell or transfer ownership within the next 10 years". Statistics Canada gives every estimate a quality letter from A (best) to F. E means use with caution, and F means too unreliable to be published. Each figure below shows its letter. The percentages are shares of surveyed Ontario businesses, as reported by their owners. They are not shares of Niagara businesses.

Across all industries (Ontario benchmark, not a Niagara result), 18.9% of businesses answered "Yes, business intends to sell or transfer ownership within the next 10 years" (quality A). 43.0% said they do not intend to (A), and for 38.1% the intention is unknown (A). Among the "yes" answers the table gives a timeline: 33.7% within 2 years, 27.5% within 3 to 5 years, 18.4% within 6 to 10 years and 20.4% with the timeline unknown (all quality B). These four shares add to 100.0%, which suggests they are shares of the businesses that intend to sell or transfer, and not of all Ontario businesses. The table notes do not state the denominator, so this is TO CONFIRM, and the timeline shares are not multiplied by 18.9%.

Table 6 shows the "yes" share by sector and by size group, with its quality letter. None of these figures is flagged E, and C and D are less precise. Rows are in code order and are not a ranking. They show what Ontario owners reported they intend. They do not show what any Niagara owner plans, or that a sale or transfer happened.

**Table 6. Ontario businesses intending to sell or transfer ownership within the next 10 years, by sector and size, 2026: share of surveyed businesses in each group (quality letter). Ontario benchmark, not a Niagara result.**

| Group | Share intending to sell or transfer | Quality letter |
|---|---|---|
| Agriculture, forestry, fishing and hunting (11) | 22.5% | C |
| Mining, quarrying, and oil and gas extraction (21) | 29.5% | D |
| Construction (23) | 15.5% | B |
| Manufacturing (31-33) | 19.6% | D |
| Wholesale trade (41) | 25.6% | D |
| Retail trade (44-45) | 23.0% | B |
| Transportation and warehousing (48-49) | 13.4% | B |
| Information and cultural industries (51) | 5.8% | A |
| Finance and insurance (52) | 12.2% | C |
| Real estate and rental and leasing (53) | 29.2% | D |
| Professional, scientific and technical services (54) | 11.6% | B |
| Administrative and support, waste management and remediation services (56) | 16.4% | C |
| Health care and social assistance (62) | 9.6% | B |
| Arts, entertainment and recreation (71) | 19.1% | D |
| Accommodation and food services (72) | 38.9% | C |
| Other services (except public administration) (81) | 30.8% | C |
| 1 to 4 employees | 14.6% | A |
| 5 to 19 employees | 27.8% | B |
| 20 to 99 employees | 18.2% | B |
| 100 or more employees | 12.5% | B |

Source: benchmark_ontario_succession.csv, table_id = 33-10-1196-01, category = "Yes, business intends to sell or transfer ownership within the next 10 years", columns business_characteristic, value and quality_flag (Statistics Canada 33-10-1196-01, 2026).

The full Ontario benchmark table has 3,332 rows. Of these, 367 are flagged E (use with caution), 592 are suppressed (quality letter F) and 498 are not available. Missing values are left empty and are not treated as zero.

### Canada benchmark: CFIB

The Canadian Federation of Independent Business (CFIB) report Succession Tsunami (2022) is a national survey of 2,479 small-business owners (Canada benchmark, not a Niagara or Ontario result). Whether the respondents are CFIB members is TO CONFIRM. Table 7 gives all 13 findings, with the report page and the group each percentage applies to. The groups differ.

Of the owners surveyed, 76.0% plan to exit within the next 10 years. An intention to exit does not indicate a confirmed transfer or succession outcome. 46.0% have no succession plan, 45.0% have an informal or unwritten plan and 9.0% have a formal written plan. Among owners who intend to exit within 12 months, 16.0% have a formal written plan and 54.0% an informal one. 54.0% named finding a buyer or suitable successor as the top obstacle, which is not a 54 percent succession failure or closure probability. The exit-method answers (49.0%, 24.0%, 23.0% and 21.0%) are not mutually exclusive and are not added together.

**Table 7. CFIB survey findings, Canada, 2022. Canada benchmark, not a Niagara or Ontario result.**

| Finding | Share | Group the percentage applies to | Report page |
|---|---|---|---|
| Owners planning to exit within the next 10 years | 76.0% | 2,479 small-business owners | 4 |
| Intended exit method: buyer(s) unrelated to family | 49.0% | 2,479 small-business owners | 8 |
| Intended exit method: family member(s) | 24.0% | 2,479 small-business owners | 8 |
| Intended exit method: employee(s) | 23.0% | 2,479 small-business owners | 8 |
| Intended exit method: transfer to family member(s) | 21.0% | 2,479 small-business owners | 8 |
| Succession planning: formal written plan | 9.0% | 2,479 small-business owners | 11 |
| Succession planning: informal unwritten plan | 45.0% | 2,479 small-business owners | 11 |
| Succession planning: no succession plan | 46.0% | 2,479 small-business owners | 11 |
| Owners intending to exit within 12 months: formal written plan | 16.0% | Owners intending to exit within 12 months | 12 |
| Owners intending to exit within 12 months: informal unwritten plan | 54.0% | Owners intending to exit within 12 months | 12 |
| Owners intending to exit in 6 to 10 years: formal written plan | 6.0% | Owners intending to exit in 6 to 10 years | 12 |
| Owners intending to exit in 6 to 10 years: informal unwritten plan | 44.0% | Owners intending to exit in 6 to 10 years | 12 |
| Top obstacle: finding a buyer or suitable successor | 54.0% | 2,479 small-business owners | 14 |

Source: benchmark_canada_cfib.csv, columns measure, value, population and source_page (CFIB, Succession Tsunami, 2022).

### Proxy register

A proxy is an indirect signal used when the real thing cannot be measured. The layer holds ten proxies (Table 8). Some are built from the NEI and CBC business counts reported in section 04, and they are listed here without counts. For each proxy, the register states what it is not. None of them measures succession for Niagara businesses.

**Table 8. The ten proxies in the data layer. The label in the last column is the evidence type of each row.**

| Proxy | What it measures | Why it is relevant | What it is not | Evidence label |
|---|---|---|---|---|
| Business age (NEI opening year) | Years since a business opened, in age bands | Business maturity may help identify groups for further succession research | The owner's age, or proof that succession is planned | proxy |
| Micro-business share (CBC, 1 to 4 employees) | Share of employer businesses with 1 to 4 employees | Small employer businesses may face different continuity and transfer constraints | A measure of owner-operators or succession plans | proxy |
| Sector exposure | Business distribution by industry sector | Industry context for comparing business composition | A direct measure of succession risk | proxy |
| Population aged 65+ share | Share of residents aged 65 or older | Demographic context for communities where succession support may be relevant | The share of business owners aged 65+ | context |
| Population aged 55 to 64 share | Share of residents aged 55 to 64 | Context on the population approaching typical retirement ages | Owners' retirement plans or succession risk | context |
| Self-employed by age and sector | Counts of self-employed people by age group and sector, Niagara-wide | Age patterns among self-employed people that may inform further research | A direct count of business owners, or a municipal measure | context |
| NEI inventory turnover | Businesses newly listed or marked closed or vacant between inventory snapshots | An indirect local signal of change in the business inventory | A closure rate, or proof that a succession occurred | proxy |
| Ontario sale or transfer intention by sector | Ontario survey shares reporting an intention to sell or transfer within 10 years | Provincial context for intentions by business characteristic | A Niagara rate, or evidence that a sale or transfer occurred | benchmark_not_niagara |
| Ontario exit rate by sector and size | Ontario employer businesses that stopped being active, by sector and size group | Broader context for continuity challenges | A succession-related closure rate | benchmark_not_niagara |
| CFIB succession planning gaps | Canadian survey evidence on plans, exit methods and obstacles | National context on planning gaps and transfer challenges | A Niagara or Ontario estimate | benchmark_not_niagara |

Source: proxy_register.csv, columns proxy_name, what_it_measures, why_relevant_to_succession, what_it_is_not and evidence_type (wording shortened).

### What the pieces add up to

The layer can describe context and benchmarks. Niagara context shows an older population and a self-employed workforce in which 41.4% of people are aged 55 or over (Niagara context: people, not business owners). Ontario owners report intentions to sell or transfer, at 18.9% (Ontario benchmark, not a Niagara result). Canadian owners report gaps in succession planning, with 46.0% having no succession plan (Canada benchmark, not a Niagara or Ontario result). These come from different groups, years and questions, so they cannot be added together or compared number by number. For example, the 18.9% of Ontario businesses intending to sell or transfer (Ontario benchmark, not a Niagara result) and the 76.0% of CFIB owners planning to exit within 10 years (Canada benchmark, not a Niagara or Ontario result) are different measures.

The layer cannot measure Niagara succession exposure, and none of these numbers is a Niagara succession rate. For that, the data would need, for Niagara businesses, the owner's age, retirement intentions, whether a succession plan or a successor exists, why a business closed, and entry and exit figures for municipalities. These gaps are set out in 06_limitations.md. No estimate of exposure is drawn here. That belongs to deliverables 4.5 and 4.7, which are not finished.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Niagara residents, 2016 | 447,890 | context_census_age_municipality.csv | total_population, geography_level = niagara_cd, year 2016 | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Niagara residents, 2021 | 477,940 | context_census_age_municipality.csv | total_population, geography_level = niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Niagara residents aged 65 or over, 2016 | 95,845 | context_census_age_municipality.csv | population_65_plus, niagara_cd, year 2016 | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Niagara residents aged 65 or over, 2021 | 111,350 | context_census_age_municipality.csv | population_65_plus, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Share of residents aged 65 or over, 2016 | 21.4% | context_census_age_municipality.csv | share_65_plus, niagara_cd, year 2016 | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Share of residents aged 65 or over, 2021 | 23.3% | context_census_age_municipality.csv | share_65_plus, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Change in the share aged 65 or over | 1.9 percentage points | context_census_age_municipality.csv | change_share_65_plus_pp, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Niagara residents aged 55 to 64, 2016 | 67,710 | context_census_age_municipality.csv | population_55_64, niagara_cd, year 2016 | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Niagara residents aged 55 to 64, 2021 | 73,410 | context_census_age_municipality.csv | population_55_64, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Share of residents aged 55 to 64, 2016 | 15.1% | context_census_age_municipality.csv | share_55_64, niagara_cd, year 2016 (layer value 15.12) | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Share of residents aged 55 to 64, 2021 | 15.4% | context_census_age_municipality.csv | share_55_64, niagara_cd, year 2021 (layer value 15.36) | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Change in the share aged 55 to 64 | 0.2 percentage points | context_census_age_municipality.csv | change_share_55_64_pp, niagara_cd, year 2021 (layer value 0.24) | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Median age, 2016 | 45.6 years | context_census_age_municipality.csv | median_age, niagara_cd, year 2016 | context | Statistics Canada Census 98-10-0022-01, 2016 |
| Median age, 2021 | 46.0 years | context_census_age_municipality.csv | median_age, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2021 |
| Change in median age | 0.4 years | context_census_age_municipality.csv | change_median_age_years, niagara_cd, year 2021 | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Self-employed people, all industries and ages | 29,055 | context_selfemployment_niagara.csv | value, naics_sector_code = ALL, summed over the nine age groups (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Number of age groups | nine | context_selfemployment_niagara.csv | age_group (9 distinct values) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Sample share of the Census | 25% | context_selfemployment_niagara.csv | source (text: "Statistics Canada Census 2021 (25% sample)") | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Self-employed aged 15 to 19 | 190 | context_selfemployment_niagara.csv | value, ALL, age_group = 15 to 19 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 20 to 24 | 710 | context_selfemployment_niagara.csv | value, ALL, age_group = 20 to 24 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 25 to 29 | 1,505 | context_selfemployment_niagara.csv | value, ALL, age_group = 25 to 29 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 30 to 34 | 2,530 | context_selfemployment_niagara.csv | value, ALL, age_group = 30 to 34 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 35 to 44 | 5,695 | context_selfemployment_niagara.csv | value, ALL, age_group = 35 to 44 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 45 to 54 | 6,410 | context_selfemployment_niagara.csv | value, ALL, age_group = 45 to 54 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 55 to 64 | 7,460 | context_selfemployment_niagara.csv | value, ALL, age_group = 55 to 64 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 65 to 74 | 3,610 | context_selfemployment_niagara.csv | value, ALL, age_group = 65 to 74 years | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 75 and over | 945 | context_selfemployment_niagara.csv | value, ALL, age_group = 75 years and over | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed aged 55 or over | 12,015 | context_selfemployment_niagara.csv | value, ALL, age groups 55 to 64, 65 to 74 and 75 and over added together (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Share of self-employed people aged 55 or over | 41.4% | context_selfemployment_niagara.csv | 12,015 divided by 29,055 (calculated from value, ALL) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed in Construction (23) | 4,615 | context_selfemployment_niagara.csv | value, naics_sector_code = 23, summed over age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); no not-available cells |
| Self-employed in Professional, scientific and technical services (54) | 4,020 | context_selfemployment_niagara.csv | value, naics_sector_code = 54, summed over age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); no not-available cells |
| Self-employed in Health care and social assistance (62) | 2,840 | context_selfemployment_niagara.csv | value, naics_sector_code = 62, summed over age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); no not-available cells |
| Self-employed in Retail trade (44-45) | 2,505 | context_selfemployment_niagara.csv | value, naics_sector_code = 44-45, summed over age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); no not-available cells |
| Self-employed in Administrative and support, waste management and remediation services (56) | 2,470 | context_selfemployment_niagara.csv | value, naics_sector_code = 56, summed over age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); no not-available cells |
| Share of the all-industries total held by the five largest sectors | 56.6% | context_selfemployment_niagara.csv | the five sector totals added together and divided by 29,055 (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Not-available cells in the table | 41 of 189 | context_selfemployment_niagara.csv | value_status = not_available | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Sectors with 8 of 9 age groups not available (Mining 21, Utilities 22, Management of companies 55) | 8 of 9 | context_selfemployment_niagara.csv | value_status = not_available, by naics_sector_code | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Public administration (91): age groups not available | 9 of 9 | context_selfemployment_niagara.csv | value_status = not_available, naics_sector_code = 91 | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Sum of the published sector cells | 29,025 | context_selfemployment_niagara.csv | value, 20 sectors, value_status = ok (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| All-industries total minus the sector-cell sum | 30 | context_selfemployment_niagara.csv | 29,055 minus 29,025 (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample); cause TO CONFIRM |
| Ontario businesses intending to sell or transfer within 10 years | 18.9% | benchmark_ontario_succession.csv | category = Yes, business intends to sell or transfer ownership within the next 10 years; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag A |
| Ontario businesses not intending to sell or transfer within 10 years | 43.0% | benchmark_ontario_succession.csv | category = No, business does not intend to sell or transfer ownership within the next 10 years; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag A |
| Ontario businesses with intention unknown | 38.1% | benchmark_ontario_succession.csv | category = Intentions for businesses to sell or transfer ownership within the next 10 years, unknown; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag A |
| Of those intending to sell or transfer: timeline within 2 years | 33.7% | benchmark_ontario_succession.csv | category = Yes, business intends to sell or transfer ownership within the next 10 years, timeline within 2 years; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Of those intending to sell or transfer: timeline within 3 to 5 years | 27.5% | benchmark_ontario_succession.csv | category = Yes, business intends to sell or transfer ownership within the next 10 years, timeline within 3 to 5 years; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Of those intending to sell or transfer: timeline within 6 to 10 years | 18.4% | benchmark_ontario_succession.csv | category = Yes, business intends to sell or transfer ownership within the next 10 years, timeline within 6 to 10 years; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Of those intending to sell or transfer: timeline unknown | 20.4% | benchmark_ontario_succession.csv | category = Yes, business intends to sell or transfer ownership within the next 10 years, timeline unknown; business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Agriculture, forestry, fishing and hunting [11] | 22.5% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Agriculture, forestry, fishing and hunting [11] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag C |
| Ontario, intending to sell or transfer, Mining, quarrying, and oil and gas extraction [21] | 29.5% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Mining, quarrying, and oil and gas extraction [21] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag D |
| Ontario, intending to sell or transfer, Construction [23] | 15.5% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Construction [23] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Manufacturing [31-33] | 19.6% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Manufacturing [31-33] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag D |
| Ontario, intending to sell or transfer, Wholesale trade [41] | 25.6% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Wholesale trade [41] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag D |
| Ontario, intending to sell or transfer, Retail trade [44-45] | 23.0% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Retail trade [44-45] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Transportation and warehousing [48-49] | 13.4% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Transportation and warehousing [48-49] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Information and cultural industries [51] | 5.8% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Information and cultural industries [51] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag A |
| Ontario, intending to sell or transfer, Finance and insurance [52] | 12.2% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Finance and insurance [52] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag C |
| Ontario, intending to sell or transfer, Real estate and rental and leasing [53] | 29.2% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Real estate and rental and leasing [53] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag D |
| Ontario, intending to sell or transfer, Professional, scientific and technical services [54] | 11.6% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Professional, scientific and technical services [54] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Administrative and support, waste management and remediation services [56] | 16.4% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Administrative and support, waste management and remediation services [56] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag C |
| Ontario, intending to sell or transfer, Health care and social assistance [62] | 9.6% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Health care and social assistance [62] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, Arts, entertainment and recreation [71] | 19.1% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Arts, entertainment and recreation [71] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag D |
| Ontario, intending to sell or transfer, Accommodation and food services [72] | 38.9% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Accommodation and food services [72] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag C |
| Ontario, intending to sell or transfer, Other services (except public administration) [81] | 30.8% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = Other services (except public administration) [81] | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag C |
| Ontario, intending to sell or transfer, 1 to 4 employees | 14.6% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = 1 to 4 employees | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag A |
| Ontario, intending to sell or transfer, 5 to 19 employees | 27.8% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = 5 to 19 employees | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, 20 to 99 employees | 18.2% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = 20 to 99 employees | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Ontario, intending to sell or transfer, 100 or more employees | 12.5% | benchmark_ontario_succession.csv | category = Yes (within 10 years); business_characteristic = 100 or more employees | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Rows in the Ontario succession benchmark table | 3,332 | benchmark_ontario_succession.csv | all rows | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 33-10-1199-01, Ontario, 2026 |
| Rows with quality flag E (use with caution) | 367 | benchmark_ontario_succession.csv | quality_flag = E | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 33-10-1199-01, Ontario, 2026 |
| Rows with value_status suppressed | 592 | benchmark_ontario_succession.csv | value_status = suppressed | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 33-10-1199-01, Ontario, 2026 |
| Rows with value_status not_available | 498 | benchmark_ontario_succession.csv | value_status = not_available | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 33-10-1199-01, Ontario, 2026 |
| Ontario All sectors (ALL): entry rate, average | 14.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario All sectors (ALL): entry rate, lowest year | 12.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario All sectors (ALL): entry rate, highest year | 16.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario All sectors (ALL): exit rate, average | 12.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario All sectors (ALL): exit rate, lowest year | 11.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario All sectors (ALL): exit rate, highest year | 15.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): entry rate, average | 9.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): entry rate, lowest year | 7.6% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): entry rate, highest year | 10.3% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): exit rate, average | 9.5% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): exit rate, lowest year | 8.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Agriculture, forestry, fishing and hunting (11): exit rate, highest year | 10.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 11 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): entry rate, average | 15.3% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): entry rate, lowest year | 12.5% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): entry rate, highest year | 22.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): exit rate, average | 15.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): exit rate, lowest year | 11.0% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Mining, quarrying, and oil and gas extraction (21): exit rate, highest year | 18.8% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 21 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): entry rate, average | 13.5% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): entry rate, lowest year | 11.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): entry rate, highest year | 15.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): exit rate, average | 11.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): exit rate, lowest year | 10.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Construction (23): exit rate, highest year | 14.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 23 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): entry rate, average | 7.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): entry rate, lowest year | 7.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): entry rate, highest year | 8.7% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): exit rate, average | 7.5% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): exit rate, lowest year | 6.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Manufacturing (31-33): exit rate, highest year | 9.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 31-33 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): entry rate, average | 7.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): entry rate, lowest year | 6.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): entry rate, highest year | 8.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): exit rate, average | 8.1% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): exit rate, lowest year | 7.0% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Wholesale trade (41): exit rate, highest year | 9.8% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 41 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): entry rate, average | 10.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): entry rate, lowest year | 9.6% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): entry rate, highest year | 13.0% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): exit rate, average | 10.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): exit rate, lowest year | 8.7% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Retail trade (44-45): exit rate, highest year | 12.8% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 44-45 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): entry rate, average | 17.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): entry rate, lowest year | 14.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): entry rate, highest year | 21.7% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): exit rate, average | 11.0% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): exit rate, lowest year | 8.7% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Transportation and warehousing (48-49): exit rate, highest year | 16.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 48-49 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): entry rate, average | 13.6% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): entry rate, lowest year | 12.0% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): entry rate, highest year | 15.5% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): exit rate, average | 12.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): exit rate, lowest year | 11.1% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Information and cultural industries (51): exit rate, highest year | 14.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 51 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): entry rate, average | 13.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): entry rate, lowest year | 12.3% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): entry rate, highest year | 15.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): exit rate, average | 13.9% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): exit rate, lowest year | 12.5% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Finance and insurance (52): exit rate, highest year | 16.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 52 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): entry rate, average | 15.0% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): entry rate, lowest year | 12.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): entry rate, highest year | 24.7% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): exit rate, average | 13.6% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): exit rate, lowest year | 11.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Real estate and rental and leasing (53): exit rate, highest year | 16.5% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 53 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): entry rate, average | 15.0% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): entry rate, lowest year | 13.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): entry rate, highest year | 16.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): exit rate, average | 12.7% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): exit rate, lowest year | 11.8% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Professional, scientific and technical services (54): exit rate, highest year | 15.1% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 54 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): entry rate, average | 9.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): entry rate, lowest year | 8.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): entry rate, highest year | 12.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): exit rate, average | 14.1% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): exit rate, lowest year | 11.8% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Management of companies and enterprises (55): exit rate, highest year | 17.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 55 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): entry rate, average | 12.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): entry rate, lowest year | 10.8% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): entry rate, highest year | 15.0% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): exit rate, average | 11.5% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): exit rate, lowest year | 10.7% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Administrative and support, waste management and remediation services (56): exit rate, highest year | 14.7% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 56 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): entry rate, average | 12.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): entry rate, lowest year | 8.4% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): entry rate, highest year | 13.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): exit rate, average | 11.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): exit rate, lowest year | 9.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Arts, entertainment and recreation (71): exit rate, highest year | 15.1% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 71 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): entry rate, average | 13.1% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): entry rate, lowest year | 10.2% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): entry rate, highest year | 14.5% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): exit rate, average | 11.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): exit rate, lowest year | 8.9% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Accommodation and food services (72): exit rate, highest year | 13.4% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 72 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): entry rate, average | 9.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_avg_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): entry rate, lowest year | 8.7% | benchmark_ontario_dynamics_sector.csv | entry_rate_min_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): entry rate, highest year | 11.9% | benchmark_ontario_dynamics_sector.csv | entry_rate_max_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): exit rate, average | 10.9% | benchmark_ontario_dynamics_sector.csv | exit_rate_avg_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): exit rate, lowest year | 9.2% | benchmark_ontario_dynamics_sector.csv | exit_rate_min_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario Other services (except public administration) (81): exit rate, highest year | 13.3% | benchmark_ontario_dynamics_sector.csv | exit_rate_max_2012_2023, naics_sector_code = 81 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Year with the highest Ontario all-sector exit rate | 2020 | benchmark_ontario_dynamics_sector.csv | exit_rate, ALL, yearly rows | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Year with the highest Ontario all-sector entry rate | 2019 | benchmark_ontario_dynamics_sector.csv | entry_rate, ALL, yearly rows | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario all sectors, 2023: active businesses (counts in units of 10) | 470,330 | benchmark_ontario_dynamics_sector.csv | active_businesses, ALL, year 2023 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario all sectors, 2023: entrants (counts in units of 10) | 63,270 | benchmark_ontario_dynamics_sector.csv | entrants, ALL, year 2023 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario all sectors, 2023: exits (counts in units of 10) | 60,660 | benchmark_ontario_dynamics_sector.csv | exits, ALL, year 2023 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario firms with less than 5 employees: derived entry rate, average | 17.6% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_avg_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with less than 5 employees: derived entry rate, lowest year | 15.6% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_min_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with less than 5 employees: derived entry rate, highest year | 20.3% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_max_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with less than 5 employees: derived exit rate, average | 15.5% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_avg_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with less than 5 employees: derived exit rate, lowest year | 14.5% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_min_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with less than 5 employees: derived exit rate, highest year | 18.9% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_max_2012_2023, size_band_detail = Less than 5 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived entry rate, average | 2.7% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_avg_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived entry rate, lowest year | 2.2% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_min_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived entry rate, highest year | 3.1% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_max_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived exit rate, average | 2.3% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_avg_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived exit rate, lowest year | 1.8% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_min_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 5 to less than 20 employees: derived exit rate, highest year | 3.0% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_max_2012_2023, size_band_detail = 5 to less than 20 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived entry rate, average | 0.9% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_avg_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived entry rate, lowest year | 0.6% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_min_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived entry rate, highest year | 1.2% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_max_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived exit rate, average | 0.8% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_avg_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived exit rate, lowest year | 0.6% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_min_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 20 to less than 50 employees: derived exit rate, highest year | 1.1% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_max_2012_2023, size_band_detail = 20 to less than 50 employees | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived entry rate, average | 0.4% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_avg_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived entry rate, lowest year | 0.2% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_min_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived entry rate, highest year | 0.6% | benchmark_ontario_dynamics_size.csv | entry_rate_derived_max_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived exit rate, average | 0.3% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_avg_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived exit rate, lowest year | 0.2% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_min_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Ontario firms with 50 employees or more: derived exit rate, highest year | 0.4% | benchmark_ontario_dynamics_size.csv | exit_rate_derived_max_2012_2023, size_band_detail = 50 employees or more | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| CFIB: Exit intention / Owners planning to exit within next 10 years / Within next 10 years | 76.0% | benchmark_canada_cfib.csv | measure = Exit intention / Owners planning to exit within next 10 years / Within next 10 years | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 4; base: 2479 small-business owners |
| CFIB: Exit method / Intended method of exiting / Buyer(s) unrelated to family | 49.0% | benchmark_canada_cfib.csv | measure = Exit method / Intended method of exiting / Buyer(s) unrelated to family | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 8; base: 2479 small-business owners |
| CFIB: Exit method / Intended method of exiting / Family member(s) | 24.0% | benchmark_canada_cfib.csv | measure = Exit method / Intended method of exiting / Family member(s) | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 8; base: 2479 small-business owners |
| CFIB: Exit method / Intended method of exiting / Employee(s) | 23.0% | benchmark_canada_cfib.csv | measure = Exit method / Intended method of exiting / Employee(s) | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 8; base: 2479 small-business owners |
| CFIB: Exit method / Intended method of exiting / Transfer to family member(s) | 21.0% | benchmark_canada_cfib.csv | measure = Exit method / Intended method of exiting / Transfer to family member(s) | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 8; base: 2479 small-business owners |
| CFIB: Succession planning / Current succession planning status / Formal written plan | 9.0% | benchmark_canada_cfib.csv | measure = Succession planning / Current succession planning status / Formal written plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 11; base: 2479 small-business owners |
| CFIB: Succession planning / Current succession planning status / Informal unwritten plan | 45.0% | benchmark_canada_cfib.csv | measure = Succession planning / Current succession planning status / Informal unwritten plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 11; base: 2479 small-business owners |
| CFIB: Succession planning / Current succession planning status / No succession plan | 46.0% | benchmark_canada_cfib.csv | measure = Succession planning / Current succession planning status / No succession plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 11; base: 2479 small-business owners |
| CFIB: Succession planning by exit timeline / Succession planning status for owners intending to exit within 12 months / Formal written plan | 16.0% | benchmark_canada_cfib.csv | measure = Succession planning by exit timeline / Succession planning status for owners intending to exit within 12 months / Formal written plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 12; base: Owners intending to exit within 12 months |
| CFIB: Succession planning by exit timeline / Succession planning status for owners intending to exit within 12 months / Informal unwritten plan | 54.0% | benchmark_canada_cfib.csv | measure = Succession planning by exit timeline / Succession planning status for owners intending to exit within 12 months / Informal unwritten plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 12; base: Owners intending to exit within 12 months |
| CFIB: Succession planning by exit timeline / Succession planning status for owners intending to exit in 6-10 years / Formal written plan | 6.0% | benchmark_canada_cfib.csv | measure = Succession planning by exit timeline / Succession planning status for owners intending to exit in 6-10 years / Formal written plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 12; base: Owners intending to exit in 6-10 years |
| CFIB: Succession planning by exit timeline / Succession planning status for owners intending to exit in 6-10 years / Informal unwritten plan | 44.0% | benchmark_canada_cfib.csv | measure = Succession planning by exit timeline / Succession planning status for owners intending to exit in 6-10 years / Informal unwritten plan | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 12; base: Owners intending to exit in 6-10 years |
| CFIB: Succession barriers / Top obstacle encountered / Finding a buyer or suitable successor | 54.0% | benchmark_canada_cfib.csv | measure = Succession barriers / Top obstacle encountered / Finding a buyer or suitable successor | benchmark_not_niagara | CFIB Succession Tsunami (2022), page 14; base: 2479 small-business owners |
| Small-business owners surveyed by CFIB | 2,479 | benchmark_canada_cfib.csv | population | benchmark_not_niagara | CFIB Succession Tsunami (2022) |
| Sectors absent from the Ontario entry and exit source | four (22, 61, 62 and 91) | benchmark_ontario_dynamics_sector.csv | naics_sector_code (these codes do not appear; calculated) | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023; docs/layer_notes/dynamics_benchmark_notes.md |
| Unit in which Ontario counts are reported | 10 | docs/layer_notes/dynamics_benchmark_notes.md (documentation, not a layer table) | precision note, section 9 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 |
| Proxies in the proxy register | ten | proxy_register.csv | rows (10) | proxy, context and benchmark_not_niagara (per row, Table 8) | Week 6 data layer; project documentation |
| Sum of the four timeline shares among Ontario businesses intending to sell or transfer (33.7% + 27.5% + 18.4% + 20.4%) | 100.0% | benchmark_ontario_succession.csv | the four timeline categories under Yes, business_characteristic = all industries (calculated) | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality flag B |
| Findings in the CFIB table | 13 | benchmark_canada_cfib.csv | rows (13) | benchmark_not_niagara | CFIB Succession Tsunami (2022) |

## Self-check before opening the pull request

- [ ] Every number in the text is in the Number trace table.
- [ ] Every number has an evidence label beside it.
- [ ] No Ontario or Canada figure is worded as a Niagara result.
- [ ] No banned claim from `REPORT_STANDARDS.md` appears.
- [ ] Anything uncertain is marked `TO CONFIRM`.
