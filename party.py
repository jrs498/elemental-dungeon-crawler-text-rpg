from player_class import Character
from abilities import Ability

class Party:
    def __init__(
        self,
        active: list[Character],
        bench: list[Character],
        max_stamina: int = 5.
    ):
        if len(active) > 4:
            raise ValueError(f"Active party cannot exceed 4 characters (got {len(active)}).")
        if len(bench) > 2:
            raise ValueError(f"Bench cannot exceed 2 characters (got {len(bench)}).")
        self.active: list[Character] = active
        self.bench: list[Character] = bench

        #Stamina
        self.max_stamina: int = max_stamina
        self.current_stamina: int = max_stamina

    def stamina_check(self, ability: Ability) -> bool:
        return self.current_stamina >= ability.stamina_cost

    def use_ability(self, amount: int) -> None:
        if self.current_stamina < amount:
            raise ValueError(
                "Not enough stamina to use this ability"
            )
        self.current_stamina -= amount

    def regain_stamina(self, amount: int = 1) -> None:
        self.current_stamina = min(self.max_stamina, self.current_stamina + amount)

    #Party member swapping is only allowed during "camp" game rounds
    def swap_at_camp(self, active_index: int, bench_index: int) -> None:
        if not (0 <= active_index < len(self.active)):
            raise IndexError(f"Active index {active_index} out of range.")
        if not (0 <= bench_index < len(self.bench)):
            raise IndexError(f"Bench index {bench_index} out of range.")

        self.active[active_index], self.bench[bench_index] = (
            self.bench[bench_index],
            self.active[active_index],
        )

    @property
    def alive_active(self) -> list[Character]:
        return [char for char in self.active if char.is_alive]

    @property
    def is_wiped(self) -> bool:
        return len(self.alive_active) == 0

    @property
    def all_members(self) -> list[Character]:
        return self.active + self.bench
