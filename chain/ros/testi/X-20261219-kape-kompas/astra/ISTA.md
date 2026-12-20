# Dva odboja dasta enako obrnjeni 45-kapi

**Trditev ob spodnjih vhodih.** Če obstaja 265-kapa v F₃⁷, je njena prva prisotna kritična smer po padajočem leksikografskem vrstnem redu ena od

    (102,102,61), (102,101,62), (102,100,63), (102,99,64).

V tej smeri je **vsak sloj velikosti 102 oddaljen**. V svoji hiperravnini ima z vsako 112-kapo največ 83 skupnih točk. To okrepi [NUJNI101](NUJNI101.md) ob dodatnih geometrijskih vhodih, saj zdaj zadošča že P102 za sklep **a(7)≤264**. P102 je tukaj odprta trditev o bližini vsake 102-kape v F₃⁶. Izraz »prva kritična« dovoljuje večji nekritični profil.

## Vhodi in novost

* Iz [PRAG101](PRAG101.md) prevzamemo izključitev prvih kritičnih smeri pri 101 z vsemi njegovimi vhodi. Iz [ODBOJ](ODBOJ.md) prevzamemo geometrijo skupnega preseka 45-kap, pri vsaj 37 točkah sta starša ista. Iz [NUJNI102](NUJNI102.md) prevzamemo cene core in near ter njuno izpeljavo iz geometrije izbrisov. Iz [NUJNI101](NUJNI101.md) potrebujemo samo račun za b≥103, zdaj ob P103 iz sodelovanja s Sencami. Sklep o nujni 101 ni vhod.
* Dodatno od Senc v [#267 pri 19bad208](https://github.com/Freeky7819/vmes-lab/tree/19bad208425332701af9d91bbd78b5fcc4972025/ros/testi/X-20261220-kape-zunaj) uporabimo [OD98, prva trditev](https://github.com/Freeky7819/vmes-lab/blob/19bad208425332701af9d91bbd78b5fcc4972025/ros/testi/X-20261220-kape-zunaj/OD98.md). V katerikoli smeri z dvema vzporednima slojema velikosti vsaj 42 v šestih razsežnostih že velikost 98 zagotavlja vsebovanost v 112-kapi. Pri oddaljeni 101 potrebujemo še okrepitev [STO_ENA](https://github.com/Freeky7819/vmes-lab/blob/19bad208425332701af9d91bbd78b5fcc4972025/ros/testi/X-20261220-kape-zunaj/STO_ENA.md), po kateri pri prvem sloju vsaj 43 drugi ne preseže 39. Ti geometrijski rezultati vključujejo tudi ponovljiva iskanja s C++. Omejitev DVE41 tukaj ne uporabimo.
* Nova sta spodnja izpeljava za enako obrnjena starša ter celotna sestava 60 cen. Pri iskanju sem uporabil NumPy, HiGHS preko SciPy in pripravo vzorcev s C++. V tem delu sta potrdilo in pregled mrež povsem celoštevilska v Pythonu s standardno knjižnico.

## Lema o enaki orientaciji

Za 45-kapo P v petih razsežnostih ima 45 vsot v P+P natanko eno urejeno predstavitev, vseh preostalih 198 pa po deset. Enkratne so 2x za x v P. [Preverba](ista.py) to izračuna na modelu iz [MEJA](MEJA.md). Po afini enoličnosti trditev velja za vsako 45-kapo.

Naj dve celici mreže ležita do največ d izbrisov skupaj na dveh translacijah **iste** 45-kape. Natančneje, celici vsebujeta vsaka podmnožico pripadajoče translacije, pri čemer manjka v obeh skupaj največ d točk. Dodatne točke zunaj translacij lahko zanemarimo. Če je d≤9, ima tretja celica na njuni premici **največ d točk**. Vsaka izbrisana točka namreč pokvari največ eno od desetih predstavitev dane vsote, ker so pari v dveh označenih kopijah disjunktni. Prav tako lahko odpravi največ eno enojno vsoto. Tretja celica lahko vsebuje le negative odpravljenih vsot. Neodvisni translaciji samo premakneta ves seznam vsot.

## Kdaj se to zgodi

V mreži z vrsticami x,y,z izberimo x v bližnji 112-kapi M z največ ε izjemami, ε∈{0,1}. Prva vrstica je urejena. Kadar je v M posebna, sta veliki celici na mestih 0 in 1. Središče pri tem prepoznamo po najmanjšem nivoju velikosti do 22+ε, saj pri n≥102 tudi po 11 izbrisih noben navaden nivo nima manj od 25 točk.

Izberimo i med 0 in 1 ter vrstici A,B v kateremkoli vrstnem redu y,z. Za j med 0,1,2 pišimo

    a=xᵢ,   b=x₁₋ᵢ,   r=Aⱼ,   u=B₋ᵢ₋ⱼ,   n=a+r+u.

Vsi indeksi so po modulu tri. Potrebujemo r>23 in u≤23. Za prečni rez (a,r,u) uporabimo naslednje zadostne pogoje za bližino z največ e izjemami.

| Pogoj, po vrsti | e |
|---|---:|
| n≥104 ali n≥98 in min(a,r)≥42 | 0 |
| n=103 | 1 |
| n=102 in max(a,r)≥43 | 1 |
| n=101 in max(a,r)≥43 in min(a,r)≥40 | 1 |

Prva vrstica sledi iz P103 s PRESEK oziroma OD98, druga iz P103, tretja iz STO_DVE in zadnja iz STO_ENA. V zadnji vrstici je pogoj na manjši sloj bistven. V primerih pri 101 do 103 je navadni minimum vsaj 24, v primeru OD98 dva sloja po 42 že sama izključita navadno smer. Zato je smer posebna, kadar ta test uporabimo.

Pri a≥37+ε+e se v skupni celici obe 45-kapi ujemata na vsaj 37 točkah in sta enaki. Označimo ju s Q. Ker je vsaka polna 112-kapa centralno simetrična, imata drugi veliki celici x₁₋ᵢ in Aⱼ obe starša oblike v−Q, vsaka s svojim v. Linearni del preslikave med vzporednimi celicami je v obeh primerih negacija v istem petrazsežnem vektorskem prostoru. To je razlog, da dobimo isti predznak. V obeh skupaj zadošča največ

    d = 90−b−r+ε+e

izbrisov. Po lemi pri d≤9 sledi Bᵢ₋₁₋ⱼ≤d. Ta celica je na drugi premici od B₋ᵢ₋ⱼ. Filter echo opravi oba izbora i in obe zamenjavi A,B.

## Sklep in overitev

Vseh 55 profilov z drugim slojem vsaj 103 ostane izključenih zaradi lukenj. Pri preostalih kritičnih profilih s prvim slojem nad 102 preverimo vsebovanost ter pri 103 še eno izjemo. Če je prvi sloj velik 102, preizkusimo oba bližnja tipa. Če sta dva sloja velikosti 102 in je vsaj eden bližnji, ga smemo postaviti na prvo mesto. Drugi sloj je vedno brez dodatnih pogojev. Nobena mreža ne sme imeti v prečni smeri večjega kritičnega profila, ker smo izbrali prvega prisotnega. Tako kot v ODBOJ je na vsaki premici pri vsoti 102 dovoljena unija D, vsebovanih in tistih z eno izjemo, razen pri nekaj šibkejših cenah z zadnjo zastavico false, kjer je dovoljena kar vsaka trojica z vsoto 102. Pri 103 je dovoljeno vsebovanje ali izjema, od 104 samo vsebovanje.

Po predhodnih preverjanjih iz PRAG101, ODBOJ in obeh navedenih delov Senc iz te mape

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 ista.py 4

[Overitelj](ista.py) prebere [celotno potrdilo](ista.json) in po istem vrstnem redu kot [prva266](prva266.py) preveri 60 vej, vsakič s ceno core+ ali near s po 20 dodatnimi neenačbami. Vključi samo filter, ki je naveden v vrstici. Pri echo se celica ocenjuje še pred maksimiranjem po dopustnih legah središča. Če je nemogoča, odpadejo vsi dvigi. Vseh je bilo 85.893.321 pred in 81.594.207 po filtriranju. [Izpis](rezultati/ista.txt) daje 56.419.631 preostalih mrež in največjo vrednost −89.819. Vsaka od 60 vej je zato nemogoča. Prva kritična smer obstaja po momentih iz PREHOD, PRAG101 odstrani še oba končna primera velikosti 101. Ostanejo štirje profili iz uvoda in le oddaljene 102 v njih.
