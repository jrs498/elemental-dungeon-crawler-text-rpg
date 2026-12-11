import random


class CritPity:
    def __init__(self, base_rate: float, missed_crit_step: float = 0.05):
        self.base_rate = base_rate
        self.current_rate = base_rate
        self.missed_crit_step = missed_crit_step

    def roll(self) -> bool:
        hit_crit = random.random() < self.current_rate

        if hit_crit:
            self.current_rate = self.base_rate
        else:
            self.current_rate = min(1.0, self.current_rate + self.missed_crit_step)

        return hit_crit
