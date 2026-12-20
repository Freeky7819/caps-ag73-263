# Dva sloja pri 101 točki

Raziskovalni dodatek po predregistraciji. Oddaljena kapa ima z vsako 112-kapo največ 83 skupnih točk.

**V oddaljeni 101-kapi v F₃⁶ veljata dve omejitvi.**

1. Nevzporedna sloja velikosti vsaj 42 in vsaj 41 imata največ 14 skupnih točk.
2. V vsakem padajočem profilu (a,b,c) je b ≤ 41, pri a ≥ 43 pa b ≤ 40.

Uporabljam klasifikacijske vhode, razvrstitev leg in izpeljavo cen iz [STO_DVE](STO_DVE.md) in [REZULTATI](REZULTATI.md). Nobene številčne omejitve za oddaljeno kapo velikosti 102 ali 103 pri tem ne uporabljam. Še vedno ostaja možnost profila (42,41,18).

## 1. Geometrija

[stik101.py](stik101.py) uporabi isti seznam 481 blokov kot stik102.py. Rezultati so v [stik101.txt](rezultati/stik101.txt). Pri izračunu s [presek.cpp](presek.cpp) je treba zdaj izbrati 101−|A|−|B|+|X| dodatnih točk. Dopustnih je 45 na vsaki premici mreže, 20 v posamezni celici in zahtevamo vsaj 18 točk zunaj vsake uporabljene priče M. Vsaka taka priča je neposredno preverjena 112-kapa.

| Večji sloj | Pari leg | Po prvih mejah | Vozlišča | S pričo M | Odprto |
|---:|---:|---:|---:|---:|---:|
| 42 | 65.006.190 | 65.005.480 | 2.304.797.179 | 13.802.418 | 0 |
| 43 | 6.936.282 | 6.936.269 | 201.826.142 | 1.467.175 | 0 |
| 44 | 480.958 | 480.956 | 11.010.814 | 102.293 | 0 |
| 45 | 16.104 | 16.104 | 284.129 | 3.444 | 0 |

Ponovitev z novim prevodom in obnovo leg se ujema v vseh 481 blokih. Kdor preveri ta del, dobi tudi prvi razdelek STO_DVE za 102. Iz oddaljene 102-kape lahko izbrišemo eno točko izven obeh slojev, ker je njuna unija velika največ 90. Za preverjanje obeh trditev tako zadošča en geometrijski pregled.

## 2. Cene in dve izjemni plasti

[cena101.py](cena101.py) pri b ≥ 42 ali a ≥ 43 in b = 41 izčrpa vse profile z največ 45 v posameznem sloju. Po vsaki vrstici mreže velikosti vsaj 42 zavrne stike s prečnim slojem velikosti vsaj 41 v celici velikosti vsaj 16, pri (43,41,17) uporabi tudi velikost 15. Prvi razdelek velja za oba praga. Na ostalih mrežah uporabi iste enačbe, neenačbe in funkcije histogramov kot razdelek 2 iz STO_DVE.

Pri (42,42,17) sta dve možnosti. Kadar je katera od prvih vrstic vsebovana v 45-kapi P, jo postavimo na prvo mesto. V veji delta tako zadošča pregledati dve izjemni plasti Δ. Za drugo uporabimo še njene točne frekvence, enako kot za prvo.

Obe velikosti 42 sta deljivi s tri. Vsota točk vsakega takega sloja je vektor, neodvisen od izhodišča. Označimo ju s s₁,s₂. V tretji vrstici se težišče o dobi z dvakratnikom vsote njenih 17 točk. Vseh devet točk o+i s₁+j s₂, i,j ∈ F₃, je torej dobro določenih v tretjem sloju. Lahko se ponovijo. Za vsako uporabimo H, R in T iz četrtega razdelka STO_DVE. Notranjih sekant je največ osem in prečnih največ 42, na zasedeni točki pa nobene. Koordinate ravno tako kot v drugih primerih upoštevamo po povprečenju na 121 mrežah.

[Potrdilo](rezultati/cena101.json) je v enakem formatu kot pri 102. V [vseh 14 primerih](rezultati/cena101.txt) so celoštevilske cene na vseh preostalih mrežah strogo negativne. Ker bi morale imeti nenegativno vsoto, zahtevani profil ne obstaja.

## Ponovitev

Iz te mape s prevajalnikom C++17 in Pythonom 3.11 ali 3.12. Pri GCC uporabimo navodilo v REZULTATI. Potrebna je različica presek.cpp, ki že pozna argument 101.

    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    python -I -S -B -X utf8 stik101.py presek.exe 3
    python -I -S -B -X utf8 cena101.py

## 3. Kvečjemu en sloj velikosti vsaj 42

To je dodaten sklep za oddaljeno 101-kapo. Vzporedni primer odpravi drugi razdelek. Za nevzporedni par in presek vsaj 15 zadošča prvi razdelek. Za vse preostale preseke uporabimo postopek iz razdelka 5 v [STO_DVE](STO_DVE.md). Razlika je v tem, da obema slojema velikosti 42 dodamo še možnost velikosti 43, 44 ali 45 na vsaki osi. V širšem pregledu združujemo pojavitve istih celic iz vseh štirih velikosti, pri partnerjih hranimo velikost izvornega sloja. Zajete so vse dvojice velikosti, ki si delijo celico. Vsi primeri s premajhnim razpetjem so tudi tu iz Δ. Vključen je poseben pregled sedmih šesttočkovnih celic, kot pri 102.

[ena101.py](ena101.py) uporabi isti prevod jedra za 101. [Arhiv](rezultati/ena101.txt) ima 408 blokov s 53.526.053 pari leg. V iskanje jih vstopi 907.048, prav toliko je vozlišč. Ni odprtih primerov, predlaganje 112-kap tokrat ni bilo potrebno. Druga izvedba z novim prevodom in obnovo vseh leg se ujema.

    python -I -S -B -X utf8 ena101.py presek.exe 2

Tudi ta trditev se z izbrisom zunaj obeh slojev prenese na 102 in na 103.

## 4. Vsak 4-rez pri sosedu sloja velikosti vsaj 43 ima največ 16 točk

Tu je mišljena 4-ravnina znotraj ene od drugih dveh vzporednih hiperravnin. Po razdelku 2 je tam največ 40 točk. Če je v prvem sloju A velikosti 45−d, d ∈ {0,1,2}, in ima eden izmed sosedov B v kaki 4-ravnini 17 točk Y, mora v drugem sosedu C veljati

    |C| ≥ 16+d,  |B| + |C| = 56+d.

V [razdelku 3 pri 102](STO_DVE.md) uporabimo isti postopek z novima pragovoma. [rez17_101.cpp](rez17_101.cpp) po izbrisih zahteva vsaj 16, 17 oziroma 18 lukenj v množici H zunaj A+Y. Če je vsot z vsaj tremi predstavitvami več kot 225 in vsot z vsaj dvema več kot 226, ne zadošča niti par izbrisov niti en sam. Nadaljnji pragovi pri preštevanju enojnih predstavitev in možnega skupnega prispevka para se znižajo za eno. Z r = |H|−16−d potrebujemo v L še vedno vsaj max(17,40−r) točk. Pri vseh 243 premikih t iščemo pričo z |L ∖ (t−P)| + |H ∖ (t+S)| ≤ 17, ker ostane potem v 112-kapi vsaj 84 točk. Zadošča prva uspešna priča.

| d | Dosežen prag | Obiskana vozlišča | Listi s pričo | Odprto |
|---:|---:|---:|---:|---:|
| 0 | 75.269 | 3.968.371 | 13.067 | 0 |
| 1 | 16.271.242 | 131.034.087 | 522.351 | 0 |
| 2 | 1.104.994.270 | 4.590.633.179 | 3.144.420 | 0 |

[Arhiv](rezultati/rez17_101.txt) iz prvega polnega zagona ima 143 vrstic s skupno 376.272.675 legami pred izbrisi. Nova celotna ponovitev s tremi delavci in svežim prevodom se ujema v vseh vrsticah. [pregled101.py](pregled101.py) preveri tudi stare kontrolne vsote pri 20 luknjah za d do 1. Z možnostjo `--log-only` preveri samo arhiv. Za ponovno iskanje uporabimo

    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17_101.cpp
    python -I -S -B -X utf8 pregled101.py rez17_101.exe 3

Po lemi o 40-kapi iz [prejšnjega poskusa](../X-20261219-kape-sence/znotraj/REZULTATI.md) ima vsaka 40-kapa v F₃⁵ nek 4-rez z vsaj 17 točkami. Zato ob **a ≥ 43 sledi b ≤ 39**.

## 5. Nevzporedna sloja z vsaj 42 in vsaj 41 točkami se sekata v največ devetih

Razdelka 1 in 3 pustita za pregled le primer 41 proti 42, 43, 44 oziroma 45 s skupno celico velikosti od 10 do 14. [mesani.py](mesani.py) sestavi seznam celic iz 278 predstavnikov za 41, nato po istem ključu in preverjeni afini preslikavi pripiše vse pojavitve iz večjih slojev. Vsaj deset točk razpenja vso skupno 4-ravnino. Celic skupnega tipa je 197. Tudi če obrnemo osi, mora biti eden od obeh slojev velik natanko 41. Pri velikosti 10 ni skupne celice, pri 11 do 14 pa [pregled](rezultati/mesani.txt) na 262 blokih preizkusi 8.619.752 parov leg. Iskanje obišče 8.610.783 vozlišč brez razvejanja, prič ali odprtih primerov. Ponovitev z obnovljenimi legami se ujema.

    python -I -S -B -X utf8 mesani.py presek.exe 2

Tudi ta sklep z izbrisom izven obeh slojev velja za oddaljeno 102 in 103. Pri 101 tako (42,41,18) sam zase prepoveduje vsako drugo smer s 42 ali več. Za prepoved drugih smeri z 41 bi morali omejiti še stike 41 proti 41.
