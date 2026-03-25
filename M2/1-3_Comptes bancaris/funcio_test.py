# -*- coding: utf-8 -*-
from compte import CompteCorrent, CompteJove, CompteNomina
from moviment import Moviment, Rebut


def test_compte(nom_fitxer: str):
    handle = open(nom_fitxer, 'r')
    for linia in handle:
        if linia[0]=="C":
            titular = linia[1:]
            compte = CompteCorrent(titular)
        elif linia[0]=="J":
            titular = linia[1:]
            compte = CompteJove(titular)
        elif linia[0]=="N":
            titular = linia[1:]
            compte = CompteNomina(titular)
        for linia in range(1, len(handle)):
            dades = linia.split()
            descripcio = dades[1]
            valor = float(dades[2])
            data = dades[3]
            mov = dades[0]
            moviment = Moviment(descripcio, valor, data)
            if mov == "R" and len(dades) > 4:
                entitat = dades[4]
                mov = Rebut(descripcio, valor, data, entitat)
            compte.afegeix_moviment(moviment, valor)