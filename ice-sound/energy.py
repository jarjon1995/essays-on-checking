"""Second gate: even if fracture is ruled out, could sound MELT anything?
Latent heat route, independent of the stress route in calc.py."""
import math
from calc import split, into_ice, Z_A

L_FUS = 334_000.0   # J/kg latent heat of fusion of ice
RHO_I = 917.0       # kg/m3
C_ICE = 2_100.0     # J/(kg K), rough heat capacity near 0 C; only used for the labelled add-on

def acoustic_power(db, area):
    _, I = split(db)
    return I * area   # W incident on that area

def melt_kg(J, subcool_K=0.0):
    return J / (L_FUS + C_ICE * subcool_K)

if __name__ == "__main__":
    # A generous dome: 20 m across -> 314 m2 of opening, one hour of playing,
    # at 120 dB SPL which is itself far above an unamplified set.
    AREA, HOURS = 314.0, 1.0
    for db in (90, 100, 110, 120):
        W = acoustic_power(db, AREA)
        J = W * 3600 * HOURS
        print(f"{db} dB over {AREA:.0f} m2 for {HOURS:.0f} h: {W:9.2f} W emitted, {J:12.3e} J -> could melt {melt_kg(J):8.2f} kg of ice at 0 C")
    print()
    one_m3 = RHO_I * L_FUS
    print(f"to melt 1 m3 of ice at 0 C: {one_m3:.3e} J = {one_m3/acoustic_power(120,AREA)*3600:.1f} h at 120 dB over {AREA:.0f} m2, 100% conversion")
    # the published soot number on the same island: 0.4 +/- 0.2 Mt of snow melting sooner per summer
    BC_KG = 0.4e6
    print(f"published BC-driven early melt on King George Island: {BC_KG:.1e} kg per summer")
    print(f"ratio BC melt : best-case concert melt at 120 dB = {BC_KG/melt_kg(acoustic_power(120,AREA)*3600):.3e}")
    # controls
    assert abs(acoustic_power(120,1.0) - 400.0/Z_A) < 1e-9
    assert abs(melt_kkg if False else melt_kg(334000.0) - 1.0) < 1e-12, "334 kJ melts 1 kg"
    assert melt_kg(acoustic_power(120, AREA)*3600) < 10.0, "concert melt stays small"
    print("controls ok: 334 kJ -> 1 kg, 120 dB -> 0.963 W/m2, concert melt < 10 kg")
