# -*- coding: utf-8 -*-
"""
Created on Fri Mar 24 16:32:04 2023

@author: Adam
"""

def multiplication(n1,n2):
    res=0
    compteur1 = 0
    compteur2 = 0
    
    if n1 > 0 and n2 > 0:
        for i in range(n1):
            res += n2     
        return res
        
    if n1 < 0 and n2 < 0 :
        while n1 != 0:
            compteur1 += 1
            n1 += 1
        n1 = compteur1
        while n2 != 0:
            compteur2 += 1
            n2 += 1
        n2 = compteur2
        for i in range(n1):
            res += n2     
        return res
        
    if n1 < 0 and n2 > 0:
        while n1 != 0:
            compteur1 += 1
            n1 += 1
        n1 = compteur1
        for i in range(n1):
            res += n2     
        return res - res - res
    
    if n1 > 0 and n2 < 0:
        while n2 != 0:
            compteur2 += 1
            n2 += 1
        n2 = compteur2
        for i in range(n1):
            res += n2     
        return res - res - res

        


print(multiplication(-6, -2))