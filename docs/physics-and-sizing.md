# Physics and sizing

Use SI internally, with standard gravity g0 = 9.80665 m/s².

## Sinusoidal motion

For x(t) = A sin(2*pi*f*t), A is peak displacement, omega = 2*pi*f, velocity peak = omega*A, acceleration peak = omega²*A. Given acceleration a_g in peak g:

- A [m] = a_g*g0 / omega²
- Stroke peak-to-peak = 2*A
- Inertial force peak = m_total*a_g*g0, where total moving mass includes the coil, adapter, moving fixture, sensor, cable contribution and DUT.
- Sine RMS acceleration = a_g/sqrt(2).

| Frequency (Hz) | Peak displacement for 0.2 g (mm) | Peak-to-peak (mm) |
| ---: | ---: | ---: |
| 10 | 0.497 | 0.994 |
| 20 | 0.124 | 0.248 |
| 50 | 0.0199 | 0.0397 |
| 100 | 0.00497 | 0.00994 |
| 150 | 0.00221 | 0.00442 |
| 500 | 0.000199 | 0.000397 |

With 200 g total moving mass, 0.2 g requires 0.392 N peak inertial force; 2 g requires 3.92 N. This is not the full actuator force requirement.

## Coupled electromechanical model

For a lumped linear model around equilibrium:

    m*x_ddot + c*x_dot + k*x = Bl*i
    v = Re*i + Le*di/dt + Bl*x_dot

where m is effective moving mass, k combines suspension and external guide stiffness, c is damping, Bl is force factor, Re is coil resistance and Le is inductance. Gravity changes the static equilibrium for vertical operation; preload and travel margins must be considered. Natural frequency fn = sqrt(k/m)/(2*pi). The actual sine force magnitude is A*sqrt((k-m*omega²)^2+(c*omega)^2), and current peak is that force divided by Bl. Coil heating is approximately I_rms²*Re; check amplifier voltage/current headroom, impedance and heat dissipation. Parameters vary with excursion, temperature and frequency. Identify the loaded plant instead of assuming constant force.

## Random vibration

For one-sided acceleration PSD S_aa(f) in g²/Hz, variance in g² = integral S_aa(f) df; g_RMS is its square root. Flat PSD: g_RMS = sqrt(S*(f_high-f_low)).

| PSD (g²/Hz) | Band (Hz) | g RMS | 3-sigma reference (g) |
| ---: | --- | ---: | ---: |
| 0.001 | 10–150 | 0.374 | 1.122 |
| 0.01 | 10–150 | 1.183 | 3.550 |
| 0.2 | 10–150 | 5.292 | 15.875 |
| 0.2 | 10–500 | 9.899 | 29.698 |
| 0.2 | 20–2000 | 19.900 | 59.699 |

A flat 0.2 g RMS across 10–150 Hz instead corresponds to 0.04/140 = 0.0002857 g²/Hz. A sine component of 0.2 g per discrete frequency is not a resolution-independent random specification; use PSD, bandwidth and RMS. A 3-sigma Gaussian level is exceeded with nonzero probability, increasingly often in long tests. Never use it as an absolute peak limiter.

Displacement PSD in m²/Hz is g0²*S_aa/(2*pi*f)^4; velocity PSD is g0²*S_aa/(2*pi*f)^2. Integrate each over the specified band to obtain RMS; low-frequency content dominates travel. For a flat 0.001 g²/Hz from 10–150 Hz, displacement RMS is approximately 0.143 mm; at 0.01 it is about 0.453 mm, before allowance for static sag and peaks. Integrate measured profile interpolation accurately; do not extend outside band or divide by zero.

For a 200 g total moving mass, 0.001 g²/Hz over 10–150 Hz implies 0.734 N RMS inertial force; 0.01 implies 2.32 N; 0.2 implies 10.38 N, excluding stiffness and damping. Force, stroke, current and heat must all be checked. For independent sine and zero-mean random components, total RMS is sqrt(a_random_rms² + sum(a_sine_peak²/2)); instantaneous peaks can add.

## Characterization metrics

Use calibrated table acceleration and drive voltage/current to estimate transfer functions and coherence. Track sine fundamental separately from broadband RMS and harmonics. THD = sqrt(sum of squared harmonic RMS amplitudes above the fundamental)/fundamental RMS, with harmonic count and analysis bandwidth recorded. Track cross-axis acceleration, fixture uniformity, drive saturation, travel, drift, and thermal derating.
