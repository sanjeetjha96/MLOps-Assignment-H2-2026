def decide_action(log: str, context: str):
    if "cpu" in log.lower():
        return {"action": "scale_service", "reason": "High CPU detected"}
    elif "memory" in log.lower():
        return {"action": "restart_service", "reason": "Memory spike detected"}
    else:
        return {"action": "investigate", "reason": "Unknown issue"}
