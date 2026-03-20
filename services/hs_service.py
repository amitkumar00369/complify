import json
# paths= "datasets\hs_codes.json"
def get_category(product):
    with open("datasets/hs_codes.json") as f:
        data = json.load(f)

    for item in data:
        if item["product"].lower() == product.lower():
            return item["category"]

    return None