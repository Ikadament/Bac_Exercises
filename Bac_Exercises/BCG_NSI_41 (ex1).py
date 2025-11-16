# -*- coding: utf-8 -*-
"""
Created on Sun Mar 26 15:13:13 2023

@author: Adam
"""

def recherche(caractere,chaine):
    nb_occurence=0
    for i in chaine:
        if i == caractere:
            nb_occurence += 1
    return nb_occurence

print(recherche('a', "mississippi"))