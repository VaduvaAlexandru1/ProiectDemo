# -*- coding: utf-8 -*-
"""Foi: Varsta (medie/mediană), Verificari, Rezultate (sinteză), Proiect (copertă)."""
from .stiluri import (
    AL_C, AL_L, AL_R, AL_WRAP, BORDER, BORDER_TOTAL, F_BOLD, F_HDR, F_NOTE, F_NORM,
    F_SUB, F_WARN, FILL_HDR, FILL_KEY, FILL_SEC, FILL_TOT, FILL_WARN, FMT_2, FMT_3,
    FMT_INT, header, note, put, section, title, widths,
)
from .foi_baza import GRUPE_VARSTA, citeste_csv


def _add_varsta_block(ws, r0, label, pop_col):
    section(ws, r0, f"Bloc calcul – {label}", 7)
    header(ws, r0 + 1, 1, [
        "Vârsta (ani; 85 = 85+)", "Populație", "Cumulat", "Cumulat înainte",
        "Flag mediană", "Mijloc interval", "Mijloc × Populație",
    ])
    first = r0 + 2
    last = first + 85
    total_row = last + 2
    half_row = total_row + 1
    pos_row = total_row + 2
    mean_row = total_row + 3
    median_row = total_row + 4
    for age in range(0, 86):
        r = first + age
        put(ws, r, 1, age, fmt=FMT_INT, align=AL_R)
        put(ws, r, 2, f"=Populatie!{pop_col}{6 + age}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"=SUM($B${first}:B{r})", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=C{r}-B{r}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 5, f"=IF(AND(C{r}>=$B${half_row},D{r}<$B${half_row}),1,0)", fmt="0", align=AL_C)
        put(ws, r, 6, f"=IF(A{r}=85,87.5,A{r}+0.5)", fmt=FMT_2, align=AL_R)
        put(ws, r, 7, f"=B{r}*F{r}", fmt="#,##0.0", align=AL_R)
    put(ws, total_row, 1, "Total populație", font=F_BOLD, border=None)
    put(ws, total_row, 2, f"=SUM(B{first}:B{last})", font=F_BOLD, fmt=FMT_INT, align=AL_R)
    put(ws, half_row, 1, "Jumătate din populație (50%)", border=None)
    put(ws, half_row, 2, f"=B{total_row}/2", fmt=FMT_2, align=AL_R)
    put(ws, pos_row, 1, "Poziția rândului median (MATCH)", border=None)
    put(ws, pos_row, 2, f"=MATCH(1,E{first}:E{last},0)", fmt=FMT_INT, align=AL_R)
    put(ws, mean_row, 1, "Vârsta medie (ani)", font=F_BOLD, fill=FILL_KEY)
    put(ws, mean_row, 2, f"=SUM(G{first}:G{last})/B{total_row}", font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
    put(ws, median_row, 1, "Vârsta mediană (ani)", font=F_BOLD, fill=FILL_KEY)
    put(ws, median_row, 2,
        f"=INDEX(A{first}:A{last},B{pos_row})+(B{half_row}-INDEX(D{first}:D{last},B{pos_row}))"
        f"/INDEX(B{first}:B{last},B{pos_row})",
        font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
    return {
        "mean": f"B{mean_row}",
        "median": f"B{median_row}",
        "total": f"B{total_row}",
        "half": f"B{half_row}",
        "pos": f"B{pos_row}",
    }


def build_varsta(wb, ref):
    ws = wb.create_sheet("Varsta")
    title(ws, "Vârsta medie și vârsta mediană a populației rezidente – județul Vâlcea, 2014 vs. 2024", 7)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelul POP106A (populație rezidentă la 1 iulie), descărcat 20.12.2026. "
         "Toate calculele de mai jos sunt formule Excel.", 7, height=26)

    section(ws, 4, "Rezumat – vârsta medie și vârsta mediană", 7)
    header(ws, 5, 1, ["Indicator", "2014", "2024", "Metodă"])
    labels = [
        (6, "Vârsta medie (ani) – Total", "Σ(mijloc × P) / ΣP; mijloc = x + 0,5 pentru 0–84 ani, 87,5 pentru 85+"),
        (7, "Vârsta medie (ani) – Masculin", "idem, populația masculină"),
        (8, "Vârsta medie (ani) – Feminin", "idem, populația feminină"),
        (9, "Vârsta mediană (ani) – Total", "interpolare liniară la 50% din populația cumulată"),
        (10, "Vârsta mediană (ani) – Masculin", "idem, populația masculină"),
        (11, "Vârsta mediană (ani) – Feminin", "idem, populația feminină"),
    ]
    for r, label, metoda in labels:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 4, metoda, font=F_NOTE, align=AL_L)

    blocks = [
        ("2014 – Total", "D", 2014, "Total"),
        ("2014 – Masculin", "C", 2014, "Masculin"),
        ("2014 – Feminin", "B", 2014, "Feminin"),
        ("2024 – Total", "G", 2024, "Total"),
        ("2024 – Masculin", "F", 2024, "Masculin"),
        ("2024 – Feminin", "E", 2024, "Feminin"),
    ]
    results = {}
    r0 = 14
    for label, pop_col, year, sex in blocks:
        results[(year, sex)] = _add_varsta_block(ws, r0, f"{label} (POP106A, 1 iulie)", pop_col)
        r0 += 95
    for i, sex in enumerate(["Total", "Masculin", "Feminin"]):
        r_mean = 6 + i
        r_med = 9 + i
        put(ws, r_mean, 2, f"={results[(2014, sex)]['mean']}", font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
        put(ws, r_mean, 3, f"={results[(2024, sex)]['mean']}", font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
        put(ws, r_med, 2, f"={results[(2014, sex)]['median']}", font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
        put(ws, r_med, 3, f"={results[(2024, sex)]['median']}", font=F_BOLD, fill=FILL_KEY, fmt=FMT_2, align=AL_R)
    note(ws, 12,
         "Metodă: vârsta medie = Σ(mijlocul intervalului × populație) / Σ populație (mijloc = x + 0,5 pentru 0–84 ani; 87,5 ani pentru 85+). "
         "Vârsta mediană = vârsta la care populația cumulată atinge 50% din total, cu interpolare liniară în vârsta singulară.", 7)
    ref["varsta_mean"] = {sex: ("Varsta", f"B{6 + i}", f"C{6 + i}") for i, sex in enumerate(["Total", "Masculin", "Feminin"])}
    ref["varsta_median"] = {sex: ("Varsta", f"B{9 + i}", f"C{9 + i}") for i, sex in enumerate(["Total", "Masculin", "Feminin"])}
    widths(ws, {"A": 36, "B": 16, "C": 16, "D": 34, "E": 12, "F": 14, "G": 18})
    ws.freeze_panes = "A6"
    return ws


def build_verificari(wb, ref):
    ws = wb.create_sheet("Verificari")
    title(ws, "Verificări încrucișate – surse oficiale de control vs. calculele din POP106A / POP201I / POP201H", 8)
    note(ws, 2,
         "Toate verificările sunt formule Excel. Surse oficiale de control: POP109A (vârsta medie), POP113A (vârsta mediană), "
         "POP203B (rate de fertilitate pe medii). Fișierele brute sunt în foile cu același nume.", 8, height=26)

    # 1. POP201I vs POP201H
    section(ws, 4, "1. POP201I (deduplicat) vs. POP201H – total născuți-vii", 8)
    header(ws, 5, 1, ["An", "Total POP201I (fără subgrupele 50+ ale tatălui)", "Total POP201H", "Diferență"])
    for r, year, bi, bh in [(6, 2014, "B14", "D19"), (7, 2024, "C14", "G19")]:
        put(ws, r, 1, year, fmt="0", align=AL_C)
        put(ws, r, 2, f"=Nasteri!{bi}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"=Nasteri!{bh}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}-C{r}", fmt=FMT_INT, align=AL_R)

    # 2. POP109A
    rows106 = citeste_csv("POP106A_populatie_rezidenta_valcea_2014_2024.csv")
    last106 = len(rows106)
    section(ws, 9, "2. POP109A – vârsta medie oficială pe sexe × mediu vs. calcul din POP106A", 8)
    header(ws, 10, 1, ["An", "Sex", "Mediu", "Vârstă medie oficială POP109A (ani)",
                       "Vârstă medie calculată din POP106A (ani)", "Diferență (calcul − oficial)",
                       "Abatere absolută (ani)"])
    for i, raw_r in enumerate(range(2, 10)):
        r = 11 + i
        put(ws, r, 1, f"=POP109A!D{raw_r}", fmt="0", align=AL_C)
        put(ws, r, 2, f"=POP109A!A{raw_r}", align=AL_L)
        put(ws, r, 3, f"=POP109A!B{raw_r}", align=AL_L)
        put(ws, r, 4, f"=POP109A!F{raw_r}", fmt=FMT_2, align=AL_R)
        put(ws, r, 5,
            f"=SUMPRODUCT((POP106A!$H$2:$H${last106}=1)*(POP106A!$E$2:$E${last106}=$A{r})"
            f"*(POP106A!$B$2:$B${last106}=$B{r})*(POP106A!$C$2:$C${last106}=$C{r})"
            f"*POP106A!$J$2:$J${last106}*POP106A!$G$2:$G${last106})"
            f"/SUMIFS(POP106A!$G:$G,POP106A!$H:$H,1,POP106A!$E:$E,$A{r},POP106A!$B:$B,$B{r},POP106A!$C:$C,$C{r})",
            fmt=FMT_3, align=AL_R)
        put(ws, r, 6, f"=E{r}-D{r}", fmt=FMT_3, align=AL_R)
        put(ws, r, 7, f"=ABS(F{r})", fmt=FMT_3, align=AL_R)
    put(ws, 19, 1, "Abatere maximă absolută (ani)", font=F_BOLD, border=None)
    put(ws, 19, 7, "=MAX(G11:G18)", font=F_BOLD, fmt=FMT_3, align=AL_R)

    # 3. POP203B
    rows203 = citeste_csv("POP203B_rata_fertilitate_valcea_2014_2024.csv")
    idx203 = {}
    for i, row in enumerate(rows203[1:], start=2):
        idx203[(str(row[3]), row[0], row[1])] = i
    section(ws, 21,
            "3. POP203B – rate oficiale de fertilitate pe medii, ponderate cu populația feminină, vs. ratele calculate din POP201I / POP106A", 8)
    header(ws, 22, 1, ["An", "Grupa de vârstă", "Rată oficială ponderată POP203B (‰)", "Rată calculată (‰)",
                       "Diferență (oficial ponderat − calcul)", "Abatere absolută (‰)",
                       "P_f Urban (femei în grupă)", "P_f Rural (femei în grupă)"])
    for yi, year in enumerate((2014, 2024)):
        for g in range(7):
            r = 23 + yi * 7 + g
            lo = 15 + 5 * g
            hi = 19 + 5 * g
            label = f"{lo}-{hi}"
            raw_age = f"Varsta mamei {label} ani"
            ru = idx203[(str(year), "Urban", raw_age)]
            rr = idx203[(str(year), "Rural", raw_age)]
            put(ws, r, 1, year, fmt="0", align=AL_C)
            put(ws, r, 2, label, align=AL_L)
            for col, res in [(7, "Urban"), (8, "Rural")]:
                L = "G" if col == 7 else "H"
                put(ws, r, col,
                    f'=SUMIFS(POP106A!$G:$G,POP106A!$H:$H,1,POP106A!$B:$B,"Feminin",'
                    f'POP106A!$E:$E,{year},POP106A!$C:$C,"{res}",'
                    f'POP106A!$I:$I,">="&{lo},POP106A!$I:$I,"<="&{hi})',
                    fmt=FMT_INT, align=AL_R)
            put(ws, r, 3, f"=(POP203B!$F${ru}*G{r}+POP203B!$F${rr}*H{r})/(G{r}+H{r})", fmt=FMT_3, align=AL_R)
            calc_col = "D" if year == 2014 else "G"
            put(ws, r, 4, f"=Natalitate!{calc_col}{28 + g}", fmt=FMT_3, align=AL_R)
            put(ws, r, 5, f"=C{r}-D{r}", fmt=FMT_3, align=AL_R)
            put(ws, r, 6, f"=ABS(E{r})", fmt=FMT_3, align=AL_R)
    put(ws, 37, 1, "Abatere maximă absolută (‰)", font=F_BOLD, border=None)
    put(ws, 37, 6, "=MAX(F23:F36)", font=F_BOLD, fmt=FMT_3, align=AL_R)

    # 4. POP113A
    section(ws, 39,
            "4. POP113A – vârsta mediană oficială (1 ianuarie, pe sexe) vs. calculul din POP106A (1 iulie)", 8)
    header(ws, 40, 1, ["An", "Sex", "Mediană oficială POP113A (ani; 1 ianuarie)",
                       "Mediană calculată POP106A (ani; 1 iulie)", "Diferență (calcul − oficial)",
                       "Abatere absolută (ani)"])
    med_cells = {
        (2014, "Masculin"): "Varsta!B10",
        (2014, "Feminin"): "Varsta!B11",
        (2024, "Masculin"): "Varsta!C10",
        (2024, "Feminin"): "Varsta!C11",
    }
    raw113 = citeste_csv("POP113A_varsta_mediana_valcea_2014_2024.csv")
    for i, row in enumerate(raw113[1:]):
        raw_r = 2 + i
        r = 41 + i
        year = int(row[2])
        sex = row[0]
        put(ws, r, 1, f"=POP113A!C{raw_r}", fmt="0", align=AL_C)
        put(ws, r, 2, f"=POP113A!A{raw_r}", align=AL_L)
        put(ws, r, 3, f"=POP113A!E{raw_r}", fmt=FMT_2, align=AL_R)
        put(ws, r, 4, f"={med_cells[(year, sex)]}", fmt=FMT_2, align=AL_R)
        put(ws, r, 5, f"=D{r}-C{r}", fmt=FMT_2, align=AL_R)
        put(ws, r, 6, f"=ABS(E{r})", fmt=FMT_2, align=AL_R)
    put(ws, 45, 1, "Abatere maximă absolută (ani)", font=F_BOLD, border=None)
    put(ws, 45, 6, "=MAX(F41:F44)", font=F_BOLD, fmt=FMT_2, align=AL_R)
    note(ws, 47,
         "Interpretare: POP109A este și ea calculată pe populația rezidentă la 1 iulie (diferențe doar de rotunjire/metodă); "
         "POP113A are data de referință 1 ianuarie, de aceea diferă ușor de calculul din POP106A (1 iulie); "
         "POP203B este rotunjit la o zecimală, iar ponderarea pe medii apropie ratele oficiale de cele calculate din POP201I/POP106A.", 8,
         height=42)
    widths(ws, {"A": 42, "B": 26, "C": 24, "D": 28, "E": 24, "F": 20, "G": 24, "H": 24})
    return ws


def _link(ws, row, col, sheet, cell, fmt, bold=False, fill=None):
    put(ws, row, col, f"={sheet}!{cell}", fmt=fmt, align=AL_R, bold=bold, fill=fill,
        border=BORDER_TOTAL if fill == FILL_KEY else BORDER)


def build_rezultate(wb, ref):
    ws = wb.create_sheet("Rezultate")
    title(ws, "Rezultate – județul Vâlcea, 2014 vs. 2024 (sinteză)", 5)
    note(ws, 2,
         "Toate valorile din această foaie sunt legături (formule Excel) către foile de calcul: Natalitate, Mortalitate, Structura, Varsta. "
         "Surse: INS – TEMPO-online / API INS+, tabelele POP106A, POP201I, POP201H, POP206K (verificări POP109A, POP113A, POP203B), descărcate 20.12.2026.", 5, height=30)

    def hdr(row):
        header(ws, row, 1, ["Indicator", "2014", "2024", "Unitate", "Formulă / observație"])

    # a)
    section(ws, 4, "a) Rata generală de natalitate", 5)
    hdr(5)
    for r, label, sheet, c14, c24, unit, obs in [
        (6, "Născuți-vii (N)", "Natalitate", "B6", "C6", "persoane", "POP201H – total"),
        (7, "Populație rezidentă (P)", "Natalitate", "B7", "C7", "persoane", "POP106A – 1 iulie"),
    ]:
        put(ws, r, 1, label, align=AL_L)
        _link(ws, r, 2, sheet, c14, FMT_INT)
        _link(ws, r, 3, sheet, c24, FMT_INT)
        put(ws, r, 4, unit, align=AL_L)
        put(ws, r, 5, obs, font=F_NOTE, align=AL_L)
    put(ws, 8, 1, "Rata generală de natalitate (RGN)", bold=True)
    _link(ws, 8, 2, "Natalitate", "B8", FMT_3, bold=True, fill=FILL_KEY)
    _link(ws, 8, 3, "Natalitate", "C8", FMT_3, bold=True, fill=FILL_KEY)
    put(ws, 8, 4, "‰", align=AL_L)
    put(ws, 8, 5, "N / P × 1000", font=F_NOTE, align=AL_L)

    # b)
    section(ws, 10, "b) Rate specifice de natalitate pe grupe de vârstă (15–49 ani)", 5)
    hdr(11)
    for g in range(7):
        r = 12 + g
        put(ws, r, 1, f"{15 + 5 * g}-{19 + 5 * g} ani", align=AL_L)
        _link(ws, r, 2, "Natalitate", f"D{12 + g}", FMT_3)
        _link(ws, r, 3, "Natalitate", f"H{12 + g}", FMT_3)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "N_g / P_g(total) × 1000", font=F_NOTE, align=AL_L)

    # c)
    section(ws, 20, "c) Rate de fertilitate feminină specifice pe grupe cincinale (15–49 ani)", 5)
    hdr(21)
    for g in range(7):
        r = 22 + g
        put(ws, r, 1, f"{15 + 5 * g}-{19 + 5 * g} ani", align=AL_L)
        _link(ws, r, 2, "Natalitate", f"D{28 + g}", FMT_3)
        _link(ws, r, 3, "Natalitate", f"G{28 + g}", FMT_3)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "N_g / F_g × 1000", font=F_NOTE, align=AL_L)
    put(ws, 29, 1, "TFR orientativ", font=F_BOLD)
    _link(ws, 29, 2, "Natalitate", "B35", FMT_3, bold=True, fill=FILL_KEY)
    _link(ws, 29, 3, "Natalitate", "C35", FMT_3, bold=True, fill=FILL_KEY)
    put(ws, 29, 4, "copii/femeie", align=AL_L)
    put(ws, 29, 5, "Σ(R_f) × 5 / 1000", font=F_NOTE, align=AL_L)

    # d)
    section(ws, 31, "d) Contribuțiile născuților-vii din populația feminină căsătorită / necăsătorită", 5)
    hdr(32)
    for r, label, src in [(33, "Mame căsătorite – contribuție", "B40"), (34, "Mame necăsătorite – contribuție", "B41")]:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f"=Natalitate!{src}", align=AL_C, font=F_WARN, fill=FILL_WARN)
        put(ws, r, 3, f"=Natalitate!{src.replace('B', 'C')}", align=AL_C, font=F_WARN, fill=FILL_WARN)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "Tabel indisponibil în TEMPO-online (starea civilă a mamei) – de completat", font=F_NOTE, align=AL_L)
    put(ws, 35, 1, "Notă: rubrica d) nu poate fi calculată din TEMPO-online; nu se inventează valori.", font=F_WARN, border=None)

    # e)
    section(ws, 37, "e) Rata generală de mortalitate pe sexe", 5)
    hdr(38)
    for r, label, src in [(39, "Masculin", "D6"), (40, "Feminin", "D7"), (41, "Total", "D8")]:
        put(ws, r, 1, label, align=AL_L, bold=(label == "Total"))
        _link(ws, r, 2, "Mortalitate", src, FMT_3)
        _link(ws, r, 3, "Mortalitate", src.replace("D", "G"), FMT_3)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "D_sex / P_sex × 1000", font=F_NOTE, align=AL_L)

    # f)
    section(ws, 43, "f) Rate specifice de mortalitate pe grupe de vârstă (total populație)", 5)
    hdr(44)
    for g, label in enumerate(GRUPE_VARSTA):
        r = 45 + g
        put(ws, r, 1, label, align=AL_L)
        _link(ws, r, 2, "Mortalitate", f"D{12 + g}", FMT_3)
        _link(ws, r, 3, "Mortalitate", f"I{12 + g}", FMT_3)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "D_g / P_g × 1000 (ratele pe sexe: foaia Mortalitate)", font=F_NOTE, align=AL_L)

    # g)
    section(ws, 64, "g) Contribuțiile sexelor la rata generală de mortalitate", 5)
    hdr(65)
    for r, label, src in [(66, "Masculin", "B33"), (67, "Feminin", "B34")]:
        put(ws, r, 1, label, align=AL_L)
        _link(ws, r, 2, "Mortalitate", src, FMT_3)
        _link(ws, r, 3, "Mortalitate", src.replace("B", "C"), FMT_3)
        put(ws, r, 4, "‰", align=AL_L)
        put(ws, r, 5, "D_sex / P_total × 1000", font=F_NOTE, align=AL_L)
    put(ws, 68, 1, "Total contribuții (= RGM total)", bold=True)
    _link(ws, 68, 2, "Mortalitate", "B35", FMT_3, bold=True, fill=FILL_KEY)
    _link(ws, 68, 3, "Mortalitate", "C35", FMT_3, bold=True, fill=FILL_KEY)
    put(ws, 68, 4, "‰", align=AL_L)
    put(ws, 68, 5, "Σ contribuții sexe", font=F_NOTE, align=AL_L)

    # h) - l)
    section(ws, 70, "h)–l) Structura populației și îmbătrânirea demografică", 5)
    hdr(71)
    for r, label, src, unit, formula in [
        (72, "h) Ponderea populației vârstnice (65+)", "B14", "%", "P65+ / P × 100"),
        (73, "h) Ponderea populației tinere (0–14)", "B15", "%", "P0–14 / P × 100"),
        (74, "i) Indicele de îmbătrânire demografică", "B16", "vârstnici la 100 tineri", "P65+ / P0–14 × 100"),
        (75, "j) Indicele de senioritate", "B17", "vârstnici la 100 persoane 15–64", "P65+ / P15–64 × 100"),
        (76, "k) Raportul de dependență al populației tinere", "B18", "0–14 la 100 persoane 15–64", "P0–14 / P15–64 × 100"),
        (77, "l) Raportul de dependență al populației vârstnice", "B19", "65+ la 100 persoane 15–64", "P65+ / P15–64 × 100"),
    ]:
        put(ws, r, 1, label, align=AL_L)
        _link(ws, r, 2, "Structura", src, FMT_3)
        _link(ws, r, 3, "Structura", src.replace("B", "C"), FMT_3)
        put(ws, r, 4, unit, align=AL_L)
        put(ws, r, 5, formula, font=F_NOTE, align=AL_L)

    # vârsta medie și mediană
    section(ws, 79, "Vârsta medie și vârsta mediană", 5)
    hdr(80)
    for r, label, src, obs in [
        (81, "Vârsta medie – Total", "B6", "Σ(mijloc × P) / ΣP – POP106A"),
        (82, "Vârsta medie – Masculin", "B7", "idem"),
        (83, "Vârsta medie – Feminin", "B8", "idem"),
        (84, "Vârsta mediană – Total", "B9", "interpolare liniară la 50% – POP106A"),
        (85, "Vârsta mediană – Masculin", "B10", "idem"),
        (86, "Vârsta mediană – Feminin", "B11", "idem"),
    ]:
        put(ws, r, 1, label, align=AL_L)
        _link(ws, r, 2, "Varsta", src, FMT_2)
        _link(ws, r, 3, "Varsta", src.replace("B", "C"), FMT_2)
        put(ws, r, 4, "ani", align=AL_L)
        put(ws, r, 5, obs, font=F_NOTE, align=AL_L)

    note(ws, 88, "Toate valorile din această foaie sunt formule care leagă foile de calcul; nimic nu este transcris manual.", 5)
    widths(ws, {"A": 52, "B": 14, "C": 14, "D": 26, "E": 52})
    ws.freeze_panes = "A4"
    return ws


def build_proiect(wb):
    ws = wb.create_sheet("Proiect")
    title(ws, "Proiect Demografie – județul Vâlcea, 2014 vs. 2024", 3)
    rows = [
        ("Echipa", "Vaduva Alexandru, Tudor Sebastian"),
        ("Disciplina", "Demografie – Facultatea de Cibernetică, Statistică și Informatică Economică, ASE București, anul universitar 2025–2026, semestrul 1"),
        ("Unitatea teritorială", "Județul Vâlcea"),
        ("Anii analizați", "2014 și 2024"),
        ("Sursa datelor", "INS – TEMPO-online / API public INS+ (https://api-ins.gov2.ro), descărcat 20.12.2026"),
        ("Populația de referință", "Populație rezidentă, 1 iulie (POP106A)"),
        ("Tabele folosite", "POP106A, POP201I, POP201H, POP206K; verificări: POP109A, POP113A, POP203B"),
        ("Observație", "Indicatorul d) (contribuțiile mamelor căsătorite / necăsătorite) nu poate fi calculat din TEMPO-online – lipsește tabelul cu starea civilă a mamei; este marcat „de completat”."),
        ("Recalculare", "Toate valorile derivate sunt formule Excel. În Excel: Formulas → Calculate Now (F9), sau se rulează calcul/recalculeaza_excel.ps1."),
    ]
    r = 3
    for label, value in rows:
        put(ws, r, 1, label, font=F_HDR, fill=FILL_HDR, align=AL_L)
        put(ws, r, 2, value, align=AL_WRAP)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
        ws.row_dimensions[r].height = 32 if len(value) > 75 else 19
        r += 1
    r += 1
    section(ws, r, "Harta foilor de lucru", 3)
    r += 1
    header(ws, r, 1, ["Foaie", "Rol", "Sursă / observație"])
    r += 1
    sheet_rows = [
        ("POP106A", "Date brute: populația rezidentă pe vârste, sexe, medii (2014, 2024)", "CSV TEMPO / API INS+ (824 rânduri)"),
        ("POP201I", "Date brute: născuți-vii pe vârsta tatălui și mamei", "CSV TEMPO / API INS+; coloană ajutătoare INCLUS_FARA_SUBGRUPE_TATA_50PLUS"),
        ("POP201H", "Date brute: născuți-vii pe sexe și medii", "CSV TEMPO / API INS+"),
        ("POP206K", "Date brute: decese pe sexe și grupe cincinale de vârstă", "CSV TEMPO / API INS+; coloană ajutătoare GRUPA_VARSTA"),
        ("POP109A", "Control: vârsta medie oficială pe sexe × mediu", "CSV TEMPO / API INS+"),
        ("POP113A", "Control: vârsta mediană oficială pe sexe (1 ianuarie)", "CSV TEMPO / API INS+"),
        ("POP203B", "Control: rate oficiale de fertilitate pe medii", "CSV TEMPO / API INS+"),
        ("Populatie", "Agregări POP106A prin SUMIFS: vârste singulare, totaluri pe medii, grupe cincinale", "Formule Excel"),
        ("Nasteri", "Agregări POP201I / POP201H: născuți-vii pe vârsta mamei, sex, mediu", "Formule Excel"),
        ("Decese", "Model seminar 3 („mrtltt”): decese + populație pe grupe de vârstă și sexe, 2014 și 2024", "Formule Excel"),
        ("Natalitate", "Indicatori a), b), c) și d) (d = de completat)", "Formule Excel + grafic curba de fertilitate"),
        ("Mortalitate", "Indicatori e), f), g)", "Formule Excel + grafic curba de mortalitate"),
        ("Structura", "Indicatori h), i), j), k), l)", "Formule Excel"),
        ("Varsta", "Vârsta medie și vârsta mediană (total, masculin, feminin), cu blocuri de calcul transparente", "Formule Excel (POP106A)"),
        ("Verificari", "Verificări încrucișate POP201I–POP201H, POP109A, POP203B, POP113A", "Formule Excel"),
        ("Rezultate", "Sinteza tuturor indicatorilor a)–l) + vârsta medie/mediană (legături către foile de calcul)", "Formule Excel"),
    ]
    for name, role, src in sheet_rows:
        put(ws, r, 1, name, font=F_BOLD, align=AL_L)
        put(ws, r, 2, role, align=AL_WRAP)
        put(ws, r, 3, src, align=AL_WRAP)
        ws.row_dimensions[r].height = 30
        r += 1
    widths(ws, {"A": 24, "B": 72, "C": 58})
    return ws
