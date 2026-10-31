# Visuals

Charts, maps and infographics for the Niagara Succession Signal project (Deliverables 4.3 and 4.4).

## Folders

| Folder | Contents |
|---|---|
| `infographics/` | Final infographics, PNG and PDF (Deliverable 4.3) |
| `graphs/` | Final analytical graphs, PNG and PDF (Deliverable 4.4) |
| `data/` | One CSV per figure: the exact data plotted |
| `scripts/` | One script per figure, named `fig_<ID>_<slug>.py`, each with a `build()` function |

## Key files

- `VISUAL_STANDARDS.md`: the rules every figure follows
- `FIGURE_REGISTER.md`: one row per figure (author, evidence label, source, status, alt text)
- `src/visual_style.py`: shared palette, layer loader, header, footer, badge and save function
- `src/build_figures.py`: builds the figures

## Build the figures

From the repository root:

```
python src/build_figures.py              # build all figures
python src/build_figures.py --only IG01  # build one figure
```

Running it twice gives identical files. All data comes from `data/processed/layer/`.

## Writing a new figure script

1. Create `visuals/scripts/fig_<ID>_<slug>.py`.
2. Import from `visual_style` (for example `from visual_style import load_layer, municipalities_only, new_figure, add_header, add_footer, save_figure, style_for`).
3. Define `build()`. Read the layer, draw, then call `save_figure(fig, "<ID>", "<slug>", plotted_df)`.
4. Run it with `--only <ID>`, then add your row to `FIGURE_REGISTER.md`.
