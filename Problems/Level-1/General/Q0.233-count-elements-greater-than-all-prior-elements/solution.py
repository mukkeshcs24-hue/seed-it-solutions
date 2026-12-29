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
a=list(map(int,input().split()))
m=a[0]
c=1
for i in a:
  if i>m:
    c+=1
    m=i
print(c)
