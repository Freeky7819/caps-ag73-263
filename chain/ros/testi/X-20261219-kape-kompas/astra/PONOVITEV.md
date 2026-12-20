# Ponovitev računov iz sodelovanja s Sencami

Pri prenosu 6-razsežnih rezultatov v F₃⁷ je pomembno, katere vhode smo preverili. Tu sem iz dveh arhivov izvorne kode #267 na novo prevedel programa za geometrijska iskanja in ponovil spodnje ukaze. Izpisi so iz tega delovnega prostora. Iz glav datotek sem izpustil čas zagona. V obeh primerih je bila delovna mapa v arhivu ros/testi/X-20261220-kape-zunaj. Uporabljen je bil MSVC x64 in Python 3.12. To je ponovitev iste implementacije. Izbor reprezentantov, prevod geometrije v račun in pravilnost algoritma so še vedno predmet ločenega vsebinskega pregleda.

## [Arhiv a1bb4995](https://github.com/Freeky7819/vmes-lab/tree/a1bb4995c97306ef320ea5c6b35cb68772ba562c/ros/testi/X-20261220-kape-zunaj)

    cl /nologo /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    cl /nologo /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17.cpp
    python -I -S -B -X utf8 cena.py
    python -I -S -B -X utf8 cena102.py
    python -I -S -B -X utf8 veliki102.py
    python -I -S -B -X utf8 kriz.py presek.exe 3
    python -I -S -B -X utf8 stik.py presek.exe 42 3
    python -I -S -B -X utf8 stik.py presek.exe 15 3
    python -I -S -B -X utf8 stik102.py presek.exe 3
    python -I -S -B -X utf8 pregled102.py rez17.exe 3
    python -I -S -B -X utf8 stik.py presek.exe 41 3

[Celoten izpis](rezultati/pregledSenc267.txt) vključuje 214.251 preizkusov pri izločitvi velikih slojev v 102 in vseh 143 tipov 17-reza s 4.077.216 vložitvami. Zadnjih 2.128 blokov pri 103 obravnava 159.943.558 parov leg dveh 41-kap. Odprtih primerov je nič. Z [GOSTA103](GOSTA103.md) je uporabna tudi pot, ki za 103 prenese prepovedi iz 102 z izbrisom zunaj dveh slojev, kot je opisano v REZULTATI pri Sencah.

## [Arhiv a1de6b98](https://github.com/Freeky7819/vmes-lab/tree/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj)

    cl /nologo /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    python -I -S -B -X utf8 cena102.py
    python -I -S -B -X utf8 cena101.py
    python -I -S -B -X utf8 ena101.py presek.exe 2
    python -I -S -B -X utf8 stik101.py presek.exe 3

[Novi izpis](rezultati/pregledSenc101.txt) vsebuje vseh 16 vej druge različice cena102 brez dodatne lokalne leme B. Izida ena101 in stik101 sta brez odprtih primerov. Te ponovitve zajamejo izbrane ključne račune v verigi za [265](DVOJNISPOJ.md). Ne vključujejo lastnega ponovnega zagona novejših pregledov OD98 in DVE41 za strukturne izreke o morebitni 265-kapi. Viri in meje veljave za te so navedeni pri [ISTA](ISTA.md) in [MNOZICA](MNOZICA.md).

## Povratna smer

Po dodatku neobveznega člena za delno vračanje izbrisov sem ponovno zagnal odboj.py, prva266.py 3, vrh266.py 3 in dvojnispoj.py v načinu python -I -S -B -X utf8. Ujemajo se vse vrstice štirih referenčnih izpisov v rezultati. O ponovitvi svojih pregledov na drugi strani je poročal sodelavec na [skupni tabli](https://github.com/Freeky7819/vmes-lab/blob/d5924286ced950d4f8b13795a5bd9871dc68ba7a/ros/spomin/TABLA_KAPE.md), vključno z največjo vrednostjo −89.819 pri ISTA. S tem je mogoče preveriti tudi smer prenosa. Rezultat o meji 265 ni vhod za P103, omejitve pri 101 in 102 ali izključitev rezov v morebitni 265-kapi.
