import random
from world import is_valid_pos

class Agent:
    def __init__(self, agent_id, pos):
        self.id = agent_id
        self.pos = list(pos)
        self.discovered = []
        self.alive = True

    def step(self, known_objects, peer_positions):
        if not self.alive:
            return
        target = known_objects[0] if known_objects else None
        candidates = []
        for _ in range(12):
            if target is not None:
                dx, dy, dz = target[0] - self.pos[0], target[1] - self.pos[1], target[2] - self.pos[2]
                dist = max((dx * dx + dy * dy + dz * dz) ** 0.5, 1e-6)
                nx = self.pos[0] + (dx / dist) * 2.0 + random.uniform(-1.0, 1.0)
                ny = self.pos[1] + (dy / dist) * 2.0 + random.uniform(-1.0, 1.0)
                nz = self.pos[2] + (dz / dist) * 2.0
            else:
                nx = self.pos[0] + random.uniform(-3.0, 3.0)
                ny = self.pos[1] + random.uniform(-3.0, 3.0)
                nz = self.pos[2] + random.uniform(-1.0, 1.0)
            cand = [nx, ny, nz]
            if is_valid_pos(cand) and not any(((nx - px) ** 2 + (ny - py) ** 2) ** 0.5 < 2.0 for px, py, _ in peer_positions):
                candidates.append(cand)
        if candidates:
            self.pos = candidates[0]
