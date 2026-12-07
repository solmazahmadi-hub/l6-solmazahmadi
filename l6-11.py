# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 20:46:02 2026

@author: mehregano
"""

def sum_until_zero(max_count):
    sum1=0
    
    for i in range(1,max_count+1):
        num=abs(int(input("enter num:")))
        if num!=0:
            sum1=sum1+num
        else:
            break
    return sum1 

print(sum_until_zero(3) )   

      
        