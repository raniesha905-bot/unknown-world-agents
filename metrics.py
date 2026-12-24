def summarize_run(steps_used, max_steps, agents, discovered, total_objects):
    alive_count = sum(1 for a in agents if a.alive)
    return {
        "steps_used": steps_used,
        "max_steps": max_steps,
        "discovered": len(discovered),
        "total_objects": total_objects,
        "alive_agents": alive_count,
        "total_agents": len(agents),
    }
