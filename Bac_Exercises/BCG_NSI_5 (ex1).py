# -*- coding: utf-8 -*-
"""
Created on Sat Mar  4 14:41:37 2023

@author: Adam
"""
import random

def lancer(n):
    liste=[]
    for i in range(n):
        liste.append(random.randint(1, 6))
    return liste


def paire_6(tab):
    compteur = 0
    for i in range(len(tab)):
        if tab[i] == 6 :
            compteur += 1
    if compteur >= 2:
        return True
    else:
        return False
    
lancer1= lancer(10)
print(lancer1)
print(paire_6(lancer1))


