"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

s=input()
s=s.replace(" ","")
ch=max(s,key=s.count)
print(ch,":",s.count(ch),sep="")
