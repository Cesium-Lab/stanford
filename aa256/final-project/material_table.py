"""T800/3900-2 ply properties used in ibeam_predictions.py, rendered as a table figure."""

from pathlib import Path

import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman", "Times", "STIXGeneral"]
plt.rcParams["mathtext.fontset"] = "stix"

ROWS = [
    (r"$E_1$ (Msi)", "23.2"),
    (r"$E_2$ (Msi)", "1.30"),
    (r"$\nu_{12}$", "0.28"),
    (r"$G_{12}$ (Msi)", "0.90"),
    (r"$X_t$ (ksi)", "412"),
    (r"$X_c$ (ksi)", "225"),
    (r"$Y_t$ (ksi)", "10"),
    (r"$Y_c$ (ksi)", "24.3"),
    (r"$S$ (ksi)", "10"),
    (r"$h$ (in)", "0.007"),
]


def main() -> None:
    fig, ax = plt.subplots(figsize=(5.0, 3.6))
    ax.axis("off")
    table = ax.table(cellText=[list(r) for r in ROWS], colLabels=["Material Properties", "T800/3900-2"],
                     colWidths=[0.55, 0.45], cellLoc="center", loc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(12)
    table.scale(1, 1.45)
    for (r, _), cell in table.get_celld().items():
        cell.set_edgecolor("0.65")
        cell.set_linewidth(0.8)
        if r == 0:
            cell.set_text_props(weight="bold")
    fig.savefig(Path(__file__).parent / "material_table.png", dpi=200, bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    main()
