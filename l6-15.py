# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:40:19 2026

@author: mehregano
"""

users=[(1,"ali","active"),(2,"sara","inactive"),(3,"reza","active")]

def search_user(users, username):
    
    for item in users:
        if item[1]==username:
            return((item[0], item[2]))
            
print(search_user(users, "reza"))        