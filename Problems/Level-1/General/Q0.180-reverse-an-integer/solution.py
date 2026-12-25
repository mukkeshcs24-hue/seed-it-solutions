"""
Problem: Q0.180 - Reverse an Integer
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

n=int(input())
while(n>0):
  r=n%10
  n=n//10
  print(r,end="")
