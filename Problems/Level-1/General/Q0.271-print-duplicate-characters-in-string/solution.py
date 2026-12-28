"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s=input().lower()
a=" "
for i in s:
  if i!=" " and s.count(i)>1 and i not in a: 
      print(i,end=" ")
      a=a+i
