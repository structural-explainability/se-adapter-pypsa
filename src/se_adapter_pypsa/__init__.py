"""Run the PyPSA evidence experiment from Python or the command line."""

import argparse
from pathlib import Path

from .adapter import Scenario, build_network, inspect_network, run_experiment

__all__ = ["Scenario", "build_network", "inspect_network", "run_experiment"]


def main() -> int:
    """Write a new evidence bundle and signal incomplete optimization."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New evidence directory")
    output = parser.parse_args().output
    if output.exists():
        parser.error(f"Output already exists: {output}")
    result = run_experiment(output)
    print(output / "evidence.json")
    return int(any(run["native"] is None for run in result["runs"]))
