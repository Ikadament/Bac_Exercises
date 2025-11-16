# -*- coding: utf-8 -*-
"""
Created on Thu Mar  2 14:51:25 2023

@author: Adam
"""

def indices_maxi(tab):
    assert len(tab)!=0
    nmax=0
    liste=[]
    for i in tab:
        if i > nmax:
            nmax = i
    for i in range(len(tab)):   
        if tab[i] == nmax:
            liste.append(i)
            
    
    return nmax, liste

print(indices_maxi([1,5,6,9,1,2,3,7,9,8]))
            
        