# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 21:33:34 2026

@author: mehregano
"""

def analyze_students(students):
    
    list1=[]
    mardod=[]
    marks=[]
    upper=[]
    sum1=0
    for student in students:
        name=f"name={student[0]},age={student[1]},mark={student[2]}"
        list1.append(name)
        if student[2]<10:
            mardod.append(student[0])
        sum1=student[2]+sum1
        marks.append(student[2])
    average=sum1/len(students)
    
    for student in students:
        if student[2]>average:
            upper.append(student[0])
    maxnum=marks[0]        
    for mark in marks:
        if mark>maxnum:
            maxnum=mark
        
            
           
    return(list1,mardod,maxnum,average,upper)
    
    

print(analyze_students([("Ali",22,18), ("Sara",20,15), ("Reza",23,9), ("Mina",21,20), ("Nima",19,12), ("Amir",24,7)]))
            
        
        
        