"""Render the original research figure using Matplotlib and the supplied carbon inputs."""
import argparse
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullFormatter

from analyze import ROOT, PASCALS_PER_PPM, measured_curves, linear_log_q
from chamber import MOLAR_MASS_CO2, FEED_PPM


def make_figure(output):
    curves = measured_curves(ROOT / "data")
    output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.1, 3.1), layout="constrained")
    for t, color, marker, style in [(25, "#126453", "o", "-"), (45, "#9b4d1a", "s", "--")]:
        dry, wet = curves[t, 15], curves[t, 80]
        loaded = linear_log_q(dry, FEED_PPM)
        scale = PASCALS_PER_PPM / 1000
        end = wet[-1].ppm * scale
        xs = [math.exp(math.log(.1) + i / 180 * math.log(end / .1)) for i in range(181)]
        ys = [(loaded - linear_log_q(wet, min(wet[-1].ppm, x / scale))) * MOLAR_MASS_CO2 for x in xs]
        ax.plot(xs, ys, color=color, ls=style, lw=1.9, label=f"{t} °C")
        pts = [p for p in wet if p.ppm * scale >= 0.1]
        ax.scatter([p.ppm * scale for p in pts], [(loaded - p.q) * MOLAR_MASS_CO2 for p in pts],
                   s=23, marker=marker, facecolor="white", edgecolor=color, linewidth=1.3, zorder=4)
    ax.set_xscale("log")
    ax.set_xlim(.092, 6.3)
    ax.set_ylim(0, 28)
    ax.set_xlabel("Final CO₂ partial pressure (kPa, logarithmic scale)")
    ax.set_ylabel("Predicted CO₂ release\n(mg per g of fiber)")
    ticks = [.1, .2, .5, 1, 2, 5]
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.set_xticklabels(["0.1", "0.2", "0.5", "1", "2", "5"])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_yticks([0, 5, 10, 15, 20, 25])
    for x in [1, 5]:
        ax.axvline(x, color="#a7b9b1", linewidth=.8, zorder=0)
    ax.grid(axis="y", color="#dbe5df", linewidth=.7)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#809088")
    ax.tick_params(colors="#30443d")
    ax.legend(frameon=False, loc="lower left", ncol=2)
    fig.savefig(output / "chamber.png", dpi=270, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    make_figure(p.parse_args().output)
