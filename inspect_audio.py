from pathlib import Path
import numpy as np

# Install once if needed: pip install numpy soundfile
import soundfile as sf


def test_wav(input_path="sample_test.wav", output_path="tested_sample_test.wav", target_peak=0.5):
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


if __name__ == "__main__":
    test_wav("sample_test.wav", "tested_sample_test.wav", target_peak=0.25)
