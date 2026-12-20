"""
Descarca din TEMPO-Online (prin API-ul public INS+, api-ins.gov2.ro) tabelele
necesare proiectului de Demografie pentru judetul Valcea, anii 2014 si 2024.

Surse oficiale ale datelor: INS - TEMPO-Online (codurile din coloana "cod").
API-ul INS+ este doar o punte de descarcare (fara cheie, read-only); datele sunt
aceleasi observatii publicate de INS in TEMPO-Online.

Rulare:
    python calcul/descarca_date.py

Fisierele sunt salvate in data/ (CSV, UTF-8 cu BOM).
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api-ins.gov2.ro"
JUDET = "Valcea"
ANI = ["2014", "2024"]
OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

TABELE = {
    # cod: (nume fisier, descriere)
    "POP106A": (
        "POP106A_populatie_rezidenta_valcea_2014_2024.csv",
        "Populatia rezidenta la 1 iulie pe grupe de varsta/varste si sexe, medii, judete",
    ),
    "POP201I": (
        "POP201I_nascuti_vii_varsta_mamei_valcea_2014_2024.csv",
        "Nascuti-vii cu resedinta obisnuita pe grupe de varsta ale tatalui si mamei, judete",
    ),
    "POP201H": (
        "POP201H_nascuti_vii_sex_valcea_2014_2024.csv",
        "Nascuti-vii cu resedinta obisnuita pe sexe, medii, judete",
    ),
    "POP206K": (
        "POP206K_decese_varsta_sex_valcea_2014_2024.csv",
        "Decedati cu resedinta obisnuita pe sexe si grupe de varsta, judete",
    ),
    "POP109A": (
        "POP109A_varsta_medie_valcea_2014_2024.csv",
        "Varsta medie a populatiei rezidente la 1 iulie pe sexe, medii, judete",
    ),
    "POP113A": (
        "POP113A_varsta_mediana_valcea_2014_2024.csv",
        "Varsta mediana a populatiei rezidente la 1 ianuarie pe sexe, judete",
    ),
    "POP203B": (
        "POP203B_rata_fertilitate_valcea_2014_2024.csv",
        "Rata de fertilitate pe grupe de varsta ale mamei, medii, judete",
    ),
}


def descarca(cod: str, fisier: str, descriere: str) -> None:
    filters = {"REF_AREA": [JUDET], "TIME_PERIOD": ANI}
    q = urllib.parse.urlencode(
        {"format": "csv", "filters": json.dumps(filters, ensure_ascii=False), "lang": "ro"}
    )
    url = f"{API}/api/datasets/{cod}/download?{q}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    t0 = time.time()
    for incercare in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
            break
        except Exception as e:
            if incercare == 3:
                raise
            print(f"  {cod}: eroare ({e}); reincerc in {5 * (incercare + 1)}s")
            time.sleep(5 * (incercare + 1))
    dest = OUT / fisier
    dest.write_bytes(raw)
    linii = raw.decode("utf-8-sig").count("\n")
    print(f"  {cod}: {fisier} | {len(raw):,} bytes | {linii - 1:,} randuri | {time.time() - t0:.1f}s")


def main() -> None:
    print(f"Descarc pentru judetul {JUDET}, anii {', '.join(ANI)} -> {OUT}")
    for cod, (fisier, descriere) in TABELE.items():
        print(f"- {cod} – {descriere}")
        descarca(cod, fisier, descriere)
    print("Gata.")


if __name__ == "__main__":
    main()
