# Soluția propusă — „Vâlcea 65+”: panou de prioritate + check-in zilnic „Sunt bine”

> Variantă unică pentru demo: **clasamentul comunelor după îmbătrânire** (unde intervenim mai întâi?) + **aplicația de check-in zilnic pe o tabletă dedicată** pentru vârstnicii singuri sau grav bolnavi (cine are nevoie de ajutor și când?). Fiecare vârstnic primește un dispozitiv de tip tabletă pe care rulează **strict aplicația Vâlcea 65+** (mod kiosk), cu touchscreen mare și butoane fizice. Realizabilă ca mock-up/demo într-o zi, cu date deja accesibile (INS/TEMPO) și fără infrastructură complicată (fără backend complex, conturi, plăți sau SMS real).

## Problema

Deși îmbătrânirea se vede la nivel de județ (65+ : **20,27% → 23,97%**), **nu se știe care comune sunt cele mai afectate**, deci nu se poate ținti intervenția. În plus, persoana vârstnică singură sau grav bolnavă nu are un mod simplu de a-și semnala zilnic că este bine; dacă pățește ceva, nimeni nu observă la timp.

- **Muntele & Horea-Șerban (2024):** zonele rurale subcarpatice din Oltenia intră în clasele cele mai degradate de îmbătrânire.
- **Șoșea (2022):** îmbătrânirea afectează mai puternic mediul rural și cere soluții locale.
- **Popa-Nedelcu et al. (2024):** îmbătrânirea populației Vâlcea este evidentă, serviciile sunt deficitare, iar studiul recomandă echipe de îngrijire la domiciliu.

## Soluția

### 1. Panou de prioritate la nivel de comună („unde intervenim mai întâi?”)

Mini-site/aplicație web („**Vâlcea 65+ — panou de proximitate**”):

- clasament al localităților din Vâlcea după ponderea populației de 65+ în 2024 și după **creșterea 2014→2024**;
- hartă stilizată cu pinii comunelor prioritare + listă clickable + fișă de comună (2014 vs. 2024, creștere în puncte procentuale, direcții de intervenție);
- filtre: „65+ ≥ 39%”, „creștere ≥ 10 pp”;
- KPI județeni (pondere 65+, vârsta mediană, indice de îmbătrânire) din calculele proiectului.

### 2. Dispozitivul dedicat și aplicația de check-in: „Sunt bine?”

- **dispozitivul dedicat al vârstnicului**: o tabletă cu touchscreen mare și butoane fizice mari, care rulează **strict aplicația Vâlcea 65+** (mod kiosk / single-app): pornește direct în aplicație, fără browser, magazin de aplicații, setări sau alte aplicații; rămâne la domiciliul vârstnicului și este instalată/configurată de asistenta comunitară (nume, oră limită, persoană de contact);
- **buton mare „Sunt bine”** pe ecranul tactil, dublat de un buton fizic verde cu aceeași funcție; butoane fizice suplimentare „Ajutor” și „Asistență” pentru apel direct;
- **trei stări**: verde (check-in făcut), galben (se apropie ora limită), roșu (check-in lipsă);
- **escaladare**: dacă check-in-ul nu vine până la ora limită → alertă către aparținător/asistent; dacă nici în **24 de ore** situația nu se confirmă → **echipa mobilă pleacă la domiciliu** pentru verificare;
- echipa mobilă primește traseul zilei cu comunele prioritare din panou (ex. Stănești, Boișoara, Glăvile) pe o tabletă dedicată echipei, cu butoane fizice pentru hartă, check-in și apel;
- în demo, alerta și escaladarea sunt **simulate** în pagină, iar dispozitivul este prezentat ca machetă (tabletă cu touchscreen și butoane fizice); datele se salvează local (`localStorage`), fără cont și fără server.

### Cum se leagă cele două

Panoul răspunde la **unde** (comunele cu cea mai mare presiune demografică), iar tableta dedicată răspunde la **cine și când** (vârstnicul dă check-in zilnic de pe dispozitivul său, iar lipsa check-in-ului declanșează echipa mobilă în 24 h). Împreună formează un singur flux: prioritate pe comună → monitorizare zilnică pe tabletă → intervenție la domiciliu.

## Cifre pe comune (POP108D, 2014 vs. 2024)

| Comună | 65+ în 2014 | 65+ în 2024 | Creștere |
|---|---:|---:|---:|
| Stănești | 34,0% | **40,5%** | +6,5 pp |
| Glăvile | 33,7% | **40,0%** | +6,3 pp |
| Boișoara | 26,8% | **39,2%** | **+12,4 pp** |
| Runcu | 31,9% | 37,4% | +5,5 pp |
| Orlești | 26,5% | 36,5% | +9,9 pp |
| Scundu | 26,7% | 36,2% | +9,5 pp |

## Ce arată mock-up-ul acum

- **Panoul de prioritate** – funcțional pentru cele 6 comune din top (pinii și lista sunt clickabile, filtrele lucrează, fișa comunei și comparația 2014→2024 se actualizează).
- **Aplicația de teren** – prezentată pe două tablete dedicate: **tableta vârstnicului** (touchscreen cu butonul „Sunt bine” + butoane fizice „Sunt bine”, „Ajutor”, „Asistență”) și **tableta echipei mobile** (traseul zilei + butoane fizice „Hartă”, „Check-in”, „Apel”).
- **De implementat pentru demo funcțional** – butonul „Sunt bine” activ, stările verde/galben/roșu, ora limită, alerta și escaladarea în 24 h, salvarea în `localStorage`; blocarea pe aplicație (kiosk) și butoanele fizice rămân concepte de hardware, simulate vizual în mock-up.

## De ce se poate face într-o zi

- Datele au fost deja testate: **POP108D se descarcă în ~1 secundă**, 2,4 MB, 36.592 rânduri, 89 localități, 2014 + 2024.
- Script Python (csv → indicatori pe localitate → JSON): **1–2 h**.
- HTML + CSS + JS pentru panou (clasament, filtre, fișă comună): **2–3 h**.
- Check-in zilnic cu stări, oră limită, alertă și `localStorage`: **2–3 h**.
- Macheta celor două tablete dedicate (touchscreen + butoane fizice, aplicație blocată): **1 h**.
- Capturi + text pentru raport/mockup: **1 h**.
- **Total: 7–9 h.**

## Riscuri / note

- POP108D este populația **după domiciliu** (nu rezidentă) – de menționat explicit în lucrare.
- Alerta și escaladarea sunt **simulate** în demo; trimiterea reală de SMS/email și verificarea periodică ar cere backend + cron.
- Dispozitivele dedicate (tablete cu touchscreen și butoane fizice) presupun achiziție, instalare la domiciliu, încărcare și conectivitate; blocarea pe o singură aplicație (kiosk) necesită o soluție de tip MDM/lock-task la implementarea reală.
- Persoanele vârstnice pot avea dificultăți cu tehnologia – interfața simplă și butoanele fizice reduc bariera, dar dispozitivul trebuie explicat și configurat de asistenta comunitară; de menționat în discuție.
- Nu este dispozitiv medical și nu înlocuiește un serviciu real.
