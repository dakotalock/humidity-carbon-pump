"""Optional audit of the archived input CSVs against the two original source files.

Usage: python extract_sources.py guzzo.pdf supplement.docx --output INPUT_DIR
Requires PyMuPDF, Pillow, NumPy, SciPy and python-docx. See README.md for URLs.
"""
import argparse
import csv
import hashlib
import io
from pathlib import Path

import fitz
import numpy as np
from docx import Document
from PIL import Image
from scipy import ndimage

EXPECTED = {
    "pdf": "af9a853499997f9a52cad17aad8f63ba7117a16d6e0304cc990abb41f97e0fa9",
    "supplement": "7b718b1b6a0e0ef72b5592970597c229f02d2dc0e9371ba6152687de61d58d7a",
}
STATES = [(25, 15), (45, 15), (25, 80), (45, 80)]
# Native Figure 13 raster pixels, measured at the horizontal axis frame centerlines.
# (top, bottom, top tick, bottom tick)
CALIBRATION = {25: (9.5, 451.5, 4, -4), 45: (9.5, 444.5, 3, -3)}


def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as fp:
        out = csv.writer(fp)
        out.writerow(fields)
        out.writerows(rows)


def get_markers(pdf):
    with fitz.open(pdf) as doc:
        refs = [im[0] for im in doc[13].get_images(full=True) if im[2:4] == (1657, 535)]
        if len(refs) != 1:
            raise ValueError("Expected one Figure 13 raster")
        picture = Image.open(io.BytesIO(doc.extract_image(refs[0])["image"]))
        rgb = np.array(picture.convert("RGB"), dtype=int)
    red, green, blue = rgb.transpose(2, 0, 1)
    mask = (blue - red > 22) & (blue - green > 16) & (red < 207)
    labels, count = ndimage.label(mask, structure=np.ones((3, 3)))
    sizes = np.bincount(labels.ravel())
    markers = {25: [], 45: []}
    for index in range(1, count + 1):
        if not 70 <= sizes[index] <= 160:
            continue
        y, x = ndimage.center_of_mass(mask, labels, index)
        if 80 < x < 720:
            if (x > 660 and y < 100) or (520 < x < 630 and y > 315):
                continue  # Terminal desorption diamond and legend.
            markers[25].append((x, y))
        if 915 < x < 1580 and not (x > 1500 and y < 100):
            markers[45].append((x, y))
    return {t: sorted(points) for t, points in markers.items()}


def extract(pdf, supplement, outdir):
    for name, file in [("pdf", pdf), ("supplement", supplement)]:
        if hashlib.sha256(file.read_bytes()).hexdigest() != EXPECTED[name]:
            raise ValueError(f"Unexpected {name} version. The calibrations apply to the cited originals.")
    outdir.mkdir(parents=True, exist_ok=True)
    document = Document(supplement)
    readings = []
    wet_steps = {}
    for (temp, rh), row in zip(STATES, document.tables[11].rows[1:], strict=True):
        _, ppm, loading, error = (cell.text.split() for cell in row.cells)
        if ppm[-1] != "0":
            raise ValueError("Expected the final regeneration step")
        for x, q, e in zip(ppm[:-1], loading[:-1], error[:-1], strict=True):
            readings.append((temp, rh, x, q, e))
        if rh == 80:
            wet_steps[temp] = list(map(int, ppm[:-1]))
    write_csv(outdir / "co2_table_s6.csv",
              ["temperature_C", "RH_percent_nominal", "CO2_ppm_feed", "CO2_loading_mmol_g",
               "source_reported_error_mmol_g"], readings)
    # The high-RH neighboring points on the upward pure-water branch, SI Table S5.
    w = []
    for t, row in zip([25, 45], document.tables[10].rows[1:], strict=True):
        rh = row.cells[3].text.split()
        loading = row.cells[4].text.split()
        error = row.cells[5].text.split()
        for j in [3, 4]:
            w.append((t, rh[j], loading[j], error[j]))
    write_csv(outdir / "pure_water_table_s5_subset.csv",
              ["temperature_C", "RH_percent", "H2O_loading_mmol_g", "source_reported_error_mmol_g"], w)
    markers = get_markers(pdf)
    water = []
    for t in [25, 45]:
        points, ppm = markers[t], wet_steps[t]
        assert len(points) == len(ppm), (t, len(points), len(ppm))
        xs, ys = np.array(points).T
        logp = np.log10(ppm)
        line = np.polyfit(logp, xs, 1)
        if max(abs(np.polyval(line, logp) - xs)) > 3.0:
            raise ValueError("Marker order does not match the logarithmic pressure axis")
        top, bottom, ymax, ymin = CALIBRATION[t]
        for p0, p1, x, y in zip([0] + ppm[:-1], ppm, xs, ys, strict=True):
            change = ymax + (y - top) / (bottom - top) * (ymin - ymax)
            water.append((t, 80, p0, p1, f"{x:.3f}", f"{y:.3f}", f"{change:.6f}"))
    write_csv(outdir / "water_figure13_digitized.csv",
              ["temperature_C", "RH_percent_nominal", "CO2_from_ppm", "CO2_to_ppm",
               "marker_x_px", "marker_y_px", "H2O_uptake_change_mmol_g"], water)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("supplement", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    extract(args.pdf, args.supplement, args.output)
