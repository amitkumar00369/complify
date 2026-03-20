import json

def get_standards(category):
    with open("datasets/standards.json") as f:
        data = json.load(f)

    return [s["standard"] for s in data if s["category"] == category]