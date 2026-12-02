from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

def create_visualizations(practitioners, hospitals, output_dir):
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    # 1. Line graph: national government practitioner counts by category.
    p = practitioners.groupby(["Year","Medical Practitioners"], as_index=False)["Count"].sum()
    fig, ax = plt.subplots(figsize=(11,6))
    for category, group in p.groupby("Medical Practitioners"):
        group = group.sort_values("Year")
        ax.plot(group.Year, group.Count, marker="o", linewidth=2, label=category)
    ax.set(title="Government Medical Practitioners by Category (2013–2023)",
           xlabel="Year", ylabel="Number of practitioners")
    ax.grid(True, alpha=.25); ax.legend(title="Practitioner category")
    fig.tight_layout(); fig.savefig(out/"01_practitioner_trends_line.png", dpi=200); plt.close(fig)

    # 2. Grouped bars by region, generated for each year to avoid unreadable crowded labels.
    sector = hospitals[hospitals.Type.isin(["Government","Private"])]
    for year in sorted(sector.Year.unique()):
        data = sector[sector.Year == year].pivot(index="Region", columns="Type", values="Count")
        data = data.reindex(columns=["Government","Private"])
        data = data.sort_values("Private", ascending=False)
        fig, ax = plt.subplots(figsize=(14,7))
        data.plot(kind="bar", ax=ax, width=.82)
        ax.set(title=f"Regulated Hospitals by Region and Sector ({year})",
               xlabel="Region", ylabel="Number of hospitals")
        ax.tick_params(axis="x", labelrotation=55); ax.grid(axis="y", alpha=.25)
        ax.legend(title="Hospital sector")
        fig.tight_layout(); fig.savefig(out/f"02_hospital_grouped_bar_{year}.png", dpi=200); plt.close(fig)

    # 3. Heatmaps: one per sector/year, plus a latest-year side-by-side comparison.
    for year in sorted(sector.Year.unique()):
        for kind in ["Government","Private"]:
            data = sector[(sector.Year==year)&(sector.Type==kind)].set_index("Region")[["Count"]]
            data = data.sort_values("Count", ascending=False)
            fig, ax = plt.subplots(figsize=(7,8))
            im = ax.imshow(data.values, aspect="auto", cmap="YlOrRd")
            ax.set_yticks(range(len(data.index))); ax.set_yticklabels(data.index, fontsize=8)
            ax.set_xticks([0]); ax.set_xticklabels([kind])
            ax.set_title(f"{kind} Regulated Hospitals by Region ({year})")
            for i, value in enumerate(data.Count):
                ax.text(0, i, str(int(value)), ha="center", va="center", fontsize=8)
            fig.colorbar(im, ax=ax, label="Number of hospitals")
            fig.tight_layout()
            fig.savefig(out/f"03_heatmap_{kind.lower()}_{year}.png", dpi=200); plt.close(fig)

    latest = int(sector.Year.max())
    data = sector[sector.Year==latest].pivot(index="Region",columns="Type",values="Count")
    data = data.reindex(columns=["Government","Private"]).sort_values("Private",ascending=False)
    fig, ax = plt.subplots(figsize=(8,9))
    im=ax.imshow(data.values,aspect="auto",cmap="YlGnBu")
    ax.set_yticks(range(len(data.index))); ax.set_yticklabels(data.index,fontsize=8)
    ax.set_xticks([0,1]); ax.set_xticklabels(["Government","Private"])
    ax.set_title(f"Government vs Private Hospitals by Region ({latest})")
    for i in range(len(data)):
        for j in range(2):
            ax.text(j,i,str(int(data.iloc[i,j])),ha="center",va="center",fontsize=8)
    fig.colorbar(im,ax=ax,label="Number of hospitals")
    fig.tight_layout(); fig.savefig(out/f"04_heatmap_sector_comparison_{latest}.png",dpi=200); plt.close(fig)
    return sorted(str(p) for p in out.glob("*.png"))
