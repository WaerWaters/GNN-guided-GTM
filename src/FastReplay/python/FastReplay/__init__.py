"""FastTokenBasedReplay's token-based replay (fitness and precision) on a numbered Petri net: the same scores to the
last bit, faster (src/FastReplay/README.md)."""
from importlib.metadata import PackageNotFoundError, version

from ._core import Log, Net, evaluate

try:
    __version__ = version("FastReplay")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = ["Log", "Net", "evaluate"]
