# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:12:34 2026

@author: mehregano
"""

students=[("Ali", 22), ("Sara", 19), ("Reza", 25), ("Nima", 20), ("Mina", 23)]

def format_students(students):
    list2=[]
    for item in students:
        age=str(item[1])
        label=("Name:"+item[0]+','+"Age:"+age)
        list2.append(label)
    return list2

print(format_students(students))    
        