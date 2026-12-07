# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 21:02:33 2026

@author: mehregano
"""
def reverse_count(start, end):
    list1=[]
    for item in range (start,end+1):
        list1.append(item)
        item=item+1
    return list1.reverse()

print(reverse_count(1, 20))



    

