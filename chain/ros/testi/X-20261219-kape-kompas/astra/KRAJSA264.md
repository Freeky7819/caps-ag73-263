# Krajša pot do pogojne meje 264

**Ob geometrijskih in klasifikacijskih vhodih spodaj je a(7) ≤ 264.** Izločamo natanko 265 točk. Vsaka večja kapa bi vsebovala tako podkapo. Glede na [prejšnjo sestavo](MEJA264.md) je krajši seznam geometrijskih zahtev, zgornja meja je ista. Za preverjanje lastnega računa po zunanjih vhodih iz te mape uporabimo

    python -I -S -B -X utf8 krajsa264.py 3

Argument 3 je število delavcev, za zaporedni pregled 240 vej izberemo 1. [Overitelj](krajsa264.py) uporabi izključno standardno knjižnico in celoštevilsko aritmetiko. [Izpis](rezultati/krajsa264.txt) je iz zaporednega pregleda. Zaključek za T je še vedno cena Senc. Veljavnost začetnih geometrijskih izrekov je ločena od uspešnega preverjanja cen.

## Sprememba vhodov

Iz [dela Senc na a262939d](https://github.com/Freeky7819/vmes-lab/tree/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj) uporabimo za oddaljeno kapo v šestih razsežnostih naslednje. Oddaljenost pomeni, da ima z vsako 112-kapo največ 83 skupnih točk.

* Pri 101 potrebujemo [STO_ENA](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) §§1–3,5, mešane pare iz [DVE41](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/DVE41.md) §4 ter geometrijo 41/41 iz [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/OZKI101.md). Za P103 zadoščata natanko omejitvi iz [KRATEK103](KRATEK103.md). Pri 101 smemo v smeri z a ≥ 43 imeti še b=40.
* Pri 102 potrebujemo največji rez do 42 po [CISTA43](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/CISTA43.md) in skupaj največ eno hiperravnino velikosti 41 ali več. Za zadnje zadošča pri 101 izključiti nevzporedni par z izbrisom zunaj unije, vzporedne pa obravnavati po [STO_DVE](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/STO_DVE.md) §2 in [DVE41](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/DVE41.md) §2 s [TOCKE41](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/TOCKE41.md). Za zadnje štiri pare je dovolj račun na točkah. CISTA43 ima lasten program os43 v C++.
* Za poljubno kapo od velikosti 98 dalje potrebujemo [OD98](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/OD98.md) §§1–3 o **vzporednih** slojih z vsaj 42 točkami. Pri velikosti 100 se s tem izognemo vsakršni omejitvi števila takih slojev v različnih smereh.
* Ohranimo lokalno geometrijo v [MEJA264](MEJA264.md) in tam navedenih virih. Za P103 zadostujeta dve ceni iz KRATEK103, nato [PRESEK](PRESEK.md) za vsebovanost od 104. Popravek o sekantah pri 44 iz [DVE](DVE.md) je ločen. V sedemdimenzionalnem zaključku ne uporabljamo sam104.py ali veliki102.py. Za vhod o 102 uvozi CISTA43 funkcijo sam104.row samo z rich=False, zato ne prevzame enačbe za sekante v bogatem pogledu. Izognemo se tudi rez17 in rez17_101, smeri100 ter smeri98. V OD98 še ostaneta primera z izjemno 42-kapo, zato je za to uporabo lega41.cpp še vedno potreben.

## Od 265 do štirih možnosti

1. Po [PREHOD](PREHOD.md) obstaja kritična smer. Prva pomeni leksikografsko največjo med prisotnimi kritičnimi smermi. [PRAG101](PRAG101.md) izloči prva profila z vrhom do 101. Pri dveh velikostih vsaj 103 število mogočih mest iz [RAZMIK](RAZMIK.md) ne zadošča za tretjo.
2. V [ISTA](ISTA.md) se spremenijo samo uporaba odboja in cene. V funkciji echo pri n=101 zdaj prezremo primer, ko je manjši od obeh velikih slojev 40. Vse druge uporabe pogojev ostajajo. Po 60 vejah so možne le T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64). V prvem profilu mora biti vsak 102-sloj oddaljen.
3. Šest vej iz prvega dela [MNOZICA](MNOZICA.md) ponovi isti test za vse pojavitve U,V,W tudi ob večji prisotni smeri. T je največja izmed štirih. Torej velja oddaljenost vseh 102 v teh štirih tipih hkrati. Vseh 174 vej [VRH265](VRH265.md) tedaj izloči reze nad 103, vključno z nekritičnimi.
4. Iz prvotnega drugega dela MNOZICA preverimo samo obe veji za W kot prvo. Iz [FORMA102](FORMA102.md) preverimo samo možnost vsebovane 100 pri V kot prvi ter vsebovane 101 ali bližnje z eno izjemo pri U kot prvi. Zadoščajo vsebovanost, en izjemni primer in podporne omejitve, brez spodnjih mej za število kritičnih smeri.
5. Če je V prva, je v vsaki V sloj 100 nevsebovan in ima po OD98 zato drugi rez največ 41. Če je U prva, je v vsaki U sloj 101 oddaljen. Nobena taka prva smer ni možna po novem skupnem preizkusu spodaj. Tako ostane T, ki ga izključi [BREZT](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/BREZT.md) v izvedbi [meja264.py](meja264.py), funkcija verify_t.

[Popravek cen](krajsa264.json) ima za vsako od datotek ista, mnozica in vrh265 par seznamov. Prvi določa novi števec dvigov po filtru za vsako vrstico z odbojem. Drugi vsebuje indeks od nič, obliko cene, novi vektor in novo funkcijo na histogramih. Zamenjanih je 24 + 1 + 20 cen. Preostala polja se preberejo iz istoimenskih prvotnih JSON. Nova preverba vsako mrežo obnovi iz dovoljenih velikosti, brez zaupanja v števce ali stare dnevnike. Ne uporablja podatkov iz prejšnjega zagona.

## Skupni preizkus U in V

[Skupni overitelj](skupniUV.py) in [ceni](skupniUV.json) delujeta tudi ločeno po predhodnih korakih.

    python -I -S -B -X utf8 skupniUV.py

Šop pri obeh profilih pregledamo iz vsake smeri istega tipa. Za i naj bo Bᵢ njen najmanjši sloj velikosti b. Pri U je b=62, pri V je b=63. Zapišemo D=b(265−b) in dᵢⱼ=265|Bᵢ∩Bⱼ|−b². V šopu z m izbranimi smermi preverimo za vsak izhodiščni pogled i

    ∑ⱼ Cⱼ + λ m (D + 364 ∑ⱼ≠ᵢ dᵢⱼ) < 0.

Po deljenju z m in seštevanju po vseh pogledih dobimo vsoto cen in nenegativni večkratnik kvadrata norme vsote centriranih indikatorjev Bᵢ, kot v [MAJHNI](MAJHNI.md). Zato je tak profil kot prvi izključen. Mreže iz drugih pogledov so dovoljene vse do skupnih omejitev, po katerih so 102 v četverici oddaljene.

**Pri U** je formula za C nespremenjena iz MAJHNI. Oslabel je pogoj pri vsakem odčitku 101. Nova cena ima λ=656.

**Pri V** so velikosti vrstic x,y,z enake 102,100,63. Prvih sedem koordinat je osnovnih enačb po [MEJA](MEJA.md), z mešanim členom 364 ∑ᵢⱼ xᵢyⱼz₋ᵢ₋ⱼ−121·102·100·63. Nato 1−364[max(x)≥41]. Uporabljamo devet točk v drugem sloju. Vsota prvega in tretjega sloja definira vektorja R in D′, saj sta obe velikosti deljivi s tri. Vsota drugega definira točko o, ker je 100≡1 po modulu tri. Izberemo o+jR+kD′ za j,k od 0 do 2. Če so r,s,d razlike zadnjih dveh členov vrstic x,y,z, je odčitek s+jr+kd. Uporabimo po šest cen H, R za sekante in J za mešane pare ter ustrezne zgornje meje iz MAJHNI, z velikostjo 100 in sosedoma 102,63.

Za vsak od štirih odčitkov w=r,d,r+d,r−d uporabimo 364[w=0]−121, po številu projektivnih smeri v jedru linearnega funkcionala. Za vsako od (r,x),(d,z) in l=1,2 je še cena

    728[w=0] + 1 − 1092[w=0 in A₀≡l mod 3].

Na jedru ustrezne vsote imajo vsi trije členi A isti ostanek. Njegov negativ je vrednost kvadratne forme, kot v FORMA102. Za vsako od dveh neničelnih vrednosti je največ 81 pojavitev med 121 ali 243 med 364 smermi, odvisno od razsežnosti jedra. Vrednosti da diagonalizacija s funkcijo profiles iz forma102.py. Pri V je λ=338.

| Prva smer | Mreže z m=1,2,3,4 | Skupaj | Največja leva stran |
|---|---|---:|---:|
| U | 1.491.734, 13.652, 13, 0 | 1.505.399 | −2.552.155 |
| V | 1.500.087, 15.684, 19, 0 | 1.515.790 | −3.837.413 |

[Izpis](rezultati/skupniUV.txt) uporablja samo cela števila. Pri iskanju sem uporabil SciPy in NumPy ter pripravo mrež v C++. V tem delu so novi oslabitev geometrijskih zahtev v sedmih razsežnostih, prehod po izbranih vejah, cene in opazovanje za V. Vir geometrije in zadnje cene za T je PR #267.
