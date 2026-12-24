from config import ORACLE_API_KEY, ORACLE_API_URL


class OracleClient:
    def __init__(self, api_url=ORACLE_API_URL, api_key=ORACLE_API_KEY):
        self.api_url = api_url
        self.api_key = api_key
        self.enabled = bool(api_url and api_key)

    def send_observation(self, agent_id, pos, discovered_count):
        if not self.enabled:
            return {"status": "offline_fallback", "agent_id": agent_id}
        return {"status": "queued", "agent_id": agent_id, "pos": pos, "discovered": discovered_count}
