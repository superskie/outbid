"""Single-GPU interruptible market.

Vast rules this models (docs.vast.ai, rental types FAQ):
- Among interruptible instances on a machine, the highest bid runs.
- An outbid instance is stopped (processes killed) but keeps its disk.
- A paused instance resumes automatically when it regains priority.

MockMarket simulates those rules on a virtual clock so whole games can be
played in seconds for testing. VastMarket (vast_market.py) implements the same
interface against the real Vast API.
"""

from dataclasses import dataclass, field


@dataclass
class Seat:
    name: str
    bid: float = 0.0          # $/hour, 0 means "not bidding"
    running: bool = False
    starting_until: float = 0.0  # virtual time when boot/resume finishes
    run_seconds: float = 0.0  # seconds of useful GPU time won
    spent: float = 0.0        # dollars billed
    steps: int = 0


class MockMarket:
    """Highest bid >= floor runs. Switching costs `swap_s` seconds of boot."""

    def __init__(self, names, floor=0.05, swap_s=45.0, steps_per_s=20.0,
                 outside_bidder=None):
        self.seats = {n: Seat(n) for n in names}
        self.floor = floor
        self.swap_s = swap_s
        self.steps_per_s = steps_per_s
        self.outside_bidder = outside_bidder  # callable(t) -> bid or None
        self.now = 0.0
        self.holder = None  # seat name, "OUTSIDE" or None

    def set_bid(self, name, bid):
        self.seats[name].bid = max(0.0, float(bid))

    def _winner(self):
        best, best_bid = None, self.floor - 1e-12
        outside = self.outside_bidder(self.now) if self.outside_bidder else None
        if outside is not None and outside >= self.floor:
            best, best_bid = "OUTSIDE", outside
        for s in self.seats.values():
            # Ties keep the current holder (no thrash), then name order.
            if s.bid > best_bid or (s.bid == best_bid and s.bid > 0 and self.holder == s.name):
                best, best_bid = s.name, s.bid
        return best

    def advance(self, dt):
        """Advance the virtual clock by dt seconds, billing the holder."""
        w = self._winner()
        if w != self.holder:
            if self.holder in self.seats:
                self.seats[self.holder].running = False
            self.holder = w
            if w in self.seats:
                self.seats[w].running = True
                self.seats[w].starting_until = self.now + self.swap_s
        if self.holder in self.seats:
            s = self.seats[self.holder]
            # Billing: pay your own bid for every second you hold the GPU,
            # including boot time (assumption to verify in the kill test).
            s.spent += s.bid * dt / 3600.0
            useful = max(0.0, self.now + dt - max(self.now, s.starting_until))
            s.run_seconds += useful
            s.steps = int(s.run_seconds * self.steps_per_s)
        self.now += dt
        return self.holder

    def snapshot(self):
        return {
            "t": round(self.now, 1),
            "holder": self.holder,
            "seats": {n: {"bid": s.bid, "running": s.running,
                          "booting": s.running and self.now < s.starting_until,
                          "run_s": round(s.run_seconds, 1),
                          "spent": round(s.spent, 6), "steps": s.steps}
                      for n, s in self.seats.items()},
        }


def val_loss(steps):
    """Stand-in learning curve for mock games (char-level LM on Shakespeare-ish
    data drops from ~4.2 towards ~1.5). Real games read the trainer's eval."""
    return round(1.5 + 2.7 * (1 + steps / 150.0) ** -0.6, 4)
