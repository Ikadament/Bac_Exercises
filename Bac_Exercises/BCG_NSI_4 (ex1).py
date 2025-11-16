# -*- coding: utf-8 -*-
"""
Created on Fri Mar  3 11:41:36 2023

@author: Adam
"""

def a_doublon(liste):
    for i in range(len(liste) - 1):
        if liste[i] == liste[i+1]:
            return True
    return False

print(a_doublon([1,2,4,6,6]))