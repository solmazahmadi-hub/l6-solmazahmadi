# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:13:42 2026

@author: mehregano
"""

def calculate_scores(scores):
    total=0
    for num in scores:
        total=num+total
    average=total/len(scores)   
    return(total,average)  

print(calculate_scores([15, 18, 12, 20, 16, 14, 19]))

