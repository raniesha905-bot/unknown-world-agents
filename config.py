import os
ORACLE_API_URL = os.getenv("ORACLE_API_URL", "")
ORACLE_API_KEY = os.getenv("ORACLE_API_KEY", "")
MAX_STEPS = 300
WORLD_BOUNDS = (-50.0, 50.0, -50.0, 50.0, 0.0, 30.0)
BUILDINGS = [(0.0, 0.0, 0.0, 6.0), (18.0, -10.0, 0.0, 5.0), (-20.0, 14.0, 0.0, 5.0)]
