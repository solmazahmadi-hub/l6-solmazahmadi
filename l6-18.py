# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 09:58:23 2026

@author: mehregano
"""

def custom_range(start, stop, step):
    i=start
    list1=[]
    while i<=stop:
        list1.append(i)
        i=i+step
    return list1


print(custom_range(2, 15, 3))    
        