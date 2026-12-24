import random
from agents import Agent
from config import MAX_STEPS
from metrics import summarize_run
from oracle_client import OracleClient
from world import is_valid_pos


def spawn_agents(count=4):
    agents = []
    for i in range(count):
        while True:
            pos = [
                random.uniform(-35.0, 35.0),
                random.uniform(-35.0, 35.0),
                random.uniform(1.0, 15.0),
            ]
            if is_valid_pos(pos):
                agents.append(Agent(i, pos))
                break
    return agents


def run_simulation(steps=MAX_STEPS):
    agents = spawn_agents(4)
    oracle = OracleClient()
    hidden_objects = [
        [12.0, 14.0, 2.0],
        [-25.0, -18.0, 4.0],
        [30.0, -22.0, 1.0],
    ]
    total_objects = len(hidden_objects)
    discovered = []
    steps_used = 0

    for step in range(steps):
        steps_used = step + 1
        positions = [a.pos for a in agents]
        for agent in agents:
            if not agent.alive:
                continue
            peers = [p for idx, p in enumerate(positions) if idx != agent.id]
            agent.step(discovered, peers)
            oracle.send_observation(agent.id, agent.pos, len(discovered))

            for obj in list(hidden_objects):
                dist = sum((a - b) ** 2 for a, b in zip(agent.pos, obj)) ** 0.5
                if dist < 4.0:
                    discovered.append(obj)
                    hidden_objects.remove(obj)
                    agent.discovered.append(obj)

        if not hidden_objects:
            break

    summary = summarize_run(steps_used, steps, agents, discovered, total_objects)
    print(
        f"Finished | Steps: {summary['steps_used']}/{summary['max_steps']} | "
        f"Discovered: {summary['discovered']}/{summary['total_objects']} | "
        f"Alive Agents: {summary['alive_agents']}/{summary['total_agents']}"
    )
    return summary


if __name__ == "__main__":
    run_simulation()