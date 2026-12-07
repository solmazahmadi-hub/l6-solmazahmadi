# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 19:47:23 2026

@author: mehregano
"""

def sum_range(start,end):
    total=start
    for item in range(start,end):
        total=total+item+1
    return total    
        
    
    
final_total=sum_range(1,100)
print(final_total)    
        