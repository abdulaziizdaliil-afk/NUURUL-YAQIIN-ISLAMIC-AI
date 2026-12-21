import csv
from pathlib import Path

OROMO_FILE = Path("knowledge/Quran/oromo_ababor.csv")


def load_oromo_quran():
    verses = {}

    with open(OROMO_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        # Odeeffannoo madda hiikkaa darbuu
        next(reader)

        # Mata-duree tarree
        header = next(reader)

        for row in reader:
            if len(row) < 5:
                continue

            surah = int(row[1])
            ayah = int(row[2])

            verses[(surah, ayah)] = {
                "translation": row[3],
                "footnotes": row[4]
            }

    return verses


def get_oromo_ayah(surah, ayah):
    quran = load_oromo_quran()
    return quran.get((surah, ayah))


if __name__ == "__main__":
    result = get_oromo_ayah(1, 1)

    print("NUURUL-YAQIIN ISLAMIC AI")
    print("Hiikkaa Afaan Oromoo - Al-Faatihaa 1")

    if result:
        print("Hiikkaa:", result["translation"])
        print("Ibsa:", result["footnotes"])
    else:
        print("Aayanni hin argamne.")