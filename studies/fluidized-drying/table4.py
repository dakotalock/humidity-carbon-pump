"""Supplement replay for DOI 10.1016/j.cej.2026.179477 (Python 3.10+)."""
import csv
import hashlib
import io
import sys
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).parent
SUPPLEMENT_HASH = "d044a5ab20395f377e7f58c4ef8b0e29e1ca218bc311ee7ea422fdf66a730373"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
FIELDS = ("setting", "ads_min", "des_min", "reg_min", "cycle_min",
          "captured_g_kg", "released_g_kg", "productivity_g_kg_h",
          "fan_kwh_kg", "heat_printed_value")


def extract(path):
    blob = Path(path).read_bytes()
    if hashlib.sha256(blob).hexdigest() != SUPPLEMENT_HASH:
        raise ValueError("source digest changed; re-inspect Table 4 before extracting")
    with ZipFile(io.BytesIO(blob)) as z:
        body = ET.fromstring(z.read("word/document.xml")).find("w:body", NS)
    previous = ""
    def value(element):
        return "".join(t.text or "" for t in element.findall(".//w:t", NS))
    for el in body:
        if el.tag.endswith("}tbl") and previous.startswith("Supplementary Table 4."):
            data = [[value(c) for c in row.findall("w:tc", NS)]
                    for row in el.findall("w:tr", NS)]
            if len(data) != 10 or any(len(r) != 10 for r in data):
                raise ValueError("unexpected table dimensions")
            if "MJ kg-1" not in data[0][-1]:
                raise ValueError("unexpected heat label")
            return data[1:]
        previous = value(el).strip()
    raise ValueError("table not found")


def data():
    with (HERE/"table4.csv").open() as f:
        return {r["setting"]: {k: F(v) for k, v in r.items() if k != "setting"}
                for r in csv.DictReader(f)}


def power_ratio(heat_s, heat_l, release_s, release_l, minutes_s, minutes_l):
    return (heat_l * release_l * minutes_s) / (heat_s * release_s * minutes_l)


def pair_power_bracket(s, l, half=F(".05")):
    # Only last printed digit varies for each of the six inputs. Units cancel.
    centers = (s["heat_printed_value"], l["heat_printed_value"], s["released_g_kg"],
               l["released_g_kg"], s["reg_min"], l["reg_min"])
    vals = [power_ratio(*(v + half*i for v,i in zip(centers, signs)))
            for signs in product([-1, 1], repeat=6)]
    return min(vals), max(vals)


def burden(row, alpha, scale=1):
    # scale=1: inferred kWh interpretation; 1/3.6: literal MJ heading.
    return row["fan_kwh_kg"] + alpha * row["heat_printed_value"] * scale


def regimes(rows, min_productivity=0, scale=1):
    eligible = {k: v for k,v in rows.items() if v["productivity_g_kg_h"] >= min_productivity}
    if not eligible:
        raise ValueError("no observed setting meets the productivity floor")
    cuts = {F(0), F(1)}
    for (u,v) in combinations(eligible.values(), 2):
        dh = scale * (u["heat_printed_value"]-v["heat_printed_value"])
        if dh:
            a = (v["fan_kwh_kg"]-u["fan_kwh_kg"])/dh
            if 0 < a < 1:
                cuts.add(a)
    out = []
    for a,b in zip(sorted(cuts), sorted(cuts)[1:]):
        vals = {k: burden(v, (a+b)/2, scale) for k,v in eligible.items()}
        winners = tuple(k for k in vals if vals[k] == min(vals.values()))
        if out and out[-1][2] == winners:
            out[-1] = (out[-1][0], b, winners)
        else:
            out.append((a,b,winners))
    return out  # Open intervals only; exact boundary points can tie.


def report():
    rows = data()
    s,l = rows["57, 30"],rows["57, 60"]
    out = []
    lo,hi = pair_power_bracket(s,l)
    out.append(f"Mean calculated sensible-heat rate ratio (long/short): {float(power_ratio(s['heat_printed_value'],l['heat_printed_value'],s['released_g_kg'],l['released_g_kg'],s['reg_min'],l['reg_min'])):.6f}; rounding-only [{float(lo):.6f}, {float(hi):.6f}]")
    for scale in (F(1), F(5,18)):
        out.append(f"Thermal kWh per printed heat unit: {scale}")
        for floor in [F(0), F("5.5"), F("6"), F("7")]:
            out.append(f"  productivity >= {float(floor):g}: " + str(regimes(rows, floor, scale)).replace("Fraction(", "F("))
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with (HERE/"table4.csv").open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(FIELDS)
            w.writerows(extract(sys.argv[1]))
    print(report(), end="")
