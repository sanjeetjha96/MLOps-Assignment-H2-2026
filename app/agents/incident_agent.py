from app.agents.decision_agent import decide_action
from app.rag.retriever import retrieve_similar_incidents

def analyze_incident(log: str):
    context = retrieve_similar_incidents(log)
    decision = decide_action(log, context)
    return {
        "log": log,
        "context": context,
        "decision": decision
    }
