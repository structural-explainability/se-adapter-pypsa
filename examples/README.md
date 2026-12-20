# Storage investment experiment

Open [evidence.json](evidence/evidence.json) and select the first two comparisons.
Each compares a fixed 20 MW battery against zero storage at the same gas price.
All inputs are synthetic and supplied under the repository license.

| Case | Gas (USD/MWh) | Battery (MW) | Dispatch (USD) | Including investment (USD) |
| --- | ---: | ---: | ---: | ---: |
| baseline | 80 | 0 | 8,000 | 8,000 |
| battery | 80 | 20 | 6,208 | 7,208 |
| cheap-gas | 35 | 0 | 5,300 | 5,300 |
| cheap-gas-battery | 35 | 20 | 4,966 | 5,966 |

## Trace the difference

Read [the battery problem](evidence/battery/problem.lp) alongside the battery run in the JSON.
For each 30 MW valley the plant has 20 MW of spare coal capacity.
One hour of charging adds 18 MWh to storage.
Discharge supplies 16.2 MWh at the next peak.
Across both cycles the system burns enough additional coal to generate 40 MWh and displaces 32.4 MWh of gas generation.
At USD 80/MWh the displaced gas saves USD 2,592.
Subtract USD 800 of coal generation and USD 1,000 for storage to obtain USD 792.
At USD 35/MWh the same arithmetic gives a loss of USD 666.

## Reproduce

From the repository root, choose an unused destination.

```shell
uv sync --locked
uv run se-adapter-pypsa output
uv run pytest
```

Compare objectives, dispatch, and the signed savings with numerical tolerance.
File hashes identify a particular export and can vary across equivalent runs.
See the [evidence guide](../docs/en/index.md) for field definitions and limits.
