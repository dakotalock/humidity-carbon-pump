"""Exact monotone bounds on A500-OH endpoint working capacity (Python 3.10+)."""
import csv
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import re
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).parent
DIGEST = "d044a5ab20395f377e7f58c4ef8b0e29e1ca218bc311ee7ea422fdf66a730373"
NS = {"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
HEADER = ["temp_c","rh_label","co2_ppm","uptake_mmol_g","reported_plus_minus_mmol_g"]


def extract(path):
    if sha256(Path(path).read_bytes()).hexdigest() != DIGEST:
        raise ValueError("source digest changed")
    with ZipFile(path) as z:
        body = ET.fromstring(z.read("word/document.xml")).find("w:body",NS)
    def value(el):
        return "".join(x.text or "" for x in el.findall(".//w:t",NS)).strip()
    last = ""
    for el in body:
        if el.tag.endswith("}tbl") and last.startswith("Supplementary Table 1."):
            rows = [[value(cell) for cell in row.findall("w:tc",NS)]
                    for row in el.findall("w:tr",NS)][2:]
            for rh,p25,q25,p35,q35 in rows:
                if rh:
                    label = rh
                for t,p,q in [(25,p25,q25),(35,p35,q35)]:
                    if not p:
                        if q:
                            raise ValueError("unexpected uptake without pressure")
                        continue
                    tokens = re.findall(r"[0-9]+\.[0-9]+",q)
                    if len(tokens) != 2 or F(p) <= 0:
                        raise ValueError("unexpected uptake columns")
                    yield [t,label,p,*tokens]
            return
        last = value(el)
    raise ValueError("table not found")


def data():
    groups = {}
    with (HERE/"source.csv").open() as f:
        for r in csv.DictReader(f):
            groups.setdefault((int(r["temp_c"]),r["rh_label"]),[]).append(
                tuple(F(r[k]) for k in HEADER[2:]))
    return groups


def envelope(rows, target, scale=1, drift=0):
    """Target can shift ±drift ppm; source abscissas exact. No extrapolation."""
    if scale < 0 or drift < 0:
        raise ValueError("scale and drift must be nonnegative")
    pmin,pmax = target-drift,target+drift
    ordered=sorted(rows)
    if not ordered or pmin < ordered[0][0] or pmax > ordered[-1][0]:
        return None
    obs=[(p,max(F(0),v-scale*u),v+scale*u) for p,v,u in ordered]
    if any(lo > hi for p,lo,_ in obs for q,_,hi in obs if p <= q):
        raise ValueError("no nondecreasing curve lies in the bands")
    return (max(lo for p,lo,_ in obs if p<=pmin),
            min(hi for p,_,hi in obs if p>=pmax))


def difference(a,b):
    if a is None or b is None:
        return None
    return (a[0]-b[1],a[1]-b[0])


def swing(groups,t,rh,pw,scale=1,drift=0):
    return difference(envelope(groups[t,rh],420,scale,drift),
                      envelope(groups[t,"80"],pw,scale,drift))


def print_band(bounds):
    if bounds is None:
        return ("","", "unbracketed")
    lo,hi=bounds
    return (f"{float(lo):.3f}", f"{float(hi):.3f}",
            "positive" if lo > 0 else "negative" if hi < 0 else "unresolved")


def write():
    gs=data()
    with (HERE/"screen.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["temp_c","uptake_rh","release_rh","uptake_ppm","release_ppm",
                    "width_multiplier","target_drift_ppm","lower_mmol_g","upper_mmol_g","sign"])
        for t,rh,pw,(s,d) in product((25,35),("~0","20","39"),(500,800,1000,1150,1400,1500),
                                    ((1,0),(2,10),(5,25))):
            w.writerow([t,rh,80,420,pw,s,d,*print_band(swing(gs,t,rh,pw,s,d))])


if __name__ == "__main__":
    if len(sys.argv)>1:
        rows=list(extract(sys.argv[1]))
        with (HERE/"source.csv").open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(HEADER)
            w.writerows(rows)
    write()
    g=data()
    for t,rh in product((25,35),("~0","20","39")):
        print(t,rh, print_band(swing(g,t,rh,1000)), print_band(swing(g,t,rh,1000,5,25)))
