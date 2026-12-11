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
        Element.TEMPEST: 1.5,
        Element.IGNIS: 1.2,
        Element.FRIGID: 0.8,
    },
    Element.AQUA: {
        Element.IGNIS: 1.5,
        Element.TERRA: 1.2,
        Element.TEMPEST: 0.8,
    },
    Element.IGNIS: {
        Element.BRAMBLE: 1.5,
        Element.FRIGID: 1.2,
        Element.AQUA: 0.8,
    },
    Element.AER: {
        Element.FRIGID: 1.5,
        Element.TERRA: 1.2,
        Element.BRAMBLE: 0.7,
    },
    Element.BRAMBLE: {
        Element.AER: 1.5,
        Element.AQUA: 1.2,
        Element.IGNIS: 0.8,
    },
    Element.FRIGID: {
        Element.TERRA: 1.5,
        Element.TEMPEST: 1.2,
        Element.AER: 0.8,
    },
    Element.TEMPEST: {
        Element.AQUA: 1.5,
        Element.BRAMBLE: 1.2,
        Element.TERRA: 0.8,
    },
    Element.VOID: {
        Element.VOID: 1.2,
    },
}


def get_multiplier(attacker: Element | str, defender: Element | str) -> float:
    """Return the damage multiplier for an attacker's element against a defender's."""
    return ELEMENT_CHART.get(Element(attacker), {}).get(Element(defender), 1.0)
