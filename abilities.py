from dataclasses import dataclass
from enum import StrEnum
from elements import Element
from models import ClassType
from typing import Callable

class TargetScope(StrEnum):
    SINGLE_ALLY = "Single Ally"
    MULTI_ALLY = "Multi Ally" # 3 max
    SINGLE_ENEMY = "Single Enemy"
    MULTI_ENEMIES = "Multi Enemy" # 3 max
    ALL_ENEMIES = "All Enemies" # All

@dataclass(frozen=True)
class Ability:
    name: str
    element: Element
    stamina_cost: int
    target_scope: TargetScope
    power: int
    is_heal: bool = False
    is_attack: bool = False
    cleanses_debuff: bool = False
    adds_buff: bool = False
    targets_count: int = 1
    description: str = ""

SkillFactory = Callable[[Element], Ability]


#Mostly placeholders for now
SKILL_PROGRESSION: dict[ClassType, dict[int, SkillFactory]] = {
    ClassType.HEALER: {
            5: lambda elem: ELEMENTAL_BASIC_HEAL[elem],
            10: lambda elem: ELEMENTAL_ADVANCED_HEAL[elem],
        },
        ClassType.DPS: {
            #3: lambda elem: make_heavy_strike(elem),
            #5: lambda elem: ELEMENTAL_DPS_BURST[elem],
            #10: lambda elem: ELEMENTAL_DPS_ULTIMATE[elem],
        },
        ClassType.TANK: {
            ###
        },
        ClassType.BUFFER: {
            ##
        }
        # Tank and Buffer trees...
}

def get_unlockable_ability(class_type: ClassType, element: Element, level: int) -> Ability | None:
    factory = SKILL_PROGRESSION.get(class_type, {}).get(level)
    if factory:
        return factory(element)
    return None

def make_lesser_heal(element: Element) -> Ability:
    return Ability(
        name=f"Lesser Heal ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=15,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=False,
        adds_buff=False,
        targets_count=1,
        description=f"A minor {element.value}-infused heal for one ally.",
    )

def make_basic_heal(element: Element) -> Ability:
    return Ability(
        name=f"Basic Heal ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=False,
        adds_buff=False,
        targets_count=1,
        description=f"A basic {element.value}-infused heal for one ally.",
    )

def make_basic_attack(element: Element) -> Ability:
    return Ability(
        name=f"Basic Attack ({element.value})",
        element=element,
        stamina_cost=0,
        target_scope=TargetScope.SINGLE_ENEMY,
        power=20,
        is_heal=False,
        is_attack=True,
        cleanses_debuff=False,
        adds_buff=False,
        targets_count=1,
        description=f"A basic {element.value}-infused attack that targets one enemy.",
    )

def default_dps_attack(element: Element) -> Ability:
    return Ability(
        name=f"Default Attack ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ENEMY,
        power=30,
        is_heal=False,
        is_attack=True,
        cleanses_debuff=False,
        adds_buff=False,
        targets_count=1,
        description=f"A default {element.value}-infused attack used by a DPS character that targets one enemy.",
    )

def default_buff(element: Element) -> Ability:
    return Ability(
        name=f"Default Buff ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=10,
        is_heal=False,
        is_attack=False,
        cleanses_debuff=False,
        adds_buff=True,
        targets_count=1,
        description=f"A default {element.value}-infused buff used by a buffer character that targets one ally.",
    )

def default_taunt(element: Element) -> Ability:
    return Ability(
        name=f"Default Taunt ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=10,
        is_heal=False,
        is_attack=False,
        cleanses_debuff=False,
        adds_buff=True,
        targets_count=1,
        description=f"A default {element.value}-infused taunt used by a tank character that targets itself and also raises defense.",
    )

ELEMENTAL_BASIC_HEAL: dict[Element, Ability] = {
    Element.TERRA: Ability(
        name="Cleansing Earth",
        element=Element.TERRA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor earthen heal that removes one debuff.",
    ),
    Element.AQUA: Ability(
        name="Cleansing Water",
        element=Element.AQUA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor water heal that removes one debuff.",
    ),
    Element.IGNIS: Ability(
        name="Cleansing Fire",
        element=Element.IGNIS,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor fire heal that removes one debuff.",
    ),
    Element.AER: Ability(
        name="Cleansing Air",
        element=Element.AER,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor wind heal that removes one debuff.",
    ),
    Element.BRAMBLE: Ability(
        name="Cleansing Thorns",
        element=Element.BRAMBLE,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor plant heal that removes one debuff.",
    ),
    Element.FRIGID: Ability(
        name="Cleansing Frost",
        element=Element.FRIGID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor frigid heal that removes one debuff.",
    ),
    Element.TEMPEST: Ability(
        name="Cleansing Thunder",
        element=Element.TEMPEST,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor electric heal that removes one debuff.",
    ),
    Element.VOID: Ability(
        name="Cleansing Void",
        element=Element.VOID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=1,
        description="A minor void heal that removes one debuff.",
    ),
}

ELEMENTAL_ADVANCED_HEAL: dict[Element, Ability] = {
    Element.TERRA: Ability(
        name="Cleansing Quake",
        element=Element.TERRA,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced earthen heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.AQUA: Ability(
        name="Cleansing Tide",
        element=Element.AQUA,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced water heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.IGNIS: Ability(
        name="Cleansing Inferno",
        element=Element.IGNIS,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced fire heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.AER: Ability(
        name="Cleansing Gust",
        element=Element.AER,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced wind heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.BRAMBLE: Ability(
        name="Cleansing Jungle",
        element=Element.BRAMBLE,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced plant heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.FRIGID: Ability(
        name="Cleansing Frostbite",
        element=Element.FRIGID,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced frigid heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.TEMPEST: Ability(
        name="Cleansing Storm",
        element=Element.TEMPEST,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced electric heal that can target up to 3 allys and removes one debuff each.",
    ),
    Element.VOID: Ability(
        name="Cleansing Abyss",
        element=Element.VOID,
        stamina_cost=2,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        is_attack=False,
        cleanses_debuff=True,
        adds_buff=False,
        targets_count=3,
        description="An advanced void heal that can target up to 3 allys and removes one debuff each.",
    ),
}
