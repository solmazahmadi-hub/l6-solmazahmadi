# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 10:16:56 2026

@author: mehregano
"""

def get_valid_number():
    while True:
        num=int(input("enter num:"))
        if num in range(1,101):
            return num
            break
    
print( get_valid_number())
    
    
          
        
        