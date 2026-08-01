"""Dynamic version resolution from package metadata."""

from __future__ import annotations

import importlib.metadata

try:
    VERSION = importlib.metadata.version("robotframework-mimesislibrary")
except importlib.metadata.PackageNotFoundError:
    # Fallback when running from source checkout without installation
    VERSION = "0.0.0.dev0"
