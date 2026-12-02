from pathlib import Path
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def create_visualizations(practitioners, hospitals, output_dir):
    """Create exactly four project visualizations: 2 practitioner + 2 hospital."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Remove stale PNGs so each workflow run leaves exactly these three figures.
    for old_png in out.glob("*.png"):
        old_png.unlink()

    created = []

    # 1. Practitioner trend: one line per practitioner category, 2013–2023.
    p = (practitioners.groupby(["Year", "Medical Practitioners"], as_index=False)["Count"]
         .sum())
    fig, ax = plt.subplots(figsize=(11, 6.5))
    for category, group in p.groupby("Medical Practitioners", sort=False):
        group = group.sort_values("Year")
        ax.plot(group["Year"], group["Count"], marker="o", linewidth=2.2,
                markersize=5, label=category)
    ax.set_title("Government Medical Practitioners by Category (2013–2023)", pad=14)
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of practitioners")
    ax.set_xticks(sorted(p["Year"].unique()))
    ax.grid(True, axis="y", alpha=.25)
    ax.legend(title="Practitioner category", ncol=2, frameon=False)
    fig.tight_layout()
    path = out / "01_medical_practitioners_line_2013_2023.png"
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    created.append(path)

    # 2. Practitioner regional heatmap: total practitioners (all four categories)
    # by region and year. The national Total column is not present in this long data.
    region_year = (practitioners.groupby(["Region", "Year"], as_index=False)["Count"]
                   .sum())
    region_pivot = region_year.pivot(index="Region", columns="Year", values="Count")
    region_pivot = region_pivot.reindex(columns=sorted(region_pivot.columns))
    region_matrix = region_pivot.to_numpy(dtype=float)
    fig_height = max(8.0, len(region_pivot.index) * 0.48)
    fig, ax = plt.subplots(figsize=(13, fig_height))
    image = ax.imshow(region_matrix, aspect="auto", cmap="YlGnBu", interpolation="nearest")
    year_labels = [str(int(year)) for year in region_pivot.columns]
    ax.set_xticks(np.arange(len(year_labels)))
    ax.set_xticklabels(year_labels, fontsize=8)
    wrapped_regions = ["\n".join(textwrap.wrap(str(region), width=28))
                       for region in region_pivot.index]
    ax.set_yticks(np.arange(len(wrapped_regions)))
    ax.set_yticklabels(wrapped_regions, fontsize=8)
    ax.set_title("Government Medical Practitioners by Region and Year (2013–2023)", pad=16)
    ax.set_xlabel("Year")
    ax.set_ylabel("Region")
    for row in range(region_matrix.shape[0]):
        for col in range(region_matrix.shape[1]):
            value = int(region_matrix[row, col])
            ax.text(col, row, f"{value:,}", ha="center", va="center", fontsize=6.2,
                    color="black" if region_matrix[row, col] < np.nanmax(region_matrix) * 0.58 else "white")
    colorbar = fig.colorbar(image, ax=ax, pad=0.02)
    colorbar.set_label("Combined number of practitioners")
    ax.set_xticks(np.arange(-.5, len(year_labels), 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(wrapped_regions), 1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=.6)
    ax.tick_params(which="minor", bottom=False, left=False)
    fig.tight_layout()
    path = out / "02_practitioners_regional_year_heatmap.png"
    fig.savefig(path, dpi=240, bbox_inches="tight")
    plt.close(fig)
    created.append(path)

    # Restrict hospital comparisons to the two requested sectors.
    sector = hospitals[hospitals["Type"].isin(["Government", "Private"])].copy()
    years = sorted(int(y) for y in sector["Year"].unique())
    regions = list(dict.fromkeys(sector["Region"].tolist()))

    # 3. Grouped bars: annual national totals for Government vs Private.
    annual = (sector.groupby(["Year", "Type"])["Count"].sum()
              .unstack("Type").reindex(index=years, columns=["Government", "Private"]))
    fig, ax = plt.subplots(figsize=(10.5, 6.5))
    x = np.arange(len(annual.index))
    width = 0.36
    bars_gov = ax.bar(x - width / 2, annual["Government"], width,
                      label="Government")
    bars_pri = ax.bar(x + width / 2, annual["Private"], width,
                      label="Private")
    ax.bar_label(bars_gov, padding=3, fontsize=8, fmt="%.0f")
    ax.bar_label(bars_pri, padding=3, fontsize=8, fmt="%.0f")
    ax.set_title("Regulated Hospitals by Sector (2020–2024)", pad=14)
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of regulated hospitals")
    ax.set_xticks(x, [str(y) for y in annual.index])
    ax.set_ylim(0, max(annual.max()) * 1.16)
    ax.grid(True, axis="y", alpha=.25)
    ax.legend(title="Hospital sector", frameon=False)
    fig.tight_layout()
    path = out / "03_hospitals_grouped_bar_by_year_and_sector.png"
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    created.append(path)

    # 4. One regional heatmap spanning every year and both sectors.
    # Columns are grouped chronologically: 2020 Government, 2020 Private, ...
    pivot = sector.pivot_table(index="Region", columns=["Year", "Type"],
                               values="Count", aggfunc="sum", fill_value=0)
    ordered_columns = [(year, kind) for year in years
                       for kind in ["Government", "Private"]
                       if (year, kind) in pivot.columns]
    pivot = pivot.reindex(index=regions, columns=pd.MultiIndex.from_tuples(ordered_columns))
    matrix = pivot.to_numpy(dtype=float)
    fig_height = max(8.5, len(pivot.index) * 0.48)
    fig, ax = plt.subplots(figsize=(15, fig_height))
    image = ax.imshow(matrix, aspect="auto", cmap="YlOrRd", interpolation="nearest")
    column_labels = [f"{year}\n{'Govt' if kind == 'Government' else 'Private'}"
                     for year, kind in ordered_columns]
    ax.set_xticks(np.arange(len(column_labels)))
    ax.set_xticklabels(column_labels, fontsize=8)
    wrapped_regions = ["\n".join(textwrap.wrap(str(region), width=28))
                       for region in pivot.index]
    ax.set_yticks(np.arange(len(wrapped_regions)))
    ax.set_yticklabels(wrapped_regions, fontsize=8)
    ax.set_title("Regulated Hospitals by Region, Year, and Sector (2020–2024)", pad=18)
    ax.set_xlabel("Year and hospital sector")
    ax.set_ylabel("Region")

    # Annotate values so exact counts remain readable as well as color-coded.
    for row in range(matrix.shape[0]):
        for col in range(matrix.shape[1]):
            value = int(matrix[row, col])
            ax.text(col, row, f"{value:,}", ha="center", va="center", fontsize=6.5,
                    color="black" if matrix[row, col] < np.nanmax(matrix) * 0.58 else "white")
    colorbar = fig.colorbar(image, ax=ax, pad=0.02)
    colorbar.set_label("Number of regulated hospitals")
    ax.set_xticks(np.arange(-.5, len(column_labels), 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(wrapped_regions), 1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=.6)
    ax.tick_params(which="minor", bottom=False, left=False)
    fig.tight_layout()
    path = out / "04_hospitals_regional_year_sector_heatmap.png"
    fig.savefig(path, dpi=240, bbox_inches="tight")
    plt.close(fig)
    created.append(path)

    return [str(path) for path in created]
