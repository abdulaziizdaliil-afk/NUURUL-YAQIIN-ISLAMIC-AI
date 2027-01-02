import json
from pathlib import Path
from functools import lru_cache

import requests

TAFSIR_FOLDER = Path("knowledge/Tafsir")

API_URL = (
    "https://cdn.jsdelivr.net/gh/spa5k/tafsir_api"
    "@v1.4.1/tafsir/ar-tafsir-ibn-kathir/{surah}.json"
)


def load_tafsir(surah):
    file_path = TAFSIR_FOLDER / f"ibn_kathir_surah_{surah}.json"

    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


@lru_cache(maxsize=16)
def load_remote_tafsir(surah):
    url = API_URL.format(surah=surah)

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()

    except Exception:
        return None


def get_tafsir(surah, ayah):
    tafsir_data = load_tafsir(surah)

    if tafsir_data is None:
        tafsir_data = load_remote_tafsir(int(surah))

    if tafsir_data is None:
        return "Tafsiirri suuraa kanaa amma argachuun hin danda'amne."

    for item in tafsir_data:
        if int(item.get("ayah", 0)) == int(ayah):
            return item.get(
                "text",
                "Tafsiirri aayataa kanaa hin argamne."
            )

    return "Tafsiirri aayataa kanaa hin argamne."


def load_oromo_tafsir(surah):
    file_path = TAFSIR_FOLDER / f"tafsir_oromo_surah_{surah}.json"

    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def get_oromo_tafsir(surah, ayah):
    tafsir_data = load_oromo_tafsir(surah)

    if tafsir_data is None:
        return None

    for item in tafsir_data:
        if int(item.get("ayah", 0)) == int(ayah):
            return item

    return None


if __name__ == "__main__":
    result = get_tafsir(2, 1)
    oromo_result = get_oromo_tafsir(1, 1)

    print("NUURUL-YAQIIN ISLAMIC AI")
    print("TAFSIIR IBN KATHIR")
    print(result[:500] if result else result)

    print("\nTAFSIIRA AFAAN OROMOO")
    print(oromo_result)