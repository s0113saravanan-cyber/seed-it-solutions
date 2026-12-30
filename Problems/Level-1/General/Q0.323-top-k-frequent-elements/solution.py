"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

n=int(input())
nums=list(map(int,input().split()))
k=int(input())
freq={}
for x in nums:
  freq[x]=freq.get(x,0)+1
result=sorted(freq,key=lambda x:-freq[x])
print(*result[:k])
