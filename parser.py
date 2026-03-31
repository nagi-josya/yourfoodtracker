import requests

# def extract_food_items(user_input):
#     prompt = f"""
#     Extract food items and quantities from this sentence.

#     Return ONLY JSON:
#     [
#       {{"food": "banana", "quantity": 2}},
#       {{"food": "egg", "quantity": 1}}
#     ]

#     Input: {user_input}
#     """

#     response = requests.post(
#         "http://localhost:11434/api/generate",
#         json={
#             "model": "llama3",
#             "prompt": prompt,
#             "stream": False
#         }
#     )

#     result = response.json()["response"]
#     return result.strip()

def extract_food_items(user_input):
    return """
    [
      {"food": "apple", "quantity": 1},
      {"food": "egg", "quantity": 2}
    ]
    """