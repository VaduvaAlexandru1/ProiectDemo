# Date

Extrase brute folosite în proiect (INS – TEMPO-online, județul Vâlcea, 2014 și 2024), descărcate în **20.12.2026** prin `calcul/descarca_date.py` (API public INS+, aceleași observații ca TEMPO-online):

| Fișier | Tabel TEMPO | Conținut |
|---|---|---|
| `POP106A_populatie_rezidenta_valcea_2014_2024.csv` | POP106A | Populația rezidentă la 1 iulie pe vârste singulare și grupe, sexe, medii de rezidență |
| `POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv` | POP201I | Născuți-vii pe grupe de vârstă ale tatălui și mamei |
| `POP201H_nascuti_vii_sex_valcea_2014_2024.csv` | POP201H | Născuți-vii pe sexe și medii de rezidență |
| `POP206K_decese_varsta_sex_valcea_2014_2024.csv` | POP206K | Decese pe sexe și grupe cincinale de vârstă |
| `POP109A_varsta_medie_valcea_2014_2024.csv` | POP109A | Vârsta medie oficială (control) |
| `POP113A_varsta_mediana_valcea_2014_2024.csv` | POP113A | Vârsta mediană oficială, 1 ianuarie (control) |
| `POP203B_rata_fertilitate_valcea_2014_2024.csv` | POP203B | Rate de fertilitate oficiale pe medii (control) |

Note:
- Rândurile „Total” nu sunt incluse în extrasele API; totalurile se obțin prin formulele `SUMIFS` din workbook-ul Excel `calcul/ProiectDemografie_Valcea_2014_2024.xlsx` (foile `Populatie`, `Nasteri`, `Decese`).
- În POP201I, categoria agregată a tatălui „50 ani și peste” coexistă cu subgrupele 50–54, 55–59, 60–64 și 65+; subgrupele se exclud la însumare pentru a evita dubla numărare.
- **Lipsă:** nu există tabel TEMPO cu născuți-vii după starea civilă a mamei (indicatorul d).
- Nu șterge fișierele brute după prelucrare – sunt dovada sursei.
