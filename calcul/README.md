# Calcul indicatori

Pune aici fișierul de calcul (Excel, Python, R). Recomandat: un singur fișier sursă de date + o foaie/secțiune de indicatori, ca să eviți erorile de transcriere.

## Formule de referință
> Verifică metodologia exactă de la seminar înainte de a le folosi (mai ales vârsta medie/mediană).

Notații: `N` = născuți-vii, `P` = populație totală, `D` = decese, `P_f(g)` = populație feminină în grupa de vârstă g, `P_x` = populație la vârsta x.

| Indicator | Formulă |
|---|---|
| Rata generală de natalitate | `N / P × 1000` |
| Rata specifică de natalitate pe grupa g | `N_g / P_f(g) × 1000` |
| Rată de fertilitate feminină pe grupa cincinală | `N_g / P_f(g) × 1000` (femei 15–49) |
| Contribuția mamelor căsătorite | `N_căsătorite / P × 1000` |
| Contribuția mamelor necăsătorite | `N_necăsătorite / P × 1000` |
| Rata generală de mortalitate pe sex | `D_sex / P_sex × 1000` |
| Rata specifică de mortalitate pe grupa x | `D_x / P_x × 1000` |
| Contribuția sexului la RGM | `D_sex / P × 1000` |
| Ponderea populației vârstnice | `P_65+ / P × 100` |
| Ponderea populației tinere | `P_0–14 / P × 100` |
| Indicele de îmbătrânire demografică | `P_65+ / P_0–14 × 100` |
| Indicele de senioritate | `P_65+ / P_15–64 × 100` |
| Raport de dependență a tinerilor | `P_0–14 / P_15–64 × 100` |
| Raport de dependență a vârstnicilor | `P_65+ / P_15–64 × 100` |
| Vârsta medie | `Σ(x_mijloc × P_x) / P` |
| Vârsta mediană | vârsta la care cumulul populației atinge 50% (cu interpolare în interval) |

## Fișiere
- `descarca_date.py` – descarcă din API-ul INS+ (TEMPO) extrasele CSV pentru Vâlcea 2014/2024 în `data/`.
- `calculeaza_indicatorii.py` – citește extrasele din `data/`, validează datele și calculează indicatorii a–l, vârsta medie și vârsta mediană.
- `REZULTATE.md` – tabelele de rezultate generate automat (pentru raport).
- `indicatori.csv` – aceleași rezultate, în format lung (o linie per indicator/categorie).

Rulare:
```
python calcul/descarca_date.py
python calcul/calculeaza_indicatorii.py
```

## Bune practici
- Păstrează populația de referință consecventă (aici: rezidentă, 1 iulie) pentru ambii ani.
- Rotunjește doar la afișare, nu în calcule.
- Adaugă o coloană de verificare: suma grupelor = total (scriptul verifică POP201I = POP201H și compară cu POP109A/POP203B).
- Documentează fiecare sursă direct lângă tabel.
- **Indicatorul d)** nu poate fi calculat din TEMPO (lipsă date pe starea civilă a mamei) – vezi `SURSE.md`.
