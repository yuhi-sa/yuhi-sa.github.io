"""Band RMS from acceleration CSV; the default input is synthetic, not measured.

Run: python example.py
Real CSV: python example.py --csv capture.csv --low 40 --high 90
Columns: time_s,accel_m_s2 (or time_s,accel_g with --unit g).
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate, signal
from scipy.constants import g as STANDARD_GRAVITY


def validate_samples(t, a, interval_rtol=1e-4):
    """Reject invalid/irregular data; this is not a resampling function."""
    t, a = np.asarray(t, dtype=float), np.asarray(a, dtype=float)
    if t.ndim != 1 or a.ndim != 1 or len(t) != len(a) or len(t) < 8:
        raise ValueError("Need matching one-dimensional arrays with >= 8 samples")
    if not (np.all(np.isfinite(t)) and np.all(np.isfinite(a))):
        raise ValueError("NaN/Inf found; resolve missing data before PSD estimation")
    dt = np.diff(t)
    if np.any(dt <= 0):
        raise ValueError("Timestamps must be strictly increasing")
    step = float(np.median(dt))
    if np.max(np.abs(dt - step)) > interval_rtol * step:
        raise ValueError("Nonuniform sampling; do not silently apply Welch")
    return t, a, 1.0 / step


def load_acceleration_csv(path, unit="m_s2"):
    column = {"m_s2": "accel_m_s2", "g": "accel_g"}.get(unit)
    if column is None:
        raise ValueError("unit must be m_s2 or g")
    data = np.genfromtxt(path, delimiter=",", names=True, dtype=float,
                         encoding="utf-8-sig")
    if not data.dtype.names or not {"time_s", column} <= set(data.dtype.names):
        raise ValueError("CSV must have time_s and " + column)
    a = np.atleast_1d(data[column])
    if unit == "g":
        a = a * STANDARD_GRAVITY
    return validate_samples(np.atleast_1d(data["time_s"]), a)


def band_mean_square(f, psd, low, high):
    """Integrate the piecewise-linear PSD, inserting exact requested edges.

    This continuous-curve convention is NOT the full-bin Parseval sum.
    """
    f, psd = np.asarray(f, dtype=float), np.asarray(psd, dtype=float)
    if (f.ndim != 1 or psd.ndim != 1 or len(f) != len(psd) or len(f) < 2
            or not np.all(np.isfinite(f)) or not np.all(np.isfinite(psd))
            or np.any(np.diff(f) <= 0) or np.any(psd < 0)):
        raise ValueError("Need increasing frequencies and finite nonnegative PSD")
    if not (np.isfinite(low) and np.isfinite(high)
            and f[0] <= low < high <= f[-1]):
        raise ValueError("Require f[0] <= low < high <= f[-1]")
    inside = (f > low) & (f < high)
    fb = np.r_[low, f[inside], high]
    pb = np.interp(fb, f, psd)
    return float(integrate.trapezoid(pb, fb))


def welch_psd(a, fs, nperseg=2048):
    if nperseg > len(a) or nperseg < 8 or nperseg % 2:
        raise ValueError("Use an even nperseg between 8 and the record length")
    return signal.welch(
        a, fs=fs, window=signal.get_window("hann", nperseg, fftbins=True),
        nperseg=nperseg, noverlap=nperseg // 2, nfft=nperseg,
        detrend="constant", scaling="density", return_onesided=True,
        average="mean",
    )


def expect_rejection(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError("Invalid input was accepted")


def self_check():
    fs = 1024.0
    t = np.arange(8192) / fs
    # Exactly bin-centered tones, no noise, and a band enclosing the Hann lobe.
    tone = 2 * np.sin(2 * np.pi * 64 * t)
    f, p = welch_psd(tone, fs)
    np.testing.assert_allclose(band_mean_square(f, p, 40, 90), 2.0, atol=1e-12)
    # Off-grid edges: a constant PSD has an exactly known integral.
    np.testing.assert_allclose(band_mean_square([0, 1, 2], [3, 3, 3], .25, 1.75), 4.5)
    rng = np.random.default_rng(42)
    noise = rng.normal(scale=.15, size=262144)
    fn, pn = welch_psd(noise, fs)
    expected_noise_band = .15**2 * (90 - 40) / (fs / 2)
    np.testing.assert_allclose(band_mean_square(fn, pn, 40, 90),
                               expected_noise_band, rtol=.08)
    # DC, noise, and even/odd record lengths exercise endpoint weighting.
    for n in (8191, 8192):
        a = 2 + rng.normal(size=n)
        f0, p0 = signal.periodogram(a, fs=fs, window="boxcar",
                                   detrend=False, scaling="density")
        np.testing.assert_allclose(np.sum(p0) * (f0[1] - f0[0]),
                                   np.mean(a * a), rtol=1e-12)
    expect_rejection(band_mean_square, f, p, 90, 40)
    expect_rejection(band_mean_square, f, p, 0, 513)
    expect_rejection(band_mean_square, f, p, np.nan, 90)
    bad = tone.copy()
    bad[10] = np.nan
    expect_rejection(validate_samples, t, bad)
    jitter = t.copy()
    jitter[50] += 1e-5
    expect_rejection(validate_samples, jitter, tone)
    duplicate = t.copy()
    duplicate[50] = duplicate[49]
    expect_rejection(validate_samples, duplicate, tone)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--unit", choices=["m_s2", "g"], default="m_s2")
    parser.add_argument("--low", type=float, default=40)
    parser.add_argument("--high", type=float, default=90)
    parser.add_argument("--nperseg", type=int, default=2048)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    self_check()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.csv is None:
        if args.unit != "m_s2":
            parser.error("The synthetic CSV is already in m/s^2; omit --unit g")
        fs = 1024.0
        t = np.arange(8192) / fs
        rng = np.random.default_rng(20261213)
        a = (0.4 + 2 * np.sin(2 * np.pi * 64 * t)
             + .8 * np.sin(2 * np.pi * 192 * t) + .15 * rng.normal(size=len(t)))
        path = args.out / "synthetic_acceleration.csv"
        np.savetxt(path, np.column_stack([t, a]), delimiter=",",
                   header="time_s,accel_m_s2", comments="", fmt="%.17g")
        label = "Synthetic: two tones + noise + DC (not measured)"
    else:
        path = args.csv
        label = "Input CSV (m/s^2 after unit conversion)"
    t, a, fs = load_acceleration_csv(path, args.unit)
    f, psd = welch_psd(a, fs, args.nperseg)
    power = band_mean_square(f, psd, args.low, args.high)
    # Boxcar + full record + no detrend is the separate exact Parseval check.
    fp, pp = signal.periodogram(a, fs=fs, window="boxcar", detrend=False,
                                scaling="density")
    time_ms = float(np.mean(a * a))
    parseval_ms = float(np.sum(pp) * (fp[1] - fp[0]))
    np.testing.assert_allclose(parseval_ms, time_ms, rtol=1e-12, atol=1e-15)
    print("self-checks: passed")
    print(f"fs={fs:.6f} Hz, samples={len(a)}, df={f[1]-f[0]:.6f} Hz")
    print(f"band [{args.low:g}, {args.high:g}] Hz mean square={power:.6f} (m/s^2)^2")
    print(f"band RMS={np.sqrt(power):.6f} m/s^2 = {np.sqrt(power)/STANDARD_GRAVITY:.6f} g")
    print(f"time full RMS={np.sqrt(time_ms):.6f} m/s^2")
    print(f"boxcar Parseval RMS={np.sqrt(parseval_ms):.6f} m/s^2")
    print(f"Welch bin-sum AC RMS={np.sqrt(np.sum(psd)*(f[1]-f[0])):.6f} m/s^2")
    fig, axes = plt.subplots(2, 1, figsize=(9, 6), constrained_layout=True)
    axes[0].plot(t[:256], a[:256], lw=1)
    axes[0].set(xlabel="Time [s]", ylabel="Acceleration [m/s^2]", title=label)
    axes[1].semilogy(f, psd, lw=1, label="Welch PSD; segment mean removed")
    axes[1].axvspan(args.low, args.high, alpha=.2, color="tab:orange",
                   label=f"{args.low:g}-{args.high:g} Hz; RMS={np.sqrt(power):.4f} m/s^2")
    axes[1].set(xlabel="Frequency [Hz]", ylabel="PSD [(m/s^2)^2/Hz]", xlim=(0, fs/2))
    for ax in axes:
        ax.grid(alpha=.25)
    axes[1].legend(loc="upper right")
    fig.savefig(args.out / "band_rms.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
