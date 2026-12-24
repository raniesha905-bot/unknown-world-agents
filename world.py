from config import BUILDINGS, WORLD_BOUNDS
def inside_bounds(pos):
    x, y, z = pos
    min_x, max_x, min_y, max_y, min_z, max_z = WORLD_BOUNDS
    return min_x <= x <= max_x and min_y <= y <= max_y and min_z <= z <= max_z
def collides_building(pos, margin=1.5):
    x, y, _ = pos
    return any(abs(x - bx) < (size + margin) and abs(y - by) < (size + margin) for bx, by, _, size in BUILDINGS)
def is_valid_pos(pos):
    return inside_bounds(pos) and not collides_building(pos)
