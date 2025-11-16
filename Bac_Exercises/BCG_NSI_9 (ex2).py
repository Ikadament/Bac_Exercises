# -*- coding: utf-8 -*-
"""
Created on Fri Mar 24 18:38:08 2023

@author: Adam
"""

def chercher(tab, n, i, j):
    if i < 0 or j > len(tab):
        return None
    elif i > j:
        return None
    m = (i + j) // 2
    if tab[m] < n:
        return chercher(tab, n, m, j)
    elif tab[m] > n:
        return chercher(tab, n, i, m)
    else:
        return m
    
print(chercher([1, 5, 6, 6, 9, 12], 6, 0, 5))