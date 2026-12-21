# -*- coding: utf-8 -*-
"""
Generează graficele finale ale proiectului (PNG + SVG) în folderul `grafice/`.

Valorile sunt citite din workbook-ul `ProiectDemografie_Valcea_2014_2024.xlsx`
(foile `Natalitate` și `Mortalitate`), care rămâne sursa de adevăr pentru calcule.
Rulează după recalcularea workbook-ului:

    python calcul/construieste_grafice.py
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import openpyxl

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
WORKBOOK = os.path.join(SCRIPT_DIR, "ProiectDemografie_Valcea_2014_2024.xlsx")
OUT_DIR = os.path.join(ROOT, "grafice")

# Paletă și stil comune
CULORI = {"2014": "#1F5A8A", "2024": "#C0504D"}
MARKERE = {"2014": "o", "2024": "s"}
plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.labelsize": 11.5,
    "axes.edgecolor": "#555555",
    "axes.labelcolor": "#1F2937",
    "text.color": "#1F2937",
    "xtick.color": "#374151",
    "ytick.color": "#374151",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "svg.fonttype": "none",
})


def citeste_date():
    wb = openpyxl.load_workbook(WORKBOOK, data_only=True)

    ws = wb["Natalitate"]
    varste_fert = [ws.cell(r, 1).value for r in range(28, 35)]
    fert_2014 = [ws.cell(r, 4).value for r in range(28, 35)]
    fert_2024 = [ws.cell(r, 7).value for r in range(28, 35)]

    ws = wb["Mortalitate"]
    varste_mort = [ws.cell(r, 1).value for r in range(12, 30)]
    mort_2014 = [ws.cell(r, 4).value for r in range(12, 30)]
    mort_2024 = [ws.cell(r, 9).value for r in range(12, 30)]

    for nume, valori in [
        ("fertilitate 2014", fert_2014), ("fertilitate 2024", fert_2024),
        ("mortalitate 2014", mort_2014), ("mortalitate 2024", mort_2024),
    ]:
        if any(v is None for v in valori):
            raise SystemExit(
                f"Valorile pentru {nume} lipsesc din workbook. "
                "Rulează mai întâi calcul/recalculeaza_excel.ps1."
            )
    return {
        "varste_fert": varste_fert, "fert_2014": fert_2014, "fert_2024": fert_2024,
        "varste_mort": varste_mort, "mort_2014": mort_2014, "mort_2024": mort_2024,
        "tfr_2014": wb["Natalitate"]["B35"].value,
        "tfr_2024": wb["Natalitate"]["C35"].value,
    }


def stilizeaza_axa(ax, x, ymax, pas_y, titlu, subtitlu, eticheta_x, eticheta_y):
    ax.set_title(titlu, pad=28 if subtitlu else 12, loc="left")
    if subtitlu:
        ax.text(0, 1.02, subtitlu, transform=ax.transAxes, fontsize=10.5,
                color="#4B5563", ha="left", va="bottom")
    ax.set_xlabel(eticheta_x, labelpad=8)
    ax.set_ylabel(eticheta_y, labelpad=8)
    ax.set_ylim(0, ymax)
    ax.yaxis.set_major_locator(MultipleLocator(pas_y))
    ax.set_xticks(range(len(x)))
    ax.set_xticklabels(x)
    ax.grid(axis="y", color="#D1D5DB", linewidth=0.8, alpha=0.9)
    ax.grid(axis="x", color="#E5E7EB", linewidth=0.5, alpha=0.6)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="both", length=0, pad=6)


def adauga_legenda(ax):
    leg = ax.legend(title="Anul", frameon=True, loc="upper left",
                    fontsize=10.5, title_fontsize=10.5)
    leg.get_frame().set_edgecolor("#D1D5DB")
    leg.get_frame().set_facecolor("white")
    leg.get_frame().set_linewidth(0.8)


def salveaza(fig, nume):
    os.makedirs(OUT_DIR, exist_ok=True)
    for ext in ("png", "svg"):
        cale = os.path.join(OUT_DIR, f"{nume}.{ext}")
        fig.savefig(cale, dpi=220, bbox_inches="tight", facecolor="white")
        print("Scris:", cale)
    plt.close(fig)


def grafic_mortalitate(d):
    fig, ax = plt.subplots(figsize=(11.5, 6.6))
    x = d["varste_mort"]
    for an, valori in [("2014", d["mort_2014"]), ("2024", d["mort_2024"])]:
        ax.plot(x, valori, color=CULORI[an], marker=MARKERE[an], markersize=5,
                linewidth=2.3, label=an, zorder=3)

    # Etichete la ultima grupă (85+) pentru evidențierea ecartului
    for an, valori, xytext, ha, va in [
        ("2014", d["mort_2014"], (-8, 8), "right", "bottom"),
        ("2024", d["mort_2024"], (9, -2), "left", "center"),
    ]:
        ax.annotate(f"{valori[-1]:.2f}".replace(".", ",") + "‰",
                    (len(x) - 1, valori[-1]),
                    textcoords="offset points", xytext=xytext,
                    ha=ha, va=va,
                    fontsize=10, color=CULORI[an], fontweight="bold")

    stilizeaza_axa(
        ax, x, ymax=145, pas_y=20,
        titlu="Curba mortalității pe grupe de vârstă, județul Vâlcea (2014 vs. 2024)",
        subtitlu="Rate specifice de mortalitate, ambele sexe (‰)",
        eticheta_x="Grupa de vârstă (ani)",
        eticheta_y="Rata specifică de mortalitate (‰)",
    )
    adauga_legenda(ax)
    fig.text(
        0.01, -0.035,
        "Sursa: INS – TEMPO-online / API INS+, tabelele POP206K (decese) și POP106A (populație rezidentă, 1 iulie), accesate 20.12.2026.\n"
        "Metodă: R_x = D_x / P_x × 1000, pe grupe cincinale de vârstă, ambele sexe; valori calculate în calcul/ProiectDemografie_Valcea_2014_2024.xlsx (fila Mortalitate).",
        fontsize=8.6, color="#4B5563", ha="left", va="top",
    )
    salveaza(fig, "grafic_mortalitate_2014_2024")


def grafic_fertilitate(d):
    fig, ax = plt.subplots(figsize=(11.5, 6.6))
    x = d["varste_fert"]
    for an, valori in [("2014", d["fert_2014"]), ("2024", d["fert_2024"])]:
        ax.plot(x, valori, color=CULORI[an], marker=MARKERE[an], markersize=6,
                linewidth=2.3, label=an, zorder=3)
        imax = max(range(len(valori)), key=lambda i: valori[i])
        ax.annotate(f"{valori[imax]:.2f}".replace(".", ",") + "‰",
                    (imax, valori[imax]),
                    textcoords="offset points", xytext=(0, 9),
                    ha="center", va="bottom", fontsize=10,
                    color=CULORI[an], fontweight="bold")

    stilizeaza_axa(
        ax, x, ymax=110, pas_y=20,
        titlu="Curba de fertilitate feminină pe grupe de vârstă, județul Vâlcea (2014 vs. 2024)",
        subtitlu="Rate de fertilitate feminină, grupe cincinale 15–49 ani (‰)",
        eticheta_x="Grupa de vârstă (ani)",
        eticheta_y="Rata de fertilitate feminină (‰)",
    )
    adauga_legenda(ax)
    tfr_14 = d["tfr_2014"]
    tfr_24 = d["tfr_2024"]
    nota_tfr = ""
    if tfr_14 is not None and tfr_24 is not None:
        nota_tfr = (
            " TFR orientativ: "
            + f"{tfr_14:.3f}".replace(".", ",")
            + " (2014) vs. "
            + f"{tfr_24:.3f}".replace(".", ",")
            + " (2024) copii/femeie."
        )
    fig.text(
        0.01, -0.035,
        "Sursa: INS – TEMPO-online / API INS+, tabelele POP201I (născuți-vii pe vârsta mamei) și POP106A (populație feminină rezidentă, 1 iulie), accesate 20.12.2026.\n"
        "Metodă: R_f = N_g / F_g × 1000, grupe cincinale 15–49 ani; născuții-vii din mame sub 15 ani nu intră în rate."
        + nota_tfr,
        fontsize=8.6, color="#4B5563", ha="left", va="top",
    )
    salveaza(fig, "grafic_fertilitate_2014_2024")


def main():
    d = citeste_date()
    grafic_mortalitate(d)
    grafic_fertilitate(d)
    print("Grafice generate în:", OUT_DIR)


if __name__ == "__main__":
    main()
