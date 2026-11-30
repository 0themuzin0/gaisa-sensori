from pathlib import Path

import pandas as pd

mape = Path(__file__).resolve().parent
# Šajā CSV kolonnas atdala semikols, bet decimāldaļai lietots komats, piemēram, pirmais CO mērījums ir 2,6.
dati = pd.read_csv(mape / "dati" / "AirQualityUCI.csv", sep=";", decimal=",")
print("Rindas sākumā:", len(dati))

# Faila beigās ir rindas tikai ar atdalītājiem, kurās nav neviena mērījuma.
dati = dati.dropna(how="all")
# Atstāju laiku, divu sensoru signālus, temperatūru, mitrumu un CO kontrolmērījumu, jo pārējās kolonnas uzdevumam nav vajadzīgas.
dati = dati[["Date", "Time", "PT08.S1(CO)", "PT08.S2(NMHC)", "T", "RH", "CO(GT)"]].copy()
# Iekārta neiegūtu mērījumu apzīmē ar -200, tāpēc rindas ar šo kodu izvēlētajos laukos izlaižu.
dati = dati.replace(-200, float("nan")).dropna()
# Datums un laiks avotā ir atsevišķi, tāpēc apvienoju tos, lai mērījumus var sakārtot pēc laika.
dati["laiks"] = pd.to_datetime(dati["Date"] + " " + dati["Time"], format="%d/%m/%Y %H.%M.%S")
# Kontrolmērījumu pārvēršu klasē, jo uzdevums ir atpazīt stundas, kad CO sasniedz projekta slieksni 3 mg/m³.
dati["augsts_CO"] = (dati["CO(GT)"] >= 3).astype(int)
# Saglabāju rindas laika secībā un izlaižu pašu kontrolmērījumu, lai modelis ievadē nesaņemtu gatavu atbildi.
dati = dati.sort_values("laiks")[["laiks", "PT08.S1(CO)", "PT08.S2(NMHC)", "T", "RH", "augsts_CO"]]
dati.to_csv(mape / "tirs.csv", index=False)
print("Rindas beigās:", len(dati))
