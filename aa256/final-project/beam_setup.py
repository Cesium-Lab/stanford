"""Side-view schematic of the 3-point bend test, styled to match the cross-section figure."""

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

BLUE = "#6A8FCC"
ORANGE = "#E8A866"
GREEN = "#8DC486"
GRAY = "0.55"

BEAM_LEN = 15.0  # in
SPAN = 12.0  # in, support span (1.5" overhangs each end)
PLY = 0.0075 * 4  # in, ply thickness exaggerated x4 like the section figure
WEB_DEPTH = 1.0  # in
ROLLER_R = 0.25  # in
NOSE_R = 0.25  # in


def layer(ax: plt.Axes, y0: float, h: float, color: str) -> float:
    ax.add_patch(Rectangle((0, y0), BEAM_LEN, h, fc=color, ec="black", lw=0.8))
    return y0 + h


def hdim(ax: plt.Axes, x0: float, x1: float, y: float, text: str, color: str = "black") -> None:
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=color, lw=1.4))
    ax.text((x0 + x1) / 2, y + 0.08, text, ha="center", va="bottom", fontsize=12, color=color)


def main() -> None:
    fig, ax = plt.subplots(figsize=(14, 6.2))

    # Bottom flange (K outside, C leg, M inside), web, top flange (mirror).
    y = layer(ax, 0.0, 2 * PLY, BLUE)
    y = layer(ax, y, 4 * PLY, ORANGE)
    y_web0 = layer(ax, y, 2 * PLY, GREEN)
    y = layer(ax, y_web0, WEB_DEPTH, ORANGE)
    y_web1 = y
    y = layer(ax, y, 2 * PLY, GREEN)
    y = layer(ax, y, 4 * PLY, ORANGE)
    y_top = layer(ax, y, 2 * PLY, BLUE)

    # Supports: rollers on fixed bases.
    xs = [(BEAM_LEN - SPAN) / 2, (BEAM_LEN + SPAN) / 2]
    for x in xs:
        ax.add_patch(Circle((x, -ROLLER_R), ROLLER_R, fc="0.85", ec="black", lw=1.0))
        base_y = -2 * ROLLER_R
        ax.add_patch(Polygon([(x, base_y), (x - 0.45, base_y - 0.55), (x + 0.45, base_y - 0.55)],
                             closed=True, fc="0.9", ec="black", lw=1.0))
        ax.plot([x - 0.7, x + 0.7], [base_y - 0.55] * 2, color="black", lw=1.2)
        for hx in [x - 0.6 + 0.2 * i for i in range(7)]:
            ax.plot([hx, hx - 0.15], [base_y - 0.55, base_y - 0.72], color="black", lw=0.8)

    # Loading nose and force arrow at midspan.
    xm = BEAM_LEN / 2
    ax.add_patch(Circle((xm, y_top + NOSE_R), NOSE_R, fc="0.85", ec="black", lw=1.0))
    ax.add_patch(Rectangle((xm - 0.3, y_top + NOSE_R), 0.6, 0.45, fc="0.9", ec="black", lw=1.0))
    ax.annotate("", (xm, y_top + NOSE_R + 0.45), (xm, y_top + 2.1),
                arrowprops=dict(arrowstyle="-|>", color="#C0392B", lw=2.5, mutation_scale=25))
    ax.text(xm + 0.2, y_top + 1.75, "P", fontsize=18, color="#C0392B", style="italic", va="center")
    ax.text(xm + 0.45, y_top + 1.35, "loading nose\n(midspan)", fontsize=11, va="center")

    # Dimensions.
    hdim(ax, 0, BEAM_LEN, y_top + 2.5, f'beam length {BEAM_LEN:.2f}"')
    y_span = -2 * ROLLER_R - 1.1
    hdim(ax, xs[0], xs[1], y_span, f'support span S = {SPAN:.2f}"')
    hdim(ax, xs[0], xm, y_span - 0.55, f'S/2 = {SPAN / 2:.2f}"', GRAY)
    for x in xs + [xm]:
        ax.plot([x, x], [y_span - 0.7, -2 * ROLLER_R - 0.8], color=GRAY, lw=0.8, ls="--")

    # Web depth (gray, matching section figure).
    xd = BEAM_LEN + 0.4
    ax.annotate("", (xd, y_web0), (xd, y_web1), arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.4))
    ax.text(xd + 0.15, (y_web0 + y_web1) / 2, 'web depth\n1.00"', color=GRAY, fontsize=11, va="center")

    # Callouts.
    # ax.annotate("K: 0° cap plies, [0]$_2$", (2.0, y_top - PLY), (0.3, y_top + 1.3),
    #             fontsize=12, arrowprops=dict(arrowstyle="->", lw=1.0))
    # ax.annotate("C-channel leg, [+45/−45]$_s$", (3.2, y_top - 4 * PLY), (2.4, y_top + 0.85),
    #             fontsize=12, arrowprops=dict(arrowstyle="->", lw=1.0))
    # ax.annotate("web: two C webs back to back, [+45/−45/−45/+45]$_s$ (8 plies)",
    #             (5.0, (y_web0 + y_web1) / 2), (3.0, -0.75),
    #             fontsize=12, arrowprops=dict(arrowstyle="->", lw=1.0))
    # ax.annotate("M: 0° plies under C legs, [0]$_2$", (12.0, y_web1 + PLY), (10.4, y_top + 0.9),
    #             fontsize=12, arrowprops=dict(arrowstyle="->", lw=1.0))
    # ax.text(xs[0] - 0.5, -2 * ROLLER_R - 0.25, "roller\nsupport", fontsize=11, ha="right", va="center")
    # ax.text(xs[1] + 0.5, -2 * ROLLER_R - 0.25, "roller\nsupport", fontsize=11, ha="left", va="center")

    ax.text(BEAM_LEN / 2, y_span - 1.35,
            'Side view, 3-point bend. Ply thicknesses exaggerated ×4 (cured ply = 0.191 mm = 0.0075"). '
            "Plies: T800SC/3900-2B, all 15.00\" long.",
            ha="center", fontsize=11, style="italic")

    ax.set_xlim(-0.6, BEAM_LEN + 1.6)
    ax.set_ylim(y_span - 1.6, y_top + 3.0)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig("beam_setup.png", dpi=200, bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    main()
