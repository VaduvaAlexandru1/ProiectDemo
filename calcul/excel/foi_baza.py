# -*- coding: utf-8 -*-
"""Foi cu date brute (transcrise din CSV-urile TEMPO) + foi de agregare cu formule Excel."""
import csv
import os
import re

from openpyxl.utils import get_column_letter

from .stiluri import (
    AL_C, AL_L, AL_R, AL_WRAP, BORDER, BORDER_TOTAL, F_BOLD, F_HDR, F_NORM, F_NOTE,
    F_SUB, FILL_HDR, FILL_SEC, FILL_TOT, FMT_INT, FMT_2, FMT_3,
    header, note, put, section, title, widths,
)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")

GRUPE_VARSTA = [
    "0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39",
    "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70-74", "75-79",
    "80-84", "85+",
]

MOTHER_LABELS = [
    ("sub 15 ani", "Varsta mamei sub 15 ani"),
    ("15-19", "Varsta mamei 15-19 ani"),
    ("20-24", "Varsta mamei 20-24 ani"),
    ("25-29", "Varsta mamei 25-29 ani"),
    ("30-34", "Varsta mamei 30-34 ani"),
    ("35-39", "Varsta mamei 35-39 ani"),
    ("40-44", "Varsta mamei 40-44 ani"),
    ("45-49", "Varsta mamei 45-49 ani"),
]

TATAL_SUBGRUPE_50_PLUS = {
    "Varsta tatalui 50-54 ani",
    "Varsta tatalui 55-59 ani",
    "Varsta tatalui 60-64 ani",
    "Varsta tatalui 65 ani si peste",
}


def norm(text):
    return re.sub(r"\s+", " ", (text or "").strip())


def num(value):
    """Transcrie numerele din CSV ca numere în Excel."""
    s = str(value).strip()
    try:
        f = float(s)
    except ValueError:
        return value
    return int(f) if f.is_integer() else f


def citeste_csv(nume):
    with open(os.path.join(DATA_DIR, nume), encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def grupa_din_eticheta(eticheta):
    a = norm(eticheta)
    if a == "85 ani si peste":
        return "85+"
    a = a.replace(" ani", "")
    a = re.sub(r"\s*-\s*", "-", a).strip()
    return a.replace(" ", "")


def scrie_foaie_bruta(wb, titlu_foaie, nume_csv, extra_cols=None):
    """Scrie CSV-ul brut în foaie Excel; extra_cols(row_dict) -> listă valori pentru coloane ajutătoare."""
    rows = citeste_csv(nume_csv)
    ws = wb.create_sheet(titlu_foaie)
    hdr = rows[0] + (list(extra_cols[0]) if extra_cols else [])
    for j, h in enumerate(hdr, start=1):
        put(ws, 1, j, h, font=F_HDR, fill=FILL_HDR, align=AL_C, border=BORDER)
    ws.row_dimensions[1].height = 26
    for i, row in enumerate(rows[1:], start=2):
        parsed = {}
        for j, (h, v) in enumerate(zip(rows[0], row), start=1):
            if h == "TIME_PERIOD":
                val = num(v)
            elif h == "OBS_VALUE":
                val = num(v)
            else:
                val = v
            parsed[h] = val
            put(ws, i, j, val, font=F_NORM,
                align=AL_R if isinstance(val, (int, float)) else AL_L,
                fmt=FMT_INT if h == "OBS_VALUE" and isinstance(val, int) else None,
                border=BORDER)
        if extra_cols:
            extras = extra_cols[1](parsed)
            for k, val in enumerate(extras, start=len(rows[0]) + 1):
                put(ws, i, k, val, font=F_NORM, border=BORDER,
                    align=AL_R if isinstance(val, (int, float)) else AL_L,
                    fmt=FMT_INT if isinstance(val, int) and val > 1 else None)
    ws.freeze_panes = "A2"
    last_col = get_column_letter(len(hdr))
    ws.auto_filter.ref = f"A1:{last_col}{len(rows)}"
    for j in range(1, len(hdr) + 1):
        ws.column_dimensions[get_column_letter(j)].width = 18 if j == 1 else 14
    return ws


def build_raw_sheets(wb):
    # POP106A: adăugăm coloane ajutătoare pentru vârste singulare
    def extr106(parsed):
        a = norm(parsed["AGE"])
        m = re.fullmatch(r"(\d+) ani", a)
        if m:
            varsta = int(m.group(1))
            return [1, varsta, varsta + 0.5]
        if a == "85 ani si peste":
            return [1, 85, 87.5]
        return [0, None, None]

    scrie_foaie_bruta(
        wb, "POP106A", "POP106A_populatie_rezidenta_valcea_2014_2024.csv",
        extra_cols=(["INCLUS_VARSTA_SINGULARA", "VARSTA_NUMERIC", "MIJLOC_INTERVAL"], extr106),
    )

    def extr201i(parsed):
        return [0 if norm(parsed["AGE"]) in TATAL_SUBGRUPE_50_PLUS else 1]

    scrie_foaie_bruta(
        wb, "POP201I", "POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv",
        extra_cols=(["INCLUS_FARA_SUBGRUPE_TATA_50PLUS"], extr201i),
    )
    scrie_foaie_bruta(wb, "POP201H", "POP201H_nascuti_vii_sex_valcea_2014_2024.csv")
    scrie_foaie_bruta(
        wb, "POP206K", "POP206K_decese_varsta_sex_valcea_2014_2024.csv",
        extra_cols=(["GRUPA_VARSTA"], lambda p: [grupa_din_eticheta(p["AGE"])]),
    )
    scrie_foaie_bruta(wb, "POP109A", "POP109A_varsta_medie_valcea_2014_2024.csv")
    scrie_foaie_bruta(wb, "POP113A", "POP113A_varsta_mediana_valcea_2014_2024.csv")
    scrie_foaie_bruta(wb, "POP203B", "POP203B_rata_fertilitate_valcea_2014_2024.csv")


def _pop_single_sumifs(year, sex, age):
    return (
        f"=SUMIFS(POP106A!$G:$G,POP106A!$I:$I,{age},POP106A!$B:$B,\"{sex}\","
        f"POP106A!$E:$E,{year},POP106A!$H:$H,1)"
    )


def _pop_total_sumifs(year, sex, residence=None):
    crit = f"POP106A!$B:$B,\"{sex}\",POP106A!$E:$E,{year},POP106A!$H:$H,1"
    if residence:
        crit += f",POP106A!$C:$C,\"{residence}\""
    return f"=SUMIFS(POP106A!$G:$G,{crit})"


def build_populatie(wb):
    ws = wb.create_sheet("Populatie")
    title(ws, "POP106A – Populația rezidentă pe vârste și sexe, județul Vâlcea (1 iulie)", 7)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelul POP106A, descărcat 20.12.2026. "
         "Populație rezidentă. Valorile din foaie sunt agregări prin SUMIFS din foaia brută POP106A "
         "(sunt folosite doar vârstele singulare 0–84 ani și 85+, marcate cu 1 în coloana INCLUS_VARSTA_SINGULARA).", 7,
         height=30)

    # A. Vârste singulare
    section(ws, 4, "A. Populație pe vârste singulare (0–84 ani, 85+) – bază pentru vârsta medie și mediană", 7)
    header(ws, 5, 1, ["Vârsta (ani; 85 = 85+)", "2014 Feminin", "2014 Masculin", "2014 Total",
                      "2024 Feminin", "2024 Masculin", "2024 Total"])
    for age in range(0, 86):
        r = 6 + age
        put(ws, r, 1, age, align=AL_R, fmt=FMT_INT)
        put(ws, r, 2, _pop_single_sumifs(2014, "Feminin", age), fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, _pop_single_sumifs(2014, "Masculin", age), fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}+C{r}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 5, _pop_single_sumifs(2024, "Feminin", age), fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, _pop_single_sumifs(2024, "Masculin", age), fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}+F{r}", fmt=FMT_INT, align=AL_R)
    total_r = 92
    put(ws, total_r, 1, "Total", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
    for col in "BCDEFG":
        put(ws, total_r, ord(col) - 64, f"=SUM({col}6:{col}91)", font=F_BOLD, fill=FILL_TOT,
            fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)

    # B. Totaluri pe sex și mediu
    section(ws, 94, "B. Totaluri pe sexe și mediu de rezidență (pentru ratele generale și pe medii)", 7)
    header(ws, 95, 1, ["Mediu", "2014 Feminin", "2014 Masculin", "2014 Total",
                       "2024 Feminin", "2024 Masculin", "2024 Total"])
    for r, label, res in [(96, "Total", None), (97, "Urban", "Urban"), (98, "Rural", "Rural")]:
        bold = label == "Total"
        fill = FILL_TOT if bold else None
        put(ws, r, 1, label, bold=bold, fill=fill)
        put(ws, r, 2, _pop_total_sumifs(2014, "Feminin", res), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, _pop_total_sumifs(2014, "Masculin", res), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}+C{r}", bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 5, _pop_total_sumifs(2024, "Feminin", res), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, _pop_total_sumifs(2024, "Masculin", res), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}+F{r}", bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
    put(ws, 99, 1, "Verificare: Total − (Urban + Rural)", font=F_NOTE, border=None)
    put(ws, 99, 4, "=D96-D97-D98", font=F_NOTE, fmt=FMT_INT, align=AL_R)
    put(ws, 99, 7, "=G96-G97-G98", font=F_NOTE, fmt=FMT_INT, align=AL_R)

    # C. Grupe cincinale
    section(ws, 101, "C. Populație pe grupe cincinale de vârstă (0–4 ... 80–84, 85+) – bază pentru mortalitate și structură", 7)
    header(ws, 102, 1, ["Grupa de vârstă", "2014 Feminin", "2014 Masculin", "2014 Total",
                        "2024 Feminin", "2024 Masculin", "2024 Total"])
    for g, label in enumerate(GRUPE_VARSTA):
        r = 103 + g
        put(ws, r, 1, label, align=AL_L)
        if g < 17:
            r1 = 6 + 5 * g
            r2 = r1 + 4
            for col in "BCEF":
                put(ws, r, ord(col) - 64, f"=SUM({col}{r1}:{col}{r2})", fmt=FMT_INT, align=AL_R)
        else:
            for col in "BCEF":
                put(ws, r, ord(col) - 64, f"={col}91", fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}+C{r}", fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}+F{r}", fmt=FMT_INT, align=AL_R)
    note(ws, 122, "Grupa „85+” corespunde vârstei deschise 85 ani și peste. Totalul din secțiunea A trebuie să fie egal cu totalul din secțiunea C.", 7)

    widths(ws, {"A": 30, "B": 14, "C": 14, "D": 14, "E": 14, "F": 14, "G": 14})
    ws.freeze_panes = "A6"
    return ws


def build_nasteri(wb):
    ws = wb.create_sheet("Nasteri")
    title(ws, "POP201I / POP201H – Născuți-vii pe grupa de vârstă a mamei, sex și mediu, județul Vâlcea", 9)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, tabelele POP201I (născuți-vii pe vârsta tatălui și mamei) și "
         "POP201H (născuți-vii pe sexe și medii), descărcate 20.12.2026. La POP201I au fost excluse subgrupele "
         "50–54, 55–59, 60–64 și 65+ ale tatălui, pentru a nu dubla categoria agregată „50 ani și peste”.", 9, height=30)

    section(ws, 4, "A. Născuți-vii pe grupa de vârstă a mamei (POP201I, fără subgrupele 50+ ale tatălui)", 9)
    header(ws, 5, 1, ["Grupa de vârstă a mamei", "2014", "2024"])
    for i, (label, raw_label) in enumerate(MOTHER_LABELS):
        r = 6 + i
        put(ws, r, 1, label, align=AL_L)
        for col, year in [(2, 2014), (3, 2024)]:
            put(ws, r, col,
                f'=SUMIFS(POP201I!$F:$F,POP201I!$B:$B,"{raw_label}",POP201I!$D:$D,{year},POP201I!$G:$G,1)',
                fmt=FMT_INT, align=AL_R)
    put(ws, 14, 1, "Total născuți-vii (POP201I deduplicat)", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
    for col in (2, 3):
        L = get_column_letter(col)
        put(ws, 14, col, f"=SUM({L}6:{L}13)", font=F_BOLD, fill=FILL_TOT, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)
    put(ws, 15, 1, "din care mame 15–49 ani", font=F_NOTE)
    for col in (2, 3):
        L = get_column_letter(col)
        put(ws, 15, col, f"=SUM({L}7:{L}13)", fmt=FMT_INT, align=AL_R)

    section(ws, 17, "B. Născuți-vii pe sex și mediu de rezidență (POP201H)", 9)
    header(ws, 18, 1, ["Mediu", "2014 Feminin", "2014 Masculin", "2014 Total",
                       "2024 Feminin", "2024 Masculin", "2024 Total"])
    for r, label, res in [(19, "Total", None), (20, "Urban", "Urban"), (21, "Rural", "Rural")]:
        bold = label == "Total"
        fill = FILL_TOT if bold else None

        def nv(year, sex):
            crit = f'POP201H!$A:$A,"{sex}",POP201H!$D:$D,{year}'
            if res:
                crit += f',POP201H!$B:$B,"{res}"'
            return f"=SUMIFS(POP201H!$F:$F,{crit})"

        put(ws, r, 1, label, bold=bold, fill=fill)
        put(ws, r, 2, nv(2014, "Feminin"), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 3, nv(2014, "Masculin"), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 4, f"=B{r}+C{r}", bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 5, nv(2024, "Feminin"), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 6, nv(2024, "Masculin"), bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
        put(ws, r, 7, f"=E{r}+F{r}", bold=bold, fill=fill, fmt=FMT_INT, align=AL_R)
    put(ws, 22, 1, "Verificare: POP201H total − POP201I total", font=F_NOTE, border=None)
    put(ws, 22, 4, "=D19-B14", font=F_NOTE, fmt=FMT_INT, align=AL_R)
    put(ws, 22, 7, "=G19-C14", font=F_NOTE, fmt=FMT_INT, align=AL_R)
    note(ws, 24,
         "Născuții-vii din mame sub 15 ani (11 în 2014 și 14 în 2024) sunt incluși în total, dar nu intră în "
         "ratele specifice standard pentru grupele 15–49 ani.", 9)
    widths(ws, {"A": 38, "B": 14, "C": 14, "D": 14, "E": 14, "F": 14, "G": 14, "H": 14, "I": 14})
    ws.freeze_panes = "A6"
    return ws


def build_decese(wb):
    ws = wb.create_sheet("Decese")
    title(ws, "POP206K – Decese și populație rezidentă pe grupe cincinale de vârstă și sexe, județul Vâlcea", 7)
    note(ws, 2,
         "Sursă: INS – TEMPO-online / API INS+, POP206K (decese) și POP106A (populație rezidentă, 1 iulie), "
         "descărcate 20.12.2026. Model de așezare inspirat de seminarul 3 (foaia „mrtltt”): dec = decese, pop = populație rezidentă.", 7, height=30)

    def bloc(header_row, total_row, first_row, year, pop_cols):
        header(ws, header_row, 1, [
            "Grupa de vârstă", f"dec_tot_{year}", f"dec_masc_{year}", f"dec_fem_{year}",
            f"pop_tot_{year}", f"pop_masc_{year}", f"pop_fem_{year}",
        ])
        for g, label in enumerate(GRUPE_VARSTA):
            r = first_row + g
            pr = 103 + g
            put(ws, r, 1, label, align=AL_L)
            put(ws, r, 2,
                f"=SUMIFS(POP206K!$F:$F,POP206K!$G:$G,A{r},POP206K!$D:$D,{year})",
                fmt=FMT_INT, align=AL_R)
            put(ws, r, 3,
                f'=SUMIFS(POP206K!$F:$F,POP206K!$G:$G,A{r},POP206K!$D:$D,{year},POP206K!$A:$A,"Masculin")',
                fmt=FMT_INT, align=AL_R)
            put(ws, r, 4,
                f'=SUMIFS(POP206K!$F:$F,POP206K!$G:$G,A{r},POP206K!$D:$D,{year},POP206K!$A:$A,"Feminin")',
                fmt=FMT_INT, align=AL_R)
            put(ws, r, 5, f"=Populatie!{pop_cols[0]}{pr}", fmt=FMT_INT, align=AL_R)
            put(ws, r, 6, f"=Populatie!{pop_cols[1]}{pr}", fmt=FMT_INT, align=AL_R)
            put(ws, r, 7, f"=Populatie!{pop_cols[2]}{pr}", fmt=FMT_INT, align=AL_R)
        put(ws, total_row, 1, "total", font=F_BOLD, fill=FILL_TOT, border=BORDER_TOTAL)
        for col in "BCDEFG":
            ci = ord(col) - 64
            put(ws, total_row, ci, f"=SUM({col}{first_row}:{col}{first_row + 17})",
                font=F_BOLD, fill=FILL_TOT, fmt=FMT_INT, align=AL_R, border=BORDER_TOTAL)

    bloc(4, 5, 6, 2014, ("D", "C", "B"))
    bloc(25, 26, 27, 2024, ("G", "F", "E"))
    note(ws, 46, "„total” este suma grupelor de vârstă. Populația din coloanele pop_* este preluată din foaia Populatie (aceeași sursă POP106A).", 7)
    widths(ws, {"A": 18, "B": 14, "C": 14, "D": 14, "E": 14, "F": 14, "G": 14})
    ws.freeze_panes = "B5"
    return ws
