"""Per-run parameter modules for the BDBV forecast deliverables.

Each module `run_YYYY_MM_DD.py` holds every quantitative input for one forecast
date, with provenance in comments. `scripts/build_forecasts.py` and
`scripts/validate_forecasts.py` are generic drivers over these modules, so any
past run stays exactly reproducible.
"""

import importlib
import os
import re

_DIR = os.path.dirname(os.path.abspath(__file__))
_PAT = re.compile(r"^run_(\d{4})_(\d{2})_(\d{2})\.py$")


def available():
    """Return run stamps ('YYYY-MM-DD') present on disk, oldest first."""
    out = []
    for fn in os.listdir(_DIR):
        m = _PAT.match(fn)
        if m:
            out.append("-".join(m.groups()))
    return sorted(out)


def load(stamp):
    """Import the run module for a 'YYYY-MM-DD' stamp."""
    return importlib.import_module(f"runs.run_{stamp.replace('-', '_')}")


def latest():
    stamps = available()
    if not stamps:
        raise SystemExit("no run modules found in scripts/runs/")
    return stamps[-1]
