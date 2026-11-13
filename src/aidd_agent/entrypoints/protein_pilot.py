"""Offline protein feasibility bundle command; never launches or submits jobs.

@author cylovelife
"""

import argparse
import json
from pathlib import Path

from aidd_agent.adapters.protein_target import prepare_il7ra


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", required=True, type=Path)
    parser.add_argument("--lock", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(prepare_il7ra(args.sources, args.lock, args.output), indent=2))


if __name__ == "__main__":
    main()
