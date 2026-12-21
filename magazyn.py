
import pandas as pd
import random

def generuj_towary(seed=42):
    # Użycie random.Random z ziarnem dla powtarzalności
    rng = random.Random(seed)
    
    # Przykładowe towary dla wariantu magazynu odzieżowego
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
    
    # Losowanie stanów początkowych od 5 do 50 sztuk
    dane = []
    for nazwa in nazwy_towarow:
        liczba = rng.randint(5, 50)
        dane.append({"nazwa": nazwa, "liczba": liczba})
        
    # Zwrócenie jako pandas DataFrame z dokładnie wymaganymi kolumnami
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    # Kopia ramki danych, aby nie mutować oryginału bezpośrednio
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    
    # Sprawdzenie czy towar już istnieje
    maska = nowy_df["nazwa"].str.lower() == nazwa_lower
    if maska.any():
        # Zwiększenie liczby istniejącego towaru
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, "liczba"] += n
    else:
        # Dopisywanie nowego towaru wyłącznie przez pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa.strip(), "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    
    # Sprawdzenie czy towar istnieje w bazie
    maska = nowy_df["nazwa"].str.lower() == nazwa_lower
    if not maska.any():
        raise ValueError(f"Towar '{nazwa}' nie istnieje w magazynie!")
        
    indeks = nowy_df[maska].index[0]
    stan_obecny = nowy_df.loc[indeks, "liczba"]
    
    # Walidacja ilości
    if stan_obecny < n:
        raise ValueError(f"Niewystarczająca ilość towaru '{nazwa}'! Dostępne: {stan_obecny}, wymagane: {n}.")
        
    # Pomniejszenie stanu (przy stanie 0 towar zostaje w tabeli)
    nowy_df.loc[indeks, "liczba"] = stan_obecny - n
    return nowy_df
