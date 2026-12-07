# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 19:53:41 2026

@author: mehregano
"""

def multiplication_table(number):
    list1=[]
    for i in range(1,11):
        list1.append(f"{number}*{i}={number*i}")
    return list1  

print(multiplication_table(7))      
        
  
 
    
    
    
        

