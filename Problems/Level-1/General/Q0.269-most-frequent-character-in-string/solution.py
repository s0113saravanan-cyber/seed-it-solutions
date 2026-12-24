"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

s=input()
freq={}
for ch in s:
  if ch !=' ':
    freq[ch]=freq.get(ch,0)+1
max_char=max(freq,key=freq.get)
print(max_char+":"+str(freq[max_char]))
