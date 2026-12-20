# Nujna oddaljena 101-podkapa pri 265 točkah

**Izrek ob navedenih lokalnih vhodih.** Če obstaja 265-kapa v F₃⁷, vsebuje v neki hiperravnini 101 točko, ki ima s katerokoli 112-kapo v tej hiperravnini skupnih največ 83 točk. Če bi torej vsaka 101-kapa v F₃⁶ imela vsaj 84 skupnih točk s kako 112-kapo (P101), bi veljalo **a(7)≤264**. Ta zadnja meja je pogojna. P101 ostaja odprto vprašanje.

Pri tej trditvi se izognemo P103 in novim geometrijskim vhodom iz #267. Uporabljamo iste lokalne leme in klasifikacije kot v prvem izreku [NUJNI102](NUJNI102.md), pa tudi zgolj veje za **bližnjo** 101 iz [PRAG101](PRAG101.md). Dopolnitve od 104 v splošnem tukaj ne potrebujemo. Novi so sestava teh vej s 41 dodatnimi, omejitev prečnih premic od 101 naprej in hkratna izključitev 18 profilov na vseh mestih, kjer jih potrebujemo.

## Dokaz

Predpostavimo, da nobena od hiperravnin nima take 101-podkape. Potem ima vsak rez z vsaj 101 točko presek vsaj 84 s kako 112-kapo M. Za to zadostuje poljubnih 101 njegovih točk. Po [PRESEK](PRESEK.md) ima rez zunaj te M največ eno točko, pri vsaj 104 pa nobene. V vsaki mreži tako pri prečnih vsotah vsaj 104 zadošča pogoj hill, od 101 do 103 pa unija hill in možnosti z eno izjemo. Zanje pri 103 in 102 vzamemo predstavnike iz [BLIZU](BLIZU.md), pri 101 vse podprofile po izbrisu ene točke iz modela z izjemo pri 102. Upravičenost izbrisa z ohranjeno izjemo utemeljuje PRAG101. Prečne vsote do vključno 100 so brez dodatnega pogoja.

Iz 456 profilov dobimo 109 kritičnih kakor v PREHOD. Pri b≥103 odpade vseh 55 profilov po izračunu v [RAZMIK](RAZMIK.md) z d=224−a−b+[a=103]+[b=103]. Naj bo t=(a,b,c) leksikografsko največji prisotni kritični profil.

* Pri a≥104 in b enakem 101 ali 102 je skupno število izbrisov d≤225−a−b. Tukaj in spodaj smemo dodatno brisati do navedene vrednosti. Pri d≤16 uporabimo 27 lukenj, pri d=17 do 21 pa 40,45,50,56,62. V vseh 18 primerih je to manj od c. Nobeden ne more nastopiti niti kot prečna smer, tudi če je manjši od t.
* Pri (103,102,60) je enak sklep za **vsebovani** prvi sloj, ker imamo 20 izbrisov in največ 56 lukenj. Pri eni izjemi ostane 21 izbrisov, zato moramo to vejo preveriti samostojno. V notranji tabeli prepovedanih profilov smeri (103,102,60) ne odstranimo na podlagi izračuna za samo eno od vej.
* Pri prvem sloju velikosti 102 ali 103 ločimo vsebovanega in bližnjega z eno izjemo. Če je drugi sloj velik vsaj 99 in je d=224−a−b+[prvi ima izjemo] tako majhen, da njegova meja lukenj ne zadošča za c, druga vrstica ne more biti v 112-kapi. V nekaterih vejah zato uporabimo p2 iz NUJNI102, torej največ 87 v dveh največjih vzporednih rezih te vrstice. Pri 99 je vhod par99.py, pri 100 do 102 lema A iz [DVOJICA](DVOJICA.md).
* V vseh ostalih primerih s prvim vsaj 102 preverimo cene core+ oziroma near iz NUJNI102, s po 20 dodatnimi neenačbami kot pri N=266. Pri T=(101,101,63) in U=(101,100,64) uporabimo [PRAG101](PRAG101.md), kjer pod našo predpostavko zadoščata zgolj veji hill in near vsakega profila. Uporabljena je širša prečna podpora kot zgoraj, kar je dovolj.

Za 41 dodatnih vej je bilo preverjenih **39.863.931 matrik in 59.212.303 dvigov**. Najvišja cena je −74.938. Protislovje torej velja za vsak možen prvi prisotni kritični profil, kar dokazuje izrek.

## Ponovitev

Iz te mape, po predhodnih lokalnih preverjanjih iz NUJNI102

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 nujni101.py 4

Prvi ukaz opravi tudi dodatni veji odd, katerih sklepa za ta izrek ne potrebujemo. [Drugi overitelj](nujni101.py) uporabi [certifikat](nujni101.json) in objavljeno skupno funkcijo calculate v [prva266](prva266.py), razširjeno s parametri za 265, označene histograme 101 in drugačen nabor prečnih premic. Privzeti način pri 266 ostane isti. Zadnja zastavica vsake vrstice zdaj pove, ali se hkrati odstrani vseh 18 izključenih profilov. Pet cen zahteva ta dodatek. Vse večje kritične smeri so v vsakem primeru prepovedane. Vsaka cena je preverjena s celimi števili, brez paketov in solverja, [izpis je tu](rezultati/nujni101.txt). Za iskanje sem uporabil NumPy, HiGHS preko SciPy in pripravo vzorcev s C++.
