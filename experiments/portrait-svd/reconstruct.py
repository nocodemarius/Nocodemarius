"""Reproduce the low-rank portrait experiment.

Install NumPy and Pillow. Download the square grayscale input next to this
script, then run: python reconstruct.py portrait.png
The output directory will contain the approximations and the measurements.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def reconstruct(source, output):
    output.mkdir(parents=True, exist_ok=True)
    pixels = np.array(Image.open(source).convert("L"), dtype=np.float64)
    left, singular_values, right = np.linalg.svd(pixels, full_matrices=False)
    ranks = sorted({min(k, len(singular_values)) for k in (1, 2, 4, 8, 16, 32, 64)} | {len(singular_values)})
    total_norm = np.linalg.norm(singular_values)
    if total_norm == 0:
        raise ValueError("The relative error is undefined for an all-black input.")

    measurements = []
    for rank in ranks:
        approximation = (left[:, :rank] * singular_values[:rank]) @ right[:rank, :]
        error = np.linalg.norm(singular_values[rank:]) / total_norm
        # The omitted singular values and the actual residual agree before
        # rounding the preview to the 8-bit grayscale display range.
        assert np.isclose(np.linalg.norm(pixels - approximation) / total_norm, error)
        filename = f"rank-{rank}.png" if rank < len(singular_values) else "portrait.png"
        display_pixels = np.rint(np.clip(approximation, 0, 255)).astype(np.uint8)
        Image.fromarray(display_pixels).save(output / filename, optimize=True)
        measurements.append({"rank": rank, "relativeError": float(error), "image": filename})

    result = {"width": pixels.shape[1], "height": pixels.shape[0], "ranks": measurements}
    (output / "measurements.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, default=Path("svd-output"))
    args = parser.parse_args()
    reconstruct(args.source, args.out)
