# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:27:38 2026

@author: mehregano
"""

products=[("Laptop",50000,2), ("Mouse",800,3), ("Keyboard",1500,2), ("Monitor",12000,1)]

def calculate_cart(products):
    total=0
    list1=[]
    for item in products:
        price=item[1]*item[2]
        list1.append((item[0],price))
        total=price+total
    return (list1,total)
   

print( calculate_cart(products))
    

    
    
       