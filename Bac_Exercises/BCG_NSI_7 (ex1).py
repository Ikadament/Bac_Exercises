# -*- coding: utf-8 -*-
"""
Created on Wed Mar  8 19:27:47 2023

@author: Adam
"""

def fusion(tab1, tab2):
    tab3 = tab1 + tab2
    tab3 = sorted(tab3)
    return tab3

print(fusion([3, 5], [2, 5]))

def fusion2(tab1, tab2):
    return sorted(tab1 + tab2)

print(fusion2([3, 5], [2, 5]))