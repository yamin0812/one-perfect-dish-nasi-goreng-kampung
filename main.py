#!/usr/bin/env python3
"""One Perfect Dish entry: writes the Nasi Goreng Kampung recipe to /output/entry.txt."""
import os

RECIPE = (
    "Ingredients: 2 cups cold cooked rice, 2 eggs, 3 shallots, 3 garlic cloves, "
    "2 red chillies, 2 tbsp sweet soy sauce, 1 tbsp soy sauce, salt, cooking oil, "
    "fried shallots and cucumber to serve. Steps: 1) Pound shallots, garlic and "
    "chillies into a paste. 2) Fry paste in hot oil 2 minutes. 3) Push aside, "
    "scramble eggs, mix in. 4) Add rice and sauces, stir-fry on high heat 5 minutes "
    "until smoky. 5) Serve hot with fried shallots and cucumber."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
