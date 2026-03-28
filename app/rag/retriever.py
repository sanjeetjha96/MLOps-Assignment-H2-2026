import json

def retrieve_similar_incidents(query: str):
    try:
        with open("data/incidents.json") as f:
            incidents = json.load(f)

        results = []
        for incident in incidents:
            if any(word in incident["log"].lower() for word in query.lower().split()):
                results.append(incident)

        return results[:2]
    except:
        return []
