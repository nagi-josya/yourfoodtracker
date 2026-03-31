import json
from food import Food

def calculate_from_ai(ai_output, food_db):
    import json
    import re

    def extract_json(text):
        match = re.search(r"\[.*\]", text, re.DOTALL)
        return match.group(0) if match else None

    total = 0
    breakdown = []

    try:
        json_text = extract_json(ai_output)
        if not json_text:
            return [], 0

        items = json.loads(json_text)

        for item in items:
            food_name = item["food"].rstrip("s")
            quantity = item["quantity"]

            if food_name in food_db:
                food_obj = food_db[food_name]
                calories = food_obj.calculate_calories(quantity)

                breakdown.append({
                    "food": food_name,
                    "quantity": quantity,
                    "calories": calories
                })

                total += calories
            else:
                breakdown.append({
                    "food": food_name,
                    "quantity": quantity,
                    "calories": 0,
                    "error": "Not found"
                })

    except Exception as e:
        print("Error:", e)

    return breakdown, total


from parser import extract_food_items

def main():
    food_db = load_food_data()

    user_input = input("Enter your food: ")

    ai_output = extract_food_items(user_input)
    print("\nAI Parsed:", ai_output)

    breakdown, total = calculate_from_ai(ai_output, food_db)

    print(f"\n🔥 Total Calories: {total:.2f}")


if __name__ == "__main__":
    main()