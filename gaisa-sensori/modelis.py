from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.tree import DecisionTreeClassifier

mape = Path(__file__).resolve().parent
dati = pd.read_csv(mape / "tirs.csv").sort_values("laiks")
pazimes = ["PT08.S1(CO)", "PT08.S2(NMHC)", "T", "RH"]

# Agrākās stundas izmantoju apmācībai, vēlākās atstāju pārbaudei.
robeza = len(dati) * 4 // 5
trenins = dati.iloc[:robeza]
tests = dati.iloc[robeza:]
modelis = DecisionTreeClassifier(max_depth=3, random_state=42)
modelis.fit(trenins[pazimes], trenins["augsts_CO"])
prognoze = modelis.predict(tests[pazimes])

biezaka_klase = trenins["augsts_CO"].mode().iloc[0]
patiesiba = tests["augsts_CO"]
baze = (patiesiba == biezaka_klase).mean()
precizitate = accuracy_score(patiesiba, prognoze)
print(f"Treniņš: {len(trenins)}, tests: {len(tests)}")
print(f"Modelis: {precizitate:.2%} | Bāzes līnija (vienmēr {biezaka_klase}): {baze:.2%}")
print("Modelis pārspēj bāzes līniju." if precizitate > baze else "Modelis nepārspēj bāzes līniju.")
pareizi_zemi, viltus_trauksmes, nepamaniti, pareizi_augsti = confusion_matrix(
    patiesiba, prognoze, labels=[0, 1]
).ravel()
print(f"Pareizi zem sliekšņa: {pareizi_zemi}, pareizi virs sliekšņa vai uz tā: {pareizi_augsti}")
print(f"Nepamatotas trauksmes: {viltus_trauksmes}, nepamanītas augsta CO stundas: {nepamaniti}")
