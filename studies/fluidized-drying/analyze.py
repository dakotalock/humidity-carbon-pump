"""Source-paired drying crossover. Python 3.10+, standard library only."""
import csv
import math
from fractions import Fraction as F
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
MJ_PER_KWH = F("3.6")


class Run(NamedTuple):
    fan: F
    heat_mj: F

    def burden(self, alpha, added=0):
        return self.fan + alpha * self.heat_mj / MJ_PER_KWH + added


def source():
    with (HERE / "source.csv").open() as f:
        return {r["regime"]: Run(F(r["fan_kwh_kg"]), F(r["heat_mj_kg"]))
                for r in csv.DictReader(f)}


def crossover(short, long):
    """Alpha at equal burdens for an electrically better, hotter long run."""
    if not (short.fan > long.fan and long.heat_mj > short.heat_mj):
        raise ValueError("expected a strict opposing trade-off")
    return (short.fan - long.fan) * MJ_PER_KWH / (long.heat_mj - short.heat_mj)


def rounding_band(short, long, half=F("0.05")):
    """Sharp closure given independent nearest-tenth rounding, not measurement CI."""
    if half < 0:
        raise ValueError("rounding half-width must be nonnegative")
    low = crossover(Run(short.fan-half, short.heat_mj-half),
                    Run(long.fan+half, long.heat_mj+half))
    high = crossover(Run(short.fan+half, short.heat_mj+half),
                     Run(long.fan-half, long.heat_mj-half))
    return low, high


def required_retention_ratio(short, long, alpha, d_short=0, d_long=0):
    """Strictly exceed this long/short retention ratio to favor the long run."""
    if min(alpha, d_short, d_long) < 0:
        raise ValueError("nonnegative burdens required")
    return long.burden(alpha, d_long) / short.burden(alpha, d_short)


def reversible_work(y, background, temperature=298.15):
    """kWh/kg added CO2: pure product and restored carrier; ideal, isothermal."""
    if not (0 < background < y < 1) or not temperature > 0:
        raise ValueError("need 0 < background < y < 1 and positive kelvins")
    def phi(x):
        return x*math.log(x) + (1-x)*math.log1p(-x)
    product = (y-background)/(1-background)
    j_per_mol = 8.314462618 * temperature * ((1-product)*phi(background)-phi(y))/product
    return j_per_mol / (0.0440095*3.6e6)


def write_outputs():
    runs = source()
    short, long = runs["short"], runs["long"]
    cross = crossover(short, long)
    lo, hi = rounding_band(short, long)
    def write(name, header, rows):
        with (HERE/name).open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)
    def fmt(x):
        return f"{float(x):.8f}"
    ratios = [F(0), lo, cross, hi, F(1,10), F(1,5), F(1,3), F(1)]
    write("scenarios.csv", ["heat_to_electricity_weight", "short_eq_kwh_per_kg",
                           "long_eq_kwh_per_kg", "long_to_short_retention_threshold"],
          [[fmt(a), fmt(short.burden(a)), fmt(long.burden(a)),
            fmt(required_retention_ratio(short, long, a))] for a in ratios])
    write("polishing-floor.csv", ["assumed_outlet_ppm", "assumed_residual_ppm",
                                 "minimum_kwh_per_kg_product_at_25_c"],
          [[ppm, b, fmt(reversible_work(ppm/1e6, b/1e6))]
           for ppm in (500, 800, 1200, 1500, 2000) for b in (400, 420, 450)])
    # Plot the contrast rather than total burden so the rounding region is visible.
    def x(a):
        return 80+600*float(a)
    def y(v):
        return 354-40*(float(v)+0.7)
    def delta(a):
        return long.burden(a)-short.burden(a)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="440" viewBox="0 0 760 440">',
           '<rect width="760" height="440" fill="#fff"/>',
           '<g font-family="sans-serif" font-size="15" fill="#152f2a">',
           '<text x="80" y="28" font-size="21">Moisture-swing drying: long minus short</text>',
           '<text x="80" y="52">Equal downstream recovery; positive means short drying uses less</text>',
           f'<rect x="{x(lo):.2f}" y="65" width="{x(hi)-x(lo):.2f}" height="289" fill="#d5e9df"/>',
           f'<path d="M80 65V354H680 M80 {y(0)}H680" fill="none" stroke="#708783"/>',
           f'<path d="M{x(0)} {y(delta(F(0)))}L{x(1)} {y(delta(F(1)))}" stroke="#146553" stroke-width="3"/>']
    for a in (0, .2, .4, .6, .8, 1):
        svg += [f'<text x="{x(a):.2f}" y="377" text-anchor="middle">{a:g}</text>']
    for v in (0, 2, 4, 6):
        svg += [f'<text x="67" y="{y(v)+5:.2f}" text-anchor="end">{v}</text>']
    svg += ['<text x="28" y="241" transform="rotate(-90 28 241)">Equivalent kWh / kg released</text>',
            '<text x="380" y="409" text-anchor="middle">Heat weight per delivered kWh relative to fan electricity</text>',
            f'<circle cx="{x(cross):.2f}" cy="{y(0):.2f}" r="4" fill="#146553"/>',
            '<text x="350" y="335">0.043 crossover; shaded: printed rounding only</text>',
            '</g></svg>']
    (HERE/"crossover.svg").write_text("\n".join(svg)+"\n", encoding="utf-8")
    print(f"crossover={cross}; closed rounding bracket={lo}..{hi}")


if __name__ == "__main__":
    write_outputs()
