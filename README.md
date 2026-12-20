# Peak Gain Controller (WAV Amplifier / Attenuator)

A small Python utility that inspects a `.wav` file, computes a single peak-based gain factor (`target_peak / peak`) to amplify or attenuate the signal, optionally clamps out-of-range values, and writes a new `.wav` file.

## Requirements

```bash
pip install numpy soundfile

```

## Usage

Place `sample_test.wav` in the working directory and run:

```bash
python test_sample_wav.py

```

## What It Does

1. Reads `sample_test.wav` as `float32` and prints sample rate, shape, duration, min/max, peak, RMS, and pre-existing clipped sample count (`>= 1.0`).
2. Computes `gain = target_peak / peak` (amplifies if `peak < target_peak`, attenuates if `peak > target_peak`).
3. Applies `np.clip(audio * gain, -1.0, 1.0)` (use `(-1.0, 1.0)` for standard `float32` WAV headroom).
4. Saves the result to `tested_sample_test.wav` and logs the new peak and RMS.

## Notes

* This is a static, clip-wide gain controller—not a noise canceller.
* Silent files (`peak == 0.0`) are skipped without writing an output.
