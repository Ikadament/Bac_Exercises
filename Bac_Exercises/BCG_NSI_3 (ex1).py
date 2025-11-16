# -*- coding: utf-8 -*-
"""
Created on Thu Mar  2 19:54:22 2023

@author: Adam
"""

def moyenne(liste):
    x = 0
    moyenne_finale = 0
    somme_coeff = 0
    
    for valeur, coeff in liste:
        somme_coeff += coeff
        x = valeur * coeff
        moyenne_finale += x
    moyenne_finale = moyenne_finale/somme_coeff
    
    if somme_coeff == 0:
        return None 
    else:
        return moyenne_finale
    
print(moyenne([(8, 2), (12, 0), (13.5, 1), (5, 0.5)]))
    
        
