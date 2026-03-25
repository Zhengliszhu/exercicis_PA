from typing import List
from moviment import Moviment


class CompteCorrent:
    _titular: str
    _saldo: float
    _moviments: List[Moviment]
    
    def __init__(self, titular:str="", saldo:float=0.0) -> None: # No es fiquen al diagrama?
        self._titular = titular
        self._saldo = saldo
        self._moviments = []
    
    def get_titular(self) -> str:
        return self._titular
    
    def get_saldo(self) -> float:
        return self._saldo

    def afegeix_moviment(self, moviment: Moviment) -> None:
        self._moviments.append(moviment)
        self._saldo += moviment.get_valor()

class CompteJove(CompteCorrent):
    _punts:int
    def __init__(self, titular:str="", saldo:float=0.0) -> None:
        super().__init__(titular, saldo)
        self._punts = 0
    def get_punts(self) -> int:
        return self._punts
    def afegeix_moviment(self, moviment: Moviment): #La capçalera ha de ser igual a la de la classe pare? Si volem afegir punts?
        super().afegeix_moviment(moviment)
        if moviment.get_valor() > 0:
            self._punts += int(moviment.get_valor()/100)

class CompteNomina(CompteCorrent):
    _bonificacio:float
    _despeses: float
    def __init__(self, titular:str="", saldo:float=0.0, despeses:float=0.0) -> None:
        super().__init__(titular, saldo)
        self._bonificacio = despeses*1.01
    def afegeix_moviment(self, moviment: Moviment):
        return super().afegeix_moviment(moviment)

