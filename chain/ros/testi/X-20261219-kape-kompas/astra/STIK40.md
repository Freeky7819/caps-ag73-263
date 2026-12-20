# Nujen presek dveh 40-kap v šestih razsežnostih

## Rezultat

Naj bo X 102-kapa v F₃⁶. V vsaki od 364 smeri uredimo velikosti vzporednih rezov padajoče. Zahtevamo, da noben rez nima več kot 42 točk in da ima **med vsemi hiperravninami skupaj največ ena** vsaj 41 točk. Vhodi o manjših rezih so navedeni spodaj. Dokaz ne uporablja sedemdimenzionalnih izločitev.

Označimo P=(40,40,22) in Q=(40,39,23). **Dve nevzporedni hiperravnini imata vsaka 40 točk in vsaj 16 skupnih točk X.** Obe smeri imata profil P ali Q. Velja celo naslednje.

| Pogoj | Smeri P ali Q skupaj vsaj | Dodatni sklep |
|---|---:|---|
| P je prisotna | 28 | Pri vsaki P je najmanj 29 parov 40-rezov s stikom 16+, eden iz te smeri in drugi iz druge P ali Q. Vsaj 9 šopov skozi to P vsebuje par s stikom 16+. |
| P ni prisotna | 68 | V vsaj 318 različnih šopih sta dve Q s stikom 16+ med njunima 40-rezoma. V vsaj 106 šopih je tak stik 17+. |
| S=0 | 29 | Samo P med P,Q. Pri vsaki P najmanj 33 stikov 16+ in vsaj 12 šopov skozi P s stikom 16+. |
| S=0 in F je negativ kvadrata neničelne linearne forme | 39 | Pri vsaki P najmanj 66 stikov 16+ in vsaj 19 šopov skozi P s stikom 16+. V vsaj 16 različnih šopih je stik 17+. |

S je vsota vseh točk, F(u)=Σₓ∈X u(x)² v F₃. Pri S=0 je F neodvisna od izhodišča. Šop je projektivna premica v prostoru normal. Ima štiri smeri. Šop skozi označeno smer lahko vsebuje tudi stik med dvema drugima smerema. Pri štetju parov stikov pa je en rez vedno iz označene smeri.

Za zadnjo vrstico velja še ostrejša omejitev. Po izbiri obeh smeri P, zamenjavah obeh velikih nivojev v vsaki ter morebitni transpoziciji dobimo v zgornjem levem bloku mreže eno od **33 četveric** na koncu [certifikata](stik40.json). Števila beremo po vrsticah. Preostale celice določijo vsote P. Šest četveric ima največjo celico 17, sedemnajst 18, deset 19. To je nujen seznam za vsaj en par. Za posamezno četverico ne trdim, da je dosegljiva.

## Vhodi in ponovitev

    python -I -S -B -X utf8 stik40_astra.py 3

[Overitelj](stik40_astra.py) uporablja Pythonovo standardno knjižnico in lokalne funkcije [meja](meja.py), [dopolni](dopolni.py) in [forma102](forma102.py). [Izpis](rezultati/stik40.txt) obsega 97.816 mrež v štirih prekrivajočih se pregledih. Obe omejitvi za X sta **hipotezi** lokalnega izreka. Za prenos na poljubno oddaljeno 102-kapo v #267 ju dajeta [STO_DVE §4](https://github.com/Freeky7819/vmes-lab/blob/08983be9bda34c1dfe7e567bf7d0a72d993626ba/ros/testi/X-20261220-kape-zunaj/STO_DVE.md) in [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/08983be9bda34c1dfe7e567bf7d0a72d993626ba/ros/testi/X-20261220-kape-zunaj/DVE41.md). Ta prenos je ločen od overitve. Uporabljamo mejo 20 v štirih dimenzijah in seznam dopustnih trojic iz fits5 v MEJA za 41,42. Natančno so pri 41 izpuščene štiri nemogoče trojice, pri 42 uporabimo omejitve za podmnožico 45-kape ali za Δ. Celih histogramov 40-kap ali 41-kap ne potrebujemo.

## Dokaz

Po dveh osnovnih momentih v šestih dimenzijah in omejitvi ene hiperravnine z 41+ dobimo vsaj 12 pojavitev P ali Q. To izračuna prva cena v certifikatu. Če obstaja P, označimo katerokoli tako smer. Sicer označimo Q in P prepovemo v vseh drugih smereh.

V posamezni označeni smeri i so tri vrstice. Prečnih 121 smeri v prvem sloju da prav toliko šopov skoznjo. Osnovno ceno Y sestavljajo dve momentni enačbi za vsako vrstico, mešana enačba, devet parov odčitkov pripadnosti in 1−121·#(prečne hiperravnine 41+). Podrobnosti teh formul in normalizacije vrstic so v [KRATEK103](KRATEK103.md). Tukaj so vsote vrstic P ali Q. Če je označena Q, projekcija S na njeno normalo ni nič, saj nivoji nimajo istega ostanka modulo tri. Zato je v vsakem šopu skozi Q vsaj ena od smeri v S⊥ in število Q v njem je največ tri.

Če je S=0, ima vsaka smer vse tri velikosti enake po modulu tri. F je tedaj negativ tega skupnega ostanka. Q zato ni. Če je F negativ kvadrata, pridejo v poštev samo ostanki 0,1. Vsak šop skozi P ima natanko eno smer z ostankom 0 in največ tri P.

### Dodatne cene pri S=0

V P so vse tri velikosti n enake 1 modulo tri. V posamezni vrstici B je odčitek njenega težišča c=B₁−B₂. Označimo a=B_c. Težišča vseh treh vrstic imajo vsoto nič. Za drugi dve vrstici U,W in velikosti b,d uporabimo

    H=121a−40n,
    T=363·binom(a,2)−39·binom(n,2)−(n−1)H,
    J=121 Σⱼ UⱼW₋ⱼ₋c−40bd.

Povprečja so 81-kratniki pripadnosti težišča, števila sekant skozi točko in števila mešanih parov do te točke. Za T imata različna odklona točk ranga dva 13 skupnih ničel med normalami. Pri rangu ena jih imata 40. Odštejemo pare, pri katerih je eno krajišče samo težišče. Preostali pari se pri eni točki ne prekrivajo po krajiščih. Sledi nenegativnost povprečij H, 81−H, T, ⌊n/2⌋(81−H)−T, J in min(b,d)(81−H)−J.

Vrednost n−a po modulu tri je kvadratna forma po normalah, vsota kvadratov odčitkov glede na to težišče. Za katerokoli neničelno izbiro treh koeficientov je tudi linearna kombinacija treh form kvadratna forma, lahko ničelna. Če so vrednosti zastopane z 0,1,2, je njihova vsota po 121 normalah kvečjemu 162. To overitelj preveri z diagonalnimi oblikami v petih spremenljivkah po [KOREN](KOREN.md).

### Sestavljeni pogled V

V šopu L naj bo s pojavitev označenega tipa. Za V seštejemo cene vseh s pogledov. Pri P za momentne in točkovne cene seštejemo še oba vrstna reda prvih dveh slojev. S tem izid ni odvisen od izbrane orientacije. Pri vsaki smeri pride skozi vse šope v vsoto celoten seznam njenih cen, zato ostaja povprečje nenegativno.

Za velikost b, ki v profilu nastopi enkrat, dodamo

    s·b(102−b) + 121 Σᵢ≠ⱼ (102 |Bᵢ∩Bⱼ| − b²),

kjer teče vsota po urejenih parih izmed s smeri, Bᵢ pa je b-sloj v i. Vsota po vseh šopih je 121·102-kratnik kvadrata norme vsote centriranih indikatorjev Bᵢ na X. Vsaka smer je v 121 šopih, vsak par smeri v natanko enem. To je ista identiteta kot pri [MAJHNI](MAJHNI.md). Pri P uporabimo le b=22.

### Branje cen

Za vsako ceno z oznako k, pragom r v tisočinkah, merilom d in utežmi w preverimo

    1000 ⟨w,C⟩ + d·m·(r−121000 z) < 0.

Pri osnovni ceni C=Y je m=1 in seštevamo po šopih skozi eno izbrano smer. Pri C=V je m=s in seštevamo po vseh šopih z vsaj eno označeno smerjo. Izraz wide meri z kot število drugih smeri P ali Q v istem šopu. Za vsako smer se to po njenih 121 šopih sešteje v skupno število P,Q manj ena. Izraz contact meri število parov 40-rezov z vsaj šestnajstimi skupnimi točkami med izbrano smerjo in drugimi P ali Q. Pri hit in high je z indikator, da v šopu obstaja vsaj en tak par pri pragu 16 oziroma 17.

Pri P je hit lokalna cena. Pri Q je hit sestavljena, high je vedno sestavljena. Če za sestavljeno ceno poznamo najmanj N označenih smeri in so v šopu največ tri, je ustreznih šopov strogo več kot N·r/3000. Tako pri Q dobimo več kot 68·4664/3000 in zato vsaj 106 šopov s stikom 17+. V zadnji vrstici tabele je to več kot 39·1160/3000 in zato vsaj 16.

Zadnja cena uporablja V brez desnega praga. Če izločimo vsak šop, v katerem katerikoli par P da katero od izbranih 33 četveric, je na ostalih 4.389 mrežah maksimum −99.957.883. Zato vsaj en šop z izbrano četverico mora obstajati. Pri iskanju seznama sem uporabljal sprostitev z ločenim stroškom za vsako razporeditev in večjo ceno za primere z največjo celico 17. Za dokaz zadoščata seznam in ena cena. Minimalnosti seznama ne trdim.
