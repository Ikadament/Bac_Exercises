# -*- coding: utf-8 -*-
"""
Created on Sun Mar 26 21:37:00 2023

@author: Adam
"""

def tri_selection(tab):
    for i in range(len(tab)):
        mini = i
        for j in range(i+1, len(tab)):
            if tab[mini] > tab[j]:
                mini = j
        tmp = tab[i]
        tab[i] = tab[mini]
        tab[mini] = tmp
    return tab

print(tri_selection([1, 52, 6, -9, 12]))
                
                