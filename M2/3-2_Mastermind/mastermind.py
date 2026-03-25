from typing import List
import random


class Codi:
    
    def __init__(self, codi: str, n_valors: int):
        self.n_valors = n_valors
        self.codi = codi
        self.codi_list = list(codi)
    def genera(self,colors_disponibles):
        for i in range(self.n_valors):
            self.codi[i] = random.choices(colors_disponibles.keys())
        return self.codi
    def get_valor(self, posicio):
        return self.codi_list[posicio]
    def index_valor(self,valor):
        ll = []
        for i in range(len(self.codi_list)):
            if self.codi_list[i] == valor:
                ll.append(i)
        return ll
    
class Intent:
    def __init__(self, valors = int):
        self.valors = valors
        self.combinacio=[]
        self.combinacio_res=[]
    def llegeix(self, colors_disponibles):
        codi = list(input("Introdueix un codi: "))
        codi=codi.split()
        
        if self.valors==len(codi):
            for i in codi:
                if i not in colors_disponibles:
                    return False
                else:
                    continue
        else:
            return False
        self.combinacio == codi
    def comprova(self,codi_secret):
        for i in self.codi:
            if self.combinacio[i] == codi_secret[i]:
                self.combinacio_res.append(1)
            elif self.codi[i] in self.codi_secret:
                self.combinacio_res.append(0)
        return self.combinacio_res
    def get_combinacio(self):
        return self.combinacio
    def get_resultat(self):
        return self.combinacio_res
    def get_correcte(self):
        if self.combinacio_res==self.combinacio:
            return True
        else:
            return False

def mastermind(n_valors, max_intents, codi_secret, colors_disponibles):
