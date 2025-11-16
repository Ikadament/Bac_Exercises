# -*- coding: utf-8 -*-
"""
Created on Sat Mar 25 14:59:19 2023

@author: Adam
"""

def maxliste(tab):
    maxi=0
    for i in range(len(tab)):
        if tab[i] > maxi:
            maxi = tab[i]
    return maxi

print(maxliste([-27, 24, -3, 15]))