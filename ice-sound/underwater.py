"""Third gate: the reference level matters. Re-do the claim for sound IN WATER,
because 'noise breaks ice' is only ever true for an underwater source - and check
my own earlier arithmetic, which was wrong."""
from calc import into_ice, Z_I, grith_a, SIG_T
import math

RHO_W, VP_W = 1025.0, 1481.0     # seawater near 0 C
Z_W = RHO_W * VP_W
REF_UW = 1.0e-6                  # Pa, reference for dB re 1 microPascal (underwater)

def uw(db):
    return REF_UW * 10 ** (db / 20.0)

def into_ice_from_water(db):
    p = uw(db)
    Tp = 2.0 * Z_I / (Z_I + Z_W)
    Te = 4.0 * Z_W * Z_I / (Z_W + Z_I) ** 2
    return Tp * p, Te

if __name__ == "__main__":
    print(f"Z_water = {Z_W:.3e} Rayl, Z_ice = {Z_I:.3e}")
    print(f"energy transmission water->ice {into_ice_from_water(180)[1]:.3f} vs air->ice 4.76e-04")
    for db in (180, 190, 200, 210, 220):
        s, te = into_ice_from_water(db)
        print(f"{db} dB re 1 uPa = {uw(db):9.1f} Pa in water -> {s:9.1f} Pa in ice, Griffith a = {grith_a(s):7.3f} m")
    print()
    print(f"tensile mean {SIG_T:.0f} Pa -> dB re 1 uPa needed in water:")
    Tp = 2.0*Z_I/(Z_I+Z_W)
    print(f"  {20*math.log10(SIG_T/Tp/REF_UW):.1f} dB")
    # my own 8 Dec note said 190 dB re 1 uPa = 100 kPa. Check both directions:
    print()
    print(f"190 dB re 1 uPa is actually {uw(190):.1f} Pa (my note said 100 kPa -> error {100000/uw(190):.1f}x)")
    print(f"100 kPa corresponds to {20*math.log10(100000/REF_UW):.1f} dB re 1 uPa")
    assert abs(uw(190) - 3162.3) < 1
    assert abs(20*math.log10(100000/REF_UW) - 220.0) < 1e-9
    assert grith_a(100000) < 0.4
    print("controls ok: 190 dB uw = 3.16 kPa, 100 kPa = 220 dB, 100 kPa drives a sub-metre crack")
