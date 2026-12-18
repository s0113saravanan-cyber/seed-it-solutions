"""
Problem: Q0.48 - Simple Arithmetic Expression Evaluator
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,op,b=input().split()
a=int(a)
b=int(b)
if op == '+':
  print(a+b)
elif op=='-':
  print(a-b)
elif op=='*':
  print(a*b)
elif op =='/':
  print(a//b)
