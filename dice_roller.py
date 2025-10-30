# ------------------------------------------------------------
# Dice Roller Simulation
# Description:
#   Simulates rolling a six-sided dice using Python's random module.
# Author: Abhishek Rana
# ------------------------------------------------------------

import random

def roll_dice():
    return random.randint(1, 6)

if __name__ == "__main__":
    roll = input("Press Enter to roll the dice 🎲 ")
    print(f"You rolled: {roll_dice()}")
