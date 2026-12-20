# PyPSA Adapter

The PyPSA adapter supports structural investigations of power system models,
assumptions, constraints, scenarios, and analytical results.

It preserves native model artifacts and exposes structured evidence
for prospective Structural Explainability.

## Initial Experiment

The experiment asks whether installing a fixed battery lowers total cost under two gas prices.
The [example](https://github.com/structural-explainability/se-adapter-pypsa/tree/main/examples)
traces the decision through independent dispatch problems.

### Assumptions

Four consecutive one-hour snapshots have demand of 30, 80, 30, and 80 MW on one bus.
Coal can supply 50 MW at USD 20/MWh.
Gas can supply 40 MW at USD 80 or 35/MWh.
The battery has zero or 20 MW of power and one hour of energy capacity at rated power.
Charge and discharge efficiencies are each 90%.
Storage starts empty with no cyclic or terminal target.
The model assumes perfect foresight, continuous dispatch, and no transmission limits, startup costs, or degradation.
All inputs are synthetic.

## Evidence guide

Each new destination contains `evidence.json` and one directory per scenario name.
The schema identifier is `se-adapter-pypsa/1`.

- `source` identifies the synthetic model definition and its file digest.
  `versions` records the runtime, adapter, provider, modeling package, solver binding, and solver.
  `execution` gives explicit options and the locked packages supply remaining defaults.
- `assumptions` identifies the baseline, time step, and investment price for this horizon.
  Each `runs[].scenario` specifies the gas marginal cost and installed battery power.
- `inputs` inventories populated PyPSA components before optimization.
  Static rows use component names and dynamic tables use index, columns, and data arrays.
  Units come from PyPSA with USD as the experiment currency.
  Empty units convey no additional information.
  JSON tables can collapse missing and nonfinite values to null.
  Consult the native network for defaults and full precision.
- `correspondence` declares the same class and name to refer to the same asset across cases.
  Zero capacity retains the battery identity.
  This convention has no force outside the experiment.
- `structure.variables` lists Linopy variable groups.
  Each key of `structure.constraints` names a constraint group.
  Its list contains variable groups with nonzero coefficients in at least one row.
  Inspect `problem.lp` for coordinates, signs, bounds, coefficients, and objective terms.
  Co-occurrence establishes neither causality nor whether a bound is active.
- `status` and `termination` retain the optimization verdict.
  A caught execution exception has adapter status `error`, a message, and null termination.
  `diagnostics` counts captured warning messages and excludes console logs.
  Missing results stay null and prevent a decision.
- `native` records the dispatch objective in USD, generation by fuel in MW,
  net battery injection in MW (negative while charging), and end-of-hour energy in MWh.
  Arrays follow `inputs.snapshots` order.
  `input.nc` and `solution.nc` are PyPSA exports before and after an optimal solve.
  PyPSA can omit all-default series including zero battery flows.
  `sha256` maps native filenames to digests of their bytes.
- `measures` selects values for downstream displays.
  Each record identifies an entity, optional parent, category, quantity, unit, source, aggregation, and value.
  The source fragment denotes a PyPSA accessor on the reloaded network.
  A horizon value is scalar and a snapshot value follows the time axis.
  Maintenance and environmental measures can use the same fields when supplied.
  Here `unavailable` lists omissions and no zeros are inferred for them.

## Interpretation

Each comparison lists a reference, alternative, and changed scenario fields as old and new values.
The derived dispatch saving equals the reference objective minus the alternative objective.
Subtract the change in installed MW times USD 50/MW to obtain net savings.
This synthetic charge covers the entire horizon once.
A positive value means lower total cost for the alternative.
Only comparisons holding gas price fixed isolate the storage decision.
The other comparisons describe changes relative to baseline.

Neither optimality within a case nor a sign reversal across cases establishes a decision for every admissible scenario.
No probability distribution, annual profitability, or causal effect is inferred.

## Inspect an existing network

```python
import pypsa

from se_adapter_pypsa import inspect_network

network = pypsa.Network("examples/evidence/battery/input.nc")
inventory = inspect_network(network)
print(inventory["components"]["Generator"]["static"]["coal"])
```

Inspection leaves the original file untouched.
The experiment runner builds its own networks and assumes a single time axis.
The inventory is a table projection and does not guarantee lossless representation of custom types or multi-index networks.

## Potential Compatibility with CQIM and Vista

EPRI describes how [CQIM relates coal quality to equipment performance, availability, and cost](https://restservice.epri.com/publicdownload/000000000001000560/0/Product#page=98).
[The Vista study, Appendix A](https://restservice.epri.com/publicdownload/000000000001022075/0/Product)
describes equipment and plant analyses for comparing fuel alternatives.
A future adapter could preserve a workbook, identify its digest and sheet ranges,
declare equipment correspondences, and record reported performance, maintenance, emissions, and cost measures.
A workbook alone may leave equations, execution options, and solver status unavailable.
Such evidence would support comparison of reported values only.
This adapter implements neither model.

## Provider references

- [PyPSA](https://pypsa.org/)
- [PyPSA source](https://github.com/PyPSA/PyPSA)
- [Storage equations](https://docs.pypsa.org/latest/user-guide/optimization/storage/)
