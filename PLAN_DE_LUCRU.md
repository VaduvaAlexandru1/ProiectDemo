# Plan de lucru – Proiect Demografie

## Date de bază
- **Județ ales:** Vâlcea
- **Anul 1:** 2014  **Anul 2:** 2024
- **Sursă principală:** INS – TEMPO-online (de confirmat disponibilitatea pe județ)
- **Echipă:** Vaduva Alexandru, Tudor Sebastian
- **Data prezentării:** _de completat_
- **Ultima actualizare:** 21.12.2026

## Structura proiectului
```
/data        – surse brute + link-uri/capturi
/calcul      – workbook Excel cu indicatori (formule)
/grafice     – export PNG/SVG
/raport      – document final (Word/PDF)
/prezentare  – slide-uri + script 3 min
/mockup      – demo/preview soluție
```

## Plan pe zile

Legendă status: `[x]` finalizat · `[~]` în lucru / parțial · `[ ]` de făcut

| Zi | Activitate | Rezultat | Responsabil | Status |
|---|---|---|---|---|
| 1 | Stabilire județ + 2 ani; inventar surse; structură foldere | `SURSE.md` completat | A + S | [x] |
| 2–3 | Descărcare date: populație pe vârste/sex, născuți-vii (vârsta mamei + stare civilă), decese (vârste/sex) | Tabele brute validate | A | [x] |
| 4–5 | Indicatori a–d (natalitate, fertilitate, contribuții) | Tabel + verificare încrucișată | A | [~] a–c gata; d – lipsă sursă |
| 4–5 | Indicatori e–h (mortalitate + ponderi) | Tabel + verificare încrucișată | S | [x] |
| 5–6 | Indicatori i–l + vârsta medie + vârsta mediană | Tabele + formule documentate | A + S | [x] |
| 7 | Grafice: curbe mortalitate (același grafic) + curbă fertilitate (grafic separat) | 2–3 grafice finale | S (mortalitate), A (fertilitate) | [x] `grafice/` (PNG + SVG) |
| 8 | Comentarii analitice (3 componente × 2p) | 3 secțiuni cu comparații cantitative | A + S | [~] idei în docx; de reformulat |
| 8–9 | Citare studiu/raport îmbătrânire în județ | Citare completă (autor, an, titlu, sursă) | S | [~] citare în `SURSE.md`; de integrat în raport |
| 9–10 | Soluția inovatoare (6 dimensiuni) | 1 pagină, max. 3 puncte/dimensiune | A + S | [x] |
| 10–11 | Mock-up/demo (+5p) | Wireframe/prototype/screenshot-uri | A + S | [x] panou funcțional; ecrane check-in statice |
| 11 | Asamblare raport + slide-uri | PDF + prezentare | A + S | [ ] |
| 12 | Rehearsal 3 min + checklist final | Cronometrare + corecturi | A + S | [ ] |

## Roluri (echipă de 2)
1. **Alexandru (A):** colectare date, indicatorii a–d, vârsta medie/mediană, graficul de fertilitate.
2. **Sebastian (S):** indicatorii e–l (mortalitate + structură), graficul de mortalitate, citarea studiului.
3. **Împreună:** comentariile analitice, soluția inovatoare, mock-up-ul, raportul și prezentarea.
   - În prezentare, fiecare vorbește ~1,5 minute (cerință: toți membrii participă).

## Riscuri și rezerve
- **Date lipsă pe județ** (ex. stare civilă a mamei): verifică din timp disponibilitatea în TEMPO; notează sursa alternativă sau ajustează anii.
- **Metodologia seminarului** (vârsta medie/mediană): confirmă formula exactă din notițe înainte de calcul.
- **Buffer:** ziua 12 doar pentru corecturi, nu pentru muncă nouă.
