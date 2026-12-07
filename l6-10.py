# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 20:35:05 2026

@author: mehregano
"""

def skip_multiples_of_three(start,end):
    list1=[]
    for num in range(start,end+1):
        if num%3!=0:
            list1.append(num)
    return list1        

print(skip_multiples_of_three(1,30))

    


    