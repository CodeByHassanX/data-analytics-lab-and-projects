# Sampling Validation

The expense study includes samples of three recorded days. Daily expenditure is strongly skewed by exceptional purchases, so a normal approximation with sample size three is not a reliable standalone justification for inference.

## Supplementary method

The validation draws 200,000 samples of three distinct days from each observed finite population, using NumPy random seed 42. The test statistic is the absolute difference between the sample mean and the observed population mean. The two-sided Monte Carlo p-value uses an add-one correction. Days within each simulated sample are distinct; samples across replications may repeat.

| Observed population | Days | Sample 1 p | Sample 2 p | Sample 3 p |
| --- | ---: | ---: | ---: | ---: |
| All recorded days | 792 | 0.9636 | 0.4787 | 0.2287 |
| Excluding one-off purchase days | 784 | 0.6688 | 0.6887 | 0.4079 |

None of these comparisons rejects at a 5% threshold. This result does **not** establish that any three-day sample is representative, validate the normal approximation, or support generalization beyond the recorded modelled population.

## Reproduce and inspect

Run `python code/validate_sampling.py` from this project folder. Inspect [the numerical results](results/q3_randomization_validation.csv) and [the sampling-distribution figure](results/figures/fig3b_randomization_validation.png). All underlying expense rows remain explicitly Estimated/modelled.
