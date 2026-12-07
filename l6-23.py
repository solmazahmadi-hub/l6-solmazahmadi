# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:15:44 2026

@author: mehregano
"""

def login_with_limit():
    attemp=3
    password="admin123"
    while True:
        key=input("enter password:")
        if key==password:
            return True
            break
        attemp=attemp-1
        if attemp==0:
            return False
            break
        
print(login_with_limit())
        