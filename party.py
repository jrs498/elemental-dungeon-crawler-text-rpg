from player_class import Character


class Party:
    def __init__(self, active: list[Character], bench: list[Character]):
        if len(active) > 4:
            raise ValueError(f"Active party cannot exceed 4 characters (got {len(active)}).")
        if len(bench) > 2:
            raise ValueError(f"Bench cannot exceed 2 characters (got {len(bench)}).")
        self.active: list[Character] = active
        self.bench: list[Character] = bench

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
