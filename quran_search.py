from pathlib import Path

QURAN_FILE = Path("knowledge/Quran/quran-uthmani.txt")


def load_quran():
    verses = {}

    with open(QURAN_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split("|", 2)

            if len(parts) != 3:
                continue

            surah, ayah, text = parts

            if surah.isdigit() and ayah.isdigit():
                verses[(int(surah), int(ayah))] = text

    return verses
def get_surah_ayah_count(surah):
    quran = load_quran()

    ayah_numbers = [
        ayah for (surah_number, ayah) in quran
        if surah_number == surah
    ]

    return max(ayah_numbers, default=1)

def get_ayah(surah, ayah):
    quran = load_quran()
    return quran.get((surah, ayah), "Aayanni hin argamne.")


if __name__ == "__main__":
    result = get_ayah(1, 1)

    print("NUURUL-YAQIIN ISLAMIC AI")
    print("Suuraa Al-Faatihaa - Aayata 1")
    print(result)