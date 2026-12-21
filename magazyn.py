magazyn_code = """import pandas as pd
import random

def generuj_towary(seed=42):
    rng = random.Random(seed)
    nazwy_towarow = [
        "buty rick owens",
        "bluza celine",
        "czapka arcteryx",
        "kurtka loro piana",
        "skarpety alexander mcqueen",
        "buty giuseppe zanotti",
        "pasek hermes",
        "okulary balenciaga"
    ]
    dane = []
    for nazwa in nazwy_towarow:
        liczba = rng.randint(5, 50)
        dane.append({"nazwa": nazwa, "liczba": liczba})
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    maska = nowy_df["nazwa"].str.lower() == nazwa_lower
    if maska.any():
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, "liczba"] += n
    else:
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa.strip(), "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
    return nowy_df

def wydanie(df, nazwa, n):
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    maska = nowy_df["nazwa"].str.lower() == nazwa_lower
    if not maska.any():
        raise ValueError(f"Towar '{nazwa}' nie istnieje w magazynie!")
    indeks = nowy_df[maska].index[0]
    stan_obecny = nowy_df.loc[indeks, "liczba"]
    if stan_obecny < n:
        raise ValueError(f"Niewystarczająca ilość towaru '{nazwa}'! Dostępne: {stan_obecny}, wymagane: {n}.")
    nowy_df.loc[indeks, "liczba"] = stan_obecny - n
    return nowy_df
"""
