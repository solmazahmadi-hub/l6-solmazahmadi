# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:02:57 2026

@author: mehregano
"""

def analyze_even_numbers(numbers):
    oddnum=[]
    count=0
    for num in numbers:
        if num%2==0:
            oddnum.append(num)
            count+=1
            
    return(oddnum,count)
   
print(analyze_even_numbers([12, 7, 25, 18, 3, 40, 11, 8]))



  
 
       
            