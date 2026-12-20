from pathlib import Path
import numpy as np

# Install once if needed: pip install numpy soundfile matplotlib
import soundfile as sf


def test_wav(input_path="sample_test.wav", output_path="tested_sample_test.wav", target_peak=0.9):
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Could not find '{path}'. Put your sample_test.wav in {Path.cwd()} or pass its path."
        )

    audio, sr = sf.read(path, dtype="float32")
    duration_sec = audio.shape[0] / sr if audio.ndim >= 1 else 0.0

    min_val = float(np.min(audio))
    max_val = float(np.max(audio))
    peak = float(np.max(np.abs(audio)))
    rms = float(np.sqrt(np.mean(audio ** 2)))
    clipped_samples = int(np.sum(np.abs(audio) >= 1.0))

    print(f"File:            {path}")
    print(f"Sample rate:     {sr} Hz")
    print(f"Shape:           {audio.shape} ({duration_sec:.2f} s)")
    print(f"Min / Max:       {min_val:.4f} / {max_val:.4f}")
    print(f"Peak amplitude:  {peak:.4f}")
    print(f"RMS energy:      {rms:.4f}")
    print(f"Clipped (>=1.0): {clipped_samples} samples")

    if peak == 0.0:
        print("Result:          Silent file (all zeros). Nothing to normalize.")
        return

    gain = target_peak / peak
    normalized = np.clip(audio * gain, -1.0, 2.0)
    new_peak = float(np.max(np.abs(normalized)))
    new_rms = float(np.sqrt(np.mean(normalized ** 2)))

    sf.write(output_path, normalized, sr)
    print(f"Saved:           {output_path} (gain={gain:.2f}x, new_peak={new_peak:.4f}, new_rms={new_rms:.4f})")


def plot_wav_comparison(
    input_path="sample_test.wav",
    output_path="tested_sample_test.wav",
    target_peak=0.25,
    save_plot="comparison.png",
):
    import matplotlib.pyplot as plt

    orig, sr = sf.read(input_path, dtype="float32")
    out, _ = sf.read(output_path, dtype="float32")

    orig_1d = orig[:, 0] if orig.ndim > 1 else orig
    out_1d = out[:, 0] if out.ndim > 1 else out
    t = np.arange(len(orig_1d)) / sr

    plt.figure(figsize=(9, 3.5))
    plt.plot(t, orig_1d, label="Original", alpha=0.6)
    plt.plot(t, out_1d, label="Output", alpha=0.85)
    plt.axhline(target_peak, linestyle="--", label=f"target_peak ({target_peak})")
    plt.axhline(1.0, linestyle=":", color="gray", label="±1.0 ceiling")
    plt.axhline(-1.0, linestyle=":", color="gray")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_plot, dpi=150)
    plt.show()


if __name__ == "__main__":
    test_wav("sample_test.wav", "tested_sample_test.wav", target_peak=0.9)
    plot_wav_comparison("sample_test.wav", "tested_sample_test.wav", target_peak=0.9)
