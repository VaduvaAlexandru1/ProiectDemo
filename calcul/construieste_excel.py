# -*- coding: utf-8 -*-
"""
Construiește workbook-ul Excel al proiectului de Demografie (Vâlcea 2014 vs. 2024).

IMPORTANT: acest script NU calculează indicatori în Python. Doar transcrie datele brute din CSV-urile
din data/ în foi Excel și scrie formule Excel pentru toate valorile derivate. Rezultatele sunt
calculate de Excel (vezi calcul/recalculeaza_excel.ps1).

Rulare:
    python calcul/construieste_excel.py
    powershell -ExecutionPolicy Bypass -File calcul/recalculeaza_excel.ps1
"""
import os
import sys

from openpyxl import Workbook

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from excel.foi_baza import build_raw_sheets, build_populatie, build_nasteri, build_decese
from excel.foi_indicatori import build_natalitate, build_mortalitate, build_structura
from excel.foi_varsta import build_varsta, build_verificari, build_rezultate, build_proiect

OUT = os.path.join(SCRIPT_DIR, "ProiectDemografie_Valcea_2014_2024.xlsx")


def main():
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.title = "Proiect Demografie – Vâlcea 2014 vs. 2024"
    wb.properties.creator = "Vaduva Alexandru, Tudor Sebastian"
    wb.properties.description = "Date INS TEMPO-online și indicatori calculați prin formule Excel."

    ref = {}
    build_proiect(wb)
    build_raw_sheets(wb)
    build_populatie(wb)
    build_nasteri(wb)
    build_decese(wb)
    build_natalitate(wb, ref)
    build_mortalitate(wb, ref)
    build_structura(wb, ref)
    build_varsta(wb, ref)
    build_verificari(wb, ref)
    build_rezultate(wb, ref)

    # culori tab-uri: date brute / calcul / sinteză
    raw_names = {"POP106A", "POP201I", "POP201H", "POP206K", "POP109A", "POP113A", "POP203B"}
    for ws in wb.worksheets:
        if ws.title == "Proiect":
            ws.sheet_properties.tabColor = "1F3864"
        elif ws.title in raw_names:
            ws.sheet_properties.tabColor = "808080"
        elif ws.title in ("Rezultate", "Verificari"):
            ws.sheet_properties.tabColor = "2E75B6"
        else:
            ws.sheet_properties.tabColor = "70AD47"
    wb.active = 0
    wb.save(OUT)
    print("Workbook scris:", OUT)


if __name__ == "__main__":
    main()
