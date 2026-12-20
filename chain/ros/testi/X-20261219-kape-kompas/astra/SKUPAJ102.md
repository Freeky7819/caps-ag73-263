# Nujen je eden od 86 stikov 40/40

## Krajša možnost s 64 mrežami

Isti dokaz in [overitelj](skupaj102.py) z drugim vhodom zmanjšata število potrebnih mrež na **64**. Pri 16 potrebujemo samo PP (16,15,15,16), (16,16,15,15), (16,16,16,15). Pri QQ s presekom 17 potrebujemo le (17,17,17,11). Za eno izključitev je dovolj eno popolno pokritje izbranega seznama.

    python -I -S -B -X utf8 skupaj102.py manj102.json

| Seznam | PP pri 16/17/18/19 | PQ pri 17/18/19 | QQ pri 17/18/19 | Zunaj izbora | Najvišja cena |
|---|---|---|---|---:|---:|
| [64](manj102.json) · [izpis](rezultati/manj102.txt) | 3/14/16/5 | 6/10/5 | 1/2/2 | 80.123 | −9.461.436 |
| [82](rezerva102.json) · [izpis](rezultati/rezerva102.txt) | 3/16/16/5 | 7/11/7 | 5/8/4 | 80.079 | −7.541.205 |

Seznama sta samostojni alternativi prvotnemu. Nimata nujno istih stikov pri 17 in več. Pri 82 sem preizkusil izpuste posameznih stikov pri 16. Pri 64 sem nato poskušal še zaporedne izpuste drugih stikov in za vsak uspešen izpust poiskal novo ceno. Minimalnosti s tem ne dokazujem. Za rezervni pregled uporabimo isti ukaz z rezerva102.json.

## Kaj je dokazano s prvo ceno

Naj bo X kapa velikosti 102 v F₃⁶. Denimo, da ima vsaka hiperravnina največ 42 točk in da ima **med vsemi hiperravninami skupaj kvečjemu ena vsaj 41 točk**. Uporabimo mejo 20 za štiri dimenzije in omejitve fits5 za 41,42 iz [STIK40](STIK40.md). Tedaj je v X vsaj ena od [86 mrež](skupaj102.json). Že pri stiku velikosti 16 jih je samo pet. Vseh pet ima obe smeri tipa P.

| Vrsta stika | 16 | 17 | 18 | 19 | Skupaj |
|---|---:|---:|---:|---:|---:|
| 0 = PP |5|16|15|5|41|
| 1 = PQ |0|8|13|8|29|
| 2 = QQ |0|5|8|3|16|
| skupaj |5|29|36|16|86|

P pomeni (40,40,22), Q pomeni (40,39,23). Prvi seznam v JSON ima vrstice [vrsta,a,b,c,d]. Vrstice mreže so v vrstnem redu prve smeri in stolpci v vrstnem redu druge. Zgornji levi blok beremo po vrsticah. V vsaki P lahko zamenjamo prva dva nivoja. Pri enakih tipih smeri lahko mrežo še transponiramo. Izberemo leksikografsko največjo četverico med dovoljenimi. Pri PQ je P v vrsticah, zato b pomeni 40/39, c pa 40/40. Vhod a je pri vseh treh vrstah stik 40/40. Preostalih pet celic je določenih z vsotami.

Za PP s stikom 16 so četverice

    (16,15,15,15)  (16,15,15,16)  (16,16,15,15)
    (16,16,16,14)  (16,16,16,15).

**Meja dosega.** Potrdilo dokazuje nujnost vsaj ene od mrež. Za izključitev takšne X bi bilo treba ločeno geometrijsko izključiti vseh 86. Iz samih 86 mrež ne sklepamo na novo globalno mejo. Pri prenosu na oddaljeno 102 sta hipotezi o 41 in 42 ločena vhoda iz [KRAJSA264](KRAJSA264.md).

## Ponovitev

    python -I -S -B -X utf8 skupaj102.py

[Overitelj](skupaj102.py) potrebuje datoteki skupaj102.json in stik40.json ter lokalne module. Iz STIK40 uporabi samo osnovno ceno za obstoj P ali Q. Ni mu treba predpostaviti S≠0, predhodnih računalniških izključitev 44 mrež PP ali [petih QQ](PETQQ.md). [Izpis](rezultati/skupaj102.txt) je nastal s celoštevilsko aritmetiko brez solverja.

| Začetna smer | Mreže | Z izbranim stikom | Najvišja cena preostalih |
|---|---:|---:|---:|
| P |39.808|230|−9.932.672|
| Q brez P v šopu |40.526|39|−3.084.869|

Štejemo obiske mrež v normaliziranem pregledu, ki lahko isto geometrijo obišče večkrat. V dokazu se vsak dejanski šop v vsoto vključi enkrat.

## Dokaz

Prva cena iz STIK40 iz dveh momentov v F₃⁶ in omejitve za 41+ da vsaj 12 smeri P ali Q skupaj. Vse šope s tako smerjo preverimo iz P, kjer je ta prisotna, sicer iz Q. Pri izbiri prečne normale smemo urediti vrstice, nato z afino spremembo stolpcev urediti prvo vrstico in s strigom ciklično premakniti drugo. Natančneje, množitelj in premik druge koordinate uredita trojico v prvi vrstici, dodatek večkratnika prve koordinate ne spremeni prve vrstice in določi premik druge. Zato layouts iz dopolni.py zadošča tudi pri enakih velikostih. Preverimo vse štiri smeri v mreži, razvrstimo tri nivoje vsake posebej in iz preseka dveh množic celic preberemo vse stike.

### Pogled iz ene smeri

X razdelimo na tri vrstice Aᵢ danih velikosti tᵢ. Pri prečni normali beležimo tri števce vsake vrstice in označimo razlike zadnjih dveh z x,y,z v F₃. Prvih sedem koordinat je istih kot v [KRATEK103](KRATEK103.md). To sta dve momentni enačbi za vsako vrstico in mešana enačba. Naslednjih 18 je devet parov H,81−H za točke, določene z vsemi trojicami u z u·t=1 v F₃. Vsaka taka točka je afina kombinacija točk X s koeficientom uᵢ v vrstici i. Njena vrstica je u₁t₁+2u₂t₂ in prečni odčitek u·(x,y,z).

Pri P za središča vzamemo težišča vseh treh vrstic, njihovi odčitki so x,y,z. Vektor premika je njihova vsota s prečnim odčitkom d=x+y+z. Pri Q so središča in premik isti kot v [PETQQ](PETQQ.md), torej odčitki x,z−x,−z in d=y. Tu dodamo tudi 121[d=0]−40. Vsaj 40 od 121 normal izniči vektor premika. Premik pri Q je vsota 39 točk istega sloja, pri P je to vsota treh točk iz treh različnih slojev, zato oba ležita v prostoru smeri sloja. Možen je ničelni vektor.

Za vsako vrstico v njenem središču ter pri premiku za enkrat in dvakrat ta vektor dodamo šest členov po [STIK40](STIK40.md). Za vrstico velikosti n s sosedoma velikosti b,c so to

    H, 81−H, T, ⌊n/2⌋(81−H)−T, J, min(b,c)(81−H)−J.

Njihova povprečja so nenegativna. H zaznava članstvo točke, T šteje sekante, J mešane pare, po normalizaciji s faktorjem 81. Če točka pripada vrstici, niti sekant niti mešanih parov ne more biti. Sicer pri vsaki vrsti parov vsako krajišče določi drugega.

Pri središču z odčitkom hᵢ je qᵢ=tᵢ−Aᵢ[hᵢ] modulo tri kvadratna forma po normalah. To je vsota kvadratov odčitkov odklonov od tega središča tudi pri velikosti 39. Dodamo 26 členov 162−121(u·q mod 3) za vse neničelne u v leksikografskem vrstnem redu. Zgornjo mejo 162 za vsoto vrednosti vsake forme preverimo z diagonalnimi oblikami po [KOREN](KOREN.md).

### Kako spojimo pogleda

Za vsak tip t posebej seštejemo vse njegove poglede v šopu. Za P vedno vključimo oba vrstna reda enakih slojev. S tem seštevanje ni odvisno od izbire vrstnega reda. Sprememba prečne koordinate je afina s premikom, odvisnim afino od vrstice, tako da vse točke, razlike in pare preberemo dosledno. Dodatne štiri koordinate za tip s številom smeri s so s(1−121·število hiperravnin s 41+ v šopu) in tri variance iz STIK40. Za velikost n, ki v tipu nastopa enkrat, je koordinata

    s n(102−n) + 242 Σᵢ<ⱼ (102 |Bᵢ∩Bⱼ| − n²),

kjer je Bᵢ n-sloj smeri i. Za 40 pri P vpišemo nič. Vsaka smer je v 121 šopih in vsak par smeri v enem. Vsota prve koordinate je zato nenegativna, vsota vsake variance pa je 121·102-kratnik kvadrata norme vsote centriranih indikatorjev Bᵢ na X. Pri odsotnem tipu so vse njegove koordinate nič.

Dobimo 109 členov za P in 110 za Q. Združimo najprej sedem enačb P in sedem Q, nato ostale člene P in ostale Q. Drugi seznam JSON vsebuje pare [indeks od nič, utež] samo za neničelne uteži. Od mesta 14 dalje so nenegativne. Vsota cen po vseh šopih s P ali Q je torej nenegativna, tudi če katerega od tipov sploh ni. Če nobena od 86 mrež ne nastopi, ima vsak od teh šopov negativno ceno. Vsaj en obstaja, kar da protislovje.

### Iskanje in viri

Novost tega koraka je ena cena, v kateri na istem šopu upoštevamo P in Q, tudi če šop z obema tipoma naštejemo le iz P. Pri iskanju s SciPy sem ceno geometrijske obdelave določil po oceni Senc in omogočil uporabo njegovih že obdelanih mrež PP in QQ brez stroška. Za zadnji izvoz sem odstranil podatke o vsoti S, energiji na njenem jedru in razmerju števil P,Q. Nobena izbira pri numeričnem iskanju ni potrebna v dokazu. Minimalnosti seznama ne trdim.
