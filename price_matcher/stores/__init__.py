from typing import Any

from .bauhof import Bauhof
from .puumarket import Puumarket

STORES: dict[str, Any] = {"bauhof": Bauhof, "puumarket": Puumarket}
