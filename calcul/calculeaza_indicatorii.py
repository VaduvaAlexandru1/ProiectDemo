"""
Calculeaza indicatorii proiectului de Demografie pentru judetul Valcea, 2014 vs 2024.

Ruleaza:
    python calcul/calculeaza_indicatorii.py

Date de intrare (in data/):
    - POP106A_populatie_rezidenta_valcea_2014_2024.csv
    - POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv
    - POP201H_nascuti_vii_sex_valcea_2014_2024.csv
    - POP206K_decese_varsta_sex_valcea_2014_2024.csv
    - POP109A_varsta_medie_valcea_2014_2024.csv      (verificare)
    - POP113A_varsta_mediana_valcea_2014_2024.csv    (verificare)
    - POP203B_rata_fertilitate_valcea_2014_2024.csv  (verificare)

Date de iesire:
    - calcul/indicatori.csv
    - calcul/REZULTATE.md
"""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CALC = Path(__file__).resolve().parent
ANI = ("2014", "2024")
JUDET = "Valcea"

# Grupe cincinale de varsta (ultima este deschisa: 85+)
GRUPE_VARSTA = [
    ("0-4", 0, 4),
    ("5-9", 5, 9),
    ("10-14", 10, 14),
    ("15-19", 15, 19),
    ("20-24", 20, 24),
    ("25-29", 25, 29),
    ("30-34", 30, 34),
    ("35-39", 35, 39),
    ("40-44", 40, 44),
    ("45-49", 45, 49),
    ("50-54", 50, 54),
    ("55-59", 55, 59),
    ("60-64", 60, 64),
    ("65-69", 65, 69),
    ("70-74", 70, 74),
    ("75-79", 75, 79),
    ("80-84", 80, 84),
    ("85+", 85, None),
]

GRUPE_MAME = ["15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49"]

MAME_LABELS = {
    "Varsta mamei sub 15 ani": "<15",
    "Varsta mamei 15-19 ani": "15-19",
    "Varsta mamei 20-24 ani": "20-24",
    "Varsta mamei 25-29 ani": "25-29",
    "Varsta mamei 30-34 ani": "30-34",
    "Varsta mamei 35-39 ani": "35-39",
    "Varsta mamei 40-44 ani": "40-44",
    "Varsta mamei 45-49 ani": "45-49",
}

# In POP201I, varsta tatalui are si o categorie agregata (50+) si subcategoriile ei.
# Le excludem pe cele din urma ca sa nu numaram de doua ori nasterile.
TATAL_SUBGRUPE_50_PLUS = {
    "Varsta tatalui 50-54 ani",
    "Varsta tatalui 55-59 ani",
    "Varsta tatalui 60-64 ani",
    "Varsta tatalui 65 ani si peste",
}


def norm(text: str) -> str:
    """Normalizeaza spatiile multiple din etichetele TEMPO."""
    return re.sub(r"\s+", " ", (text or "").strip())


def citeste(nume: str) -> list[dict[str, str]]:
    with open(DATA / nume, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def varsta_singulara(eticheta: str) -> int | None:
    """'0 ani' -> 0, ..., '84 ani' -> 84, '85 ani si peste' -> 85."""
    a = norm(eticheta)
    m = re.fullmatch(r"(\d+) ani", a)
    if m:
        return int(m.group(1))
    if a == "85 ani si peste":
        return 85
    return None


def eticheta_grupa(eticheta: str) -> str:
    """'0-  4 ani' -> '0-4', '85 ani si peste' -> '85+'."""
    a = norm(eticheta)
    if a == "85 ani si peste":
        return "85+"
    a = a.replace(" ani", "").replace(" ", "")
    return a


def fmt(x: float, zecimale: int = 2) -> str:
    return f"{x:.{zecimale}f}".replace(".", ",")


def incarca_populatie():
    """
    P[an][sex][mediu][varsta_singulara] = numar persoane (POP106A).
    Folosim doar varstele singulare (0-84 ani + 85+), nu si grupele cincinale,
    ca sa evitam dubla numarare.
    """
    P = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(float))))
    for r in citeste("POP106A_populatie_rezidenta_valcea_2014_2024.csv"):
        v = varsta_singulara(r["AGE"])
        if v is None:
            continue
        P[r["TIME_PERIOD"]][r["SEX"]][r["RESIDENCE"]][v] += float(r["OBS_VALUE"])
    return P


def incarca_nasteri():
    """Nasterile din POP201I (deduplicate pe varsta tatalui) + totalurile POP201H."""
    nasteri_varsta = defaultdict(lambda: defaultdict(float))
    for r in citeste("POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv"):
        if norm(r["AGE"]) in TATAL_SUBGRUPE_50_PLUS:
            continue
        eticheta = MAME_LABELS[norm(r["AGE_2"])]
        nasteri_varsta[r["TIME_PERIOD"]][eticheta] += float(r["OBS_VALUE"])

    total_h = defaultdict(float)
    pe_mediu = defaultdict(lambda: defaultdict(float))
    pe_sex = defaultdict(lambda: defaultdict(float))
    for r in citeste("POP201H_nascuti_vii_sex_valcea_2014_2024.csv"):
        v = float(r["OBS_VALUE"])
        an = r["TIME_PERIOD"]
        total_h[an] += v
        pe_mediu[an][r["RESIDENCE"]] += v
        pe_sex[an][r["SEX"]] += v
    return nasteri_varsta, total_h, pe_mediu, pe_sex


def incarca_decese():
    """D[an][grupa_varsta][sex] si totaluri pe sex."""
    D = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    for r in citeste("POP206K_decese_varsta_sex_valcea_2014_2024.csv"):
        D[r["TIME_PERIOD"]][eticheta_grupa(r["AGE"])][r["SEX"]] += float(r["OBS_VALUE"])
    return D


# ---------- functii de agregare ----------

def pop_total(P, an: str, sex: str | None = None) -> float:
    total = 0.0
    for s, pe_mediu in P[an].items():
        if sex is not None and s != sex:
            continue
        for varste in pe_mediu.values():
            total += sum(varste.values())
    return total


def pop_varsta(P, an: str, lo: int, hi: int | None, sex: str | None = None) -> float:
    total = 0.0
    for s, pe_mediu in P[an].items():
        if sex is not None and s != sex:
            continue
        for varste in pe_mediu.values():
            for varsta, val in varste.items():
                if varsta >= lo and (hi is None or varsta <= hi):
                    total += val
    return total


def decese_total(D, an: str, sex: str | None = None) -> float:
    return sum(
        val
        for grupa in D[an].values()
        for s, val in grupa.items()
        if sex is None or s == sex
    )


def varsta_medie(P, an: str, sex: str | None = None) -> float:
    """
    Vârsta medie = suma(varsta_mijloc * populatie) / total.
    Pentru varstele singulare 0-84 folosim mijlocul intervalului (x + 0,5);
    pentru grupa deschisa 85+ folosim 87,5 ani.
    """
    numarator = 0.0
    total = 0.0
    for s, pe_mediu in P[an].items():
        if sex is not None and s != sex:
            continue
        for varste in pe_mediu.values():
            for varsta, val in varste.items():
                mijloc = 87.5 if varsta == 85 else varsta + 0.5
                numarator += mijloc * val
                total += val
    return numarator / total


def varsta_mediana(P, an: str, sex: str | None = None) -> float:
    """
    Vârsta mediana: varsta la care populatia cumulata atinge 50% din total,
    cu interpolare liniara in interiorul varstei singulare.
    """
    counts = defaultdict(float)
    total = 0.0
    for s, pe_mediu in P[an].items():
        if sex is not None and s != sex:
            continue
        for varste in pe_mediu.values():
            for varsta, val in varste.items():
                counts[varsta] += val
                total += val
    jumatate = total / 2
    cumulat = 0.0
    for varsta in range(0, 86):
        c = counts.get(varsta, 0.0)
        if cumulat + c >= jumatate:
            return varsta + (jumatate - cumulat) / c
        cumulat += c
    raise ValueError(f"Nu s-a putut calcula mediana pentru {an}")


def main() -> None:
    P = incarca_populatie()
    nasteri_varsta, total_h, nasteri_mediu, nasteri_sex = incarca_nasteri()
    D = incarca_decese()

    # ---------- validari ----------
    for an in ANI:
        total_i = sum(nasteri_varsta[an].values())
        if abs(total_i - total_h[an]) > 1e-6:
            raise AssertionError(
                f"{an}: POP201I deduplicat ({total_i}) != POP201H ({total_h[an]})"
            )

    # ---------- colectam indicatorii ----------
    randuri: list[dict[str, str]] = []

    def adauga(cod, indicator, categorie, unitate, formula, v2014, v2024, observatii=""):
        randuri.append(
            {
                "cod": cod,
                "indicator": indicator,
                "categorie": categorie,
                "unitate": unitate,
                "formula": formula,
                "valoare_2014": fmt(v2014, 3) if isinstance(v2014, float) else str(v2014),
                "valoare_2024": fmt(v2024, 3) if isinstance(v2024, float) else str(v2024),
                "observatii": observatii,
            }
        )

    # valori de baza
    Ptotal = {an: pop_total(P, an) for an in ANI}
    Psex = {an: {s: pop_total(P, an, s) for s in ("Feminin", "Masculin")} for an in ANI}
    Dsex = {an: {s: decese_total(D, an, s) for s in ("Feminin", "Masculin")} for an in ANI}
    Dtotal = {an: decese_total(D, an) for an in ANI}

    adauga("aux_populatie_totala", "Populația rezidentă totală", "Total județ", "persoane", "POP106A", int(Ptotal["2014"]), int(Ptotal["2024"]))
    adauga("aux_nascuti_vii_total", "Născuți-vii (total)", "Total județ", "persoane", "POP201H", int(total_h["2014"]), int(total_h["2024"]))
    adauga("aux_decese_total", "Decese (total)", "Total județ", "persoane", "POP206K", int(Dtotal["2014"]), int(Dtotal["2024"]))

    # a) RGN
    rgn = {an: total_h[an] / Ptotal[an] * 1000 for an in ANI}
    adauga(
        "a_rgn", "Rata generală de natalitate", "Total județ", "născuți-vii la 1000 locuitori",
        "N / P × 1000", rgn["2014"], rgn["2024"],
    )

    # b) rate specifice de natalitate pe grupe de varsta (populatia totala a grupei)
    # + contributia grupei la RGN (N_g / P_total * 1000)
    for g in GRUPE_MAME:
        lo, hi = map(int, g.split("-"))
        vals = {}
        contrib = {}
        for an in ANI:
            pg = pop_varsta(P, an, lo, hi)
            ng = nasteri_varsta[an].get(g, 0.0)
            vals[an] = ng / pg * 1000
            contrib[an] = ng / Ptotal[an] * 1000
        adauga(
            "b_natalitate_specifica", "Rata specifică de natalitate pe grupa de vârstă a mamei",
            g + " ani", "născuți-vii la 1000 locuitori din grupa de vârstă", "N_g / P_g(total) × 1000",
            vals["2014"], vals["2024"],
        )
        adauga(
            "b_contributie_rgn", "Contribuția grupei de vârstă a mamei la RGN",
            g + " ani", "puncte la 1000 locuitori", "N_g / P(total) × 1000",
            contrib["2014"], contrib["2024"],
        )

    # b') rata de natalitate pe medii de rezidenta (optional, din POP201H + POP106A)
    for mediu in ("Urban", "Rural"):
        vals = {}
        for an in ANI:
            p_mediu = sum(
                sum(varste.values())
                for s in P[an].values()
                for res, varste in s.items()
                if res == mediu
            )
            vals[an] = nasteri_mediu[an].get(mediu, 0.0) / p_mediu * 1000
        adauga(
            "b_natalitate_mediu", "Rata de natalitate pe mediu de rezidență",
            mediu, "născuți-vii la 1000 locuitori", "N_mediu / P_mediu × 1000",
            vals["2014"], vals["2024"],
        )

    # c) rate de fertilitate feminina pe grupe cincinale 15-49
    fert = {an: {} for an in ANI}
    for g in GRUPE_MAME:
        lo, hi = map(int, g.split("-"))
        vals = {}
        for an in ANI:
            pf = pop_varsta(P, an, lo, hi, sex="Feminin")
            ng = nasteri_varsta[an].get(g, 0.0)
            fert[an][g] = ng / pf * 1000
            vals[an] = fert[an][g]
        adauga(
            "c_fertilitate", "Rata de fertilitate feminină specifică pe grupa cincinală",
            g + " ani", "născuți-vii la 1000 femei din grupa de vârstă", "N_g / F_g × 1000",
            vals["2014"], vals["2024"],
        )
    # TFR orientativ (suma ratelor * 5 / 1000)
    tfr = {an: sum(fert[an].values()) * 5 / 1000 for an in ANI}
    adauga(
        "c_tfr_orientativ", "Rata totală de fertilitate (TFR, calcul orientativ)",
        "Femei 15-49 ani", "copii pe femeie", "Σ(N_g / F_g) × 5 / 1000",
        tfr["2014"], tfr["2024"], "calculat din datele noastre; pentru control",
    )

    # d) nu se poate calcula din TEMPO (lipsa nasteri pe starea civila a mamei)
    # Nu inventam valori.

    # e) RGM pe sexe
    rgm_sex = {an: {s: Dsex[an][s] / Psex[an][s] * 1000 for s in ("Masculin", "Feminin")} for an in ANI}
    for sex in ("Masculin", "Feminin"):
        adauga(
            "e_rgm_sex", "Rata generală de mortalitate pe sex", sex,
            "decese la 1000 locuitori", "D_sex / P_sex × 1000",
            rgm_sex["2014"][sex], rgm_sex["2024"][sex],
        )
    rgm_total = {an: Dtotal[an] / Ptotal[an] * 1000 for an in ANI}
    adauga(
        "e_rgm_total", "Rata generală de mortalitate (total)", "Total județ",
        "decese la 1000 locuitori", "D / P × 1000",
        rgm_total["2014"], rgm_total["2024"],
    )

    # f) rate specifice de mortalitate pe grupe de varsta (total si pe sexe)
    for eticheta, lo, hi in GRUPE_VARSTA:
        vals_total = {}
        vals_m = {}
        vals_f = {}
        for an in ANI:
            dx_total = sum(D[an].get(eticheta, {}).values())
            dx_m = D[an].get(eticheta, {}).get("Masculin", 0.0)
            dx_f = D[an].get(eticheta, {}).get("Feminin", 0.0)
            vals_total[an] = dx_total / pop_varsta(P, an, lo, hi) * 1000
            vals_m[an] = dx_m / pop_varsta(P, an, lo, hi, sex="Masculin") * 1000
            vals_f[an] = dx_f / pop_varsta(P, an, lo, hi, sex="Feminin") * 1000
        adauga(
            "f_mortalitate_varsta_total", "Rata specifică de mortalitate pe grupa de vârstă (total)",
            eticheta, "decese la 1000 locuitori din grupa de vârstă", "D_g / P_g × 1000",
            vals_total["2014"], vals_total["2024"],
        )
        adauga(
            "f_mortalitate_varsta_masculin", "Rata specifică de mortalitate pe grupa de vârstă (masculin)",
            eticheta, "decese la 1000 bărbați din grupa de vârstă", "D_g,M / P_g,M × 1000",
            vals_m["2014"], vals_m["2024"],
        )
        adauga(
            "f_mortalitate_varsta_feminin", "Rata specifică de mortalitate pe grupa de vârstă (feminin)",
            eticheta, "decese la 1000 femei din grupa de vârstă", "D_g,F / P_g,F × 1000",
            vals_f["2014"], vals_f["2024"],
        )

    # g) contributiile sexelor la RGM
    contrib_sex = {an: {s: Dsex[an][s] / Ptotal[an] * 1000 for s in ("Masculin", "Feminin")} for an in ANI}
    for sex in ("Masculin", "Feminin"):
        adauga(
            "g_contributie_sex_rgm", "Contribuția sexului la rata generală de mortalitate", sex,
            "puncte la 1000 locuitori", "D_sex / P(total) × 1000",
            contrib_sex["2014"][sex], contrib_sex["2024"][sex],
        )

    # h) ponderi
    struct = {}
    for an in ANI:
        p0_14 = pop_varsta(P, an, 0, 14)
        p15_64 = pop_varsta(P, an, 15, 64)
        p65 = pop_varsta(P, an, 65, None)
        struct[an] = dict(p0_14=p0_14, p15_64=p15_64, p65=p65)
    adauga(
        "h_pondere_varstnici", "Ponderea populației vârstnice (65+) în total",
        "65+ ani", "% din populația totală", "P_65+ / P × 100",
        struct["2014"]["p65"] / Ptotal["2014"] * 100,
        struct["2024"]["p65"] / Ptotal["2024"] * 100,
    )
    adauga(
        "h_pondere_tineri", "Ponderea populației tinere (0-14) în total",
        "0-14 ani", "% din populația totală", "P_0-14 / P × 100",
        struct["2014"]["p0_14"] / Ptotal["2014"] * 100,
        struct["2024"]["p0_14"] / Ptotal["2024"] * 100,
    )

    # i)-l)
    adauga(
        "i_imbatranire", "Indicele de îmbătrânire demografică", "Total județ",
        "vârstnici la 100 tineri", "P_65+ / P_0-14 × 100",
        struct["2014"]["p65"] / struct["2014"]["p0_14"] * 100,
        struct["2024"]["p65"] / struct["2024"]["p0_14"] * 100,
    )
    adauga(
        "j_senioritate", "Indicele de senioritate", "Total județ",
        "vârstnici la 100 persoane 15-64", "P_65+ / P_15-64 × 100",
        struct["2014"]["p65"] / struct["2014"]["p15_64"] * 100,
        struct["2024"]["p65"] / struct["2024"]["p15_64"] * 100,
    )
    adauga(
        "k_dependenta_tineri", "Raportul de dependență a populației tinere", "Total județ",
        "tineri la 100 persoane 15-64", "P_0-14 / P_15-64 × 100",
        struct["2014"]["p0_14"] / struct["2014"]["p15_64"] * 100,
        struct["2024"]["p0_14"] / struct["2024"]["p15_64"] * 100,
    )
    adauga(
        "l_dependenta_varstnici", "Raportul de dependență a populației vârstnice", "Total județ",
        "vârstnici la 100 persoane 15-64", "P_65+ / P_15-64 × 100",
        struct["2014"]["p65"] / struct["2014"]["p15_64"] * 100,
        struct["2024"]["p65"] / struct["2024"]["p15_64"] * 100,
    )

    # varsta medie si mediana
    medie = {an: varsta_medie(P, an) for an in ANI}
    mediana = {an: varsta_mediana(P, an) for an in ANI}
    adauga(
        "varsta_medie", "Vârsta medie a populației", "Total județ", "ani",
        "Σ(mijlocul intervalului × P_x) / P", medie["2014"], medie["2024"],
        "vârste singulare; 85+ cu mijloc 87,5 ani",
    )
    adauga(
        "varsta_mediana", "Vârsta mediană a populației", "Total județ", "ani",
        "interpolare liniară la 50% din populația cumulată", mediana["2014"], mediana["2024"],
        "din POP106A (1 iulie); vezi și POP113A (1 ianuarie)",
    )
    for sex in ("Masculin", "Feminin"):
        adauga(
            "varsta_medie_sex", "Vârsta medie a populației pe sex", sex, "ani",
            "Σ(mijlocul intervalului × P_x) / P",
            varsta_medie(P, "2014", sex), varsta_medie(P, "2024", sex),
        )
        adauga(
            "varsta_mediana_sex", "Vârsta mediană a populației pe sex", sex, "ani",
            "interpolare liniară la 50% din populația cumulată",
            varsta_mediana(P, "2014", sex), varsta_mediana(P, "2024", sex),
        )

    # ---------- scriere CSV ----------
    with open(CALC / "indicatori.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["cod", "indicator", "categorie", "unitate", "formula", "valoare_2014", "valoare_2024", "observatii"],
        )
        writer.writeheader()
        writer.writerows(randuri)

    # ---------- verificari incrucisate ----------
    # POP109A: varsta medie oficiala pe sexe x mediu
    abateri_109a = []
    for r in citeste("POP109A_varsta_medie_valcea_2014_2024.csv"):
        an = r["TIME_PERIOD"]
        sex = r["SEX"]
        res = r["RESIDENCE"]
        calc = varsta_medie(P, an, sex)  # nu putem filtra usor pe mediu cu functia de mai sus; calculam direct
        numarator = total = 0.0
        for varsta, val in P[an][sex][res].items():
            mijloc = 87.5 if varsta == 85 else varsta + 0.5
            numarator += mijloc * val
            total += val
        calc_mediu = numarator / total
        abateri_109a.append((an, sex, res, calc_mediu, float(r["OBS_VALUE"]), calc_mediu - float(r["OBS_VALUE"])))
    abatere_max_109a = max(abs(x[-1]) for x in abateri_109a)

    # POP203B: rate oficiale pe medii; le ponderam cu populatia feminina pe medii si comparam cu ratele noastre
    abateri_203b = []
    for r in citeste("POP203B_rata_fertilitate_valcea_2014_2024.csv"):
        an = r["TIME_PERIOD"]
        res = r["RESIDENCE"]
        g = eticheta_grupa(r["AGE"].replace("Varsta mamei ", ""))
        lo, hi = map(int, g.split("-"))
        pf = sum(P[an]["Feminin"][res].get(varsta, 0.0) for varsta in range(lo, hi + 1))
        abateri_203b.append((an, g, res, pf, float(r["OBS_VALUE"])))
    diferente_203b = []
    for an in ANI:
        for g in GRUPE_MAME:
            lo, hi = map(int, g.split("-"))
            numarator = numitor = 0.0
            for an2, g2, res, pf, rata in abateri_203b:
                if an2 == an and g2 == g:
                    numarator += rata * pf
                    numitor += pf
            if numitor > 0:
                rata_ponderata = numarator / numitor
                diferente_203b.append((an, g, rata_ponderata, fert[an][g], rata_ponderata - fert[an][g]))
    abatere_max_203b = max(abs(x[-1]) for x in diferente_203b)

    # POP113A: mediana oficiala pe sexe (1 ianuarie) vs calculul nostru (1 iulie)
    diferente_113a = []
    for r in citeste("POP113A_varsta_mediana_valcea_2014_2024.csv"):
        an = r["TIME_PERIOD"]
        sex = r["SEX"]
        calc = varsta_mediana(P, an, sex)
        diferente_113a.append((an, sex, calc, float(r["OBS_VALUE"])))

    # ---------- generare REZULTATE.md ----------
    def val(cod: str, categorie: str | None = None) -> dict[str, str]:
        for r in randuri:
            if r["cod"] == cod and (categorie is None or r["categorie"] == categorie):
                return r
        raise KeyError((cod, categorie))

    L: list[str] = []
    L.append("# Rezultate calculate – Vâlcea 2014 vs 2024\n")
    L.append("Generate automat de `calcul/calculeaza_indicatorii.py` din fișierele din `data/`.\n")
    L.append("**Surse:** INS – TEMPO-online, tabelele POP106A, POP201I, POP201H, POP206K "
             "(verificări: POP109A, POP113A, POP203B). **Populație de referință:** rezidentă, 1 iulie.\n")

    L.append("## a) Rata generală de natalitate\n")
    L.append("| Indicator | 2014 | 2024 |")
    L.append("|---|---:|---:|")
    L.append(f"| Născuți-vii (N) | {fmt(total_h['2014'], 0)} | {fmt(total_h['2024'], 0)} |")
    L.append(f"| Populație rezidentă (P) | {fmt(Ptotal['2014'], 0)} | {fmt(Ptotal['2024'], 0)} |")
    L.append(f"| **RGN (‰)** | **{fmt(rgn['2014'])}** | **{fmt(rgn['2024'])}** |")
    L.append("")

    L.append("## b) Rate specifice de natalitate pe grupe de vârstă (15–49 ani)\n")
    L.append("Formula: `N_g / P_g(total) × 1000`. Ultima coloană este contribuția grupei la RGN: `N_g / P(total) × 1000`.\n")
    L.append("| Grupa de vârstă | N_g 2014 | P_g 2014 | R_b 2014 (‰) | Contrib. 2014 (‰) | N_g 2024 | P_g 2024 | R_b 2024 (‰) | Contrib. 2024 (‰) |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for g in GRUPE_MAME:
        lo, hi = map(int, g.split("-"))
        r_b = val("b_natalitate_specifica", g + " ani")
        r_c = val("b_contributie_rgn", g + " ani")
        p14 = pop_varsta(P, "2014", lo, hi)
        p24 = pop_varsta(P, "2024", lo, hi)
        n14 = nasteri_varsta["2014"].get(g, 0.0)
        n24 = nasteri_varsta["2024"].get(g, 0.0)
        L.append(f"| {g} | {fmt(n14,0)} | {fmt(p14,0)} | {fmt(float(r_b['valoare_2014'].replace(',','.')))} | "
                 f"{fmt(float(r_c['valoare_2014'].replace(',','.')))} | {fmt(n24,0)} | {fmt(p24,0)} | "
                 f"{fmt(float(r_b['valoare_2024'].replace(',','.')))} | {fmt(float(r_c['valoare_2024'].replace(',','.')))} |")
    L.append("")
    L.append("Rate de natalitate pe medii de rezidență (calcul suplimentar):\n")
    L.append("| Mediu | 2014 (‰) | 2024 (‰) |")
    L.append("|---|---:|---:|")
    for mediu in ("Urban", "Rural"):
        rr = val("b_natalitate_mediu", mediu)
        L.append(f"| {mediu} | {rr['valoare_2014']} | {rr['valoare_2024']} |")
    L.append("")

    L.append("## c) Rate de fertilitate feminină pe grupe cincinale (15–49 ani)\n")
    L.append("Formula: `N_g / F_g × 1000`, unde `F_g` este populația feminină rezidentă din grupa de vârstă.\n")
    L.append("| Grupa de vârstă | N_g 2014 | F_g 2014 | R_f 2014 (‰) | N_g 2024 | F_g 2024 | R_f 2024 (‰) |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for g in GRUPE_MAME:
        lo, hi = map(int, g.split("-"))
        r = val("c_fertilitate", g + " ani")
        n14 = nasteri_varsta["2014"].get(g, 0.0)
        n24 = nasteri_varsta["2024"].get(g, 0.0)
        f14 = pop_varsta(P, "2014", lo, hi, sex="Feminin")
        f24 = pop_varsta(P, "2024", lo, hi, sex="Feminin")
        L.append(f"| {g} | {fmt(n14,0)} | {fmt(f14,0)} | {fmt(fert['2014'][g])} | "
                 f"{fmt(n24,0)} | {fmt(f24,0)} | {fmt(fert['2024'][g])} |")
    L.append(f"| **TFR orientativ (copii/femeie)** | | | **{fmt(tfr['2014'],3)}** | | | **{fmt(tfr['2024'],3)}** |")
    L.append("")
    L.append("> Născuții-vii din mame sub 15 ani (POP201I): "
             f"{fmt(nasteri_varsta['2014'].get('<15',0),0)} în 2014 și {fmt(nasteri_varsta['2024'].get('<15',0),0)} în 2024; "
             "nu intră în ratele standard 15–49.\n")

    L.append("## d) Contribuțiile născuților-vii din populația feminină căsătorită / necăsătorită\n")
    L.append("**Nu se poate calcula din TEMPO-online:** nu există (în catalogul curent INS/TEMPO) un tabel cu "
             "născuți-vii pe starea civilă a mamei la nivel de județ. De completat după identificarea sursei "
             "(Anuarul statistic / Mișcarea naturală a populației) sau după confirmarea cu cadrul didactic.\n")

    L.append("## e) Rata generală de mortalitate pe sexe\n")
    L.append("| Sex | Decese 2014 | Populație 2014 | RGM 2014 (‰) | Decese 2024 | Populație 2024 | RGM 2024 (‰) |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for sex in ("Masculin", "Feminin"):
        L.append(f"| {sex} | {fmt(Dsex['2014'][sex],0)} | {fmt(Psex['2014'][sex],0)} | {fmt(rgm_sex['2014'][sex])} | "
                 f"{fmt(Dsex['2024'][sex],0)} | {fmt(Psex['2024'][sex],0)} | {fmt(rgm_sex['2024'][sex])} |")
    L.append(f"| **Total** | **{fmt(Dtotal['2014'],0)}** | **{fmt(Ptotal['2014'],0)}** | **{fmt(rgm_total['2014'])}** | "
             f"**{fmt(Dtotal['2024'],0)}** | **{fmt(Ptotal['2024'],0)}** | **{fmt(rgm_total['2024'])}** |")
    L.append("")

    L.append("## f) Rate specifice de mortalitate pe grupe de vârste (total ambele sexe)\n")
    L.append("Formula: `D_g / P_g × 1000`. Ratele pe sexe sunt în `calcul/indicatori.csv`.\n")
    L.append("| Grupa de vârstă | Decese 2014 | Populație 2014 | Rată 2014 (‰) | Decese 2024 | Populație 2024 | Rată 2024 (‰) |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for eticheta, lo, hi in GRUPE_VARSTA:
        r = val("f_mortalitate_varsta_total", eticheta)
        d14 = sum(D["2014"].get(eticheta, {}).values())
        d24 = sum(D["2024"].get(eticheta, {}).values())
        L.append(f"| {eticheta} | {fmt(d14,0)} | {fmt(pop_varsta(P,'2014',lo,hi),0)} | {r['valoare_2014']} | "
                 f"{fmt(d24,0)} | {fmt(pop_varsta(P,'2024',lo,hi),0)} | {r['valoare_2024']} |")
    L.append("")

    L.append("## g) Contribuțiile sexelor la rata generală de mortalitate\n")
    L.append("Formula: `D_sex / P(total) × 1000`; suma celor două contribuții = RGM total.\n")
    L.append("| Sex | Contribuție 2014 (‰) | Contribuție 2024 (‰) |")
    L.append("|---|---:|---:|")
    for sex in ("Masculin", "Feminin"):
        r = val("g_contributie_sex_rgm", sex)
        L.append(f"| {sex} | {r['valoare_2014']} | {r['valoare_2024']} |")
    L.append("")

    L.append("## h)–l) Structura populației și îmbătrânirea demografică\n")
    L.append("| Indicator | 2014 | 2024 |")
    L.append("|---|---:|---:|")
    labels = [
        ("h_pondere_varstnici", "Ponderea populației vârstnice (65+) – %"),
        ("h_pondere_tineri", "Ponderea populației tinere (0–14) – %"),
        ("i_imbatranire", "Indicele de îmbătrânire demografică – vârstnici la 100 tineri"),
        ("j_senioritate", "Indicele de senioritate – vârstnici la 100 persoane 15–64"),
        ("k_dependenta_tineri", "Raportul de dependență a tinerilor – 0–14 la 100 persoane 15–64"),
        ("l_dependenta_varstnici", "Raportul de dependență a vârstnicilor – 65+ la 100 persoane 15–64"),
    ]
    for cod, text in labels:
        r = val(cod)
        L.append(f"| {text} | {r['valoare_2014']} | {r['valoare_2024']} |")
    L.append("")
    L.append("Populația pe grupe mari (persoane):\n")
    L.append("| Grupa | 2014 | 2024 |")
    L.append("|---|---:|---:|")
    L.append(f"| 0–14 ani | {fmt(struct['2014']['p0_14'],0)} | {fmt(struct['2024']['p0_14'],0)} |")
    L.append(f"| 15–64 ani | {fmt(struct['2014']['p15_64'],0)} | {fmt(struct['2024']['p15_64'],0)} |")
    L.append(f"| 65+ ani | {fmt(struct['2014']['p65'],0)} | {fmt(struct['2024']['p65'],0)} |")
    L.append(f"| **Total** | **{fmt(Ptotal['2014'],0)}** | **{fmt(Ptotal['2024'],0)}** |")
    L.append("")

    L.append("## Vârsta medie și vârsta mediană\n")
    L.append("| Indicator | 2014 | 2024 |")
    L.append("|---|---:|---:|")
    L.append(f"| **Vârsta medie (ani)** | **{fmt(medie['2014'])}** | **{fmt(medie['2024'])}** |")
    L.append(f"| Vârsta medie – Masculin | {fmt(varsta_medie(P,'2014','Masculin'))} | {fmt(varsta_medie(P,'2024','Masculin'))} |")
    L.append(f"| Vârsta medie – Feminin | {fmt(varsta_medie(P,'2014','Feminin'))} | {fmt(varsta_medie(P,'2024','Feminin'))} |")
    L.append(f"| **Vârsta mediană (ani)** | **{fmt(mediana['2014'])}** | **{fmt(mediana['2024'])}** |")
    L.append(f"| Vârsta mediană – Masculin | {fmt(varsta_mediana(P,'2014','Masculin'))} | {fmt(varsta_mediana(P,'2024','Masculin'))} |")
    L.append(f"| Vârsta mediană – Feminin | {fmt(varsta_mediana(P,'2014','Feminin'))} | {fmt(varsta_mediana(P,'2024','Feminin'))} |")
    L.append("")
    L.append("**Metodă:** vârsta medie folosește mijlocul intervalului pentru fiecare vârstă singulară (x + 0,5) și 87,5 ani pentru grupa deschisă 85+. "
             "Vârsta mediană se obține prin interpolare liniară în vârsta singulară la care populația cumulată atinge 50% din total. "
             "Ambele se calculează din POP106A (populația rezidentă la 1 iulie).\n")

    L.append("## Verificări încrucișate\n")
    L.append(f"- **POP201I vs POP201H:** totalul născuților-vii din POP201I (după eliminarea subgrupelor 50+ ale tatălui, care ar dubla categoria agregată) "
             f"este {fmt(sum(nasteri_varsta['2014'].values()),0)} în 2014 și {fmt(sum(nasteri_varsta['2024'].values()),0)} în 2024, "
             f"egal cu POP201H ({fmt(total_h['2014'],0)} / {fmt(total_h['2024'],0)}).")
    L.append(f"- **POP109A (vârsta medie oficială pe sexe × mediu):** abaterea maximă absolută față de calculul nostru este {fmt(abatere_max_109a, 2)} ani "
             "(diferențe mici de rotunjire / metodă).")
    L.append(f"- **POP203B (rate de fertilitate oficiale pe medii, ponderate cu populația feminină):** abaterea maximă absolută față de ratele calculate din POP201I/POP106A este "
             f"{fmt(abatere_max_203b, 2)}‰ (în principal din rotunjirea la o zecimală a ratelor oficiale).")
    L.append("- **POP113A (vârsta mediană oficială, 1 ianuarie, pe sexe)** diferă ușor de calculul nostru din POP106A (1 iulie):")
    for an, sex, calc, oficial in diferente_113a:
        L.append(f"  - {an} {sex}: calcul 1 iulie = {fmt(calc)} ani; oficial 1 ianuarie = {fmt(oficial,1)} ani")
    L.append("")

    (CALC / "REZULTATE.md").write_text("\n".join(L), encoding="utf-8")

    # ---------- afisare sumara ----------
    print("S-au scris:")
    print(" -", CALC / "indicatori.csv")
    print(" -", CALC / "REZULTATE.md")
    print()
    print(f"RGN: {rgn['2014']:.2f}‰ (2014) -> {rgn['2024']:.2f}‰ (2024)")
    print(f"RGM total: {rgm_total['2014']:.2f}‰ -> {rgm_total['2024']:.2f}‰")
    print(f"Vârsta medie: {medie['2014']:.2f} -> {medie['2024']:.2f} ani")
    print(f"Vârsta mediană: {mediana['2014']:.2f} -> {mediana['2024']:.2f} ani")
    print(f"Verificare POP109A abatere max: {abatere_max_109a:.3f} ani")
    print(f"Verificare POP203B abatere max: {abatere_max_203b:.3f}‰")


if __name__ == "__main__":
    main()
