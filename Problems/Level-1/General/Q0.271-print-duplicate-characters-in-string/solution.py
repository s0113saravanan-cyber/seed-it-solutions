"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

s=input().lower()
seen=set()
result=[]
for ch in s:
  if ch!= ' ' and s.count(ch) > 1 and ch not in seen:
    result.append(ch)
    seen.add(ch)
print(*result)
