class Food:
    def __init__(self, name, calories, food_type):
        self.name = name
        self.calories = calories
        self.food_type = food_type  # "unit" or "weight"

    def calculate_calories(self, quantity):
        if self.food_type == "unit":
            return quantity * self.calories

        elif self.food_type == "weight":
            return (quantity / 100) * self.calories

        return 0