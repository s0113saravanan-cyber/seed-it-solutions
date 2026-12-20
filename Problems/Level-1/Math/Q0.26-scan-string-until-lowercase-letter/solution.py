"""
Problem: Q0.26 - Scan String Until Lowercase Letter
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
    if 'a' <= ch <= 'z':
        break
    res += ch
print(res)
