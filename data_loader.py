import json
from food import Food

def load_food_data():
    with open("data/calories.json", "r") as file:
        raw_data = json.load(file)

    food_objects = {}

    for name, data in raw_data.items():
        food_objects[name] = Food(
            name=name,
            calories=data["calories"],
            food_type=data["type"]
        )

    return food_objects