# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 11:37:30 2026

@author: mehregano
"""

def sum_until_zero_conditional():
    sum1=0
    num=int(input("enter number:"))
    while num!=0:
        sum1=num+sum1
        num=int(input("enter number:"))
    return sum1

print(sum_until_zero_conditional())

# =============================================================================
# =============================================================================
#
# =============================================================================
# =============================================================================

def sum_until_zero_break():
    num=int(input("enter number:"))
    sum1=0
    while True:
        if num==0:
            return sum1
            break
        sum1=num+sum1
        num=int(input("enter number:"))
        
        
        
print(sum_until_zero_break())        
        
    
        
        