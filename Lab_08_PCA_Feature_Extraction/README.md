# Lab 08 | Principal Component Analysis

Investigate dimensionality reduction, image reconstruction and nonlinear feature extraction.

## Files

| File | Purpose |
| --- | --- |
| [Lab08_PCA_Feature_Extraction.ipynb](Lab08_PCA_Feature_Extraction.ipynb) | Main notebook with saved outputs. |
| [results/wine_accuracy.csv](results/wine_accuracy.csv) | Held-out Wine classification comparison. |
| [results/digits_reconstruction.csv](results/digits_reconstruction.csv) | Digits reconstruction error at different component counts. |
| [results/kernel_pca_accuracy.csv](results/kernel_pca_accuracy.csv) | Linear and RBF Kernel PCA benchmark results. |

## Analysis workflow

1. Wine: select enough components to retain at least 95% of training variance; plot two and three components.
2. Compare classification using original features and PCA features.
3. Digits: reconstruct held-out images with 5, 20, 40 and 64 components and compare MSE.
4. Circles and moons: compare linear PCA with RBF Kernel PCA.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

Generated comparison tables are written to `results/`.

## Reading the results

Preprocessing and component fitting use training observations. Linear and kernel experiments use different feature counts, so their accuracy comparison reflects the complete experimental pipelines. Built-in and generated benchmark datasets require no local input CSV.
