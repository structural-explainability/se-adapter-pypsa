"""Build the battery sketch from its source files.

Run from the repository root:

    uv run python sketches/battery/build_sketch.py

Add --solve to compute the savings again with PyPSA first.
"""

import json
from pathlib import Path
import sys

from se_adapter_pypsa.adapter import OPTIONS, Scenario, build_network

HERE = Path(__file__).resolve().parent
NAME = "is-the-battery-worth-it"
GAS_PRICES = range(20, 105, 5)
BATTERY_MW = 20


def running_cost(gas_price: float, battery_mw: float) -> float:
    """Return the lowest running cost PyPSA finds."""
    network = build_network(Scenario("sketch", gas_price, battery_mw))
    result = network.optimize(
        solver_name="highs",
        solver_options=OPTIONS.copy(),
        log_to_console=False,
        include_objective_constant=False,
    )
    cost = network.objective
    if result != ("ok", "optimal") or cost is None:
        raise RuntimeError(f"No optimal answer at gas price {gas_price}: {result}")
    return float(cost)


def solve() -> None:
    """Compute what the battery saves at each gas price."""
    savings = {
        price: round(running_cost(price, 0) - running_cost(price, BATTERY_MW), 2)
        for price in GAS_PRICES
    }
    # REQ: Write UTF-8 with LF line endings on every platform.
    (HERE / "savings.json").write_text(
        json.dumps(savings, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


def main() -> None:
    """Write the self-contained page."""
    if "--solve" in sys.argv[1:]:
        solve()
    page = (HERE / f"{NAME}.source.html").read_text(encoding="utf-8")
    scripts = [
        (HERE / name).read_text(encoding="utf-8")
        for name in ("common.js", f"{NAME}.js")
    ]
    page = page.replace(
        "/* STYLES */", (HERE / "sketch.css").read_text(encoding="utf-8")
    )
    page = page.replace(
        "/* DATA */", (HERE / "savings.json").read_text(encoding="utf-8").strip()
    )
    page = page.replace("/* SCRIPTS */", "\n".join(scripts))
    # REQ: Write UTF-8 with LF line endings on every platform.
    (HERE / f"{NAME}.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"{NAME}.html")


if __name__ == "__main__":
    main()
