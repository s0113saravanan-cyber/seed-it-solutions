"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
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

a,b,c=map(int,input().split())
print(a if a > b and a > c else b if b > c else c)
