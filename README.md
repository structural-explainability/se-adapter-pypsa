# se-adapter-pypsa

<!--
REQ: This README is shown on PyPI; use full URLs, never relative links.
REQ: Python and license badges read from PyPI (shields.io pypi/pyversions, pypi/l).
REQ: Badge only workflows with their own triggers; a workflow that runs
     only through workflow_call shows "no status".
-->

[![PyPI](https://img.shields.io/pypi/v/se-adapter-pypsa?logo=pypi&label=pypi)](https://pypi.org/project/se-adapter-pypsa/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-adapter-pypsa/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-adapter-pypsa)
[![Python versions](https://img.shields.io/pypi/pyversions/se-adapter-pypsa?logo=python)](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/pyproject.toml)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-2F80ED)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-purple)](https://zensical.org/)
[![License](https://img.shields.io/pypi/l/se-adapter-pypsa?color=yellow)](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/LICENSE)

[![CI](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/deploy-zensical.yml)
[![Release](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/release-pypi.yml)
[![Release-Versions](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/release-pypi-versions.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/release-pypi-versions.yml)
[![Links](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-adapter-pypsa/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/structural-explainability/se-adapter-pypsa/security)

> Inspect PyPSA models, compare engineering scenarios,
> and trace analytical results to their underlying evidence.

## PyPSA Adapter

This Structural Explainability testbed uses
[PyPSA](https://pypsa.org/) to dispatch coal, gas, and storage against four hours of synthetic demand.
It preserves native networks and equations so readers can trace a cost comparison back to its inputs.

## Use

From this checkout with [uv](https://docs.astral.sh/uv/) and Python 3.14, run the following commands.

```shell
uv sync --locked
uv run se-adapter-pypsa output
```

Choose a new directory for each run.
Open `output/evidence.json` for the comparisons and follow each scenario name to its native files.
The [example bundle](https://github.com/structural-explainability/se-adapter-pypsa/tree/main/examples)
includes recorded results and a guide to the evidence.

## Findings

| Gas cost (USD/MWh) | Dispatch savings (USD) | Battery charge (USD) | Net savings (USD) |
| -----------------: | ---------------------: | -------------------: | ----------------: |
|                 80 |                  1,792 |                1,000 |               792 |
|                 35 |                    334 |                1,000 |              -666 |

The battery shifts spare coal output into peak hours.
Cheaper gas reduces the value of the displaced generation.
Only the first pair covers the assumed investment charge.
These observations apply to the four declared cases.

## Structural Explainability

Use [the evidence guide](https://structural-explainability.github.io/se-adapter-pypsa/en/)
to distinguish native outputs, declared assumptions, derived quantities, and interpretations.
The adapter supplies evidence for downstream visualization and review.

## Annotations

[.annotations/annotations.md](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/.annotations/annotations.md)

## Changelog

[CHANGELOG.md](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/CITATION.cff)

## Contributing

See [CONTRIBUTING.md](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/CONTRIBUTING.md)
for development setup, validation, and contribution instructions.

## Documentation

- [Documentation](https://structural-explainability.github.io/se-adapter-pypsa/)

## License

[MIT](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/LICENSE)

## Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-adapter-pypsa/blob/main/SE_MANIFEST.toml)
