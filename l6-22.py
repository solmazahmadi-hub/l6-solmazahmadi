# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:02:25 2026

@author: mehregano
"""

def login_conditional():
    password="python123"
    key=input("please enter password:")
    while key!=password:
        key=input("please enter password:")
    return True

if (login_conditional()==True):
    print("login successful")


###########################################################


def login_break():
    password="python123"
    
    while True:
        key=input("please enter password:")
        if key==password:
            return True
            break
            

if  login_break()==True:
    print("login successful")
        
    
    