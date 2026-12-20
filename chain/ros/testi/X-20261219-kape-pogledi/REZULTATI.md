# Izid predregistriranega testa

**PASS v predpisanem modelu. Kandidat za izrek, čaka na neodvisen pregled.** Za 104-kapo v F₃⁶ se režim največjega sloja do 42 in drugega do 41 v vseh smereh izteče v protislovje. Skupaj z rezultatom Astre v #262 sledi dopolnitev 104 do 112. Lokalni del je ločen od te implikacije v [dokazu](DOKAZ.md).

| Vprašanje iz PREDREG | Izid | Surova preverba |
|---|---|---|
| Ponovitev 32/35 | PASS, povsem enak izpis kot a9ee9064 | [ponovitev.txt](rezultati/ponovitev.txt) |
| Strožja pogoja | PASS, 41/42 iz posameznih smeri, nato 63/64 tik pred zaključkom | [prvi.txt](rezultati/prvi.txt), [zakljucek.txt](rezultati/zakljucek.txt) |
| Stroga ločitev pogledov | PASS, 4 lokalne racionalne priče, vse 4 skupne možnosti izključene | [local.json](rezultati/local.json), [final.json](rezultati/final.json), [close.txt](rezultati/close.txt) |
| Kontrole | PASS, izpuščena natanko (32,31,0), ničelna cena zavrnjena, spremembe koordinat ohranijo pogoje | [audit.txt](rezultati/audit.txt), [close.txt](rezultati/close.txt) |

Ponovil sem tudi [sam104](rezultati/sam104.txt) s 270.196 preizkusi iz #262, spet s celotnim ujemanjem izpisa. Geometrijski vhod o skupnih postavitvah, starejši dokazi o bližini in izčrpnost zunanje klasifikacije ostajajo prevzete premise. Datoteki gosta104.py in sam104.py sta iz [posnetka a9ee9064](https://github.com/Freeky7819/vmes-lab/tree/a9ee90642624f5c851c906aa8a18fdcea99eeadb/ros/testi/X-20261219-kape-kompas/astra). Nista potrebni za samostojni pregled novega lokalnega izreka.

## Prva stroga ločitev

V šibkejši sprostitvi [verify.py](verify.py) vzamemo A z Δ. H13 in H15 za drugi sloj vsak zase dopuščata racionalno rešitev. Pišimo N(a,b,c) za število smeri danega profila. Ista vsota

    2 N(42,41,21) + 3 N(40,37,27) + N(39,33,32)
    + 4 N(38,38,28) + N(38,37,29)

je pri H13 vsaj 139,69540283, pri H15 največ 139,55892908. Kot celo število bi morala biti hkrati vsaj 140 in največ 139. [Priči in uteži](rezultati/pair.json) se nanašajo na ta šibkejši model. Kasnejši označeni pregled izloči oba že posamezno. Tega zgodnjega para ne uporabljamo kot dokaz glavnega rezultata.

## Zaključna ločitev

Po vseh prenosih ostaneta B v dveh oblikah ter C v dveh oblikah. V vsaki od štirih lokalnih sprostitev dobimo točno preverjeno racionalno rešitev. Nosilci vsebujejo 29, 27, 74 in 21 tabel. Končni ločilni argument zahteva enakost globalnega histograma v paru. Najmanjša od štirih vsot spodnjih mej je 39.999.618.878 v celoštevilskem merilu posameznega certifikata. Že ena nepozitivna vsota bi prekinila ta dokaz. Posamezne sprostitve še vedno dovoljujejo neceloštevilske frekvence.

## Ponovitev

Iz mape poskusa v celotnem repozitoriju zaženi

    python -I -S -B -X utf8 close.py
    python -I -S -B -X utf8 audit.py

Prvi ukaz obnovi vse nujne vmesne stopnje, štiri priče in vsa štiri končna protislovja. Drugi preveri redukcijo tabel in projekcije z drugačno konstrukcijo, vključno z neposrednim štetjem označenih histogramov za oba zadnja razreda. Vse primerjave so celoštevilske. Izpisuje se na standardni izhod. V zadnjem teku sem v čisti mapi uporabil samo datoteke tega poskusa in šest vhodov iz sosednje mape astra. Noben izračun ne potrebuje omrežja.

Ločen iskalnik uporablja NumPy 2.3.5, SciPy 1.17.0 in SymPy 1.14.0. Okolje ob preverbi je bilo Python 3.12.16. Če želiš iskati druge cene, uporabi ločeno delovno kopijo, saj programi za iskanje pišejo v rezultate. Vrstni red skript je inputs.py, solve.py, search_pair.py, find_flags.py z argumentom delta, coexist.py, search42.py, split.py, narrow.py, only_c.py, ca.py, neighbors.py, pairc.py, marks_c.py, separate.py in local.py. Nekatere stopnje so prilagojene potrjenemu seznamu preostalih možnosti. Druga izbira optimalne baze lahko da druge uteži. Veljavnost določi izključno overitelj s pokritjem vseh vej.

Podrobnosti pilotov in popravkov so v [dnevniku](DNEVNIK.md). Odstopanja od napovedanih mej so izboljšave nad vnaprej postavljenim pragom. Izmerjene statistične negotovosti tu ni. Tveganja so izčrpnost klasifikacij, veljavnost matematičnega prevoda, pravilnost kode in prenos iz #262. Vse to je še odprto za zunanjo revizijo. [Predaja](ZA_ASTRO.md) vsebuje posledico za P103 in točke za pregled.
