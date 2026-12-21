app_code = '''import streamlit as st
import pandas as pd
from magazyn import generuj_towary, przyjecie, wydanie

st.set_page_config(page_title="Zarządzanie Magazynem Odzieżowym", layout="centered")

# Modern Dark Look z wykorzystaniem CSS injection
css_style = """<style>
    .stApp {
        background-color: #0e1117;
        color: #ecf0f1;
    }
    div[data-testid="stForm"] {
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 10px !important;
        padding: 20px !important;
    }
    h1, h2, h3 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
    }
    button[kind="primaryFormSubmit"] {
        background-color: #00ff88 !important;
        color: #000000 !important;
        font-weight: bold !important;
        border-radius: 5px !important;
        transition: 0.3s ease;
    }
    button[kind="primaryFormSubmit"]:hover {
        background-color: #00cc6e !important;
        box-shadow: 0px 0px 10px #00ff88;
    }
</style>"""

st.markdown(css_style, unsafe_allow_html=True)

st.title("🕶️ Archive Vault: Dark Mode Warehouse")
st.write("Ekskluzywny system logistyczny do zarządzania unikalną odzieżą (Etap 1).")

if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary(seed=42)

st.subheader("📥 / 📤 Nowa operacja")
with st.form("operacja_form"):
    lista_towarow = list(st.session_state["towary"]["nazwa"].unique())
    rodzaj_operacji = st.selectbox("Wybierz typ operacji:", ["Przyjęcie", "Wydanie"])

    if rodzaj_operacji == "Przyjęcie":
        opcja_towaru = st.radio("Typ towaru:", ["Wybierz z istniejących", "Dodaj całkowicie nowy towar"])
        if opcja_towaru == "Dodaj całkowicie nowy towar":
            nazwa_input = st.text_input("Wpisz nazwę nowego towaru:")
        else:
            nazwa_input = st.selectbox("Wybierz towar z listy:", lista_towarow)
    else:
        nazwa_input = st.selectbox("Wybierz towar do wydania:", lista_towarow)

    ilosc_input = st.number_input("Ilość:", min_value=1, step=1, value=1)
    zatwierdz = st.form_submit_button("Wykonaj operację")

if zatwierdz:
    if not nazwa_input or not nazwa_input.strip():
        st.warning("Nazwa towaru nie może być pusta!")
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

st.subheader("📊 Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

st.subheader("⚠️ Alerty i optymalizacja zapasów")
niski_stan_limit = 5
towary_niski_stan = st.session_state["towary"][st.session_state["towary"]["liczba"] < niski_stan_limit]

if not towary_niski_stan.empty:
    st.warning(f"Poniższe towary wymagają pilnego zamówienia (stan < {niski_stan_limit} szt.):")
    st.dataframe(towary_niski_stan, use_container_width=True)
else:
    st.info("Wszystkie towary posiadają bezpieczną ilość zapasów (co najmniej 5 szt.).")
'''
