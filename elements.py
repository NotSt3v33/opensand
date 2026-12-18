""""""


from dataclasses import dataclass
from enum import IntEnum

from config import BG_COLOR


class Element(IntEnum):
    """Identifiers for each cell type."""

    EMPTY = 0
    SAND = 1

class State(IntEnum):
    POWDER = 0
    LIQUID = 1
    GAS = 2
    SOLID = 3
    EMPTY = 4


@dataclass(frozen=True)
class ElementSpec:
    """Properties of each element."""

    name: str
    color: tuple[int, int, int]
    hotkey: str | None
    state : int
    flammable: bool = False

ELEMENTS: dict[Element, ElementSpec] = {
    Element.EMPTY: ElementSpec(name="Empty", color=BG_COLOR, hotkey=None, state = State.EMPTY),
    Element.SAND: ElementSpec(name="Sand", color=(203, 189, 147), hotkey="1", state=State.POWDER)
}

# Translate cell IDs into (R, G, B) tuples.
# Needs all element IDs to be in order without gaps
ELEMENT_COLORS: tuple[tuple[int, int, int], ...] = tuple(
    ELEMENTS[elem].color for elem in Element
)
ELEMENT_STATE = tuple(
    ELEMENTS[elem].state for elem in Element
)
