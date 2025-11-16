# -*- coding: utf-8 -*-
"""
Created on Wed Mar  1 20:01:50 2023

@author: Adam
"""

def verifie(tableau):
    assert tableau != []
    if tableau == sorted(tableau) :
        return True
    else :
        return False
    

print(verifie([1,3,1,6]))
    