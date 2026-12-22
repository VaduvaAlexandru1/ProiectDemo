# Mock-up - Vâlcea 65+ · panou de proximitate

Estetică inspirată din **shadcn/ui**: paletă neutră zinc, carduri albe cu border subțire de 1px și umbră discretă, colțuri mici, butoane/badge-uri/segmented control în stil shadcn, tipografie Inter, fără gradiente. Ierarhie vizuală clară: indicatori KPI sus, hartă + listă + detaliu, comparație 2014 → 2024, previzualizare pe tablete dedicate și nota de transparență privind datele.

## Fișiere

| Fișier | Conținut |
|---|---|
| `valcea65_mockup.html` | structura HTML a mock-up-ului, cu conținutul implicit scris direct în HTML (KPI, pinii hărții, lista comunelor, fișa detaliată, comparația, opțiunile de an) și datele sursă în blocul `<script type="application/json" id="valceaData">` |
| `valcea65_mockup.css` | stilurile mock-up-ului (design inspirat din shadcn/ui: tokens HSL zinc, carduri, grid, responsive, print) |
| `valcea65_mockup.js` | logica interactivă: citește datele din HTML și recalculează pinii, lista, fișa, KPI și comparația doar când se schimbă anii, filtrul, căutarea sau comuna selectată |
| `valcea65_mockup_preview.png` | captură completă a ecranului (pentru raport / slide-uri) |
| `valcea65_mockup.pdf` | versiunea PDF a mock-up-ului (pentru anexe) |
| `PROBLEMA_SOLUTIE.md` | formularea problemei și descrierea soluției |
| `SOLUTIE.md` | soluția unică propusă (panou de prioritate + tabletă dedicată cu check-in zilnic) și cifrele pe comune (POP108D) |

## Ce arată mock-up-ul

1. **Comparație între ani** - selectorii „De la” / „Până la” se populează automat din anii prezenți în date; toate modulele (KPI, hartă, listă, fișă, grafic) se recalculează pentru orice pereche de ani aleasă.
2. **KPI** - ponderea populației de 65+ ani, vârsta mediană, indicele de îmbătrânire și numărul de comune prioritare, pentru anul de comparație ales, cu variația față de anul de referință.
3. **Hartă de prioritate** - pinii celor 6 comune din top (Stănești, Glăvile, Boișoara, Runcu, Orlești, Scundu), cu filtre „65+ ≥ 39%” și „creștere ≥ 10 pp” aplicate intervalului selectat.
4. **Listă + fișă comună** - ponderea 65+ în anul de referință vs. anul de comparație, variația în puncte procentuale, direcții de intervenție (echipă mobilă, transport sanitar, centru de zi / telemedicină).
5. **Comparație între ani (grafic)** - bare pentru fiecare comună din top: anul de referință vs. anul de comparație, cu variația aferentă.
5. **Dispozitivele dedicate din teren** - două tablete pe care rulează strict aplicația Vâlcea 65+ (mod kiosk): **tableta vârstnicului** (touchscreen cu butonul „Sunt bine” + butoane fizice „Sunt bine”, „Ajutor”, „Asistență”) și **tableta echipei mobile** (traseul zilei + butoane fizice „Hartă”, „Check-in”, „Apel”). Fiecare vârstnic primește acasă tableta dedicată, cu alertă către aparținător dacă nu se înregistrează check-in-ul.

## Date și limitări

- Valorile demografice pentru comune (ponderea 65+ pe anii disponibili în sursă) provin din **INS/TEMPO - POP108D** (populație după domiciliu) și sunt preluate din analiza proiectului (`SOLUTIE.md`).
- Indicatorii județeni afișați în KPI sunt cei calculați în `calcul/ProiectDemografie_Valcea_2014_2024.xlsx` (populație rezidentă, POP106A).
- Datele sursă (județ + comune, pe ani) stau în `valcea65_mockup.html`, în blocul `<script type="application/json" id="valceaData">`; conținutul implicit (2014 vs 2024, Stănești) este scris direct în HTML, nu generat de JS la încărcare. Anii disponibili se extrag automat din seriile de date. Pentru a adăuga un an nou, completează valoarea în `values` (la fiecare comună) și în obiectele din `county`; selectorii și toate calculele se actualizează singure.
- Scorul de prioritate, recomandările de servicii și funcționalitățile de alocare sunt **ilustrative** (mock-up), urmează a fi validate cu DSP/CAS Vâlcea și date OpenStreetMap.

## Regenerare capturi

```powershell
$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$url = "file:///" + ((Resolve-Path "mockup\valcea65_mockup.html").Path -replace '\\','/')
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,2380 --screenshot="mockup\valcea65_mockup_preview.png" $url
& $edge --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="mockup\valcea65_mockup.pdf" $url
```
