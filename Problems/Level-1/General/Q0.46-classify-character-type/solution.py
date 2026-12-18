"""
Problem: Q0.46 - Classify Character Type
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

ch=input()
if ch.isdigit():
  print("NUMBER")
elif ch.isalpha():
  print("ALPHABET")
else:
  print("SPECIAL CHARACTER")
