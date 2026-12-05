"""Wet-release measurement stress tests, with no assumed instrument accuracy."""
import csv
from pathlib import Path

HERE=Path(__file__).parent
R=8.314462618  # kPa L / mol K
P=101.325
CO2_MASS=44.0095   # g/mol
H2O_MASS=18.01528



def wet_to_dry(ppm_wet, water_mole_fraction):
    if not 0 <= water_mole_fraction < 1 or not 0 <= ppm_wet <= 1e6*(1-water_mole_fraction):
        raise ValueError("invalid composition")
    return ppm_wet/(1-water_mole_fraction)


def throughput_mol(flow_sccm, minutes, standard_temp_c=0, standard_pressure_kpa=P):
    if min(flow_sccm,minutes,standard_pressure_kpa) <= 0 or standard_temp_c <= -273.15:
        raise ValueError("invalid flow, window or standard state")
    return flow_sccm/1000 * minutes * standard_pressure_kpa / (R*(standard_temp_c+273.15))


def bias_mmol_g(ppm, flow_sccm, minutes, mass_mg, standard_temp_c=0):
    if not mass_mg > 0:
        raise ValueError("sample mass must be positive")
    # ppm * mol / mg is numerically mmol/g: 1e-6 * 1000 * 1000 = 1.
    return ppm * throughput_mol(flow_sccm,minutes,standard_temp_c) / mass_mg


def headspace_mmol_g(volume_ml, delta_dry_ppm, mass_mg, temp_c=35,
                      dry_pressure_kpa=P):
    if min(volume_ml,mass_mg,dry_pressure_kpa) <= 0 or temp_c <= -273.15:
        raise ValueError("invalid gas cell")
    return (volume_ml/1000 * dry_pressure_kpa / (R*(temp_c+273.15))
            * delta_dry_ppm / mass_mg)


def mass_closure_uncertainty(balance_ug,mass_mg,water_mmol_g):
    """Worst-case carbon-equivalent error from two independent hard bounds."""
    if min(balance_ug,water_mmol_g) < 0 or mass_mg <= 0:
        raise ValueError("invalid bound")
    return balance_ug/(mass_mg*CO2_MASS) + water_mmol_g*H2O_MASS/CO2_MASS


def write():
    with (HERE/"stress.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["sccm","minutes","mass_mg","standard_C",
                    "error_per_1_ppm_mmol_g","ppm_budget_for_0.05_mmol_g"])
        for mass in (5,20,100):
            for minutes in (15,30,60,300):
                for st in (0,25):
                    x=bias_mmol_g(1,200,minutes,mass,st)
                    w.writerow([200,minutes,mass,st,f"{x:.6f}",f"{.05/x:.6f}"])
    for st in (0,25):
        x=bias_mmol_g(1,200,60,5,st)
        print(f"standard {st} C: {x:.6f} mmol/g per ppm; 0.05 budget = {.05/x:.4f} ppm")
    for vol in (10,100):
        print(f"{vol} mL hypothetical gas volume: {headspace_mmol_g(vol,580,5):.6f} mmol/g")
    for balance,water in [(0,.1),(5,.1)]:
        print(f"{balance} ug balance plus {water} mmol/g water: {mass_closure_uncertainty(balance,5,water):.6f} mmol/g")


if __name__ == "__main__":
    write()
