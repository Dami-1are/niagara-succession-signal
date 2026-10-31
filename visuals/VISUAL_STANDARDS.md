# Visual Standards (Deliverables 4.3 and 4.4)

**Status:** draft
**Owner:** Joyce Ebruphyo Etata

Every infographic (4.3) and graph (4.4) follows this file. It matches `reports/research_report/REPORT_STANDARDS.md`. If the two ever disagree, `REPORT_STANDARDS.md` wins.

Items marked `PROPOSED` were set for planning and can be changed. Items marked `TO CONFIRM` need a decision.

## 1. Audience and tone

Economic-development staff and local business bodies, not data scientists. Use plain words. Define NAICS, CBC, NEI and "proxy" in a one-line key on any figure that uses them.

- NAICS: the North American Industry Classification System, which groups businesses into sectors.
- CBC: Canadian Business Counts (Statistics Canada), a count of employer businesses.
- NEI: the Niagara Employment Inventory (Niagara Region), a count of public-facing business records.
- Proxy: an indirect measure of something the data do not measure directly.

## 2. Figure IDs and file names

- Infographics: `IG01`, `IG02`, and so on. Graphs: `G01`, `G02`, and so on.
- File name: `<ID>_<slug>`, for example `IG01_niagara_at_a_glance.png`.
- Script name: `visuals/scripts/fig_<ID>_<slug>.py`, with a `build()` function.
- Each figure has: a script, a PNG, a PDF, a plotted-data CSV, a row in `FIGURE_REGISTER.md` and alt text.

## 3. What every figure must show

1. A title in plain words that says what is shown. It is not a risk claim.
2. A subtitle with source, geography and period, for example "Canadian Business Counts, Niagara Region, January 2026".
3. An evidence badge for one of the four labels (section 4).
4. A source line naming the layer file and column.
5. A one-line caveat that fits the figure, for example "Population age is not owner age."
6. The project footer (added by `add_footer`).

## 4. Evidence labels and how they are drawn

| Label | How it is drawn | Wording required |
|---|---|---|
| `observed_niagara` | Solid blue | Source and period |
| `proxy` | Orange, hatched | "Proxy" or "estimate" in the title or subtitle, and what it is not |
| `context` | Green | What it does not show |
| `benchmark_not_niagara` | Grey | "Ontario benchmark, not a Niagara result" |

A benchmark never shares a colour with Niagara observed data.

## 5. Colour, type and size

- Palette: defined once in `src/visual_style.py` (colour-blind safe). Do not add colours in a script.
- Do not use red and green as the only difference between two things.
- Text no smaller than 9 pt at final size. The only exceptions are the source, caveat and footer lines (7 to 7.5 pt).
- Font: DejaVu Sans (the matplotlib default), so rebuilds look identical on every machine. `PROPOSED`
- Infographics: A4 portrait, 2480 x 3508 px at 300 dpi. `PROPOSED`
- Graphs: 1800 x 1100 px at 200 dpi. `PROPOSED`
- Save every figure as PNG and PDF. `PROPOSED`, `TO CONFIRM` with the mentors for infographics (the brief names PDF for reports and briefings only).

## 6. Honesty rules

1. NEI and CBC are never added, averaged or drawn on one merged bar. Show them side by side, each named, each with its own total and scale.
2. No risk ranking. No "will close". No "owners are aging". No benchmark percentage drawn as a Niagara figure.
3. Cells with fewer than 10 businesses are greyed and not interpreted. Quality flag E carries a "use with caution" note.
4. Missing stays missing. Draw a gap or "n/a", never zero. Never interpolate.
5. Bar charts start at zero. No truncated axes, dual axes or 3D. No pie charts with more than five slices.
6. Correlation is not causation. Population age is not owner age. Self-employment is not business ownership. Estimated jobs are not observed employment.
7. An exit (Business Dynamics) means an employer business is no longer active as an employer. It does not show why. A closed or vacant NEI record is not necessarily a closure.
8. Do not use the word "exposed" or "risk" in a title unless a decision recorded in the Week 8 Issue 1 PR allows it.

## 7. Reading the layer

- Read only from `data/processed/layer/`, using `load_layer()` from `src/visual_style.py`.
- The core, CBC and census tables hold a total row (`geography_level` is `niagara_cd`) beside the 12 municipality rows. Use `municipalities_only()` or `niagara_total()`. Summing both doubles the total.
- No number is typed into a figure script. Every number shown is in the plotted-data CSV.

## 8. Per-figure deliverables

1. Script in `visuals/scripts/`
2. PNG and PDF in `visuals/infographics/` or `visuals/graphs/`
3. Plotted-data CSV in `visuals/data/`
4. A row in `visuals/FIGURE_REGISTER.md`
5. Alt text: two sentences saying what a screen-reader user needs to know

## 9. Checks before a pull request

- Numbers match the layer and the report (print the values behind the figure).
- Evidence badge, source line and period are present.
- Banned-claims check on every word on the figure.
- Readable in greyscale and at 50% size.
- Running the script twice gives identical files.

## 10. Never in a figure

Business names, addresses, postal codes, websites, `nei_id`, owner information, non-public NEI material, or advice for an identifiable business.
