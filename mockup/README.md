# Mock-up – Vâlcea 65+ · panou de proximitate

Inspirat de estetica **medical UI design** (Pinterest: *medical UI design*): paletă calmă alb–teal–albastru, carduri rotunjite cu umbre fine, ierarhie vizuală clară, indicatori KPI sus, hartă + listă + detaliu, previzualizare pe tablete dedicate și nota de transparență privind datele.

## Fișiere

| Fișier | Conținut |
|---|---|
| `valcea65_mockup.html` | mock-up interactiv (deschide în browser; pinii și lista sunt clicabile, filtrele funcționează) |
| `valcea65_mockup.css` | stilurile mock-up-ului, în fișier separat (legat prin `<link>` din HTML) |
| `valcea65_mockup_preview.png` | captură completă a ecranului (pentru raport / slide-uri) |
| `valcea65_mockup.pdf` | versiunea PDF a mock-up-ului (pentru anexe) |
| `PROBLEMA_SOLUTIE.md` | formularea problemei și descrierea soluției |
| `SOLUTIE.md` | soluția unică propusă (panou de prioritate + tabletă dedicată cu check-in zilnic) și cifrele pe comune (POP108D) |

## Ce arată mock-up-ul

1. **KPI** – ponderea populației de 65+ ani (23,97%), vârsta mediană (48,11 ani), indicele de îmbătrânire (183,83) și numărul de comune prioritare.
2. **Hartă de prioritate** – pinii celor 6 comune din top (Stănești, Glăvile, Boișoara, Runcu, Orlești, Scundu), cu filtre „65+ ≥ 39%” și „creștere ≥ 10 pp”.
3. **Listă + fișă comună** – ponderea 65+ în 2014 vs. 2024, creșterea în puncte procentuale, direcții de intervenție (echipă mobilă, transport sanitar, centru de zi / telemedicină).
4. **Comparație 2014 → 2024** – bare pentru fiecare comună din top.
5. **Dispozitivele dedicate din teren** – două tablete pe care rulează strict aplicația Vâlcea 65+ (mod kiosk): **tableta vârstnicului** (touchscreen cu butonul „Sunt bine” + butoane fizice „Sunt bine”, „Ajutor”, „Asistență”) și **tableta echipei mobile** (traseul zilei + butoane fizice „Hartă”, „Check-in”, „Apel”). Fiecare vârstnic primește acasă tableta dedicată, cu alertă către aparținător dacă nu se înregistrează check-in-ul.

## Date și limitări

- Valorile demografice pentru comune (ponderea 65+ în 2014 și 2024) provin din **INS/TEMPO – POP108D** (populație după domiciliu) și sunt preluate din analiza proiectului (`SOLUTIE.md`).
- Indicatorii județeni afișați în KPI sunt cei calculați în `calcul/ProiectDemografie_Valcea_2014_2024.xlsx` (populație rezidentă, POP106A).
- Scorul de prioritate, recomandările de servicii și funcționalitățile de alocare sunt **ilustrative** (mock-up), urmează a fi validate cu DSP/CAS Vâlcea și date OpenStreetMap.

## Regenerare capturi

```powershell
$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$url = "file:///" + ((Resolve-Path "mockup\valcea65_mockup.html").Path -replace '\\','/')
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,2260 --screenshot="mockup\valcea65_mockup_preview.png" $url
& $edge --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="mockup\valcea65_mockup.pdf" $url
```
