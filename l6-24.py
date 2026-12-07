# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:24:28 2026

@author: mehregano
"""

def guess_number_conditional():
   key=13
   count=1
   num=int(input("enter number:"))
   while num!=key:
          if num>key:
           print("Too high")
           count=count+1
           num=int(input("enter number:")) 
           
          if num<key: 
           print("Too low")
           count=count+1
           num=int(input("enter number:")) 
           
   if num==key:
               print("correct")
               return count
                              
           
           
     
           


print(f"you try {guess_number_conditional()} times")   


###############################################################

def guess_number_break():
    key=13
    count=1
    num=int(input("enter number:"))
    while True:
        if num==key:
            print("correct")
            return count
            break
        if num>key:
         print("Too high")
         count=count+1
         num=int(input("enter number:")) 
         
        if num<key: 
         print("Too low")
         count=count+1
         num=int(input("enter number:")) 
        
print(f"you try {guess_number_break()} times")    
           
            
            
  
        