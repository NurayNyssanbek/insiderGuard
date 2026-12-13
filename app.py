"""Hosted demo entrypoint (Vercel and similar platforms).

Serves the analyst console on the bundled *synthetic* demo run in demo_bundle/.
Real CERT data must never be deployed publicly: its license forbids redistribution.
Verdicts are written to /tmp on read-only hosts, so they reset when the instance restarts.

Local use stays the same: `insiderguard serve`.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from insiderguard.config import load_settings  # noqa: E402
from insiderguard.web.app import create_app  # noqa: E402

os.environ.setdefault("INSIDERGUARD_VERDICTS", "/tmp/insiderguard_verdicts.json")

settings = load_settings(dataset="demo")
settings.paths.features = str(ROOT / "demo_bundle" / "features")
settings.paths.outputs = str(ROOT / "demo_bundle" / "outputs")

app = create_app(settings)
