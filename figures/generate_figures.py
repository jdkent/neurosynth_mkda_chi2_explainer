from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle
from matplotlib.path import Path as MplPath
from nilearn import plotting
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "assets" / "figures"

ACCENT = "#d85d3b"
ACCENT_SOFT = "#f2c6b9"
INK = "#142126"
MUTED = "#617174"
PAPER = "#fff9f1"
TEAL = "#2d7b78"
TEAL_SOFT = "#cfe5e3"
SAND = "#f4efe6"
GRID = "#d7d0c6"

LATERAL_BRAIN_OUTLINE = MplPath(
    [
        (-92, -6),
        (-88, 16),
        (-78, 35),
        (-61, 54),
        (-35, 69),
        (-9, 72),
        (15, 66),
        (34, 54),
        (47, 36),
        (53, 16),
        (50, -4),
        (41, -23),
        (27, -41),
        (8, -54),
        (-16, -57),
        (-41, -51),
        (-61, -40),
        (-78, -26),
        (-89, -11),
    ],
    closed=True,
)


def apply_base(ax: plt.Axes) -> None:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_facecolor(SAND)


def rounded_card(ax: plt.Axes, xy: tuple[float, float], width: float, height: float, facecolor: str, edgecolor: str = "none") -> None:
    card = FancyBboxPatch(
        xy,
        width,
        height,
        boxstyle="round,pad=0.02,rounding_size=0.18",
        linewidth=1.0 if edgecolor != "none" else 0,
        edgecolor=edgecolor,
        facecolor=facecolor,
    )
    ax.add_patch(card)


def draw_paper_card(
    ax: plt.Axes,
    xy: tuple[float, float],
    facecolor: str,
    highlighted_feature: int,
    voxel_reported: bool,
) -> None:
    x, y = xy
    card_face = ACCENT_SOFT if highlighted_feature == 0 else facecolor
    card_edge = ACCENT if highlighted_feature == 0 else "white"
    rounded_card(ax, (x, y), 1.1, 0.9, card_face, edgecolor=card_edge)
    ax.text(x + 0.14, y + 0.63, "paper", fontsize=8.5, color=MUTED)

    for dot_index in range(3):
        dot_color = ACCENT if dot_index == highlighted_feature else GRID
        ax.add_patch(Circle((x + 0.2 + dot_index * 0.18, y + 0.28), 0.05, color=dot_color))

    voxel_fill = GRID if voxel_reported else PAPER
    ax.add_patch(
        Rectangle(
            (x + 0.74, y + 0.18),
            0.18,
            0.18,
            facecolor=voxel_fill,
            edgecolor=INK,
            linewidth=0.9,
        )
    )


def study_pool() -> None:
    fig, ax = plt.subplots(figsize=(10, 7), facecolor=SAND)
    apply_base(ax)
    ax.text(0.6, 6.35, "Study pool", fontsize=26, fontweight="bold", color=INK)
    ax.text(0.6, 5.95, "Each card stands in for a paper with text features and reported activations.", fontsize=11.5, color=MUTED)

    xs = np.linspace(0.8, 8.2, 5)
    ys = np.linspace(1.1, 4.9, 4)
    rng = np.random.default_rng(3)
    for y in ys:
        for x in xs:
            face = PAPER if rng.random() > 0.2 else TEAL_SOFT
            draw_paper_card(
                ax,
                (x, y),
                face,
                highlighted_feature=int(rng.integers(0, 3)),
                voxel_reported=bool(rng.integers(0, 2)),
            )

    ax.text(6.0, 0.62, "text features", fontsize=11, color=MUTED)
    ax.add_patch(Circle((6.35, 0.28), 0.085, color=ACCENT))
    ax.add_patch(Circle((6.65, 0.28), 0.085, color=GRID))
    ax.add_patch(Circle((6.95, 0.28), 0.085, color=GRID))
    ax.text(7.55, 0.62, "voxel report", fontsize=11, color=MUTED)
    ax.add_patch(Rectangle((7.88, 0.18), 0.22, 0.22, facecolor=GRID, edgecolor=INK, linewidth=0.9))
    ax.text(8.18, 0.31, "yes", fontsize=9.5, color=MUTED, va="center")
    ax.add_patch(Rectangle((8.65, 0.18), 0.22, 0.22, facecolor=PAPER, edgecolor=INK, linewidth=0.9))
    ax.text(8.95, 0.31, "no", fontsize=9.5, color=MUTED, va="center")

    fig.savefig(OUTPUT_DIR / "study-pool.svg", bbox_inches="tight", transparent=True)
    plt.close(fig)


def term_split() -> None:
    fig, ax = plt.subplots(figsize=(10, 7), facecolor=SAND)
    apply_base(ax)
    ax.text(0.65, 6.3, "Split by one term", fontsize=26, fontweight="bold", color=INK)
    ax.text(0.65, 5.92, "The word memory splits the papers into the two row groups of the table.", fontsize=11.5, color=MUTED)

    rounded_card(ax, (3.7, 4.35), 2.4, 1.0, PAPER, edgecolor="white")
    ax.text(4.05, 4.95, "term filter", fontsize=10, color=MUTED)
    ax.text(4.0, 4.57, "memory", fontsize=22, color=INK, fontweight="bold")

    left_bucket = FancyBboxPatch((1.05, 1.3), 3.15, 2.15, boxstyle="round,pad=0.02,rounding_size=0.22", facecolor=ACCENT_SOFT, edgecolor="white")
    right_bucket = FancyBboxPatch((5.8, 1.3), 3.15, 2.15, boxstyle="round,pad=0.02,rounding_size=0.22", facecolor=TEAL_SOFT, edgecolor="white")
    ax.add_patch(left_bucket)
    ax.add_patch(right_bucket)

    ax.text(1.4, 2.95, "mentions", fontsize=16, color=MUTED, fontweight="bold")
    ax.text(1.4, 2.55, "memory", fontsize=24, color=INK, fontweight="bold")
    ax.text(1.4, 1.95, "60 papers", fontsize=15, color=MUTED)
    ax.add_patch(Circle((1.55, 1.62), 0.055, color=ACCENT))
    ax.add_patch(Circle((1.74, 1.62), 0.055, color=GRID))
    ax.add_patch(Circle((1.93, 1.62), 0.055, color=GRID))
    ax.text(2.08, 1.62, "text cue", fontsize=10.5, color=MUTED, va="center")

    ax.text(6.1, 2.95, "does not mention", fontsize=16, color=MUTED, fontweight="bold")
    ax.text(6.1, 2.55, "memory", fontsize=24, color=INK, fontweight="bold")
    ax.text(6.1, 1.95, "60 papers", fontsize=15, color=MUTED)
    ax.add_patch(Circle((6.25, 1.62), 0.055, color=GRID))
    ax.add_patch(Circle((6.44, 1.62), 0.055, color=ACCENT))
    ax.add_patch(Circle((6.63, 1.62), 0.055, color=GRID))
    ax.text(6.78, 1.62, "text cue", fontsize=10.5, color=MUTED, va="center")

    arrow_left = FancyArrowPatch((4.45, 4.3), (2.55, 3.25), arrowstyle="simple", mutation_scale=18, color=ACCENT, alpha=0.9)
    arrow_right = FancyArrowPatch((5.3, 4.3), (7.6, 3.25), arrowstyle="simple", mutation_scale=18, color=TEAL, alpha=0.9)
    ax.add_patch(arrow_left)
    ax.add_patch(arrow_right)

    fig.savefig(OUTPUT_DIR / "term-split.svg", bbox_inches="tight", transparent=True)
    plt.close(fig)


def brain_base(ax: plt.Axes) -> None:
    apply_base(ax)
    ax.add_patch(Ellipse((4.9, 3.45), 6.8, 4.9, facecolor=PAPER, edgecolor=GRID, linewidth=2.0))
    ax.add_patch(Ellipse((3.2, 3.5), 1.3, 1.1, facecolor=SAND, edgecolor="none"))
    ax.plot([5.1, 7.5], [3.45, 3.45], color=GRID, linewidth=1.4, alpha=0.8)
    ax.plot([4.7, 5.5], [5.2, 1.6], color=GRID, linewidth=1.1, alpha=0.5)
    ax.plot([4.2, 6.2], [2.2, 4.8], color=GRID, linewidth=1.1, alpha=0.5)


def overlay_projection_grid(ax: plt.Axes, target_coord: tuple[float, float, float]) -> None:
    x_limits = sorted(ax.get_xlim())
    y_limits = sorted(ax.get_ylim())
    grid_step = 18
    cell_size = 8

    grid_x = np.arange(np.ceil(x_limits[0] / grid_step) * grid_step, x_limits[1], grid_step)
    grid_y = np.arange(np.ceil(y_limits[0] / grid_step) * grid_step, y_limits[1], grid_step)
    for grid_left in grid_x:
        for grid_bottom in grid_y:
            ax.add_patch(
                Rectangle(
                    (grid_left - cell_size / 2, grid_bottom - cell_size / 2),
                    cell_size,
                    cell_size,
                    facecolor="none",
                    edgecolor=GRID,
                    linewidth=0.8,
                    alpha=0.8,
                )
            )

    _, target_y, target_z = target_coord
    target_y = float(grid_x[np.argmin(np.abs(grid_x - target_y))])
    target_z = float(grid_y[np.argmin(np.abs(grid_y - target_z))])
    ax.add_patch(
        Rectangle(
            (target_y - cell_size / 2, target_z - cell_size / 2),
            cell_size,
            cell_size,
            facecolor=ACCENT,
            edgecolor=INK,
            linewidth=1.2,
            alpha=0.96,
            zorder=7,
        )
    )
    ax.annotate(
        "target voxel",
        xy=(target_y, target_z),
        xytext=(x_limits[1] - 14, target_z + 24),
        fontsize=12,
        color=INK,
        ha="left",
        va="center",
        arrowprops={"arrowstyle": "->", "color": ACCENT, "linewidth": 1.5},
        zorder=8,
    )


def glass_brain_projection(fig: plt.Figure, target_coord: tuple[float, float, float], axes_rect: list[float]) -> plt.Axes:
    brain_ax = fig.add_axes(axes_rect, facecolor=SAND)
    display = plotting.plot_glass_brain(
        None,
        display_mode="l",
        black_bg=False,
        colorbar=False,
        plot_abs=False,
        annotate=False,
        figure=fig,
        axes=brain_ax,
    )
    projection_ax = next(iter(display.axes.values())).ax
    projection_ax.set_facecolor(SAND)
    overlay_projection_grid(projection_ax, target_coord)
    return projection_ax


def inside_lateral_brain(y_coord: float, z_coord: float) -> bool:
    return bool(LATERAL_BRAIN_OUTLINE.contains_point((y_coord, z_coord)))


def voxel_focus() -> None:
    fig = plt.figure(figsize=(10, 7), facecolor=SAND)
    fig.text(0.08, 0.92, "One voxel", fontsize=26, fontweight="bold", color=INK)
    fig.text(0.08, 0.875, "Every study is now reduced to yes or no for this single location.", fontsize=11.5, color=MUTED)

    target_coord = (-34, -12, 30)
    glass_brain_projection(fig, target_coord, [0.08, 0.12, 0.84, 0.72])

    fig.savefig(OUTPUT_DIR / "voxel-focus.svg", bbox_inches="tight", transparent=True)
    plt.close(fig)


def whole_brain_map() -> None:
    fig = plt.figure(figsize=(10, 7), facecolor=SAND)
    fig.text(0.08, 0.92, "Whole-brain association map", fontsize=26, fontweight="bold", color=INK)
    fig.text(0.08, 0.875, "Repeat the same test voxel by voxel, then threshold the result.", fontsize=11.5, color=MUTED)

    target_coord = (-34, -12, 30)
    projection_ax = glass_brain_projection(fig, target_coord, [0.08, 0.12, 0.62, 0.72])
    x_limits = sorted(projection_ax.get_xlim())
    y_limits = sorted(projection_ax.get_ylim())
    grid_step = 18
    cell_size = 8
    rng = np.random.default_rng(12)
    grid_x = np.arange(np.ceil(x_limits[0] / grid_step) * grid_step, x_limits[1], grid_step)
    grid_y = np.arange(np.ceil(y_limits[0] / grid_step) * grid_step, y_limits[1], grid_step)
    target_y = float(grid_x[np.argmin(np.abs(grid_x - target_coord[1]))])
    target_z = float(grid_y[np.argmin(np.abs(grid_y - target_coord[2]))])
    for grid_left in grid_x:
        for grid_bottom in grid_y:
            score = rng.normal(loc=0.0, scale=1.0)
            if abs(score) < 0.85:
                continue
            if not inside_lateral_brain(float(grid_left), float(grid_bottom)):
                continue

            color = ACCENT if score > 0 else TEAL
            alpha = 0.82 if score > 0 else 0.72
            edgecolor = INK if (grid_left == target_y and grid_bottom == target_z) else "none"
            linewidth = 1.2 if edgecolor == INK else 0.0
            projection_ax.add_patch(
                Rectangle(
                    (grid_left - cell_size / 2, grid_bottom - cell_size / 2),
                    cell_size,
                    cell_size,
                    facecolor=color,
                    edgecolor=edgecolor,
                    linewidth=linewidth,
                    alpha=alpha,
                    zorder=6,
                )
            )

    legend_ax = fig.add_axes([0.74, 0.26, 0.2, 0.22], facecolor="none")
    legend_ax.axis("off")
    rounded_card(legend_ax, (0.0, 0.0), 1.0, 1.0, PAPER, edgecolor="white")
    legend_ax.text(0.12, 0.73, "thresholded map", fontsize=11.5, color=MUTED)
    legend_ax.add_patch(Rectangle((0.12, 0.42), 0.12, 0.12, facecolor=ACCENT, edgecolor="none", alpha=0.82))
    legend_ax.text(0.3, 0.48, "positive", fontsize=10.5, color=INK, va="center")
    legend_ax.add_patch(Rectangle((0.12, 0.2), 0.12, 0.12, facecolor=TEAL, edgecolor="none", alpha=0.72))
    legend_ax.text(0.3, 0.26, "negative", fontsize=10.5, color=INK, va="center")
    legend_ax.set_xlim(-0.02, 1.02)
    legend_ax.set_ylim(-0.02, 1.02)

    fig.savefig(OUTPUT_DIR / "whole-brain-map.svg", bbox_inches="tight", transparent=True)
    plt.close(fig)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    study_pool()
    term_split()
    voxel_focus()
    whole_brain_map()
    print(f"Wrote figures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
