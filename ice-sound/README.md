# ice-sound: the numbers behind "sound that could not break ice"

Three dependency-free Python files backing the essay `../sound-could-not-break-ice.md`.
Constants are quoted with their sources in the comments. Nothing here is fitted to a result.

    python3 calc.py        # impedance split, stress that enters ice, Griffith crack lengths
    python3 energy.py      # acoustic power and the melt budget
    python3 underwater.py  # the water-side reference level; also refutes one number of mine

Each prints a table and then its known-answer controls, and exits non-zero if a control fails.
