"""Sound in air against ice: what stress actually crosses the interface.
Constants are quoted, with source, in SOURCES below. Nothing here is fitted.
"""
import math

# --- published constants -------------------------------------------------
E      = 9.33e9     # Pa   Young's modulus, homogeneous polycrystalline ice Ih (Gammon 1983)
NU     = 0.325      # -    Poisson's ratio, same source
SIG_T  = 1.43e6     # Pa   mean tensile strength, -10..-20 C, spread 0.7-3.1 MPa (Schulson & Duval review)
GC     = 1.0        # J/m^2 fracture energy from K_Ic with E=9.3 GPa, nu=0.33 (NSF "Fracture, Friction and Permeability of Ice")
RHO_I, VP_I = 917.0, 3800.0   # kg/m3, m/s (Kohnen 1974: 3800 +/- 5 m/s at -2 +/- 2 C)
RHO_A, VP_A = 1.21,  343.0    # kg/m3, m/s, dry air at ~20 C, sea level
P_REF  = 2.0e-5     # Pa   reference pressure for dB SPL

Z_I = RHO_I * VP_I
Z_A = RHO_A * VP_A

def split(db):
    """Pressure amplitude (Pa), intensity (W/m^2) of a plane wave in air at dB SPL."""
    p = P_REF * 10 ** (db / 20.0)
    return p, p * p / Z_A

def into_ice(db):
    """Normal incidence air -> ice. Returns pressure amplitude in the ice (Pa),
    intensity transmitted (W/m^2), and the energy transmission coefficient."""
    p_air, I_air = split(db)
    Tp = 2.0 * Z_I / (Z_I + Z_A)          # pressure transmission coefficient
    Te = 4.0 * Z_A * Z_I / (Z_A + Z_I) ** 2  # energy transmission coefficient
    p_i = Tp * p_air
    return p_i, I_air * Te, Te

def grith_a(sigma):
    """Half-length (m) of an embedded crack that a tensile stress sigma can drive (G = Gc)."""
    return GC * E / (math.pi * sigma * sigma)

def sigma_for_a(a):
    """Stress (Pa) needed to drive an embedded crack of half-length a (m)."""
    return math.sqrt(GC * E / (math.pi * a))

def db_for_stress_in_ice(sigma):
    """Air SPL whose transmitted stress in the ice equals sigma."""
    Tp = 2.0 * Z_I / (Z_I + Z_A)
    return 20.0 * math.log10(sigma / Tp / P_REF)

if __name__ == "__main__":
    print(f"Z_air = {Z_A:.0f} Rayl   Z_ice = {Z_I:.3e} Rayl   ratio = {Z_I/Z_A:.3e}")
    p_i, I_i, Te = into_ice(120.0)
    print(f"energy transmission air->ice: {Te:.3e} = {10*math.log10(Te):+.1f} dB")
    print("SPL_air  p_air(Pa)  stress_in_ice(Pa)  strain        Griffith crack half-length (m)")
    for db in (90, 100, 110, 120, 130, 150):
        p_a, _ = split(db)
        s, _, _ = into_ice(db)
        print(f"{db:5d}   {p_a:9.2f}  {s:15.1f}  {s/E:11.2e}  {grith_a(s):14.3e}")
    print()
    print(f"tensile strength {SIG_T:.0f} Pa -> strain at failure {SIG_T/E:.3e}")
    print(f"SPL in air needed to reach mean tensile strength: {db_for_stress_in_ice(SIG_T):.1f} dB")
    print(f"SPL needed for the LOW end 0.7 MPa: {db_for_stress_in_ice(0.7e6):.1f} dB")
    print(f"deficit vs 120 dB: {db_for_stress_in_ice(SIG_T)-120:.1f} dB")
    print()
    for a in (1e-3, 0.1, 1.0, 10.0):
        s = sigma_for_a(a)
        print(f"crack half-length {a:8.3f} m: needs {s:11.0f} Pa in the ice = {db_for_stress_in_ice(s):7.1f} dB SPL in air")
    print()
    # controls: known-answer checks
    assert abs(Z_I - 3.4846e6) < 1, "impedance arithmetic"
    assert abs(grith_a(sigma_for_a(1.0)) - 1.0) < 1e-9, "round trip"
    assert 33.0 < -10*math.log10(Te) < 34.0, "impedance loss ~33 dB"
    p140 = P_REF*10**(140/20); assert abs(p140-200.0) < 1e-9, "140 dB = 200 Pa"
    print("controls ok: impedance, Griffith round trip, 140 dB = 200 Pa, ~33 dB interface loss")
