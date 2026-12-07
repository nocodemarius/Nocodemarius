# Portrait SVD

How much of a face survives a low-rank reconstruction? This experiment represents a 128 × 128 grayscale portrait as a matrix and retains the largest $k$ singular values. On this image, rank 1 gives 18.41% relative Frobenius error. At rank 8 the error falls to 6.76%, and at rank 32 it reaches 1.72%.

[Explore the interactive experiment](https://mariuslutter.com/en/experiments/svd) · [Download the exact grayscale input](https://mariuslutter.com/experiments/svd/portrait.png)

## Reproduce the results

Run the following commands in this directory with Python 3 installed.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install numpy Pillow
curl -fL https://mariuslutter.com/experiments/svd/portrait.png -o portrait.png
python reconstruct.py portrait.png
```

Open `svd-output/measurements.json` for the relative errors as fractions and `svd-output/rank-8.png` for the rank-8 reconstruction. To compare a different image, replace `portrait.png` in the last command with its path.

## What the error measures

For a pixel matrix $A$ and its truncated SVD $A_k$, the script reports $\lVert A-A_k\rVert_F/\lVert A\rVert_F$. It calculates the ratio from the discarded singular values and checks it against the residual in the pixel matrix. Only the displayed PNG is rounded to 8-bit intensities.
