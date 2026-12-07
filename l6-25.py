# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 12:55:53 2026

@author: mehregano
"""

def user_management_menu():
    users=[]
    print("====UserManagment====")

    print("1-Add user"
    " 2-Show user"
    " 3-Search user"
    " 4-Exit") 
    print("**************************")
    while True:
        
        choice=input("enter your choice:")
        if choice=="1":
            name=input("please enter name:")
            users.append(name)
            print("====UserManagment====")

            print("1-Add user"
            " 2-Show user"
            " 3-Search user"
            " 4-Exit") 
            print("**************************")
        elif choice=="2":
             print(users)
             print("====UserManagment====")

             print("1-Add user"
             " 2-Show user"
             " 3-Search user"
             " 4-Exit") 
             print("**************************")
        elif  choice=="3":
            sname=input("please enter name:")
            count=users.count(sname)
            if count>=1:
                print("user find")
            else:
                print("user dosent exist")
        elif choice=="4":
            break
        else:
            print("invalid choice")
            
    return users


print(user_management_menu())

      
             
             
            
    