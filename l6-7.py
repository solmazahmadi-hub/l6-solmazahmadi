# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 09:26:23 2026

@author: mehregano
"""

def square_numbers(numbers):
    newlist=[]
    for num in numbers:
        newlist.append(num**2)
    return newlist

print(square_numbers([2, 4, 6, 8, 10]))    