# Problemă concretă pentru soluția inovatoare

> Mock-up vizual: [`valcea65_mockup.html`](valcea65_mockup.html) · captură: [`valcea65_mockup_preview.png`](valcea65_mockup_preview.png) · PDF: [`valcea65_mockup.pdf`](valcea65_mockup.pdf) · detalii în [`README.md`](README.md).

## Titlu

**Vâlcea 65+: identificarea comunelor în care îmbătrânirea se suprapune cu izolarea de servicii și prioritizarea intervențiilor de proximitate**

## Formularea problemei

În județul Vâlcea, populația îmbătrânește accelerat, iar ponderea persoanelor de 65 de ani și peste a crescut de la **20,27% în 2014 la 23,97% în 2024**, în timp ce vârsta mediană a urcat de la **44,03 la 48,11 ani**, iar indicele de îmbătrânire de la **141,93 la 183,83**. Cu toate acestea, **nu există un instrument operațional care să arate la nivel de comună unde se suprapun îmbătrânirea accentuată, declinul natural și accesul redus la servicii medicale/sociale** (medic de familie, farmacie, spital, îngrijire la domiciliu, transport sanitar, centru de zi).

Ca urmare, resursele pentru vârstnici se alocă mai degrabă uniform sau după criterii administrative, nu după nevoie. Comunele cele mai fragile rămân nevăzute: acolo unde ponderea vârstnicilor este mare, iar distanța până la servicii este lungă, riscul de izolare socială și medicală este cel mai ridicat.

**Întrebarea de cercetare:** *Care comune din județul Vâlcea cumulează risc demografic (pondere 65+, indice de îmbătrânire, spor natural negativ) și risc de acces la servicii, și cum poate fi construit un instrument programatic care să prioritizeze intervențiile de proximitate pentru vârstnici?*

## De ce tocmai această problemă? (dovezi din studii + datele noastre)

### 1. Datele calculate de noi (Vâlcea, 2014 vs. 2024)

| Indicator | 2014 | 2024 | Interpretare |
|---|---:|---:|---|
| Ponderea populației 65+ | 20,27% | 23,97% | aproape 1 din 4 locuitori are 65+ |
| Ponderea populației 0–14 ani | 14,28% | 13,04% | bază de reproducere în scădere |
| Vârsta medie | 43,44 ani | 45,81 ani | îmbătrânire accelerată |
| Vârsta mediană | 44,03 ani | 48,11 ani | jumătate din populație are peste 48 de ani |
| Indicele de îmbătrânire | 141,93 | 183,83 | ~2 persoane vârstnice la 1 tânăr |
| Rata generală de natalitate | 8,16‰ | 5,77‰ | scădere puternică |
| Rata generală de mortalitate | 11,25‰ | 9,63‰ | mortalitatea rămâne peste natalitate |
| Sporul natural | negativ | negativ | declin natural continuu |

### 2. Popa-Nedelcu et al. (2024), *Population Health Review in Vâlcea County in the Last Decade*

- Studiul documentează direct **îmbătrânirea populației Vâlcea** și **declinul demografic accentuat** față de acum un deceniu, cauzat de migrație, natalitate scăzută și mortalitate în creștere; vârsta medie a populației era **44,8 ani** (2022).
- Deși Vâlcea are **speranța de viață cea mai mare din țară**, infrastructura și serviciile medicale rămân deficitare: investigațiile **RMN și CT sunt de aproximativ 3 ori mai mici decât media națională**, cardiologia intervențională este absentă, lipsesc serviciile de paliație și oncologie, iar **102.878 persoane erau neasigurate** (2022).
- Studiul recomandă explicit **echipe medicale care să asigure îngrijirea la domiciliu** și servicii adaptate nevoilor populației vârstnice.

### 3. Muntele & Horea-Șerban (2024), *Regional patterns of the population ageing process in Romania (1992–2021)*

- În **Oltenia**, vârsta medie a crescut de la **36 de ani (1992) la 43,6 ani (2021)**.
- Zonele rurale subcarpatice din Oltenia (din care face parte și Vâlcea) apar frecvent în **clasele cele mai degradate de îmbătrânire (6 și 7)**: pondere mică a tinerilor, îmbătrânire avansată și perspectivă de menținere a tendinței pe termen mediu.

### 4. Șoșea (2022), *Population ageing in rural Romania – regional disparities and social implications*

- Îmbătrânirea afectează **mai puternic și mai rapid mediul rural**, iar declinul rural necesită **soluții locale** și politici adaptate, nu doar măsuri naționale.

## Definiția operatorie a problemei

Problemă = **lipsa unui instrument de tip „hartă a vulnerabilității vârstnicilor” la nivel de comună**, care să combine:
1. **riscul demografic** – ponderea 65+, indicele de îmbătrânire, sporul natural, ponderea 80+;
2. **izolarea geografică** – distanța/timpul până la medic de familie, farmacie, spital, centru de zi, furnizor de îngrijire la domiciliu;
3. **acoperirea serviciilor** – existența/nu a serviciilor de proximitate la nivel local;
4. **proiecția** – cum arată comunele în 2030/2040 dacă tendințele actuale continuă.

## Ce ar trebui să facă soluția programatică (direcție orientativă)

- **Index de vulnerabilitate la nivel de comună** (scor compus, ponderi justificate, analiză de sensibilitate).
- **Hartă interactivă + clasament** al comunelor, cu filtre pe componente (ex. doar comunele cu 65+ peste X% și fără medic de familie).
- **Modul de simulare** 2030/2040 pe baza tendințelor din datele INS.
- **Modul de alocare/prioritizare**: propune unde ar trebui direcționate echipele de îngrijire la domiciliu / transportul sanitar / centrele de zi.
- **Modul de semnalare zilnică**: fiecare vârstnic primește acasă o tabletă dedicată pe care rulează strict aplicația Vâlcea 65+ (mod kiosk), cu touchscreen și butoane fizice mari; check-in-ul „Sunt bine” zilnic, cu alertă la check-in lipsă și escaladare către echipa mobilă în 24 de ore.
- **Export/raport** pentru primărie/DSP/Consiliul Județean.

## Date disponibile / necesare

- **Deja descărcate:** POP106A (structura pe vârste, județ), POP201I/H, POP206K, POP109A, POP113A, POP203B – pentru indicatorii județeni 2014 vs. 2024.
- **De adăugat pentru nivel de comună:** populația pe grupe de vârstă și sexe pe localități – TEMPO **POP107D / POP108D** (populația după domiciliu, pe județe și localități; se folosește ca proxy pentru distribuția teritorială) sau date recensământ 2021 pe comune.
- **Registru de servicii:** medicii de familie, farmaciile, spitalele, furnizorii de îngrijire la domiciliu, centrele de zi – din surse publice (DSP Vâlcea, CAS Vâlcea, listele unităților sanitare, OpenStreetMap pentru geolocalizare/distanțe).
- **Distanțe/timpuri de deplasare:** OpenStreetMap + rutare (ex. OSRM) sau distanțe rutiere aproximative.

## Rezultatul așteptat (ce poate fi evaluat)

- un **scor de vulnerabilitate** și un **top al comunelor prioritare** din Vâlcea;
- o **hartă interactivă** (mock-up / demo);
- **recomandări concrete** de alocare pentru cel puțin 3–5 comune;
- o **proiecție** a îmbătrânirii la nivel de comună.

## Legătura cu criteriul de inovație

Soluția nu inventează date noi, ci **transformă datele demografice deja analizate în decizii teritoriale**: trece de la constatarea „Vâlcea îmbătrânește” la întrebarea „**unde exact și cui ajută mai întâi?**”.
