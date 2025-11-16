# -*- coding: utf-8 -*-
"""
Created on Mon Mar 13 21:51:01 2023

@author: Adam
"""

def max_dico(dico):
    maxi = 0
    nom = ''
    for keys, values in dico.items() :
        if values > maxi :
            maxi = values
            nom = keys
    return nom, maxi

TipTop = {'Alan': 222, 'Ada': 201, 'Eve': 220, 'Tim': 50}
print(max_dico(TipTop))
            
            