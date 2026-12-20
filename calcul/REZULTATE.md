# Rezultate calculate – Vâlcea 2014 vs 2024

Valorile sunt calculate în Excel (`calcul/ProiectDemografie_Valcea_2014_2024.xlsx`, foaia `Rezultate`; formule în foile `Natalitate`, `Mortalitate`, `Structura`, `Varsta`). Acest fișier este doar o sinteză pentru raport, extrasă din workbook.

**Surse:** INS – TEMPO-online, tabelele POP106A, POP201I, POP201H, POP206K (verificări: POP109A, POP113A, POP203B). **Populație de referință:** rezidentă, 1 iulie.

## a) Rata generală de natalitate

| Indicator | 2014 | 2024 |
|---|---:|---:|
| Născuți-vii (N) | 2975 | 1966 |
| Populație rezidentă (P) | 364535 | 340527 |
| **RGN (‰)** | **8,16** | **5,77** |

## b) Rate specifice de natalitate pe grupe de vârstă (15–49 ani)

Formula: `N_g / P_g(total) × 1000`. Ultima coloană este contribuția grupei la RGN: `N_g / P(total) × 1000`.

| Grupa de vârstă | N_g 2014 | P_g 2014 | R_b 2014 (‰) | Contrib. 2014 (‰) | N_g 2024 | P_g 2024 | R_b 2024 (‰) | Contrib. 2024 (‰) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 15-19 | 300 | 20555 | 14,60 | 0,82 | 182 | 17968 | 10,13 | 0,53 |
| 20-24 | 751 | 18475 | 40,65 | 2,06 | 405 | 16826 | 24,07 | 1,19 |
| 25-29 | 924 | 20825 | 44,37 | 2,54 | 568 | 15171 | 37,44 | 1,67 |
| 30-34 | 626 | 20813 | 30,08 | 1,72 | 407 | 16859 | 24,14 | 1,20 |
| 35-39 | 298 | 26756 | 11,14 | 0,82 | 318 | 21392 | 14,87 | 0,93 |
| 40-44 | 62 | 29018 | 2,14 | 0,17 | 64 | 21189 | 3,02 | 0,19 |
| 45-49 | 3 | 28502 | 0,10 | 0,01 | 8 | 26906 | 0,30 | 0,02 |

Rate de natalitate pe medii de rezidență (calcul suplimentar):

| Mediu | 2014 (‰) | 2024 (‰) |
|---|---:|---:|
| Urban | 9,504 | 6,314 |
| Rural | 7,080 | 5,342 |

## c) Rate de fertilitate feminină pe grupe cincinale (15–49 ani)

Formula: `N_g / F_g × 1000`, unde `F_g` este populația feminină rezidentă din grupa de vârstă.

| Grupa de vârstă | N_g 2014 | F_g 2014 | R_f 2014 (‰) | N_g 2024 | F_g 2024 | R_f 2024 (‰) |
|---|---:|---:|---:|---:|---:|---:|
| 15-19 | 300 | 10080 | 29,76 | 182 | 8823 | 20,63 |
| 20-24 | 751 | 8545 | 87,89 | 405 | 8012 | 50,55 |
| 25-29 | 924 | 9882 | 93,50 | 568 | 7026 | 80,84 |
| 30-34 | 626 | 10237 | 61,15 | 407 | 7900 | 51,52 |
| 35-39 | 298 | 13231 | 22,52 | 318 | 10395 | 30,59 |
| 40-44 | 62 | 14209 | 4,36 | 64 | 10246 | 6,25 |
| 45-49 | 3 | 13867 | 0,22 | 8 | 13080 | 0,61 |
| **TFR orientativ (copii/femeie)** | | | **1,497** | | | **1,205** |

> Născuții-vii din mame sub 15 ani (POP201I): 11 în 2014 și 14 în 2024; nu intră în ratele standard 15–49.

## d) Contribuțiile născuților-vii din populația feminină căsătorită / necăsătorită

**Nu se poate calcula din TEMPO-online:** nu există (în catalogul curent INS/TEMPO) un tabel cu născuți-vii pe starea civilă a mamei la nivel de județ. De completat după identificarea sursei (Anuarul statistic / Mișcarea naturală a populației) sau după confirmarea cu cadrul didactic.

## e) Rata generală de mortalitate pe sexe

| Sex | Decese 2014 | Populație 2014 | RGM 2014 (‰) | Decese 2024 | Populație 2024 | RGM 2024 (‰) |
|---|---:|---:|---:|---:|---:|---:|
| Masculin | 2058 | 178320 | 11,54 | 1735 | 166524 | 10,42 |
| Feminin | 2043 | 186215 | 10,97 | 1545 | 174003 | 8,88 |
| **Total** | **4101** | **364535** | **11,25** | **3280** | **340527** | **9,63** |

## f) Rate specifice de mortalitate pe grupe de vârste (total ambele sexe)

Formula: `D_g / P_g × 1000`. Ratele pe sexe sunt în foaia `Mortalitate` din `calcul/ProiectDemografie_Valcea_2014_2024.xlsx`.

| Grupa de vârstă | Decese 2014 | Populație 2014 | Rată 2014 (‰) | Decese 2024 | Populație 2024 | Rată 2024 (‰) |
|---|---:|---:|---:|---:|---:|---:|
| 0-4 | 32 | 15376 | 2,081 | 16 | 12254 | 1,306 |
| 5-9 | 3 | 17649 | 0,170 | 3 | 15646 | 0,192 |
| 10-14 | 6 | 19040 | 0,315 | 3 | 16503 | 0,182 |
| 15-19 | 11 | 20555 | 0,535 | 8 | 17968 | 0,445 |
| 20-24 | 15 | 18475 | 0,812 | 7 | 16826 | 0,416 |
| 25-29 | 11 | 20825 | 0,528 | 6 | 15171 | 0,395 |
| 30-34 | 17 | 20813 | 0,817 | 14 | 16859 | 0,830 |
| 35-39 | 29 | 26756 | 1,084 | 24 | 21392 | 1,122 |
| 40-44 | 51 | 29018 | 1,758 | 36 | 21189 | 1,699 |
| 45-49 | 88 | 28502 | 3,088 | 67 | 26906 | 2,490 |
| 50-54 | 149 | 22537 | 6,611 | 127 | 28790 | 4,411 |
| 55-59 | 235 | 25789 | 9,112 | 161 | 27855 | 5,780 |
| 60-64 | 293 | 25302 | 11,580 | 211 | 21543 | 9,794 |
| 65-69 | 318 | 20845 | 15,255 | 330 | 23557 | 14,009 |
| 70-74 | 394 | 16512 | 23,861 | 406 | 21100 | 19,242 |
| 75-79 | 734 | 17438 | 42,092 | 434 | 15436 | 28,116 |
| 80-84 | 750 | 11573 | 64,806 | 485 | 10117 | 47,939 |
| 85+ | 965 | 7530 | 128,154 | 942 | 11415 | 82,523 |

## g) Contribuțiile sexelor la rata generală de mortalitate

Formula: `D_sex / P(total) × 1000`; suma celor două contribuții = RGM total.

| Sex | Contribuție 2014 (‰) | Contribuție 2024 (‰) |
|---|---:|---:|
| Masculin | 5,646 | 5,095 |
| Feminin | 5,604 | 4,537 |

## h)–l) Structura populației și îmbătrânirea demografică

| Indicator | 2014 | 2024 |
|---|---:|---:|
| Ponderea populației vârstnice (65+) – % | 20,272 | 23,970 |
| Ponderea populației tinere (0–14) – % | 14,283 | 13,039 |
| Indicele de îmbătrânire demografică – vârstnici la 100 tineri | 141,934 | 183,828 |
| Indicele de senioritate – vârstnici la 100 persoane 15–64 | 30,975 | 38,054 |
| Raportul de dependență a tinerilor – 0–14 la 100 persoane 15–64 | 21,824 | 20,701 |
| Raportul de dependență a vârstnicilor – 65+ la 100 persoane 15–64 | 30,975 | 38,054 |

Populația pe grupe mari (persoane):

| Grupa | 2014 | 2024 |
|---|---:|---:|
| 0–14 ani | 52065 | 44403 |
| 15–64 ani | 238572 | 214499 |
| 65+ ani | 73898 | 81625 |
| **Total** | **364535** | **340527** |

## Vârsta medie și vârsta mediană

| Indicator | 2014 | 2024 |
|---|---:|---:|
| **Vârsta medie (ani)** | **43,44** | **45,81** |
| Vârsta medie – Masculin | 41,86 | 44,08 |
| Vârsta medie – Feminin | 44,94 | 47,46 |
| **Vârsta mediană (ani)** | **44,03** | **48,11** |
| Vârsta mediană – Masculin | 42,51 | 46,29 |
| Vârsta mediană – Feminin | 45,44 | 49,99 |

**Metodă:** vârsta medie folosește mijlocul intervalului pentru fiecare vârstă singulară (x + 0,5) și 87,5 ani pentru grupa deschisă 85+. Vârsta mediană se obține prin interpolare liniară în vârsta singulară la care populația cumulată atinge 50% din total. Ambele se calculează din POP106A (populația rezidentă la 1 iulie).

## Verificări încrucișate

- **POP201I vs POP201H:** totalul născuților-vii din POP201I (după eliminarea subgrupelor 50+ ale tatălui, care ar dubla categoria agregată) este 2975 în 2014 și 1966 în 2024, egal cu POP201H (2975 / 1966).
- **POP109A (vârsta medie oficială pe sexe × mediu):** abaterea maximă absolută față de calculul nostru este 0,12 ani (diferențe mici de rotunjire / metodă).
- **POP203B (rate de fertilitate oficiale pe medii, ponderate cu populația feminină):** abaterea maximă absolută față de ratele calculate din POP201I/POP106A este 0,04‰ (în principal din rotunjirea la o zecimală a ratelor oficiale).
- **POP113A (vârsta mediană oficială, 1 ianuarie, pe sexe)** diferă ușor de calculul nostru din POP106A (1 iulie):
  - 2014 Feminin: calcul 1 iulie = 45,44 ani; oficial 1 ianuarie = 45,2 ani
  - 2024 Feminin: calcul 1 iulie = 49,99 ani; oficial 1 ianuarie = 49,6 ani
  - 2014 Masculin: calcul 1 iulie = 42,51 ani; oficial 1 ianuarie = 42,1 ani
  - 2024 Masculin: calcul 1 iulie = 46,29 ani; oficial 1 ianuarie = 46,0 ani
