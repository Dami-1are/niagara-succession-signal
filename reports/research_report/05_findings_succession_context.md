# 05. Findings: succession context and benchmarks

**Author:** Adeleye Theophilus
**Date:** 2026-10-28
**Status:** in review

## Purpose

This section shows what the data layer can say about succession when no source measures succession for Niagara businesses. It reports Niagara context, Ontario benchmarks and one Canada benchmark. Each is labelled, and each is described with what it does not show.

## Body

### What this section can and cannot show

No source in the data layer gives the age of Niagara business owners, their retirement intentions, whether a business has a named successor, or why a business closed. What follows is context and benchmarks. None of it is a measured Niagara succession rate.

- **Niagara context** describes Niagara's population and workforce. It is background, and it is not about business owners.
- A **benchmark** is a figure for a larger area. Ontario figures are labelled "Ontario benchmark, not a Niagara result". The Canada figures are labelled "Canada benchmark, not a Niagara or Ontario result".
- Niagara context and benchmark figures are never combined in one table or chart.

### Niagara context: population age

The Census is the count of the whole population that Statistics Canada carries out every five years. In this section, Niagara means the Niagara census division. Every share below is a share of all Niagara residents, of every age.

In 2021, 23.3% of Niagara's residents were aged 65 or over: 111,350 of 477,940 people (Niagara context, Census 2021). In 2016 the share was 21.4%: 95,845 of 447,890 people (Niagara context, Census 2016). The share rose by 1.9 percentage points between the two Censuses (Niagara context). Residents aged 55 to 64 made up 15.12% of the population in 2016 and 15.36% in 2021, a rise of 0.24 percentage points (Niagara context). The median age, which splits residents into two equal halves, moved from 45.6 years to 46.0 years (Niagara context).

These figures show that residents aged 65 or over are a growing share of Niagara's population.

They do not show the age of business owners. Population age is not owner age: these figures count residents. They say nothing about whether any owner plans to retire, or whether any business will be sold, transferred or closed.

**Table 1. Niagara population by age, Census 2016 and 2021. Niagara context: this is population age, not the age of business owners.**

| Measure | 2016 | 2021 | Change, 2016 to 2021 |
|---|---|---|---|
| Residents, all ages | 447,890 | 477,940 | not given in the layer |
| Residents aged 65 or over | 95,845 | 111,350 | not given in the layer |
| Share of residents aged 65 or over | 21.4% | 23.3% | +1.9 percentage points |
| Residents aged 55 to 64 | 67,710 | 73,410 | not given in the layer |
| Share of residents aged 55 to 64 | 15.12% | 15.36% | +0.24 percentage points |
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

Source: context_selfemployment_niagara.csv, value, summed over age_group for each naics_sector_code (Statistics Canada Census, table 98-10-0592-01, 2021). None of these five sectors has a not-available age cell. Sector counts are sums of the age-group cells, so they can differ by a few people from the Census's published sector totals. This is consistent with random rounding, but the source does not say so.

The data have limits. They cover Niagara as a whole, with no split by municipality. They come from a 25% sample, and counts are randomly rounded, so sums of cells can differ slightly from published totals. Some cells are not available, and these are not zero: 41 of the table's 189 cells are not available (Niagara context). Public administration has no value in any of its nine age groups. Mining, quarrying, and oil and gas extraction, Utilities, and Management of companies and enterprises have 8 of 9 age groups not available, so they have no usable sector total and are not interpreted. The published sector cells add up to 29,025, which is 30 fewer than the all-industries total of 29,055. The source does not state the cause. Random rounding of the 25% sample is one possible explanation.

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

Across all industries (Ontario benchmark, not a Niagara result), 18.9% of businesses answered "Yes, business intends to sell or transfer ownership within the next 10 years" (quality A). 43.0% said they do not intend to (A), and for 38.1% the intention is unknown (A). Among the "yes" answers the table gives a timeline: 33.7% within 2 years, 27.5% within 3 to 5 years, 18.4% within 6 to 10 years and 20.4% with the timeline unknown (all quality B). These four shares add to 100.0%. In the table's structure the four timeline answers sit under the "Yes" answer, and only businesses that said yes were asked for a timeline (Statistics Canada table notes, 33-10-1196-01). They are therefore shares of the businesses that intend to sell or transfer, not of all Ontario businesses. For this reason the timeline shares are not multiplied by 18.9%.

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

The Canadian Federation of Independent Business (CFIB) report Succession Tsunami (2022) is a national survey of 2,479 small-business owners (Canada benchmark, not a Niagara or Ontario result). Table 7 gives all 13 findings, with the report page and the group each percentage applies to. The groups differ.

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

The layer can describe context and benchmarks. Niagara context shows that 23.3% of residents are aged 65 or over (Niagara context: population age, not owner age), and that 41.4% of self-employed people are aged 55 or over (Niagara context: people, not business owners). Ontario owners report intentions to sell or transfer, at 18.9% (Ontario benchmark, not a Niagara result). Canadian owners report gaps in succession planning, with 46.0% having no succession plan (Canada benchmark, not a Niagara or Ontario result). These come from different groups, years and questions, so they cannot be added together or compared number by number. For example, the 18.9% of Ontario businesses intending to sell or transfer (Ontario benchmark, not a Niagara result) and the 76.0% of CFIB owners planning to exit within 10 years (Canada benchmark, not a Niagara or Ontario result) are different measures.

The layer cannot measure Niagara succession exposure, and none of these numbers is a Niagara succession rate. For that, the data would need, for Niagara businesses, the owner's age, retirement intentions, whether a succession plan or a successor exists, why a business closed, and entry and exit figures for municipalities. These gaps are set out in 06_limitations.md. No estimate of exposure is drawn here. That belongs to deliverables 4.5 and 4.7, which are not finished.

## Number trace

| Number in text | Value | Layer file | Column or measure | Evidence label | Source and period |
|---|---|---|---|---|---|
| Niagara residents, all ages | 447,890 (2016); 477,940 (2021) | context_census_age_municipality.csv | total_population, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Residents aged 65 or over | 95,845 (2016); 111,350 (2021) | context_census_age_municipality.csv | population_65_plus, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Share aged 65 or over | 21.4% (2016); 23.3% (2021) | context_census_age_municipality.csv | share_65_plus, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Change in share aged 65 or over | 1.9 percentage points | context_census_age_municipality.csv | change_share_65_plus_pp, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Residents aged 55 to 64 | 67,710 (2016); 73,410 (2021) | context_census_age_municipality.csv | population_55_64, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Share aged 55 to 64 | 15.12% (2016); 15.36% (2021) | context_census_age_municipality.csv | share_55_64, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Change in share aged 55 to 64 | 0.24 percentage points | context_census_age_municipality.csv | change_share_55_64_pp, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Median age | 45.6 (2016); 46.0 (2021) | context_census_age_municipality.csv | median_age, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Change in median age | 0.4 years | context_census_age_municipality.csv | change_median_age_years, niagara_cd | context | Statistics Canada Census 98-10-0022-01, 2016 and 2021 |
| Self-employed people, all ages | 29,055 | context_selfemployment_niagara.csv | value, ALL, nine age groups summed (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Self-employed by age group (Table 2) | see Table 2 | context_selfemployment_niagara.csv | value, ALL, age_group | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Nine age groups; 25% sample | nine; 25% | context_selfemployment_niagara.csv | age_group; source text | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Self-employed aged 55 or over; share | 12,015; 41.4% | context_selfemployment_niagara.csv | value, ALL, three age groups summed; 12,015 / 29,055 (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Five largest sectors (Table 3); share of total | see Table 3; 56.6% | context_selfemployment_niagara.csv | value summed over age_group by naics_sector_code; five sectors / 29,055 (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 (25% sample) |
| Not-available cells | 41 of 189 | context_selfemployment_niagara.csv | value_status = not_available | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Sectors with 8 of 9, and 9 of 9, age groups not available | 21, 22, 55: 8 of 9; 91: 9 of 9 | context_selfemployment_niagara.csv | value_status = not_available by naics_sector_code | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Sector-cell sum; difference from total | 29,025; 30 | context_selfemployment_niagara.csv | value, 20 sectors, value_status = ok; 29,055 minus 29,025 (calculated) | context | Statistics Canada Census 98-10-0592-01, 2021 |
| Ontario: intends to sell or transfer; does not intend; unknown | 18.9%; 43.0%; 38.1% | benchmark_ontario_succession.csv | category, business_characteristic = all industries | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality A |
| Ontario: timeline among those intending to sell or transfer | 33.7%; 27.5%; 18.4%; 20.4% (sum 100.0%) | benchmark_ontario_succession.csv | timeline categories under Yes, all industries (sum calculated) | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality B |
| Ontario: intending to sell or transfer by sector and size (Table 6) | see Table 6 | benchmark_ontario_succession.csv | category = Yes; business_characteristic; quality_flag | benchmark_not_niagara | Statistics Canada 33-10-1196-01, Ontario, 2026; quality letter in Table 6 |
| Ontario succession table: rows; flag E; suppressed; not available | 3,332; 367; 592; 498 | benchmark_ontario_succession.csv | all rows; quality_flag = E; value_status | benchmark_not_niagara | Statistics Canada 33-10-1196-01 to 1199-01, Ontario, 2026 |
| Ontario all sectors: entry rate, average and range | 14.1% (12.4% to 16.2%) | benchmark_ontario_dynamics_sector.csv | entry_rate_avg / min / max_2012_2023, ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Ontario all sectors: exit rate, average and range | 12.3% (11.6% to 15.2%) | benchmark_ontario_dynamics_sector.csv | exit_rate_avg / min / max_2012_2023, ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Years with highest all-sector entry rate; exit rate | 2019; 2020 | benchmark_ontario_dynamics_sector.csv | yearly entry and exit rates, ALL | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 |
| Ontario 2023: active businesses; entries; exits | 470,330; 63,270; 60,660 | benchmark_ontario_dynamics_sector.csv | active_businesses, entrants, exits, ALL, 2023 | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2023 (counts in units of 10) |
| Ontario entry and exit by sector (Table 4) | see Table 4 | benchmark_ontario_dynamics_sector.csv | entry_rate and exit_rate avg / min / max_2012_2023 by naics_sector_code | benchmark_not_niagara | Statistics Canada 33-10-0087-01, Ontario, 2012 to 2023 (2012 NAICS) |
| Sectors absent from the Ontario entry and exit source | four (22, 61, 62, 91) | benchmark_ontario_dynamics_sector.csv | naics_sector_code (codes do not appear; calculated) | benchmark_not_niagara | Statistics Canada 33-10-0087-01; dynamics_benchmark_notes.md |
| Ontario entry and exit by firm size (Table 5) | see Table 5 | benchmark_ontario_dynamics_size.csv | entry_rate_derived and exit_rate_derived avg / min / max_2012_2023 by size_band_detail | benchmark_not_niagara | Statistics Canada 33-10-0088-01, Ontario, 2012 to 2023; rates derived in src/build_dynamics_benchmark.py |
| Unit of Ontario counts | 10 | docs/layer_notes/dynamics_benchmark_notes.md | precision note (documentation, not a layer table) | benchmark_not_niagara | Statistics Canada 33-10-0087-01 |
| CFIB survey: owners surveyed; findings | 2,479; 13 | benchmark_canada_cfib.csv | population; rows | benchmark_not_niagara | CFIB Succession Tsunami (2022) |
| CFIB findings (text and Table 7), including 76.0%, 46.0%, 45.0%, 9.0%, 54.0%, 16.0% | see Table 7 | benchmark_canada_cfib.csv | measure, value, population, source_page | benchmark_not_niagara | CFIB Succession Tsunami (2022), pages 4, 8, 11, 12 and 14 |
| Proxies in the proxy register | ten | proxy_register.csv | rows (Table 8) | proxy, context and benchmark_not_niagara (per row) | Week 6 data layer |

## Self-check before opening the pull request

- [ ] Every number in the text is in the Number trace table.
- [ ] Every number has an evidence label beside it.
- [ ] No Ontario or Canada figure is worded as a Niagara result.
- [ ] No banned claim from `REPORT_STANDARDS.md` appears.
- [ ] Anything uncertain is marked `TO CONFIRM`.
