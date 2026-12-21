# Calcul indicatori – Excel

Fișierul de calcul al proiectului este workbook-ul **`ProiectDemografie_Valcea_2014_2024.xlsx`**. Toate valorile derivate (indicatorii a–l, vârsta medie/mediană, verificările) sunt **formule Excel**, nu valori calculate prin funcții Python.

## Structura workbook-ului

| Foaie | Conținut |
|---|---|
| `Proiect` | copertă: echipă, surse, harta foilor, mod de recalculare |
| `POP106A`, `POP201I`, `POP201H`, `POP206K`, `POP109A`, `POP113A`, `POP203B` | datele brute transcrise din CSV-urile din `data/` (cu coloane ajutătoare pentru filtrare) |
| `Populatie` | agregări POP106A prin `SUMIFS`: vârste singulare, totaluri pe sexe/medii, grupe cincinale |
| `Nasteri` | agregări POP201I / POP201H: născuți-vii pe vârsta mamei, sex și mediu |
| `Decese` | decese + populație pe grupe cincinale și sexe (modelul seminarului 3, foaia `mrtltt`) |
| `Natalitate` | indicatorii **a), b), c)** și rubrica **d)** marcată „de completat” + grafic curba de fertilitate |
| `Mortalitate` | indicatorii **e), f), g)** + grafic curba de mortalitate |
| `Structura` | indicatorii **h), i), j), k), l)** |
| `Varsta` | vârsta medie și vârsta mediană (total, masculin, feminin), cu blocuri de calcul transparente |
| `Verificari` | verificări încrucișate: POP201I vs. POP201H, POP109A, POP203B, POP113A |
| `Rezultate` | sinteza tuturor indicatorilor a)–l) și a vârstelor medie/mediană (legături către foile de calcul) |

## Formule de referință

Notații: `N` = născuți-vii, `P` = populație totală, `D` = decese, `F(g)` = populație feminină în grupa de vârstă g, `P_x` = populație la vârsta x.

| Indicator | Formulă |
|---|---|
| Rata generală de natalitate | `N / P × 1000` |
| Rata specifică de natalitate pe grupa g | `N_g / P_g(total) × 1000` |
| Contribuția grupei g la RGN | `N_g / P(total) × 1000` |
| Rată de fertilitate feminină pe grupa cincinală | `N_g / F_g × 1000` (femei 15–49) |
| Contribuția mamelor căsătorite | `N_căsătorite / P × 1000` (de completat – lipsă sursă) |
| Contribuția mamelor necăsătorite | `N_necăsătorite / P × 1000` (de completat – lipsă sursă) |
| Rata generală de mortalitate pe sex | `D_sex / P_sex × 1000` |
| Rata specifică de mortalitate pe grupa x | `D_x / P_x × 1000` |
| Contribuția sexului la RGM | `D_sex / P × 1000` |
| Ponderea populației vârstnice | `P_65+ / P × 100` |
| Ponderea populației tinere | `P_0–14 / P × 100` |
| Indicele de îmbătrânire demografică | `P_65+ / P_0–14 × 100` |
| Indicele de senioritate | `P_65+ / P_15–64 × 100` |
| Raport de dependență a tinerilor | `P_0–14 / P_15–64 × 100` |
| Raport de dependență a vârstnicilor | `P_65+ / P_15–64 × 100` |
| Vârsta medie | `Σ(x_mijloc × P_x) / P`, cu `x_mijloc = x + 0,5` pentru 0–84 ani și `87,5` pentru 85+ |
| Vârsta mediană | vârsta la care cumulul populației atinge 50% (cu interpolare liniară în vârsta singulară) |

## Fișiere

- `ProiectDemografie_Valcea_2014_2024.xlsx` – workbook-ul cu date brute + formule Excel + grafice (sursa de adevăr pentru calcule).
- `construieste_excel.py` + `excel/` – doar așază datele din CSV în foi Excel și scrie formulele; **nu calculează indicatori în Python**.
- `recalculeaza_excel.ps1` – deschide workbook-ul în Excel, forțează recalcularea completă și salvează valorile cache.
- `descarca_date.py` – descarcă extrasele CSV din API-ul public INS+ (TEMPO) în `data/`.
- `REZULTATE.md` – sinteză lizibilă extrasă din foaia `Rezultate` (pentru raport).
- `construieste_grafice.py` – generează graficele finale (PNG + SVG) în `grafice/`, citind valorile din workbook: curba mortalității (2014 vs. 2024, ambele sexe) și curba de fertilitate feminină (15–49 ani, 2014 vs. 2024).

## Recalculare

```powershell
python calcul/construieste_excel.py
powershell -ExecutionPolicy Bypass -File calcul/recalculeaza_excel.ps1
python calcul/construieste_grafice.py
```

Sau, direct în Excel: deschide workbook-ul → `Formulas` → `Calculate Now` (`F9`) → salvează.

## Bune practici

- Populația de referință este consecventă: rezidentă, 1 iulie (POP106A), pentru ambii ani.
- Se rotunjește doar la afișare, nu în calcule (formulele păstrează valorile complete; celulele au format numeric).
- Coloanele de verificare din foi confirmă sumele grupelor = total, POP201I = POP201H, iar foaia `Verificari` compară cu POP109A / POP203B / POP113A.
- Documentează fiecare sursă direct lângă tabel (notele din foi și `SURSE.md`).
- **Indicatorul d)** nu poate fi calculat din TEMPO (lipsă date pe starea civilă a mamei) – este marcat „de completat” în foile `Natalitate` și `Rezultate`.
