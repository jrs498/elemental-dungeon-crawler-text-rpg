from enum import StrEnum


class Element(StrEnum):
    TERRA = "Terra"
    AQUA = "Aqua"
    IGNIS = "Ignis"
    AER = "Aer"
    BRAMBLE = "Bramble"
    FRIGID = "Frigid"
    TEMPEST = "Tempest"
    VOID = "Void"


ELEMENT_CHART: dict[Element, dict[Element, float]] = {
    Element.TERRA: {
        Element.TEMPEST: 2.0,
        Element.IGNIS: 1.5,
        Element.FRIGID: 0.7,
    },
    Element.AQUA: {
        Element.IGNIS: 2.0,
        Element.TERRA: 1.5,
        Element.TEMPEST: 0.7,
    },
    Element.IGNIS: {
        Element.BRAMBLE: 2.0,
        Element.FRIGID: 1.5,
        Element.AQUA: 0.7,
    },
    Element.AER: {
        Element.FRIGID: 2.0,
        Element.TERRA: 1.5,
        Element.BRAMBLE: 0.7,
    },
    Element.BRAMBLE: {
        Element.AER: 2.0,
        Element.AQUA: 1.5,
        Element.IGNIS: 0.7,
    },
    Element.FRIGID: {
        Element.TERRA: 2.0,
        Element.TEMPEST: 1.5,
        Element.AER: 0.7,
    },
    Element.TEMPEST: {
        Element.AQUA: 2.0,
        Element.BRAMBLE: 1.5,
        Element.TERRA: 0.7,
    },
    Element.VOID: {
        Element.VOID: 1.5,
    },
}


def get_multiplier(attacker: Element | str, defender: Element | str) -> float:
    """Return the damage multiplier for an attacker's element against a defender's."""
    return ELEMENT_CHART.get(Element(attacker), {}).get(Element(defender), 1.0)
