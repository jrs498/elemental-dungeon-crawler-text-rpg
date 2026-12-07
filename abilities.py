from dataclasses import dataclass
from enum import StrEnum
from typing import Callable

from elements import Element
from models import ClassType, StatType


class TargetScope(StrEnum):
    SINGLE_ALLY = "Single Ally"
    MULTI_ALLY = "Multi Ally" # 3 max
    SINGLE_ENEMY = "Single Enemy"
    MULTI_ENEMIES = "Multi Enemy" # 3 max
    ALL_ENEMIES = "All Enemies" # All

BASIC_HEAL_NAMES = {
    Element.TERRA: "Cleansing Earth",
    Element.AQUA: "Cleansing Water",
    Element.IGNIS: "Cleansing Fire",
    Element.AER: "Cleansing Air",
    Element.BRAMBLE: "Cleansing Thorns",
    Element.FRIGID: "Cleansing Frost",
    Element.TEMPEST: "Cleansing Thunder",
    Element.VOID: "Cleansing Void"
}

ADVANCED_HEAL_NAMES = {
    Element.TERRA: "Cleansing Quake",
    Element.AQUA: "Cleansing Tide",
    Element.IGNIS: "Cleansing Inferno",
    Element.AER: "Cleansing Gust",
    Element.BRAMBLE: "Cleansing Jungle",
    Element.FRIGID: "Cleansing Frostbite",
    Element.TEMPEST: "Cleansing Storm",
    Element.VOID: "Cleansing Abyss",
}

BASIC_ATTACK_NAMES = {
    Element.TERRA: "Thrusting Earth",
    Element.AQUA: "Thrusting Water",
    Element.IGNIS: "Thrusting Fire",
    Element.AER: "Thrusting Air",
    Element.BRAMBLE: "Thrusting Thorns",
    Element.FRIGID: "Thrusting Frost",
    Element.TEMPEST: "Thrusting Thunder",
    Element.VOID: "Thrusting Void"
}

@dataclass
class ActiveEffect:
    name: str
    stat: StatType
    amount: int
    turns_remaining: int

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
    cleanses_all_debuffs: bool = False
    adds_buff: bool = False
    is_taunt: bool = False
    targets_count: int = 1
    applied_effects: tuple[ActiveEffect, ...] = ()
    description: str = ""

SkillFactory = Callable[[Element], Ability]


#Skills allowed by class and sorted by when they unlock
SKILL_PROGRESSION: dict[ClassType, dict[int, SkillFactory]] = {
    ClassType.HEALER: {
            5: lambda elem: ELEMENTAL_BASIC_HEAL[elem],
            10: lambda elem: ELEMENTAL_ADVANCED_HEAL[elem],
            20: lambda elem: ELEMENTAL_PERFECTED_HEAL[elem],
            30: lambda elem: PURE_ELEMENTAL_TEAM_HEAL[elem],
            40: lambda elem: PURE_ELEMENTAL_HEAL[elem],
        },
        ClassType.DPS: {
            5: lambda elem: ELEMENTAL_BASIC_ATTACK[elem],
            10: lambda elem: ELEMENTAL_BASIC_MULTI_ATTACK[elem],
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
        is_attack=True,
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
        is_attack=True,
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
        adds_buff=True,
        targets_count=1,
        description=f"A default {element.value}-infused buff used by a buffer character that targets one ally.",
    )

def default_taunt(element: Element) -> Ability:
    return Ability(
        name=f"Default Taunt ({element.value})",
        element=element,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ENEMY,
        power=10,
        is_taunt=True,
        targets_count=1,
        description=f"A default {element.value}-infused taunt used by a tank character that raises the chance for enemy to target them and also raises defense.",
    )

#HEALER
ELEMENTAL_BASIC_HEAL = {
    elem: Ability(
        name=name,
        element=elem,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=20,
        is_heal=True,
        cleanses_debuff=True,
        targets_count=1,
        description=f"A minor {elem.value} heal that removes one debuff.",
    )
    for elem, name in BASIC_HEAL_NAMES.items()
}

ELEMENTAL_ADVANCED_HEAL = {
    elem: Ability(
        name=name,
        element=elem,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        targets_count=3,
        description=f"An advanced {elem.value} heal that can target up to 3 allies and removes one debuff each.",
    )
    for elem, name in ADVANCED_HEAL_NAMES.items()
}

ELEMENTAL_PERFECTED_HEAL: dict[Element, Ability] = {
    Element.TERRA: Ability(
        name="Pulverizing Quake",
        element=Element.TERRA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Quaking Aura", stat=StatType.DEFENSE, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental earthen heal that targets 1 ally, cleanses 1 debuff, and raises defense by a small amount for 3 turns.",
    ),
    Element.AQUA: Ability(
        name="Surging Tide",
        element=Element.AQUA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Tidal Aura", stat=StatType.MAX_HP, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental water heal that targets 1 ally, cleanses 1 debuff, and raises HP by a small amount for 3 turns.",
    ),
    Element.IGNIS: Ability(
        name="Blazing Inferno",
        element=Element.IGNIS,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Inferno Aura", stat=StatType.ATTACK, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental fire heal that targets 1 ally, cleanses 1 debuff, and raises attack by a small amount for 3 turns.",
    ),
    Element.AER: Ability(
        name="Unrelenting Gust",
        element=Element.AER,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Gust Aura", stat=StatType.ATTACK, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental wind heal that targets 1 ally, cleanses 1 debuff, and raises attack by a small amount for 3 turns.",
    ),
    Element.BRAMBLE: Ability(
        name="Sprawling Jungle",
        element=Element.BRAMBLE,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Jungle Aura", stat=StatType.MAX_HP, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental plant heal that targets 1 ally, cleanses 1 debuff, and raises HP by a small amount for 3 turns.",
    ),
    Element.FRIGID: Ability(
        name="Bitter Frostbite",
        element=Element.FRIGID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Frostbite Aura", stat=StatType.DEFENSE, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental icy heal that targets 1 ally, cleanses 1 debuff, and raises defense by a small amount for 3 turns.",
    ),
    Element.TEMPEST: Ability(
        name="Thundering Storm",
        element=Element.TEMPEST,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Storm Aura", stat=StatType.ATTACK, amount=20, turns_remaining=3),
        ),
        description="A perfected elemental electric heal that targets 1 ally, cleanses 1 debuff, and raises attack by a small amount for 3 turns.",
    ),
    Element.VOID: Ability(
        name="Pitch Black Abyss",
        element=Element.VOID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=40,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Abyssal Aura Attack", stat=StatType.ATTACK, amount=7, turns_remaining=3),
            ActiveEffect(name="Abyssal Aura Defense", stat=StatType.DEFENSE, amount=7, turns_remaining=3),
            ActiveEffect(name="Abyssal Aura HP", stat=StatType.MAX_HP, amount=7, turns_remaining=3),
        ),
        description="A perfected void heal that targets 1 ally, cleanses 1 debuff, and raises attack, HP, and defense by a very small amount for 3 turns.",
    ),
}

PURE_ELEMENTAL_TEAM_HEAL: dict[Element, Ability] = {
    Element.TERRA: Ability(
        name="Pure Quake",
        element=Element.TERRA,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Quaking Aura", stat=StatType.DEFENSE, amount=10, turns_remaining=3),
        ),
        description="A pure elemental earthen heal that targets 3 allies, cleanses 1 debuff each, and raises defense by a very small amount for 3 turns.",
    ),
    Element.AQUA: Ability(
        name="Pure Tide",
        element=Element.AQUA,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Tidal Aura", stat=StatType.MAX_HP, amount=10, turns_remaining=3),
        ),
        description="A pure elemental water heal that targets 3 allies, cleanses 1 debuff each, and raises HP by a very small amount for 3 turns.",
    ),
    Element.IGNIS: Ability(
        name="Pure Inferno",
        element=Element.IGNIS,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Inferno Aura", stat=StatType.ATTACK, amount=10, turns_remaining=3),
        ),
        description="A pure elemental fire heal that targets 3 allies, cleanses 1 debuff each, and raises attack by a very small amount for 3 turns.",
    ),
    Element.AER: Ability(
        name="Pure Gust",
        element=Element.AER,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Gust Aura", stat=StatType.ATTACK, amount=10, turns_remaining=3),
        ),
        description="A pure elemental wind heal that targets 3 allies, cleanses 1 debuff each, and raises attack by a very small amount for 3 turns.",
    ),
    Element.BRAMBLE: Ability(
        name="Pure Jungle",
        element=Element.BRAMBLE,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Jungle Aura", stat=StatType.MAX_HP, amount=10, turns_remaining=3),
        ),
        description="A pure elemental plant heal that targets 3 allies, cleanses 1 debuff each, and raises HP by a very small amount for 3 turns.",
    ),
    Element.FRIGID: Ability(
        name="Pure Frostbite",
        element=Element.FRIGID,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Frostbite Aura", stat=StatType.DEFENSE, amount=10, turns_remaining=3),
        ),
        description="A pure elemental icy heal that targets 3 allies, cleanses 1 debuff each, and raises defense by a very small amount for 3 turns.",
    ),
    Element.TEMPEST: Ability(
        name="Pure Storm",
        element=Element.TEMPEST,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Storm Aura", stat=StatType.ATTACK, amount=10, turns_remaining=3),
        ),
        description="A pure elemental electric heal that targets 3 allies, cleanses 1 debuff each, and raises attack by a very small amount for 3 turns.",
    ),
    Element.VOID: Ability(
        name="Pure Abyss",
        element=Element.VOID,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ALLY,
        power=30,
        is_heal=True,
        cleanses_debuff=True,
        adds_buff=True,
        targets_count=3,
        applied_effects=(
            ActiveEffect(name="Pure Abyssal Aura Attack", stat=StatType.ATTACK, amount=4, turns_remaining=3),
            ActiveEffect(name="Pure Abyssal Aura Defense", stat=StatType.DEFENSE, amount=4, turns_remaining=3),
            ActiveEffect(name="Pure Abyssal Aura HP", stat=StatType.MAX_HP, amount=4, turns_remaining=3),
        ),
        description="A pure void heal that targets 3 allies, cleanses 1 debuff each, and raises attack, HP, and defense by a very small amount for 3 turns.",
    ),
}

PURE_ELEMENTAL_HEAL: dict[Element, Ability] = {
    Element.TERRA: Ability(
        name="Pure Quake",
        element=Element.TERRA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Quaking Aura", stat=StatType.DEFENSE, amount=30, turns_remaining=3),
        ),
        description="A pure elemental earthen heal that targets 1 ally, cleanses all debuffs, and raises defense for 3 turns.",
    ),
    Element.AQUA: Ability(
        name="Pure Tide",
        element=Element.AQUA,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Tidal Aura", stat=StatType.MAX_HP, amount=30, turns_remaining=3),
        ),
        description="A pure elemental water heal that targets 1 ally, cleanses all debuffs, and raises HP for 3 turns.",
    ),
    Element.IGNIS: Ability(
        name="Pure Inferno",
        element=Element.IGNIS,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Inferno Aura", stat=StatType.ATTACK, amount=30, turns_remaining=3),
        ),
        description="A perfected elemental fire heal that targets 1 ally, cleanses all debuffs, and raises attack for 3 turns.",
    ),
    Element.AER: Ability(
        name="Pure Gust",
        element=Element.AER,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Gust Aura", stat=StatType.ATTACK, amount=30, turns_remaining=3),
        ),
        description="A pure elemental wind heal that targets 1 ally, cleanses all debuffs, and raises attack for 3 turns.",
    ),
    Element.BRAMBLE: Ability(
        name="Pure Jungle",
        element=Element.BRAMBLE,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Jungle Aura", stat=StatType.MAX_HP, amount=30, turns_remaining=3),
        ),
        description="A pure elemental plant heal that targets 1 ally, cleanses all debuffs, and raises HP for 3 turns.",
    ),
    Element.FRIGID: Ability(
        name="Pure Frostbite",
        element=Element.FRIGID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Frostbite Aura", stat=StatType.DEFENSE, amount=30, turns_remaining=3),
        ),
        description="A pure elemental icy heal that targets 1 ally, cleanses all debuffs, and raises defense for 3 turns.",
    ),
    Element.TEMPEST: Ability(
        name="Pure Storm",
        element=Element.TEMPEST,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Storm Aura", stat=StatType.ATTACK, amount=30, turns_remaining=3),
        ),
        description="A pure elemental electric heal that targets 1 ally, cleanses all debuffs, and raises attack for 3 turns.",
    ),
    Element.VOID: Ability(
        name="Pure Abyss",
        element=Element.VOID,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ALLY,
        power=45,
        is_heal=True,
        cleanses_all_debuffs=True,
        adds_buff=True,
        targets_count=1,
        applied_effects=(
            ActiveEffect(name="Pure Abyssal Aura Attack", stat=StatType.ATTACK, amount=11, turns_remaining=3),
            ActiveEffect(name="Pure Abyssal Aura Defense", stat=StatType.DEFENSE, amount=11, turns_remaining=3),
            ActiveEffect(name="Pure Abyssal Aura HP", stat=StatType.MAX_HP, amount=11, turns_remaining=3),
        ),
        description="A pure void heal that targets 1 ally, cleanses all debuffs, and raises attack, HP, and defense by a small amount for 3 turns.",
    ),
}

#DPS
ELEMENTAL_BASIC_ATTACK = {
    elem: Ability(
        name=name,
        element=elem,
        stamina_cost=1,
        target_scope=TargetScope.SINGLE_ENEMY,
        power=40,
        is_attack=True,
        targets_count=1,
        description=f"A thrusting attack infused with {elem.value}. Targets one enemy.",
    )
    for elem, name in BASIC_ATTACK_NAMES.items()
}

ELEMENTAL_BASIC_MULTI_ATTACK = {
    elem: Ability(
        name=name,
        element=elem,
        stamina_cost=1,
        target_scope=TargetScope.MULTI_ENEMIES,
        power=30,
        is_attack=True,
        targets_count=3,
        description=f"A thrusting attack infused with {elem.value}. Targets 3 enemies.",
    )
    for elem, name in BASIC_ATTACK_NAMES.items()
}
