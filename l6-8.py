# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 09:33:37 2026

@author: mehregano
"""

def collect_numbers(count):
    
    list1=[]
    for i in range(1,count+1):
        num=abs(int(input("enter number:")))
        list1.append(num)
    return list1


print(collect_numbers(5))   
        