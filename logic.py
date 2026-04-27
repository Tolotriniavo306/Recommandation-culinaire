import json
import random
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'recipes.json')

def load_recipes():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_recommendation(recipes, epsilon=0.2):
    # Epsilon-greedy : 20% exploration, 80% exploitation
    if random.random() < epsilon:
        return random.choice(recipes)
    return max(recipes, key=lambda x: x['score'])