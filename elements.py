""""""


from dataclasses import dataclass
from enum import IntEnum

from config import BG_COLOR


class Element(IntEnum):
    """Identifiers for each cell type."""

    EMPTY = 0
    SAND = 1
    STONE = 2
    WATER = 3
    WOOD = 4
    STEAM = 5
    FIRE = 6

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
    state: int
    density: int
    lifetime: tuple[int,int] = (-1,-1)
    flammable: bool = False


ELEMENTS: dict[Element, ElementSpec] = {
    Element.EMPTY: ElementSpec(name="Empty", color=BG_COLOR, hotkey=None, state = State.EMPTY, density=5),
    Element.SAND: ElementSpec(name="Sand", color=(203, 189, 147), hotkey="1", state=State.POWDER, density=20),
    Element.STONE: ElementSpec(name="Stone", color=(163,161,156), hotkey="2", state=State.SOLID, density=100),
    Element.WATER: ElementSpec(name="Water", color=(0, 56, 255), hotkey="3", state=State.LIQUID, density=10),
    Element.WOOD: ElementSpec(name="Wood", color=(139, 69, 19), hotkey="4", state=State.SOLID, density=100, flammable=True),
    Element.STEAM: ElementSpec(name="Steam", color=(255, 255, 255), hotkey="5", state=State.GAS, density=4, lifetime=(120,240)),
    Element.FIRE: ElementSpec(name="Fire", color=(255, 90, 0), hotkey="6", state=State.GAS, density=4, lifetime=(30,60))
}

# Translate cell IDs into (R, G, B) tuples.
# Needs all element IDs to be in order without gaps
ELEMENT_COLORS: tuple[tuple[int, int, int], ...] = tuple(
    ELEMENTS[elem].color for elem in Element
)
ELEMENT_STATE = tuple(
    ELEMENTS[elem].state for elem in Element
)
ELEMENT_DENSITY = tuple(
    ELEMENTS[elem].density for elem in Element
)
ELEMENT_LIFETIME = tuple(
    ELEMENTS[elem].lifetime for elem in Element
)
ELEMENT_FLAMMABLE = tuple(
    ELEMENTS[elem].flammable for elem in Element
)
