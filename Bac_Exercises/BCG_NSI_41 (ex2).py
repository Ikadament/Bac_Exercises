# -*- coding: utf-8 -*-
"""
Created on Sun Mar 26 19:22:09 2023

@author: Adam
"""

valeurs = [100,50,20,10,5,2,1]

def rendu_glouton(a_rendre, rang):
    if a_rendre == 0:
        return []
    v = valeurs[rang]
    if v <= a_rendre :
        return [v] + rendu_glouton(a_rendre - v, rang)
    else :
        return rendu_glouton(a_rendre, rang+1)

print(rendu_glouton(291, 0))