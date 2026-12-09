# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Gisel Davenport
# Date: 10/1/26
# File: A5_Davenport_Gisel.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================

import random

def create_hero(name, role = "Warrior"):
    return f"{name} the {role} has entered the realm!"

def roll_damage(weapon, bonus = 0):
    base = random.randint(1,10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

def level_up(current_level, xp_earned = 50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level
    
playing = True

while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter your name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")

        if use_default.upper() == "Y":
            print(create_hero(name))
        else:
            role = input("Enter a role: ")
            print(create_hero(name, role))

    elif choice == "2":
        weapon = input("Choose a weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")

        if use_default.upper() == "Y":
            # roll_damamge returns two values at once, so I spilt them into total and message
            total, message = roll_damage(weapon)
            print(message)
        else:
            bonus = int(input("Enter a bonus: "))
            total, message = roll_damage(weapon, bonus)
            print(message)


    elif choice == "3":
        current_level = int(input("Enter your current level: "))
        use_default = input("Use default XP (50)? (Y/N): ")

        if use_default.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter an amount of XP: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print(f"Congrats, you leveled up to level {new_level}!")
        else:
            print(f"Not enough XP to level up, you're still on level {current_level}")
        
    elif choice.upper() =="Q":
        print("So long, adventurer!")
        playing = False