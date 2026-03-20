import json

def check_saber(category, market):
    with open("datasets/saber_rules.json") as f:
        data = json.load(f)

    for rule in data:
        if rule["category"] == category and rule["market"] == market:
            return True

    return False