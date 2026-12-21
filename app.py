
import streamlit as st
import pandas as pd
from magazyn import generuj_towary, przyjecie, wydanie

st.set_page_config(page_title="Zarządzanie Magazynem Odzieżowym", layout="centered")
st.title("📦 System Zarządzania Magazynem (Etap 1)")
st.write("Aplikacja demonstracyjna dla studentów logistyki - dane przechowywane tylko w pamięci podręcznej.")

# 5. Inicjalizacja danych w st.session_state (tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥 / 📤 Nowa operacja")
with st.form("operacja_form"):
    nazwa_input = st.text_input("Nazwa towaru:")
    ilosc_input = st.number_input("Ilość:", min_value=1, step=1, value=1)
    rodzaj_operacji = st.selectbox("Wybierz typ operacji:", ["Przyjęcie", "Wydanie"])
    zatwierdz = st.form_submit_button("Wykonaj operację")

if zatwierdz:
    if not nazwa_input.strip():
        st.warning("Wprowadź nazwę towaru!")
    else:
        try:
            if rodzaj_operacji == "Przyjęcie":
                st.session_state["towary"] = przyjecie(
                    st.session_state["towary"], 
                    nazwa_input, 
                    ilosc_input
                )
                st.success(f"Pomyślnie przyjęto {ilosc_input} szt. towaru: '{nazwa_input}'!")
            elif rodzaj_operacji == "Wydanie":
                st.session_state["towary"] = wydanie(
                    st.session_state["towary"], 
                    nazwa_input, 
                    ilosc_input
                )
                st.success(f"Pomyślnie wydano {ilosc_input} szt. towaru: '{nazwa_input}'!")
        except ValueError as e:
            st.error(f"Błąd operacji: {e}")

# Wizualizacja aktualnego stanu magazynu
st.subheader("📊 Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

# 6. Dodatkowa funkcja: Alerty o niskim stanie zapasów (poniżej 5 sztuk)
st.subheader("⚠️ Alerty i optymalizacja zapasów")
niski_stan_limit = 5
towary_niski_stan = st.session_state["towary"][st.session_state["towary"]["liczba"] < niski_stan_limit]

if not towary_niski_stan.empty:
    st.warning(f"Poniższe towary wymagają pilnego zamówienia (stan < {niski_stan_limit} szt.):")
    st.dataframe(towary_niski_stan, use_container_width=True)
else:
    st.info("Wszystkie towary posiadają bezpieczną ilość zapasów (co najmniej 5 szt.).")
