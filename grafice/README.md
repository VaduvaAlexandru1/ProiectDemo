# Grafice finale – Vâlcea 2014 vs. 2024

Graficele sunt generate din valorile workbook-ului `calcul/ProiectDemografie_Valcea_2014_2024.xlsx`
(foile `Natalitate` și `Mortalitate`) cu scriptul `calcul/construieste_grafice.py`.

| Fișier | Conținut |
|---|---|
| `grafic_mortalitate_2014_2024.png` / `.svg` | curbele de mortalitate pe grupe de vârstă (ambele sexe), 2014 și 2024, în același grafic |
| `grafic_fertilitate_2014_2024.png` / `.svg` | curba de fertilitate feminină pe grupe cincinale (15–49 ani), 2014 și 2024, grafic separat |

Fiecare grafic conține titlu, unități pe axe (grupe de vârstă; ‰), legendă, sursa datelor și
precizările metodologice (formulă, populație de referință, data accesării).

## Regenerare

```powershell
# dacă s-a modificat workbook-ul, recalculează-l mai întâi în Excel
powershell -ExecutionPolicy Bypass -File calcul/recalculeaza_excel.ps1
python calcul/construieste_grafice.py
```
