"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

n=int(input())
arr=list(map(int,input().split()))
count=0
max_val=float('-inf')
for x in arr:
  if x > max_val:
    count+=1
    max_val=x
print(count)
