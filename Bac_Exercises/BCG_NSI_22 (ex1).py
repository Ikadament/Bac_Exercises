# -*- coding: utf-8 -*-
"""
Created on Sat Mar 25 15:39:40 2023

@author: Adam
"""

def liste_puissances(a,n):
    liste=[]
    liste.append(a)
    nb = a 
    for i in range(n-1):
        a = nb * a
        liste.append(a)
    return liste

def liste_puissances_borne(a, borne):
    liste_bornes=[]
    nb = a
    while a < borne :
        liste_bornes.append(a)
        a = nb * a
    return liste_bornes


print(liste_puissances_borne(2, 16))