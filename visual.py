import random
import tkinter as tk
from agents import Agent
from config import BUILDINGS, MAX_STEPS, WORLD_BOUNDS
from world import is_valid_pos

WIDTH, HEIGHT = 600, 600
MIN_X, MAX_X, MIN_Y, MAX_Y, _, _ = WORLD_BOUNDS

def to_screen(x, y):
    sx = (x - MIN_X) / (MAX_X - MIN_X) * WIDTH
    sy = HEIGHT - (y - MIN_Y) / (MAX_Y - MIN_Y) * HEIGHT
    return sx, sy

def spawn_agents(count=4):
    agents = []
    for i in range(count):
        while True:
            pos = [random.uniform(-35.0, 35.0), random.uniform(-35.0, 35.0), 5.0]
            if is_valid_pos(pos):
                agents.append(Agent(i, pos))
                break
    return agents

agents = spawn_agents(4)
hidden_objects = [[12.0, 14.0, 2.0], [-25.0, -18.0, 4.0], [30.0, -22.0, 1.0]]
discovered = []
step_count = 0

root = tk.Tk()
root.title("The Unknown World - Multi-Agent Simulation")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()
status = tk.Label(root, text="Step: 0", font=("Arial", 12))
status.pack()

def draw_world():
    canvas.delete("all")
    for bx, by, _, size in BUILDINGS:
        x1, y1 = to_screen(bx - size, by + size)
        x2, y2 = to_screen(bx + size, by - size)
        canvas.create_rectangle(x1, y1, x2, y2, fill="gray", outline="black")
    for obj in hidden_objects:
        ox, oy = to_screen(obj[0], obj[1])
        canvas.create_oval(ox-5, oy-5, ox+5, oy+5, fill="orange")
    for a in agents:
        ax, ay = to_screen(a.pos[0], a.pos[1])
        canvas.create_oval(ax-7, ay-7, ax+7, ay+7, fill="blue")
        canvas.create_text(ax, ay-12, text=f"A{a.id}", font=("Arial", 8))

def move_agents():
    global step_count
    if step_count >= MAX_STEPS or not hidden_objects:
        status.config(text=f"Finished | Steps: {step_count}/{MAX_STEPS} | Discovered: {len(discovered)}")
        return
    step_count += 1
    positions = [a.pos for a in agents]
    for agent in agents:
        peers = [p for idx, p in enumerate(positions) if idx != agent.id]
        agent.step(discovered, peers)
        for obj in list(hidden_objects):
            dist = sum((a - b) ** 2 for a, b in zip(agent.pos, obj)) ** 0.5
            if dist < 12.0:
                discovered.append(obj)
                hidden_objects.remove(obj)
                agent.discovered.append(obj)
    draw_world()
    status.config(text=f"Step: {step_count}/{MAX_STEPS} | Discovered: {len(discovered)}")
    root.after(100, move_agents)

draw_world()
root.after(500, move_agents)
root.mainloop()
