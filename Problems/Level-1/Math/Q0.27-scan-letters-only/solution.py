"""
Problem: Q0.27 - Scan Letters Only
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-20
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

s=input()
res= ""
for ch in s:
    if not ch.isalpha():
        break
    res += ch
print(res)
