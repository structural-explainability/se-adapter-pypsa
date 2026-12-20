"""Inspect native PyPSA networks and run a synthetic storage experiment.

REQ: Build each case independently and compare only optimal pairs.
OBS: Equation incidence describes the generated optimization problem.
"""

from collections import Counter
from dataclasses import asdict, dataclass
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
from typing import Any
import warnings

import highspy
import pypsa

type Record = dict[str, Any]


@dataclass(frozen=True)
class Scenario:
    """Declare gas cost in USD/MWh and installed battery power in MW."""

    name: str
    gas_cost: float
    battery_mw: float


CASES = (
    Scenario("baseline", 80, 0),
    Scenario("battery", 80, 20),
    Scenario("cheap-gas", 35, 0),
    Scenario("cheap-gas-battery", 35, 20),
)
DEMAND = (30, 80, 30, 80)
PRICE = 50  # USD per MW for the entire four-hour experiment.
OPTIONS = {"threads": 1, "random_seed": 0}


def build_network(case: Scenario) -> pypsa.Network:
    """Construct a fresh, single-bus system with one-hour snapshots.

    Args:
        case: Synthetic operating and investment assumptions.
    """
    n = pypsa.Network(name=case.name)
    n.set_snapshots(range(len(DEMAND)))
    n.add("Carrier", "AC")
    n.add("Bus", "system")
    n.add("Load", "demand", bus="system", p_set=list(DEMAND))
    for fuel, capacity, cost in (("coal", 50, 20), ("gas", 40, case.gas_cost)):
        n.add("Generator", fuel, bus="system", p_nom=capacity, marginal_cost=cost)
    # WHY: Keep the same asset identifier even when its available capacity is zero.
    n.add(
        "StorageUnit",
        "battery",
        bus="system",
        p_nom=case.battery_mw,
        max_hours=1,
        efficiency_store=0.9,
        efficiency_dispatch=0.9,
        state_of_charge_initial=0,
        cyclic_state_of_charge=False,
    )
    return n


def inspect_network(n: pypsa.Network) -> Record:
    """Inventory populated native tables without solving or changing the network.

    Args:
        n: PyPSA network, including one loaded from an existing native export.
    """
    return {
        "name": n.name,
        "snapshots": [str(t) for t in n.snapshots],
        "components": {
            c.name: {
                "static": json.loads(
                    c.static.to_json(orient="index", double_precision=15)
                ),
                "series": {
                    key: json.loads(frame.to_json(orient="split", double_precision=15))
                    for key, frame in c.dynamic.items()
                    if not frame.empty
                },
                "units": json.loads(c.defaults["unit"].to_json()),
            }
            for c in n.components.values()
            if not c.empty
        },
    }


def _structure(model: Any) -> Record:
    """Read only nonzero variable occurrences from native Linopy rows."""
    variables = model.variables
    return {
        "variables": list(variables),
        "constraints": {
            name: sorted(
                {
                    variables.get_label_position(int(term["vars"]))[0]
                    for term in model.constraints[name]
                    .to_polars()
                    .iter_rows(named=True)
                    if term["vars"] is not None
                    and term["vars"] >= 0
                    and term["coeffs"] != 0
                }
            )
            for name in model.constraints
        },
    }


def _digest(path: Path) -> str:
    """Identify the exact stored bytes."""
    return sha256(path.read_bytes()).hexdigest()


def _run(case: Scenario, root: Path) -> Record:
    """Preserve the model before optimization and retain unsuccessful verdicts."""
    folder = root / case.name
    folder.mkdir()
    record: Record = {"scenario": asdict(case), "native": None}
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("once")
        n = build_network(case)
        record["inputs"] = inspect_network(n)
        n.export_to_netcdf(folder / "input.nc")
        try:
            status, condition = n.optimize(
                solver_name="highs",
                solver_options=OPTIONS.copy(),
                log_to_console=False,
                include_objective_constant=False,
            )
        except (RuntimeError, ValueError, OSError) as exc:
            record.update(status="error", termination=None, error=str(exc))
        else:
            record.update(
                status=status, termination=condition, structure=_structure(n.model)
            )
            n.model.to_file(folder / "problem.lp", explicit_coordinate_names=True)
            if (status, condition) == ("ok", "optimal") and n.objective is not None:
                n.export_to_netcdf(folder / "solution.nc")
                record["native"] = {
                    "objective_usd": float(n.objective),
                    "generation_mw": n.generators_t.p.to_dict("list"),
                    "battery_net_mw": n.storage_units_t.p["battery"].tolist(),
                    "battery_energy_mwh": n.storage_units_t.state_of_charge[
                        "battery"
                    ].tolist(),
                }
    record["diagnostics"] = dict(Counter(str(item.message) for item in messages))
    record["measures"] = [
        {
            "entity": "Bus/system",
            "category": "economic",
            "name": "dispatch",
            "unit": "USD",
            "source": "solution.nc#objective",
            "aggregation": "horizon",
            "value": record["native"]["objective_usd"] if record["native"] else None,
        },
        {
            "entity": "StorageUnit/battery",
            "parent": "Bus/system",
            "category": "performance",
            "name": "stored energy",
            "unit": "MWh",
            "source": "solution.nc#storage_units_t.state_of_charge",
            "aggregation": "snapshot",
            "value": record["native"]["battery_energy_mwh"]
            if record["native"]
            else None,
        },
    ]
    record["sha256"] = {p.name: _digest(p) for p in sorted(folder.iterdir())}
    return record


def _compare(reference: Record, option: Record) -> Record:
    """Charge fixed investment once, outside PyPSA's dispatch objective."""
    a, b = reference["scenario"], option["scenario"]
    result: Record = {
        "reference": a["name"],
        "alternative": b["name"],
        "changes": {
            k: [a[k], b[k]] for k in ("gas_cost", "battery_mw") if a[k] != b[k]
        },
        "derived": None,
        "interpretation": "unavailable",
    }
    if reference["native"] and option["native"]:
        saving = (
            reference["native"]["objective_usd"] - option["native"]["objective_usd"]
        )
        cost = (b["battery_mw"] - a["battery_mw"]) * PRICE
        net = saving - cost
        result["derived"] = {
            "dispatch_saving_usd": saving,
            "investment_usd": cost,
            "net_saving_usd": net,
        }
        result["interpretation"] = (
            "lower cost" if net > 0 else "higher cost" if net < 0 else "equal cost"
        )
    return result


def run_experiment(output: Path) -> Record:
    """Export four independent cases and paired comparisons.

    Args:
        output: New directory to create. Existing paths are never reused.
    """
    output.mkdir(parents=True)
    runs = [_run(case, output) for case in CASES]
    baseline, battery, cheap, cheap_battery = runs
    evidence = {
        "schema": "se-adapter-pypsa/1",
        "source": {
            "data": "synthetic",
            "model": "se_adapter_pypsa/adapter.py",
            "model_sha256": _digest(Path(__file__)),
            "provider": "https://pypsa.org/",
        },
        "versions": {
            "python": platform.python_version(),
            "highs": highspy.Highs().version(),
            **{
                pkg: version(pkg)
                for pkg in ("se-adapter-pypsa", "pypsa", "linopy", "highspy")
            },
        },
        "execution": {
            "solver": "highs",
            "options": OPTIONS,
            "log_to_console": False,
            "include_objective_constant": False,
        },
        "assumptions": {
            "snapshot_hours": 1,
            "investment_usd_per_mw": PRICE,
            "baseline": baseline["scenario"]["name"],
        },
        "correspondence": "Same component class and name across these four networks",
        "unavailable": ["maintenance", "emissions", "equipment internals"],
        "limits": "Four synthetic cases only. Constraint incidence does not establish causation.",
        "runs": runs,
        "comparisons": [
            _compare(baseline, battery),
            _compare(cheap, cheap_battery),
            _compare(baseline, cheap),
            _compare(baseline, cheap_battery),
        ],
    }
    (output / "evidence.json").write_text(
        json.dumps(evidence, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    return evidence
