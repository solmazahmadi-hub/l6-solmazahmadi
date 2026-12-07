# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:22:27 2026

@author: mehregano
"""

students=[("Ali",18), ("Sara",12), ("Reza",9), ("Mina",20), ("Nima",14)]
def filter_students_by_grade(students, min_grade):
    list2=[]
    for item in students:
        if item[1]>=min_grade:
            list2.append(item[0])
    return list2

print(filter_students_by_grade(students, 10))        
            