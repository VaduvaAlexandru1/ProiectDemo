# Soluția propusă — „Vâlcea 65+”: panou de prioritate + check-in zilnic „Sunt bine”

> Variantă unică pentru demo: **clasamentul comunelor după îmbătrânire** (unde intervenim mai întâi?) + **aplicația de check-in zilnic** pentru vârstnicii singuri sau grav bolnavi (cine are nevoie de ajutor și când?). Realizabilă ca mock-up/demo într-o zi, cu date deja accesibile (INS/TEMPO) și fără infrastructură complicată (fără backend complex, conturi, plăți sau SMS real).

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

### 2. Aplicația de teren: check-in zilnic și escaladare în 24 h („sunt bine?”)

- **buton mare „Sunt bine”** pe care vârstnicul singur sau grav bolnav îl apasă o dată pe zi;
- setări simple pentru aparținător/asistent comunitar: nume, ora limită, persoană de contact;
- **trei stări**: verde (check-in făcut), galben (se apropie ora limită), roșu (check-in lipsă);
- **escaladare**: dacă check-in-ul nu vine până la ora limită → alertă către aparținător/asistent; dacă nici în **24 de ore** situația nu se confirmă → **echipa mobilă pleacă la domiciliu** pentru verificare;
- echipa mobilă primește traseul zilei cu comunele prioritare din panou (ex. Stănești, Boișoara, Glăvile);
- în demo, alerta și escaladarea sunt **simulate** în pagină; datele se salvează local (`localStorage`), fără cont și fără server.

### Cum se leagă cele două

Panoul răspunde la **unde** (comunele cu cea mai mare presiune demografică), iar aplicația răspunde la **cine și când** (vârstnicul dă check-in zilnic, iar lipsa check-in-ului declanșează echipa mobilă în 24 h). Împreună formează un singur flux: prioritate pe comună → monitorizare zilnică → intervenție la domiciliu.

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
- **Aplicația de teren** – prezentată ca două ecrane mobile statice (traseul echipei mobile + ecranul „Sunt bine”).
- **De implementat pentru demo funcțional** – butonul „Sunt bine” activ, stările verde/galben/roșu, ora limită, alerta și escaladarea în 24 h, salvarea în `localStorage`.

## De ce se poate face într-o zi

- Datele au fost deja testate: **POP108D se descarcă în ~1 secundă**, 2,4 MB, 36.592 rânduri, 89 localități, 2014 + 2024.
- Script Python (csv → indicatori pe localitate → JSON): **1–2 h**.
- HTML + CSS + JS pentru panou (clasament, filtre, fișă comună): **2–3 h**.
- Check-in zilnic cu stări, oră limită, alertă și `localStorage`: **2–3 h**.
- Capturi + text pentru raport/mockup: **1 h**.
- **Total: 6–8 h.**

## Riscuri / note

- POP108D este populația **după domiciliu** (nu rezidentă) – de menționat explicit în lucrare.
- Alerta și escaladarea sunt **simulate** în demo; trimiterea reală de SMS/email și verificarea periodică ar cere backend + cron.
- Persoanele vârstnice pot avea dificultăți cu tehnologia – de menționat în discuție.
- Nu este dispozitiv medical și nu înlocuiește un serviciu real.
