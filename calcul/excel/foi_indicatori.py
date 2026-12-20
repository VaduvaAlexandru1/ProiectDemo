# -*- coding: utf-8 -*-
"""Foi de indicatori: Natalitate (a–d), Mortalitate (e–g), Structura (h–l)."""
from openpyxl.chart import LineChart, Reference

from .stiluri import (
    AL_C, AL_L, AL_R, AL_WRAP, BORDER, BORDER_TOTAL, F_BOLD, F_NOTE, F_WARN,
    FILL_KEY, FILL_TOT, FILL_WARN, FMT_2, FMT_3, FMT_INT,
    header, note, put, section, title, widths,
)
from .foi_baza import GRUPE_VARSTA


def build_natalitate(wb, ref):
    ws = wb.create_sheet("Natalitate")
    title(ws, "Indicatori de natalitate și fertilitate – județul Vâlcea, 2014 vs. 2024", 9)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelele POP201I, POP201H (născuți-vii) și POP106A (populație rezidentă), "
         "descărcate 20.12.2026. Toate valorile din această foaie sunt formule Excel care leagă foile Populatie și Nasteri.", 9, height=30)

    # a) RGN
    section(ws, 4, "a) Rata generală de natalitate (RGN) – N / P × 1000", 9)
    header(ws, 5, 1, ["Indicator", "2014", "2024", "Formulă / sursă"])
    put(ws, 6, 1, "Născuți-vii (N)")
    put(ws, 6, 2, "=Nasteri!D19", fmt=FMT_INT, align=AL_R)
    put(ws, 6, 3, "=Nasteri!G19", fmt=FMT_INT, align=AL_R)
    put(ws, 6, 4, "POP201H – total născuți-vii", font=F_NOTE, align=AL_L)
    put(ws, 7, 1, "Populație rezidentă (P)")
    put(ws, 7, 2, "=Populatie!D96", fmt=FMT_INT, align=AL_R)
    put(ws, 7, 3, "=Populatie!G96", fmt=FMT_INT, align=AL_R)
    put(ws, 7, 4, "POP106A – populație rezidentă, 1 iulie", font=F_NOTE, align=AL_L)
    put(ws, 8, 1, "RGN (‰)", font=F_BOLD, fill=FILL_KEY, border=BORDER_TOTAL)
    put(ws, 8, 2, "=B6/B7*1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    put(ws, 8, 3, "=C6/C7*1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    put(ws, 8, 4, "N / P × 1000", font=F_NOTE, align=AL_L)
    ref["rgn"] = ("Natalitate", "B8", "C8")

    # b) rate specifice de natalitate pe grupe de vârstă ale mamei
    section(ws, 10, "b) Rate specifice de natalitate pe grupe de vârstă (15–49 ani) – N_g / P_g(total) × 1000", 9)
    header(ws, 11, 1, [
        "Grupa de vârstă", "N_g 2014", "P_g total 2014", "R_b 2014 (‰)", "Contrib. 2014 (‰)",
        "N_g 2024", "P_g total 2024", "R_b 2024 (‰)", "Contrib. 2024 (‰)",
    ])
    for g in range(7):
        r = 12 + g
        put(ws, r, 1, f"{15 + 5 * g}-{19 + 5 * g}", align=AL_L)
        put(ws, r, 2, f"=Nasteri!B{7 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"=Populatie!D{106 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}/C{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 5, f"=B{r}/Populatie!$D$96*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 6, f"=Nasteri!C{7 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=Populatie!G{106 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 8, f"=F{r}/G{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 9, f"=F{r}/Populatie!$G$96*1000", fmt=FMT_3, align=AL_R)
    r = 19
    put(ws, r, 1, "Total 15–49 ani", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
    for col, val in [
        (2, "=SUM(B12:B18)"), (3, "=SUM(C12:C18)"), (4, f"=B{r}/C{r}*1000"),
        (5, "=SUM(E12:E18)"), (6, "=SUM(F12:F18)"), (7, "=SUM(G12:G18)"),
        (8, f"=F{r}/G{r}*1000"), (9, "=SUM(I12:I18)"),
    ]:
        fmt = FMT_INT if col in (2, 3, 6, 7) else FMT_3
        put(ws, r, col, val, font=F_BOLD, fill=FILL_TOT, fmt=fmt, align=AL_R, border=BORDER_TOTAL)
    ref["b_rata"] = [("Natalitate", f"D{12 + g}", f"H{12 + g}") for g in range(7)]

    # b2) rata de natalitate pe medii
    section(ws, 21, "b2) Rata de natalitate pe medii de rezidență (calcul suplimentar) – N_mediu / P_mediu × 1000", 9)
    header(ws, 22, 1, ["Mediu", "N_mediu 2014", "P_mediu 2014", "R_2014 (‰)",
                       "N_mediu 2024", "P_mediu 2024", "R_2024 (‰)"])
    for r, label, nb, pb, ne, pe in [
        (23, "Urban", "Nasteri!D20", "Populatie!D97", "Nasteri!G20", "Populatie!G97"),
        (24, "Rural", "Nasteri!D21", "Populatie!D98", "Nasteri!G21", "Populatie!G98"),
    ]:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f"={nb}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"={pb}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}/C{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 5, f"={ne}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, f"={pe}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}/F{r}*1000", fmt=FMT_3, align=AL_R)

    # c) fertilitate feminină
    section(ws, 26, "c) Rate de fertilitate feminină specifice pe grupe cincinale (15–49 ani) – N_g / F_g × 1000", 9)
    header(ws, 27, 1, ["Grupa de vârstă", "N_g 2014", "F_g 2014", "R_f 2014 (‰)",
                       "N_g 2024", "F_g 2024", "R_f 2024 (‰)"])
    for g in range(7):
        r = 28 + g
        put(ws, r, 1, f"{15 + 5 * g}-{19 + 5 * g}", align=AL_L)
        put(ws, r, 2, f"=Nasteri!B{7 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"=Populatie!B{106 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}/C{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 5, f"=Nasteri!C{7 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, f"=Populatie!E{106 + g}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}/F{r}*1000", fmt=FMT_3, align=AL_R)
    put(ws, 35, 1, "TFR orientativ (copii/femeie)", font=F_BOLD, fill=FILL_KEY)
    put(ws, 35, 2, "=SUM(D28:D34)*5/1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R)
    put(ws, 35, 3, "=SUM(G28:G34)*5/1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R)
    put(ws, 35, 4, "TFR = Σ(R_f) × 5 / 1000; col. B = 2014, col. C = 2024", font=F_NOTE, align=AL_L)
    put(ws, 36, 1, "Notă: născuții-vii din mame sub 15 ani (11 în 2014 și 14 în 2024) sunt incluși în total, dar nu intră în ratele standard 15–49 ani.", font=F_NOTE, border=None)
    ref["c_rata"] = [("Natalitate", f"D{28 + g}", f"G{28 + g}") for g in range(7)]
    ref["tfr"] = ("Natalitate", "B35", "C35")

    # d) contribuții stare civilă
    section(ws, 38, "d) Contribuțiile născuților-vii din populația feminină căsătorită și necăsătorită la formarea ratei de natalitate", 9)
    header(ws, 39, 1, ["Categorie", "2014", "2024", "Observații"])
    for r, label in [(40, "Mame căsătorite – contribuție (‰)"), (41, "Mame necăsătorite – contribuție (‰)")]:
        put(ws, r, 1, label, font=F_WARN, fill=FILL_WARN)
        put(ws, r, 2, "de completat", font=F_WARN, fill=FILL_WARN, align=AL_C)
        put(ws, r, 3, "de completat", font=F_WARN, fill=FILL_WARN, align=AL_C)
        put(ws, r, 4, "TEMPO-online nu publică născuți-vii pe starea civilă a mamei (lipsește tabelul).", font=F_NOTE, fill=FILL_WARN, align=AL_L)
    note(ws, 42,
         "Rubrica d) rămâne necompletată până la identificarea sursei (Anuarul statistic al României / Mișcarea naturală a populației) "
         "sau confirmarea cu cadrul didactic. Nu se inventează valori.", 9, font=F_WARN, fill=FILL_WARN, height=28)

    # grafic curba de fertilitate
    chart = LineChart()
    chart.title = "Curba de fertilitate feminină (15–49 ani), Vâlcea"
    chart.y_axis.title = "Născuți-vii la 1000 femei"
    chart.x_axis.title = "Grupa de vârstă"
    chart.height = 8.5
    chart.width = 16
    data = Reference(ws, min_col=4, max_col=4, min_row=27, max_row=34)
    chart.add_data(data, titles_from_data=True)
    data2 = Reference(ws, min_col=7, max_col=7, min_row=27, max_row=34)
    chart.add_data(data2, titles_from_data=True)
    cats = Reference(ws, min_col=1, min_row=28, max_row=34)
    chart.set_categories(cats)
    ws.add_chart(chart, "K4")

    widths(ws, {"A": 40, "B": 14, "C": 15, "D": 14, "E": 15, "F": 14, "G": 15, "H": 14, "I": 15})
    return ws


def build_mortalitate(wb, ref):
    ws = wb.create_sheet("Mortalitate")
    title(ws, "Indicatori de mortalitate – județul Vâlcea, 2014 vs. 2024", 11)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelele POP206K (decese) și POP106A (populație rezidentă, 1 iulie), "
         "descărcate 20.12.2026. Toate valorile din această foaie sunt formule Excel care leagă foile Decese și Populatie.", 11, height=30)

    # e) RGM pe sexe
    section(ws, 4, "e) Rata generală de mortalitate pe sexe – D_sex / P_sex × 1000", 11)
    header(ws, 5, 1, ["Sex", "Decese 2014", "Populație 2014", "RGM 2014 (‰)",
                      "Decese 2024", "Populație 2024", "RGM 2024 (‰)"])
    data_e = [
        (6, "Masculin", "Decese!C5", "Decese!F5", "Decese!C26", "Decese!F26"),
        (7, "Feminin", "Decese!D5", "Decese!G5", "Decese!D26", "Decese!G26"),
    ]
    for r, label, dB, pB, dE, pE in data_e:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f"={dB}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"={pB}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}/C{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 5, f"={dE}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, f"={pE}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}/F{r}*1000", fmt=FMT_3, align=AL_R)
    r = 8
    put(ws, r, 1, "Total", font=F_BOLD, fill=FILL_KEY, border=BORDER_TOTAL)
    put(ws, r, 2, "=SUM(B6:B7)", font=F_BOLD, fill=FILL_KEY, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, r, 3, "=SUM(C6:C7)", font=F_BOLD, fill=FILL_KEY, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, r, 4, "=B8/C8*1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    put(ws, r, 5, "=SUM(E6:E7)", font=F_BOLD, fill=FILL_KEY, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, r, 6, "=SUM(F6:F7)", font=F_BOLD, fill=FILL_KEY, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, r, 7, "=E8/F8*1000", font=F_BOLD, fill=FILL_KEY, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    ref["rgm_sex"] = {"Masculin": ("Mortalitate", "D6", "G6"), "Feminin": ("Mortalitate", "D7", "G7")}
    ref["rgm_total"] = ("Mortalitate", "D8", "G8")

    # f) rate specifice pe grupe de vârstă
    section(ws, 10, "f) Rate specifice de mortalitate pe grupe de vârstă – D_g / P_g × 1000", 11)
    header(ws, 11, 1, [
        "Grupa de vârstă", "D_total 2014", "P_total 2014", "R_total 2014 (‰)",
        "R_masculin 2014 (‰)", "R_feminin 2014 (‰)",
        "D_total 2024", "P_total 2024", "R_total 2024 (‰)", "R_masculin 2024 (‰)", "R_feminin 2024 (‰)",
    ])
    for g, label in enumerate(GRUPE_VARSTA):
        r = 12 + g
        d14 = 6 + g
        d24 = 27 + g
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f"=Decese!B{d14}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f"=Decese!E{d14}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}/C{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 5, f"=Decese!C{d14}/Decese!F{d14}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 6, f"=Decese!D{d14}/Decese!G{d14}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 7, f"=Decese!B{d24}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 8, f"=Decese!E{d24}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 9, f"=G{r}/H{r}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 10, f"=Decese!C{d24}/Decese!F{d24}*1000", fmt=FMT_3, align=AL_R)
        put(ws, r, 11, f"=Decese!D{d24}/Decese!G{d24}*1000", fmt=FMT_3, align=AL_R)
    ref["f_rata_total"] = [("Mortalitate", f"D{12 + g}", f"I{12 + g}") for g in range(18)]

    # g) contribuțiile sexelor
    section(ws, 31, "g) Contribuțiile sexelor la rata generală de mortalitate – D_sex / P_total × 1000", 11)
    header(ws, 32, 1, ["Sex", "Contribuție 2014 (‰)", "Contribuție 2024 (‰)"])
    put(ws, 33, 1, "Masculin", align=AL_L)
    put(ws, 33, 2, "=Decese!C5/Populatie!D96*1000", fmt=FMT_3, align=AL_R)
    put(ws, 33, 3, "=Decese!C26/Populatie!G96*1000", fmt=FMT_3, align=AL_R)
    put(ws, 34, 1, "Feminin", align=AL_L)
    put(ws, 34, 2, "=Decese!D5/Populatie!D96*1000", fmt=FMT_3, align=AL_R)
    put(ws, 34, 3, "=Decese!D26/Populatie!G96*1000", fmt=FMT_3, align=AL_R)
    put(ws, 35, 1, "Total contribuții", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
    put(ws, 35, 2, "=SUM(B33:B34)", font=F_BOLD, fill=FILL_TOT, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    put(ws, 35, 3, "=SUM(C33:C34)", font=F_BOLD, fill=FILL_TOT, fmt=FMT_3, align=AL_R, border=BORDER_TOTAL)
    put(ws, 36, 1, "Verificare: Total contribuții − RGM total", font=F_NOTE, border=None)
    put(ws, 36, 2, "=B35-D8", font=F_NOTE, fmt=FMT_3, align=AL_R)
    put(ws, 36, 3, "=C35-G8", font=F_NOTE, fmt=FMT_3, align=AL_R)
    ref["g_contrib"] = {"Masculin": ("Mortalitate", "B33", "C33"), "Feminin": ("Mortalitate", "B34", "C34")}
    ref["g_total"] = ("Mortalitate", "B35", "C35")

    # grafic curba de mortalitate
    chart = LineChart()
    chart.title = "Curba de mortalitate pe grupe de vârstă (total), Vâlcea"
    chart.y_axis.title = "Decese la 1000 locuitori"
    chart.x_axis.title = "Grupa de vârstă"
    chart.height = 8.5
    chart.width = 16
    chart.add_data(Reference(ws, min_col=4, max_col=4, min_row=11, max_row=29), titles_from_data=True)
    chart.add_data(Reference(ws, min_col=9, max_col=9, min_row=11, max_row=29), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=12, max_row=29))
    ws.add_chart(chart, "M4")

    widths(ws, {"A": 18, "B": 14, "C": 14, "D": 14, "E": 18, "F": 18, "G": 14,
                "H": 14, "I": 14, "J": 18, "K": 18})
    return ws


def build_structura(wb, ref):
    ws = wb.create_sheet("Structura")
    title(ws, "Structura populației și îmbătrânirea demografică – județul Vâlcea, 2014 vs. 2024", 5)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelul POP106A (populație rezidentă pe vârste, sexe și medii), "
         "descărcat 20.12.2026. Populația pe grupe mari este agregată din foaia Populatie (grupe cincinale); toți indicatorii sunt formule Excel.", 5, height=30)

    section(ws, 4, "Populația pe grupe mari de vârstă (persoane)", 5)
    header(ws, 5, 1, ["Grupa de vârstă", "2014", "2024", "Sursă / calcul"])
    for r, label, f14, f24 in [
        (6, "0–14 ani", "=SUM(Populatie!D103:D105)", "=SUM(Populatie!G103:G105)"),
        (7, "15–64 ani", "=SUM(Populatie!D106:D115)", "=SUM(Populatie!G106:G115)"),
        (8, "65+ ani", "=SUM(Populatie!D116:D120)", "=SUM(Populatie!G116:G120)"),
    ]:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f14, fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, f24, fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, "Populatie – grupe cincinale", font=F_NOTE, align=AL_L)
    put(ws, 9, 1, "Total", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
    put(ws, 9, 2, "=SUM(B6:B8)", font=F_BOLD, fill=FILL_TOT, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, 9, 3, "=SUM(C6:C8)", font=F_BOLD, fill=FILL_TOT, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, 10, 1, "Verificare: total − POP106A total (diferență)", font=F_NOTE, border=None)
    put(ws, 10, 2, "=B9-Populatie!D96", font=F_NOTE, fmt=FMT_INT, align=AL_R)
    put(ws, 10, 3, "=C9-Populatie!G96", font=F_NOTE, fmt=FMT_INT, align=AL_R)

    section(ws, 12, "h)–l) Indicatori ai structurii și îmbătrânirii demografice", 5)
    header(ws, 13, 1, ["Indicator", "2014", "2024", "Formulă"])
    rows = [
        (14, "h1) Ponderea populației vârstnice (65+) – %", "=B8/B9*100", "=C8/C9*100", "P65+ / P × 100"),
        (15, "h2) Ponderea populației tinere (0–14) – %", "=B6/B9*100", "=C6/C9*100", "P0–14 / P × 100"),
        (16, "i) Indicele de îmbătrânire demografică (vârstnici la 100 tineri)", "=B8/B6*100", "=C8/C6*100", "P65+ / P0–14 × 100"),
        (17, "j) Indicele de senioritate (vârstnici la 100 persoane 15–64)", "=B8/B7*100", "=C8/C7*100", "P65+ / P15–64 × 100"),
        (18, "k) Raportul de dependență al populației tinere (0–14 la 100 persoane 15–64)", "=B6/B7*100", "=C6/C7*100", "P0–14 / P15–64 × 100"),
        (19, "l) Raportul de dependență al populației vârstnice (65+ la 100 persoane 15–64)", "=B8/B7*100", "=C8/C7*100", "P65+ / P15–64 × 100"),
    ]
    for r, label, f14, f24, formula in rows:
        put(ws, r, 1, label, align=AL_L)
        put(ws, r, 2, f14, fmt=FMT_3, align=AL_R)
        put(ws, r, 3, f24, fmt=FMT_3, align=AL_R)
        put(ws, r, 4, formula, font=F_NOTE, align=AL_L)
    ref["h_v"] = ("Structura", "B14", "C14")
    ref["h_t"] = ("Structura", "B15", "C15")
    ref["i"] = ("Structura", "B16", "C16")
    ref["j"] = ("Structura", "B17", "C17")
    ref["k"] = ("Structura", "B18", "C18")
    ref["l"] = ("Structura", "B19", "C19")

    note(ws, 21,
         "h) ponderea populației vârstnice (65+) și tinere (0–14) în total; i)–l) conform formulării din barem. "
         "j) și l) coincid numeric, ambele raportând populația de 65+ la populația de 15–64 ani.", 5)
    widths(ws, {"A": 66, "B": 14, "C": 14, "D": 34, "E": 14})
    return ws
