"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,b,c=map(int,input().split())
max_num=a if a>b else b
max_num=max_num if max_num>c else c
print(max_num)
