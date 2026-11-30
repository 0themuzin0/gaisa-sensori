Darbam izvēlējos UCI datu kopu "Air Quality". Mērījumi veikti pie ceļa kādā Itālijas pilsētā. Viena rinda tabulā atbilst vienai stundai. Stacija reģistrēja sensoru signālus, temperatūru un mitrumu, bet blakus esošais analizators mērīja arī oglekļa monoksīda (CO) koncentrāciju. Pēc analizatora rādījuma varēju pārbaudīt katru modeļa atbildi. Datu kopas saite un lejupielādes datums ir failā \[AVOTS.txt](dati/AVOTS.txt).



CSV failā bija 9 471 datu rinda. Kolonnas tajā atdalītas ar semikolu, bet decimāldaļām lietots komats. Faila beigās atradu 114 rindas, kurās bija tikai semikoli. Tās izlaidu. Svarīgāka problēma bija vērtība "-200", ar kuru datu autors apzīmēja trūkstošu mērījumu. CO kolonnā vien tā parādījās 1 683 reizes. Ja es atstātu "-200" kā parastu skaitli, programma to pieskaitītu zemajiem CO rādījumiem arī tad, kad par konkrēto stundu nekas nav zināms.



Pēc tukšo rindu izņemšanas atmetu vēl 2 013 stundas, kurām trūka CO kontrolmērījuma vai kāda no četriem modelim vajadzīgajiem rādījumiem. Ja vērtības trūka tikai kolonnā, kuru darbā neizmantoju, rindu paturēju. Beigās palika 7 344 stundas. Apvienoju datumu un laiku vienā kolonnā un sakārtoju ierakstus no vecākā uz jaunāko.



Katru stundu iedalīju vienā no divām grupām. Ja analizators uzrādīja vismaz 3 mg/m³ CO, atbilde bija 1. Ja rādījums bija zemāks, atbilde bija 0. Šo robežu izvēlējos mācību darbam. Modelim vajadzēja noteikt atbildi par to pašu stundu, izmantojot tikai abu sensoru signālus, temperatūru un relatīvo mitrumu.



Pirmās 5 875 stundas izmantoju apmācībai, bet pēdējās 1 469 atstāju pārbaudei. Tā varēju redzēt, kā modelis tiek galā ar mērījumiem, kas veikti vēlāk. Izvēlējos lēmumu koku ar dziļumu 3. Apmācības laikā tas atrod, pie kādām rādījumu vērtībām sadalīt stundas grupās. Lai vienai stundai nonāktu līdz atbildei 0 vai 1, kokam jāveic ne vairāk kā trīs secīgas pārbaudes.



Treniņa datos biežākā atbilde bija 0. Ja katrai testa stundai automātiski piešķirtu 0, pareizas būtu 1 191 no 1 469 atbildēm jeb \*\*81,08 %\*\*. Tā ir bāzes līnija. Lēmumu kokam pareizas bija 1 398 atbildes jeb 95,17 %. Starpība ir 207 pareizi novērtētas stundas jeb 14,09 procentpunkti. Praksē svarīgākais ir tas, kas notika ar 278 stundām, kurās CO tiešām sasniedza robežu. Vienmēr minot 0, visas paliktu nepamanītas. Modelis atrada 233 no tām.



Stacijas uzraudzības sistēmā es pie prognozes 1 žurnālā pieliktu atzīmi "pārbaudīt CO". Tehniķis atvērtu analizatora ierakstu par konkrēto stundu un pārbaudītu, vai rādījums tiešām sasniedza 3 mg/m³. Tas dotu konkrētu sarakstu ar stundām, kuras apskatīt vispirms.



Testā bija 26 nepamatotas trauksmes. Katrā no šiem gadījumiem tehniķis veltītu laiku pārbaudei un žurnālā redzētu, ka CO tomēr bija zem robežas. Vēl 45 stundās bija pretēja kļūda - CO sasniedza robežu, bet modelis to nepamanīja. Šo kļūdu uzskatu par sliktāku, jo attiecīgā stunda vispār neparādītos tehniķa pārbaudes sarakstā.



Ar šo modeli nedrīkst aizstāt CO signalizatoru telpā. Modelis apmācīts uz āra stacijas datiem, turklāt katrs ieraksts ir vidējais rādījums par veselu stundu. Ja koncentrācija strauji pieaugtu tikai uz dažām minūtēm, stundas vidējais rādījums joprojām varētu būt zems.



Man izdevās sakārtot stacijas datus un pārbaudīt, par cik modelis pārspēj vienkāršu minējumu. Visas stundas ar paaugstinātu CO atpazīt neizdevās, jo 45 no tām palika bez atzīmes. Nākamreiz daļu treniņa datu atstātu dažāda dziļuma koku salīdzināšanai un pārbaudītu, vai kāds no tiem palaiž garām mazāk šādu stundu.

