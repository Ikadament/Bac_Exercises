# -*- coding: utf-8 -*-
"""
Created on Sun Mar 26 15:07:35 2023

@author: Adam
"""

def nbr_occurences(chaine):
    dico={}
    for i in chaine:
        if i in dico:
            dico[i] += 1
        else :
            dico[i] = 1
    return dico

print(nbr_occurences('Hello world !'))