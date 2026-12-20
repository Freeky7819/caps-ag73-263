# Izključitev oddaljene 102-kape s 64 mrežami

**P102.** Ob spodaj navedenih vhodih ni oddaljene 102-kape v F₃⁶. Pri glavni izbiri je zaprtih vseh 64 mrež. Pri drugi izbiri je zaprtih vseh 76 mrež. Vsaka pot potrebuje svojo ceno za nujnost vsaj ene izbrane mreže. Geometrijski del obeh poti vsebuje C++.

| Izbor | Mreže | Bloki | Pari leg | Po filtrih | Vozlišča | Ponovitve s pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|---:|
| manj102 | 64 | 5.819 | 3.134.809.451 | 595.589.931 | 7.339.150.154 | 15.646.695 | 0 |
| brez17 | 76 | 7.354 | 3.253.716.187 | 428.951.775 | 5.135.450.208 | 15.643.635 | 0 |

Blok je par mreže in predstavnika skupne celice. Štejemo izvedbe pregledov, zato lahko isti par leg ali ista priča prispeva večkrat. V prvi vrstici odpade na stik 16 skupaj 15.643.635 ponovitev s pričo, pri 17 pa 310 na tip 30, 950 na tip 78 in 1.800 na tip 142. V drugi vrstici so vse ponovitve pri 16. Vrstic ne seštevamo.

[Astrina cena](https://github.com/Freeky7819/vmes-lab/blob/70e5c47b4/ros/testi/X-20261219-kape-kompas/astra/SKUPAJ102.md) zagotovi vsaj eno od [64 mrež](https://github.com/Freeky7819/vmes-lab/blob/70e5c47b4/ros/testi/X-20261219-kape-kompas/astra/manj102.json), če je maksimalni rez 102-kape do 42 in ima med vsemi hiperravninami največ ena vsaj 41 točk. Ti predpostavki za oddaljeno kapo sta ločen vhod po [CISTA43](CISTA43.md), [DVE41](DVE41.md) in [TOCKE41](TOCKE41.md). Oddaljenost pomeni največ 83 skupnih točk s katerokoli 112-kapo. P102 pomeni, da taka 102-kapa ne obstaja.

## Kateri par pregledujemo

Pri P=(40,40,22) in Q=(40,39,23) sta smeri označeni z vrsticami in stolpci v tem vrstnem redu. Zapis (a,b,c,d) pomeni prvi dve vrstici in stolpca, bran po vrsticah. P smemo obrniti v enakih velikostih, enaka tipa smeri pa še transponirati. Za PQ je P v vrsticah. Za vsako od oznak iz certifikata se preveri dobesedno ta razpored.

| Vrsta | a=16 | a=17 | a=18 | a=19 |
|---|---:|---:|---:|---:|
| PP | 3 | 14 | 16 | 5 |
| PQ | 0 | 6 | 10 | 5 |
| QQ | 0 | 1 | 2 | 2 |

Za a≥17 zadoščajo vse 40-kape ob dani osi iz [VSOTA102 §1](VSOTA102.md), s formulami za vse štiri preostale celice iz [QQ40](QQ40.md). Za del PP in vse QQ so pregledi že v teh dveh datotekah. Dodatke daje [vec40.py](vec40.py). Pri PP za a=17 sta najdaljša tipa 78 in 142 v ločenem arhivu, na drugih 141 tipih pregledujemo istih šest četveric. Ta delitev je samo za razporejanje časa.

## Pri 16 je nujna pazljivost

[primer16.py](primer16.py) pokaže, zakaj iz samega stika (16,15,15,16) ne moremo dobiti protislovja. V modelu iz stars.py vzemimo po vrsti P₀, −P₀ in 22 manjkajočih razlik, kjer tu P₀ označuje standardizirano 45-kapo stars.P. Prečno normalo (1,0,0,1,1,1) uporabimo v koordinatah iz tega programa. Prehod z leve na desno dobimo z izbrisom 2,3,3,2 točk v zgornjem levem bloku.

    18 18 9        16 15 9
    18 18 9   →    15 16 9
     9  9 4         9  9 4

Pri izbiri leksikografsko prvih preostalih točk v vsaki celici ima desna kapa največji sloj 45 in skupaj 65 slojev velikosti vsaj 41. Obe kapi preverimo neposredno po parih. Manjša je vsebovana v večji.

### Vseh 748 tipov

[stik16.py](stik16.py) uporablja isto načelo kot sedemnajst.py iz astra. Pri 16-kapi v štirih razsežnostih je po [MEJA](../X-20261219-kape-kompas/astra/MEJA.md) povprečje v enako 16·(81−16)/(2·40)=13, povprečje h pa 16·(81−16²)/40=−70. Zato ima vsaj en profil h−4v≤−122. Program uporablja šibkejši pogoj h−4v≤−58. [prelet.py](prelet.py) preveri, da pri danih mejah oba pogoja izbereta iste profile. Izmed profilov s členi do 9 so to

    (9,7,0), (9,6,1), (8,8,0), (8,7,1), (8,6,2), (7,7,2), (7,6,3).

V treh razsežnostih naštejemo kape od 6 do 9, ki vsebujejo nič. Za vsak profil izberemo prvo celico do afinih ekvivalenc po orbits in drugo do premikov. Premika sta neodvisna zaradi striga. Tretjo celico izberemo iz vseh točk, ki ne zaključijo prepovedane trojice s prvima dvema, ter pri velikosti tri izločimo še premico. Na 92.372 postavitvah uporabimo sig kot grobo razdelitev, enačimo le s preslikavo iz transforms. Uporabljamo iste funkcije kot v lice18.py. Zadnji trije profili ne dodajo novih tipov. Pri ponovitvi se vedno pregledajo vsi.

### Drugi pregled ob priči bližine

Tudi za a=16 sta obe osi dolgi 40. Uporabimo enake strige in grupo kakor v [CISTA43 §2](CISTA43.md). Vsakič posebej iz preostalih štirih celic iščemo 38 točk po [QQ40](QQ40.md). Pri dodatnih šestih PP s stikom 17 uporabimo enak postopek za 39 točk z oznako PPD. Če je prva preiskava uspešna, [stik40.cpp](stik40.cpp) pri a=16 ali PPD pokliče witness iz [presek.cpp](presek.cpp). Kandidat za 112-kapo B mora prestati iscap, kjer preverimo velikost in vsak par različnih točk. Ob neuspešni rekonstrukciji ostane par odprt. Ob uspehu ponovimo celotno iskanje za isti par osi z zahtevo vsaj 19 točk zunaj B, upoštevaje tudi že izbrani osi. Vsaka oddaljena rešitev to izpolnjuje. Zato smemo par izločiti, če drugo iskanje propade. Pred vsakim novim parom ponastavimo zahtevo, da nobena priča ne postane pogoj v drugem primeru.

## Ponovitev

Iz imenika astra pri 70e5c47b4 v #268

    python -I -S -B -X utf8 skupaj102.py manj102.json

Od 80.334 mrež je zadetkov 198 pri P in 13 pri Q brez P v šopu. Za preostalih 80.123 je največja cena −9.461.436. Iz te mape s Pythonom 3.12 in prevajalnikom v x64 Native Tools za Visual Studio 2022

    python -I -S -B -X utf8 primer16.py
    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 stik40.cpp
    python -I -S -B -X utf8 stik16.py stik40.exe 16 6
    python -I -S -B -X utf8 vec40.py PP stik40.exe 17 2 --rob
    python -I -S -B -X utf8 vec40.py PP stik40.exe 17 3
    python -I -S -B -X utf8 vec40.py PP stik40.exe 18 3

Za vsako vrednost a=17,18,19 še spodnji štirje ukazi, kjer a nadomestimo s številom.

    python -I -S -B -X utf8 stik40.py stik40.exe a 3
    python -I -S -B -X utf8 dodatne40.py stik40.exe a 3
    python -I -S -B -X utf8 qq40.py stik40.exe a 3
    python -I -S -B -X utf8 vec40.py PQ stik40.exe a 3

Nazadnje, z datoteko manj102.json iz prej navedene različice Astre v sosednji mapi astra ali s potjo do nje kot argumentom

    python -I -S -B -X utf8 most64.py

[most64.py](most64.py) primerja seznam nujnih stikov z arhivi, preveri oznake modelov, večkratnosti, števce in nič odprtih. Posamezni gonilniki prej obnovijo vse tipe, izvedejo geometrijski pregled in primerjajo vsako vrstico izpisa z arhivom. Sam most64.py ne izvede niti geometrije niti cene. Za nedokončane račune možnost `--stanje` izpiše manjkajoče dele.

Arhiv po vrsticah podaja model v šestnajstiškem zapisu, velikost grupe, a,b,c,d, dolžini seznamov leg, preostanek po filtrih, vozlišča, pri a=16 in v obeh datotekah vecPP za a=17 še število ponovitev ob priči, na koncu število odprtih parov. Produkt dolžin je število pregledanih parov. Pri različnih mrežah se isti par lahko pregleda večkrat.

## Rezervna pot prek 76 mrež

[Astrin BREZ17](https://github.com/Freeky7819/vmes-lab/blob/8fe3b0aaa/ros/testi/X-20261219-kape-kompas/astra/BREZ17.md) ob dodatnem vhodu [VSOTA102](VSOTA102.md) izpusti (17,15,14,16) in (17,15,15,16). Zajame vseh pet PP pri 16. Za 11 porazdelitev kvadratne forme na jedru vsote je na 80.087 mrežah zunaj izbora skupaj 880.957 vrednotenj, največja cena je −989.484. K že navedenim geometrijskim preverjanjem dodamo še vecQQ pri 18. Četverica (18,17,17,10) je že v qq40 in se v povzetku šteje enkrat.

    python -I -S -B -X utf8 vsota102.py
    python -I -S -B -X utf8 vec40.py QQ stik40.exe 18 2

V mapi astra pri 8fe3b0aaa preverimo rezervno ceno.

    python -I -S -B -X utf8 brez17.py

V tej mapi za primerjavo arhivov uporabimo naslednji ukaz in po potrebi dodamo pot do brez17.json.

    python -I -S -B -X utf8 most64.py --76
