# Illustrative input profiles

These are synthetic configuration examples only, not validated or authorized drive profiles. The controller must reject them until a suitable calibrated operating envelope has been established.

Random CSV contains strictly increasing breakpoint frequencies and one-sided acceleration PSD in g²/Hz. For random-flat-low.csv, interpolate linearly between 10 and 150 Hz, and use zero outside the closed band; do not extend endpoints. Expected nominal RMS = sqrt(0.001*140) = 0.3741657 g. An executable profile format must additionally specify interpolation, duration, ramps, estimator settings and safety envelope ID.

The sine JSON specifies peak acceleration (not RMS) and a logarithmic sweep. The example is a lower-level commissioning target, not a guarantee of safe excitation. Duration excludes ramps; sweep from 10 to 150 Hz at approximately one octave/minute (234.4 s).
