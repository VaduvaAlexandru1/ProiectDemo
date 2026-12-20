# Variante simple de problemă + soluție (realizabile într-o zi)

> Toate cele 3 variante au fost gândite ca **mock-up/demo funcțional într-o singură zi**, cu date deja accesibile (INS/TEMPO) și fără infrastructură complicată (fără backend complex, conturi, plăți sau SMS real).

---

## Varianta 1 — „Topul comunelor care îmbătrânesc” (recomandată: cea mai simplă și cea mai direct demografică)

### Problema
Deși îmbătrânirea se vede la nivel de județ (65+ : **20,27% → 23,97%**), **nu se știe care comune sunt cele mai afectate**, deci nu se poate ținti intervenția. Din datele TEMPO pe localități (POP108D), în 2024:

| Comună | 65+ în 2014 | 65+ în 2024 | Creștere |
|---|---:|---:|---:|
| Stănești | 34,0% | **40,5%** | +6,5 pp |
| Glăvile | 33,7% | **40,0%** | +6,3 pp |
| Boișoara | 26,8% | **39,2%** | **+12,4 pp** |
| Runcu | 31,9% | 37,4% | +5,5 pp |
| Orlești | 26,5% | 36,5% | +9,9 pp |
| Scundu | 26,7% | 36,2% | +9,5 pp |

- **Muntele & Horea-Șerban (2024):** zonele rurale subcarpatice din Oltenia intră în clasele cele mai degradate de îmbătrânire.
- **Șoșea (2022):** îmbătrânirea afectează mai puternic mediul rural și cere soluții locale.
- **Popa-Nedelcu et al. (2024):** îmbătrânirea populației Vâlcea este evidentă, iar serviciile sunt deficitare.

### Soluția programatică (o zi)
Mini-site/aplicație web statică „**Vâlcea 65+ — top comunale**”:
- clasament interactiv al **tuturor celor 89 de localități** din Vâlcea după ponderea 65+ în 2024 și după **creșterea 2014→2024**;
- grafic cu bare pentru top 10 (Chart.js);
- filtre: „doar comune” / „doar orașe”, sortare, căutare;
- opțional: aceeași pagină pentru indicele de îmbătrânire (65+ / 0–14).

### De ce se poate face în o zi
- Datele au fost deja testate: **POP108D se descarcă în ~1 secundă**, 2,4 MB, 36.592 rânduri, 89 localități, 2014 + 2024.
- Script Python (csv → indicatori pe localitate → JSON): **1–2 h**.
- HTML + JS + Chart.js (un singur fișier): **2–3 h**.
- Screenshot-uri + text pentru raport/mockup: **1 h**.
- **Total: 4–6 h.**

### Riscuri / note
- POP108D este populația **după domiciliu** (nu rezidentă) – de menționat explicit în lucrare.
- Fără hartă geografică reală decât dacă găsești rapid un GeoJSON cu comunele Vâlcea; clasamentul + graficele sunt suficiente pentru demo.
- Nu include serviciile (medici, școli) – varianta „completă” din `PROBLEMA_SOLUTIE.md` rămâne pentru proiectul mai mare.

---

## Varianta 2 — „TeleMed Vâlcea: ghidul RMN/CT” (legată direct de studiul pe Vâlcea)

### Problema
Studiul Popa-Nedelcu et al. (2024) arată că **investigațiile RMN și CT sunt de ~3 ori mai mici decât media națională** în Vâlcea, din cauza lipsei de personal specializat și echipamente. Pacientul (mulți vârstnici, cu boli degenerative/oncologice) **nu are o sursă simplă** ca să afle unde poate face investigația, ce documente îi trebuie și cât de departe trebuie să meargă.

### Soluția programatică (o zi)
Aplicație web statică cu 2 pași:
1. ce investigație vrei (RMN / CT);
2. de unde pleci (localitatea ta);

→ listă de centre (în Vâlcea + orașe apropiate: Râmnicu Vâlcea, Drăgășani, Craiova, Sibiu, Pitești), cu adresă, telefon, link hartă, distanță aproximativă, documente necesare (bilet de trimitere, card de sănătate, CI) și notă „**verificați telefonic disponibilitatea**”.
- buton „Cere programare” care salvează cererea în browser (mock) – demonstrează fluxul.

### De ce se poate face în o zi
- 10–15 de centre adunate manual de pe site-urile spitalelor/clinicilor: **1–2 h**;
- JSON + HTML/CSS/JS cu card-uri, filtre și link `tel:` / Google Maps: **2–3 h**;
- testare + screenshot: **1 h**.
- **Total: 4–6 h.**

### Riscuri / note
- Datele de contact se pot schimba – marchează clar „**demo, informații orientative**”.
- Nu e o soluție „demografică” în sens strict, ci o soluție la o consecință a îmbătrânirii și a sistemului sanitar deficitar.
- Variantă și mai sigură: doar spitalele publice din Vâlcea + 2–3 centre mari din Craiova/Sibiu.

---

## Varianta 3 — „Vârstnicul Singur: butonul zilnic «Sunt bine»”

### Problema
**23,97%** dintre locuitorii județului au 65+ ani, iar îmbătrânirea este mai accentuată în mediul rural (Muntele & Horea-Șerban, Șoșea). Studiul Popa-Nedelcu et al. (2024) arată servicii insuficiente de îngrijire la domiciliu și recomandă **echipe de îngrijire la domiciliu**. Persoana vârstnică singură nu are un mod simplu de a-și semnala zilnic prezența; dacă pățește ceva, nimeni nu observă la timp.

### Soluția programatică (o zi)
Prototip web/PWA cu:
- **buton mare „Sunt bine”** (check-in zilnic) pentru vârstnic;
- setări simple pentru aparținător: nume, ora limită, persoană de contact;
- **panou cu 3 stări**: verde (check-in făcut), galben (se apropie ora), roșu (check-in lipsă → alertă);
- alerta este **simulată** în demo (afișată în pagină); opțional, trimitere reală de email prin Formspree.
- datele se salvează local (`localStorage`), fără cont și fără server.

### De ce se poate face în o zi
- wireframe + text: **1 h**;
- HTML/CSS/JS cu buton mare, setări, stări și alertă simulată: **3–4 h**;
- opțional service worker/PWA + iconițe: **1 h**;
- testare + capturi: **1 h**.
- **Total: 5–6 h.**

### Riscuri / note
- Nu este dispozitiv medical și nu înlocuiește un serviciu real; partea de SMS/email/verificare periodică ar cere backend + cron.
- Persoanele vârstnice pot avea dificultăți cu tehnologia – de menționat în discuție.
- În schimb, este **foarte vizuală** pentru prezentare și se leagă direct de îmbătrânire, izolare și îngrijirea la domiciliu.

---

## Bonus rapid (opțional) — „Ghidul familiei tinere din Vâlcea”

- **Problema:** natalitatea a scăzut de la **8,16‰ (2014) la 5,77‰ (2024)**, iar studiul Popa-Nedelcu vorbește de „criză” a natalității și de nevoia de sprijin pentru familiile tinere.
- **Soluția într-o zi:** mini-site cu întrebări („Ce vârstă are copilul? Ce sprijin cauți?”) → beneficii (alocație, indemnizație, stimulent de inserție) + link-uri oficiale + listă de creșe/grădinițe/pediatri din Vâlcea.
- **Risc:** informațiile legislative trebuie verificate și actualizate; fără date oficiale la zi, rămâne demo.

---

## Comparație rapidă

| Variantă | Cât de ușor | Timp | Date gata? | Impact vizual | Risc principal |
|---|---|---|---|---|---|
| 1. Topul comunelor 65+ | ⭐⭐⭐⭐⭐ | 4–6 h | Da (POP108D) | Mare (clasament, grafice) | datele sunt după domiciliu |
| 2. TeleMed Vâlcea (RMN/CT) | ⭐⭐⭐ | 4–6 h | Nu (listă manuală) | Mediu | acuratețea datelor de contact |
| 3. Vârstnicul Singur | ⭐⭐⭐⭐ | 5–6 h | Da (design + demo) | Foarte mare | alertă doar simulată |
| Bonus: Ghidul familiei tinere | ⭐⭐ | 4–5 h | Nu (legislație) | Mediu | informații legislative |
