"""Crossed temperature, dry-air flow and duration screen for moisture-swing DAC."""
import csv
from itertools import product
from math import exp, log
from pathlib import Path
from random import Random

HERE = Path(__file__).parent
P0 = 101.325  # kPa
R_DRY = 0.287042  # kPa m3 / (kg K)
EPS = 0.621945  # molecular mass ratio H2O/dry air


def psat(c):
    """ASHRAE liquid-water vapor pressure [kPa]. Restrict to study range."""
    if not 0 <= c <= 60:
        raise ValueError("study covers 0 to 60 C only")
    k = 273.15+c
    return exp(-5800.2206/k+1.3914993-.048640239*k+.000041764768*k**2
               -.000000014452093*k**3+6.5459673*log(k))/1000


def humidity_ratio(pv, p=P0):
    if not 0 <= pv < p:
        raise ValueError("need 0 <= vapor pressure < total pressure")
    return EPS*pv/(p-pv)


def vapor_pressure(w, p=P0):
    if w < 0 or p <= 0:
        raise ValueError("invalid humidity ratio or total pressure")
    return p*w/(EPS+w)


def dry_rate(c, pv, actual_cube_per_hour, p=P0):
    if actual_cube_per_hour <= 0 or not 0 <= pv < p:
        raise ValueError("invalid flow or pressure")
    return (p-pv)*actual_cube_per_hour/(R_DRY*(c+273.15))


def actual_flow(c, w, dry_kg_per_hour, p=P0):
    return dry_kg_per_hour/dry_rate(c,vapor_pressure(w,p),1,p)


def dewpoint(pv):
    if not psat(0) <= pv <= psat(60):
        raise ValueError("dew point is outside the model range")
    lo,hi=0.,60.
    for _ in range(55):
        mid=(lo+hi)/2
        if psat(mid)<pv:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


def source_rows():
    return [(36,.25,28),(39,.22,41),(43,.17,57)]  # Table 1 tags, not exact control traces


def round_bounds(c, rh):
    """Nearest-integer display sensitivity, not an instrument specification."""
    return ((rh-.005)*psat(c-.5), (rh+.005)*psat(c+.5))


def settings(p=P0):
    """Pressure-compensated RH and actual-flow setpoints for fixed kg dry air/h."""
    w=humidity_ratio(1.50)
    # Pick the two standard dry-air mass setpoints at a 39 C reference.
    targets=[dry_rate(39,1.50,q) for q in (28,57)]
    for i,(c,m,t) in enumerate(product((36,43),targets,(30,60)),1):
        yield (i,c,t,m,100*vapor_pressure(w,p)/psat(c),actual_flow(c,w,m,p))


def air_water_mass(m_dry, inlet_w, outlet_w):
    """Net air-side pickup [kg]; valid for one integrated dry-air mass parcel."""
    return m_dry*(outlet_w-inlet_w)


def report():
    print("Table 1 nominal conditions at 101.325 kPa:")
    for c,rh,q in source_rows():
        pv=rh*psat(c)
        print(f"{c} C, RH {rh:.0%}: p_v={pv:.4f} kPa; W={1000*humidity_ratio(pv):.3f} g/kg dry; dewpoint={dewpoint(pv):.2f} C")
    a,z=zip(*(round_bounds(c,rh) for c,rh,_ in source_rows()))
    print(f"Common pressure under display-rounding hypothesis: {max(a):.4f} to {min(z):.4f} kPa")
    w36=humidity_ratio(.25*psat(36))
    w43=humidity_ratio(.25*psat(43))
    wet_air_extra=1000*(w43-w36)
    atwet=humidity_ratio(psat(30))
    print(f"Same RH 25%, 36 to 43 C: +{wet_air_extra:.3f} g/kg dry; dewpoint-matched warm RH={25*psat(36)/psat(43):.2f}%")
    print(f"At a stipulated 30 C saturated outlet, this cuts kg/kg dry headroom by {(w43-w36)/(atwet-w36):.2%}")
    for p in (95,P0,105):
        x=list(settings(p))
        print(f"{p:g} kPa: cool/heat RH {x[0][4]:.2f}/{x[4][4]:.2f}%; actual low-flow setpoints {x[0][5]:.2f}/{x[4][5]:.2f} m3/h")
    warm=[row for row in settings() if row[0]==8][0]
    print(f"At warm/high/60 test, flow-weighted 1 g/kg humidity error = {warm[3]/1000:.4f} kg water")
    with (HERE/"design-setpoints.csv").open("w",newline="") as h:
        out=csv.writer(h,lineterminator="\n")
        out.writerow(("block","order","cell","inlet_C","reg_min","dry_kg_h","RH_percent","actual_inlet_m3_h"))
        rows=list(settings())
        Random(419).shuffle(rows)
        for b, order in enumerate((rows,rows[::-1]),1):
            for i,(cell,c,t,m,rh,q) in enumerate(order,1):
                out.writerow((b,i,cell,c,t,round(m,4),round(rh,4),round(q,4)))


if __name__ == "__main__":
    report()
