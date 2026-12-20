# Če v 102-kapi manjka (40,40,22), je nujna ena od petih mrež

Naj bo X kapa velikosti 102 v F₃⁶, z največ enim rezom velikosti vsaj 41 med vsemi hiperravninami in brez reza nad 42. Veljajo isti nizkodimenzionalni vhodi kot v [STIK40](STIK40.md). Če ni smeri P=(40,40,22), obstajata dve različni smeri Q=(40,39,23) s takšno mrežo presekov, da je njen zgornji levi blok ena od naslednjih možnosti.

| 40/40 | 40/39 | 39/40 | 39/39 |
|---:|---:|---:|---:|
|17|17|17|11|
|18|17|16|12|
|18|18|15|12|
|19|18|13|13|
|19|18|14|13|

Vrstice in stolpci so urejeni po padajoči velikosti. Smeri po potrebi zamenjamo tako, da je drugi člen vsaj tolikšen kot tretji. Vseh pet preostalih velikosti v mreži sledi iz vsot. Za dokaz obstoja P bi zdaj zadoščala geometrijska izločitev teh petih možnosti. Ta korak je ločen. Minimalnosti seznama ali obstoja katere od teh konfiguracij ne trdim.

## Ponovitev

    python -I -S -B -X utf8 stik40_astra.py 1
    python -I -S -B -X utf8 petqq.py

Prvi ukaz med drugim zagotovi, da Q nastopi, če P ni. [Drugi overitelj](petqq.py) iz [certifikata](petqq.json) prebere samo seznam in celoštevilsko ceno. Izmed 40.526 mrež okoli Q jih 13 vsebuje vsaj eno od navedenih četveric, na ostalih 40.513 je največja cena −9.828.766. [Izpis](rezultati/petqq.txt) je iz pregleda brez zunanjih knjižnic.

## Dokaz dodatnih šestih koordinat

Ohranimo sestavljeni pogled V za Q iz STIK40. Za vsak pogled iz smeri Q v šopu označimo tri vrstice z A,B,C velikosti 40,39,23. Po afini identifikaciji slojev s F₃⁵ vzamemo točki a,c, ki sta težišči A,C, in točko b=−a−c. Označimo z d vsoto točk B. Ker je 39 deljivo s tri, je d vektor. Pri izbrani normali označimo z r,t,e razlike velikosti nivojev 1 in 2 v vrsticah. Odčitki a,b,c,d so r,e−r,−e,t po modulu tri. Zato izbrane točke pravilno sledijo tudi afini spremembi druge koordinate v šopu.

Uporabimo H,T,J iz STIK40, zdaj v poljubni izbrani točki z. Za vrstico U velikosti n in drugi vrstici D,E ter odčitek h točke z so

    H(U,z) = 121 Uₕ − 40n
    T(U,z) = 363 binom(Uₕ,2) − 39 binom(n,2) − (n−1) H(U,z)
    J(U,z) = 121 Σᵢ Dᵢ E₋ᵢ₋ₕ − 40 |D| |E|.

Prvih pet novih členov je 20(81−H(A,a+2d))−T(A,a+2d), J(B,b), T(B,b+2d), T(C,c+d), T(C,c+2d). Njihova povprečja so nenegativna po štetju sekant in mešanih parov iz STIK40.

Za šesti člen vzamemo najmanjši nenegativni ostanek q izraza 2(40−Aᵣ)+23−C₋ₑ pri deljenju s tri. To je dvakrat vsota kvadratov odčitkov razlik od a na A in enkrat od c na C. Tako je q kvadratna forma po normalah in Σq ≤ 162 po preverjanju diagonalnih oblik v petih spremenljivkah. Povprečje 162−121q je torej nenegativno.

Teh šest členov po vseh pogledih Q v šopu seštejemo in vstavimo za prvih 25 koordinat V. Zadnje štiri ostanejo pogoj za 41+ in tri variance. Prvih sedem uteži ima poljuben predznak, druge so nenegativne. Ker vsaka Q prispeva vseh 121 šopov in obstaja vsaj ena, skupna vsota cen ne more biti negativna. Če bi manjkalo vseh pet mrež, bi bila vsaka cena strogo negativna, kar je protislovje.

Pri iskanju sem uporabil numerično linearno programiranje in dodatno ceno za vsako vrsto stika glede na zahtevnost geometrijskega pregleda po nasvetu Senc. Iz prvotnega seznama šestih je odpadla četverica (18,17,17,10). Noben numerični korak ni potreben za overitev.
