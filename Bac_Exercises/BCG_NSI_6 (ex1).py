# -*- coding: utf-8 -*-
"""
Created on Mon Mar  6 19:53:04 2023

@author: Adam
"""

def recherche(tab, n):
    index=[]
    if n not in tab :
        return len(tab)
    else :
        for i in range(len(tab)):
            if tab[i] == n:
                index.append(i)
        return max(index)
    
print(recherche([2, 4], 2))
                
            