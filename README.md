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

## How to Use
1. Name the audio file as `sample_test.wav`.
2. in the file `inspect_audio.py`, go to line 46 and change the value of target_peak to desired amplification peak or attenuation peak.


## Notes

* This is a static, clip-wide gain controller—not a noise canceller.
* Silent files (`peak == 0.0`) are skipped without writing an output.
