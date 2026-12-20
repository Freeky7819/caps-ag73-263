# Preostanek F3

Mapa naj vsebuje izvirno datoteko `rezultati/jedra16.txt` z Windowsovimi zaključki vrstic CRLF. Vhod ima 298.361.227 bajtov. Zgoščeno vrednost SHA-256 preveri sam program. Uporablja samo standardno knjižnico Pythona 3 in prevajalnik C++17 z OpenMP. Na Linuxu je privzeti prevajalnik g++. Vključene naj ostanejo kontrole assert.

## En računalnik

V razpakirani mapi na Linuxu, denimo s 64 nitmi, je ukaz

```sh
python3 nadaljuj.py --niti 64 --deli 16
python3 nadaljuj.py --preveri --deli 16
```

Prvi ukaz prevede program in obdela vse dele. Po prekinitvi ponovi isti ukaz. Dokončane dele preskoči. Ime izhoda vsebuje število delov in ostanek. Če uporabiš 16 delov, se kratki preizkusi z deliteljem 1024 ponovijo kot del celotnega računa.

## Več računalnikov

Za štiri stroje uporabi različne polodprte intervale. Primer za prvi in zadnji stroj je spodaj. Na srednjih dveh izberi [4,8) in [8,12).

```sh
python3 nadaljuj.py --niti 64 --deli 16 --od 0 --do 4
python3 nadaljuj.py --niti 64 --deli 16 --od 12 --do 16
```

Združi nastale datoteke iz `izracun/` v eno mapo istega imena in zaženi drugi ukaz za preverjanje. Vsak proces naj ima svojo mapo za prevajanje. Za hitro meritev enega dela je na voljo tudi ukaz

```sh
python3 nadaljuj.py --niti 16 --deli 1024 --od 7 --do 8
```

## Kaj šteje kot zaključek

Ukaz naj se konča s kodo 0, preverjenimi 6.426.093.440 pari, nič manjkajočimi deli in nič nerešenimi listi. Program kontrolira oznako DONE, obseg, vsoto števcev in obstoj izhodov. Vrniti je treba vse datoteke `.log` in `.txt` iz `izracun/`, tudi prazne datoteke. Izhodna koda 2 označi manjkajoče dele, koda 3 pa vsaj en nerešen list. V tem primeru vsaka vrstica v neprazni datoteki `.txt` vsebuje eno 102-kapo v zapisu s potencami 3. Sledi še preverjanje oddaljenosti. Sam izpis take kape ne ovrže F3.

Neposredno prevajanje in zagon brez gonilnika je mogoč z ukazoma

```sh
g++ -std=c++17 -O3 -march=native -fopenmp server.cpp -o server
OMP_NUM_THREADS=64 ./server 0 1 0 preostanek > preostanek.log
```

Argumenti so način, delitelj, ostanek in predpona izhoda. Način 0 pokrije obe skupini. Ločena načina 1 in 2 uporabljata vsak svoje številčenje. Za združeno kontrolo z gonilnikom uporabi način 0. Pod Windows je vključen prevajalni ukaz za lokalno namestitev VS Build Tools 2022.

Program je bil preveden in preizkušen v Windows z MSVC. Linuxova različica ukazov je pripravljena za najeti strežnik. Ne uporabljaj zastavice `-DNDEBUG`. Pri ponavljanju celotne raziskave se lahko izbira predstavnikov kap in vrstni red datotek zaradi večnitnosti razlikujeta. Za deljenje računa na ostanke morajo vsi stroji prebrati isti priloženi vhod.
