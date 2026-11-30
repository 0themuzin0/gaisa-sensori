Šajā darbā pārbaudīju, vai pēc gaisa kvalitātes stacijas sensoru rādījumiem var noteikt, kurās stundās oglekļa monoksīda (CO) koncentrācija sasniedza 3 mg/m³. Modelim ir četri ievades dati - divu sensoru signāli, temperatūra un gaisa mitrums. Pareizo atbildi katrai stundai var pārbaudīt pēc atsevišķa CO mērījuma.



Projektu palaidu Windows vidē ar Python 3.12. Datu apstrādei izmantoju pandas, bet modeļa apmācībai - scikit-learn. Lai palaistu projektu, atver PowerShell mapē, kur atrodas abi Python faili, un izpildi šīs komandas pēc kārtas. Pirmā komanda uzinstalē bibliotēkas, tāpēc nākamajā reizē pietiek ar pēdējām divām.



py -3.12 -m pip install --only-binary=:all: pandas==2.2.3 scikit-learn==1.8.0

py -3.12 tirisana.py

py -3.12 modelis.py



"tirisana.py" nolasa sākotnējo CSV no mapes "dati" un izveido sakārtotu failu "tirs.csv". Oriģinālais fails paliek savā vietā. Pēc šī soļa terminālī jāparādās, ka no 9 471 rindas palikušas 7 344.



"modelis.py" nolasa "tirs.csv", apmāca modeli un pārbauda to uz vēlākām stundām. Terminālī var redzēt modeļa precizitāti, bāzes līniju un kļūdu skaitu. Ko šie rezultāti nozīmē un kā tos varētu izmantot tehniķis, aprakstīju failā "rezultati.md".

