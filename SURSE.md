# Surse de date

> Completează câte un rând pentru fiecare indicator/grup de indicatori, pentru ambii ani.
> Menționarea corectă a surselor = 1 punct (criteriul 1).

## Date de bază
- **Județ:** Vâlcea
- **Anul 1:** 2014
- **Anul 2:** 2024
- **Populație de referință:** populația rezidentă la 1 iulie (tabelul POP106A), pentru ambii ani
- **Data descărcării:** 20.12.2026
- **Bază de date:** INS – TEMPO-online, http://statistici.insse.ro:8077/tempo-online/
  - Extrasele CSV din `data/` au fost descărcate prin API-ul public INS+ (https://api-ins.gov2.ro), care servește aceleași observații publicate de INS în TEMPO-online; scriptul de descărcare este `calcul/descarca_date.py`.

## Tabel surse

| Indicator / dată | Sursă (instituție, bază de date) | Tabel / cod | Link / fișier local | Observații |
|---|---|---|---|---|
| Populație pe vârste și sexe (1 iulie, rezidentă) | INS – TEMPO-online | **POP106A** | `data/POP106A_populatie_rezidenta_valcea_2014_2024.csv` | Vâlcea, 2014/2024; vârste singulare 0–84 + 85+, sexe Feminin/Masculin, medii Urban/Rural. Totalurile pe sexe/mediu se obțin prin însumare (rândurile „Total” nu sunt incluse în extras). |
| Populație pe vârste și sexe (1 iulie, domiciliu) – alternativ | INS – TEMPO-online | **POP108B** (județ) / POP108D (localități) | — | NU se folosește; proiectul folosește consecvent populația rezidentă. |
| Născuți-vii pe vârsta mamei (rezidentă obișnuită) | INS – TEMPO-online | **POP201I** | `data/POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv` | Vâlcea, 2014/2024; tatăl „Total” nu apare în extras, deci se însumează categoriile. ATENȚIE: categoria „50 ani și peste” a tatălui coexistă cu subgrupele 50–54, 55–59, 60–64, 65+; subgrupele se exclud pentru a evita dubla numărare. Totalul astfel obținut = POP201H (2975 în 2014; 1966 în 2024). |
| Născuți-vii pe sexe (total) | INS – TEMPO-online | **POP201H** | `data/POP201H_nascuti_vii_sex_valcea_2014_2024.csv` | Vâlcea, 2014/2024; sexe × medii de rezidență; totalul anului se obține prin însumare. Folosit pentru N total și pentru rate pe medii. |
| Decese pe vârste și sexe (rezidentă obișnuită) | INS – TEMPO-online | **POP206K** | `data/POP206K_decese_varsta_sex_valcea_2014_2024.csv` | Vâlcea, 2014/2024; sexe × grupe cincinale 0–4 … 85+; totalurile se obțin prin însumare. |
| Rata de fertilitate pe grupe de vârstă (verificare) | INS – TEMPO-online | **POP203B** | `data/POP203B_rata_fertilitate_valcea_2014_2024.csv` | Vâlcea, 2014/2024; rate oficiale pe medii de rezidență; ponderate cu populația feminină din POP106A, verifică ratele calculate (abatere max. 0,04‰). |
| Populație feminină 15–49 ani | INS – TEMPO-online | din **POP106A** | `data/POP106A_populatie_rezidenta_valcea_2014_2024.csv` | Se filtrează Sexe = Feminin și se însumează vârstele singulare din grupele 15–19 … 45–49. |
| Vârsta medie a populației (1 iulie) | INS – TEMPO-online | **POP109A** | `data/POP109A_varsta_medie_valcea_2014_2024.csv` | Vâlcea, 2014/2024; valoare oficială pe sexe × medii pentru control; abatere max. 0,12 ani față de calculul din POP106A. |
| Vârsta mediană a populației (1 ianuarie) | INS – TEMPO-online | **POP113A** | `data/POP113A_varsta_mediana_valcea_2014_2024.csv` | Vâlcea, 2014/2024; valoare oficială pe sexe pentru control (referință 1 ianuarie, față de 1 iulie în POP106A). |
| Născuți-vii pe stare civilă a mamei | **NEDISPONIBIL în TEMPO / INS+** | — | — | Nu există tabel în catalogul TEMPO curent cu născuți-vii după starea civilă a mamei la nivel de județ. Indicatorul **d) rămâne de completat**: de întrebat la seminar sau de căutat în Anuarul statistic / „Mișcarea naturală a populației”. |
| Studiu / raport despre îmbătrânirea populației în Vâlcea (criteriul 7 – citare) | Popa-Nedelcu R., Domnariu C. D., Siserman C., Delcea C. (2024), *Population Health Review in Vâlcea County in the Last Decade*, Filodiritto Editore, ISBN 979-12-80225-64-1 | DOI: 10.26352/i914-population_health_review-2024 | [PDF](https://www.sexology.ro/wp-content/uploads/2025/01/I914-E-Book-Population-Health-Review-in-Valcea-2024-1.pdf) · [DOI](https://doi.org/10.26352/i914-population_health_review-2024) | Studiu direct despre județul Vâlcea: analiză demografică (vârsta medie 44,8 ani, îmbătrânire, declin natural, speranță de viață) și starea de sănătate a populației în ultimul deceniu; de citat la comentarii și în raport. |
| Studiu alternativ despre îmbătrânire (criteriul 7) | Șoșea C. (2022), *Population ageing in rural Romania – regional disparities and social implications*, Annals of the University of Craiova – Series Geography, 22(1) | DOI: 10.52846/aucsg.22.1.07 | [DOI](https://doi.org/10.52846/aucsg.22.1.07) · [PDF](https://analegeo.ro/wp-content/uploads/2022/02/Sosea_2021.pdf) | Îmbătrânirea și declinul rural în România postcomunistă; context național/regional pentru Vâlcea. |
| Studiu alternativ despre îmbătrânire (criteriul 7) | Muntele I., Horea-Șerban R.-I. (2024), *Regional patterns of the population ageing process in Romania (1992–2021)*, Revue Roumaine de Géographie / Romanian Journal of Geography, 68(2) | DOI: 10.59277/rrg.2024.2.01 | [DOI](https://doi.org/10.59277/rrg.2024.2.01) | Tipologii regionale și locale ale îmbătrânirii; context pentru disparitățile din Oltenia. |

## Linkuri de verificare online (CSV)

Extrasele CSV folosite pot fi verificate/descărcate direct din API-ul public INS+ (`https://api-ins.gov2.ro`), care servește aceleași observații publicate de INS în TEMPO-online. Linkurile de mai jos sunt pentru **Vâlcea, 2014 și 2024** și au fost testate în 20.12.2026 (răspuns `200 OK`):

| Tabel | Link direct CSV | Metadate |
|---|---|---|
| **POP106A** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP106A/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP106A](https://api-ins.gov2.ro/api/datasets/POP106A?lang=ro) |
| **POP201I** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP201I/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP201I](https://api-ins.gov2.ro/api/datasets/POP201I?lang=ro) |
| **POP201H** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP201H/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP201H](https://api-ins.gov2.ro/api/datasets/POP201H?lang=ro) |
| **POP206K** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP206K/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP206K](https://api-ins.gov2.ro/api/datasets/POP206K?lang=ro) |
| **POP109A** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP109A/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP109A](https://api-ins.gov2.ro/api/datasets/POP109A?lang=ro) |
| **POP113A** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP113A/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP113A](https://api-ins.gov2.ro/api/datasets/POP113A?lang=ro) |
| **POP203B** | [Descarcă CSV](https://api-ins.gov2.ro/api/datasets/POP203B/download?format=csv&filters=%7B%22REF_AREA%22%3A%5B%22Valcea%22%5D%2C%22TIME_PERIOD%22%3A%5B%222014%22%2C%222024%22%5D%7D&lang=ro) | [POP203B](https://api-ins.gov2.ro/api/datasets/POP203B?lang=ro) |

- **Documentație API INS+:** https://api-ins.gov2.ro/llms.txt
- **Interfața originală TEMPO-online:** http://statistici.insse.ro:8077/tempo-online/ (căutare după codul tabelului, ex. `POP106A`; selecție județ Vâlcea, anii 2014 și 2024)

## Capturi / extrase
- Fișierele CSV din `data/` sunt extrasele folosite (descărcate în 20.12.2026, UTF-8 cu BOM).
- Rezultatele calculelor sunt în workbook-ul Excel `calcul/ProiectDemografie_Valcea_2014_2024.xlsx` (foile `Natalitate`, `Mortalitate`, `Structura`, `Varsta`, sinteza în `Rezultate`); toate valorile derivate sunt formule Excel. Sinteza lizibilă pentru raport este în `calcul/REZULTATE.md`.
- Graficele finale sunt în `grafice/` (PNG + SVG): `grafic_mortalitate_2014_2024` și `grafic_fertilitate_2014_2024`, generate de `calcul/construieste_grafice.py` din valorile workbook-ului.
- Nu șterge fișierele brute după prelucrare – sunt dovada sursei.
- Opțional: adaugă o captură de ecran cu filtrele TEMPO aplicate (Vâlcea, 2014/2024).

## Citare în raport
Format recomandat:
> Institutul Național de Statistică, _TEMPO-online_, [denumire tabel, cod], accesat la 20.12.2026, http://statistici.insse.ro:8077/tempo-online/.

Pentru studiul/raportul despre îmbătrânire (criteriul 7):
> [Autor/Instituție], _[Titlu]_, [an], [link/ISBN].
