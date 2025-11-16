# -*- coding: utf-8 -*-
"""
Created on Sat Mar 25 18:31:03 2023

@author: Adam
"""
animaux = [{'nom':'Medor', 'espece':'chien', 'age':5, 'enclos':2},
{'nom':'Titine', 'espece':'chat', 'age':2, 'enclos':5},
{'nom':'Tom', 'espece':'chat', 'age':7, 'enclos':4},
{'nom':'Belle', 'espece':'chien', 'age':6, 'enclos':3},
{'nom':'Mirza', 'espece':'chat', 'age':6, 'enclos':5}]

def selection_enclos(table_animaux, num_enclos):
    select=[]
    for i in range(len(table_animaux)):
        if table_animaux[i]['enclos'] == num_enclos:
            select.append(table_animaux[i])
    return select


print(selection_enclos(animaux, 5))