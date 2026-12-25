"""Reproduce the synthetic-data figure and checks; does not generate audio."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pywt
import scipy
from scipy.signal import ShortTimeFFT, get_window

FS = 512.0
N = 2048
TIME = np.arange(N) / FS
rng = np.random.default_rng(20261225)
# A constant component, a localized oscillation, and a separate frequency sweep.
steady = np.sin(2 * np.pi * 20 * TIME)
burst = 2 * np.exp(-0.5 * ((TIME - 1.2) / 0.04) ** 2) * np.cos(2 * np.pi * 80 * TIME)
u = TIME - 2.0
sweep = 0.6 * np.sin(2 * np.pi * (30 * u + 45 * u**2))
sweep *= (u >= 0) & (u < 1)
x = steady + burst + sweep + rng.normal(0, 0.03, N)

window = get_window("hann", N, fftbins=True)
frequency = np.fft.rfftfreq(N, 1 / FS)
amplitude = np.abs(np.fft.rfft(x * window)) / window.sum()
amplitude[1:-1] *= 2
peak = frequency[np.argmax(amplitude)]
assert peak == 20.0

stfts = []
for length in (64, 256):
    transform = ShortTimeFFT(get_window("hann", length, fftbins=True),
                             hop=16, fs=FS, mfft=length,
                             fft_mode="onesided", scale_to="magnitude")
    spectrum = transform.stft(x)
    times = transform.t(N)
    # Only show frames whose entire window lies within the observed record.
    inside = (times >= length / (2 * FS)) & (times <= (N - length / 2) / FS)
    stfts.append((transform.f, times[inside], spectrum[:, inside]))
    print(f"L={length}: window={length/FS:.3f} s, hop={16/FS:.5f} s, grid={FS/length:.1f} Hz")

wavelet = "cmor1.5-1.0"
target_hz = np.geomspace(12.0, 128.0, 128)
scales = pywt.frequency2scale(wavelet, target_hz / FS)
coefficients, cwt_hz = pywt.cwt(x, scales, wavelet, sampling_period=1 / FS,
                               method="fft")
assert np.allclose(cwt_hz, target_hz)
# The selected continuous wavelet has support bounds [-8, 8] in this implementation.
# Mask any point whose scaled wavelet support would overlap an unobserved endpoint.
psi = pywt.ContinuousWavelet(wavelet)
left_width = -psi.lower_bound * scales / FS
right_width = psi.upper_bound * scales / FS
edge = (TIME[None, :] < left_width[:, None]) | ((TIME[-1] - TIME)[None, :] < right_width[:, None])

f_short, t_short, z_short = stfts[0]
row80 = np.argmin(np.abs(f_short - 80))
local = (t_short >= 0.7) & (t_short <= 1.7)
burst_time_stft = t_short[local][np.argmax(np.abs(z_short[row80, local]))]
row_cwt = np.argmin(np.abs(cwt_hz - 80))
local_cwt = (TIME >= 0.7) & (TIME <= 1.7)
burst_time_cwt = TIME[local_cwt][np.argmax(np.abs(coefficients[row_cwt, local_cwt]))]
assert abs(burst_time_stft - 1.2) < 0.04
assert abs(burst_time_cwt - 1.2) < 0.04
print(f"FFT largest peak={peak:.2f} Hz; corrected amplitude={amplitude.max():.4f}")
print(f"80 Hz burst peak: STFT={burst_time_stft:.5f} s; CWT({cwt_hz[row_cwt]:.2f} Hz)={burst_time_cwt:.5f} s")

fig, axes = plt.subplots(5, 1, figsize=(10, 12), constrained_layout=True)
axes[0].plot(TIME, x, lw=0.65)
axes[0].set(xlim=(0, 4), xlabel="Time [s]", ylabel="Value [a.u.]", title="Same synthetic input: 20 Hz + 80 Hz burst + 30-120 Hz sweep")
axes[1].plot(frequency, amplitude, lw=0.9)
axes[1].set(xlim=(0, 140), xlabel="Frequency [Hz]", ylabel="Peak-amplitude estimate [a.u.]", title="Whole-record FFT: no occurrence-time axis")
for ax, length, (f, tt, z) in zip(axes[2:4], (64, 256), stfts):
    relative_db = 20 * np.log10(np.maximum(np.abs(z) / np.abs(z).max(), 1e-3))
    mesh = ax.pcolormesh(tt, f, relative_db, shading="auto", vmin=-45, vmax=0, cmap="magma")
    ax.set(xlim=(0, 4), ylim=(12, 128), xlabel="Time [s]", ylabel="Frequency [Hz]", title=f"STFT: Hann {length/FS:.3f} s, hop {16/FS:.5f} s")
    fig.colorbar(mesh, ax=ax, label="dB / panel maximum")
cwt_db = 20 * np.log10(np.maximum(np.abs(coefficients) / np.abs(coefficients).max(), 1e-3))
mesh = axes[4].pcolormesh(TIME, cwt_hz, np.ma.masked_where(edge, cwt_db), shading="auto", vmin=-45, vmax=0, cmap="magma")
axes[4].set_facecolor("#d9d9d9")
axes[4].set(xlim=(0, 4), ylim=(12, 128), xlabel="Time [s]", ylabel="Frequency [Hz]", title="CWT: cmor1.5-1.0; gray = scaled support overlaps an endpoint")
axes[4].set_yscale("log")
axes[4].set_yticks([16, 32, 64, 128], labels=["16", "32", "64", "128"])
fig.colorbar(mesh, ax=axes[4], label="dB / panel maximum")
fig.savefig(Path(__file__).with_name("tf_five_method_comparison.png"), dpi=160)
plt.close(fig)
print(f"NumPy={np.__version__}, SciPy={scipy.__version__}, PyWavelets={pywt.__version__}")
