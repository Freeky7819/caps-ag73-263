# Sedemnajstica ob izbrisu iz 45-kape

**Izrek.** Naj bo X 104-kapa v F₃⁶, ki ni vsebovana v nobeni 112-kapi (NC104). Če ima v neki smeri največji sloj 44 točk, nobeden od preostalih dveh slojev nima štirirazsežnega reza s 17 ali več točkami. Drugi največji sloj v tej smeri ima največ **38** točk.

Pri velikosti 45 prejšnji [izračun brez izbrisa](LICE17.md) že daje meji 16 in 36. Pri 44 je bila prejšnja meja za drugi sloj 40. Uporabljamo iste nizkodimenzionalne izreke kot v [LICE](LICE.md) in prvem delu [DOPOLNITEV](DOPOLNITEV.md).

## Geometrijski del

Pišimo A,B,C za tri sloje. Po klasifikaciji 44-kap je A = P ∖ {p}, kjer je P polna 45-kapa. Po H3 sta sosednja sloja velika največ 40, torej oba vsaj 20. Predpostavimo 17-kapo Y v štirirazsežnem rezu B. Za vse take lege preverjamo

    (A+B) ∩ (−C) = ∅,    |C| ≥ 20,    |B|+|C| ≥ 60.

Od B zahtevamo samo, da vsebuje Y in ne vsebuje tretje točke nobene sekante Y. Izračun da B ⊆ v−P za neki v in največ 23 točk zunaj A+B.

1. Za 143 predstavnikov Y uporabimo razvrstitev iz [sedemnajst.py](sedemnajst.py), do linearnih simetrij P s premiki in simetrij Y pa izračun iz [spomin.py](spomin.py). Dobimo 376.272.675 leg. Premik P permutira tudi izbris p. Za vsako lego obravnavamo vse izbire p, zato redukcija simetrij ostaja veljavna.
2. V [izbris17.py](izbris17.py) označimo s f vse pokrite in s t vsaj dvakrat pokrite vsote P+Y. Izbris p odpre samo enkrat pokrita mesta p+y. Odprtih mest je na novo največ 17. Če so bila sprva prosta manj kot tri ali če je |t| > 223, ni mogoče dobiti 20 lukenj. Sicer združimo enkrat pokrita mesta po p in obdržimo vse izbire z vsaj 20 prostimi mesti. Ostane 154.843 parov lege in izbrisa, največ 31 začetnih lukenj.
3. Nadaljujemo s preiskovanjem iz [LICE17](LICE17.md). Množica H vsebuje še mogoča mesta za −C, L pa kandidate za B. Zahtevamo vsaj max(17,60−|H|) kandidatov. Izbira b stane mesta H ∩ (A+b). Kandidate, po katerih ostane manj kot 20 mest, izločimo. Po preostalih s pozitivno ceno razvejamo z vključitvijo ali izključitvijo. Vključeni b odtlej ostane v L s ceno nič. Ko vsi stanejo nič, pri zadostnem številu kandidatov preverimo L ⊆ v−P. Kandidati za v izvirajo iz ene točke Y. Veja, ki sledi dejanski izbiri B, obdrži B v L in ima na koncu H natanko komplement A+B.
4. Izračun obišče 6.759.267 vozlišč in 9.105 zadostnih končnih listov. Na vseh teh listih je |H| ≤ 23. Ker med luknjami že leži 22 mest v+S iz [LICE](LICE.md), je v C največ ena točka zunaj −v+S. Cela kapa ima z modelom (P,v−P,−v+S) vsaj 103 skupne točke. Zunanja točka bi zahtevala deset izbrisov, na voljo jih je največ devet. To je protislovje. Z zamenjavo B in C dobimo izrek za obe vrstici.

## Dve dodatni izločitvi

Funkcija narrow uporablja mreže in cene extra iz [prag43.py](prag43.py), [dopolni.py](dopolni.py) in [DOPOLNITEV](DOPOLNITEV.md). V drugi in tretji vrstici so vse vrednosti do 16. Če v kateri od treh drugih smeri nastopi vsota vsaj 44, imata obe ostali premici same vnose do 16. Tu uporabimo tudi različico LICE17 za 45. Izhajamo iz prejšnjega seznama po izključitvah pri 45. Po prvi izločitvi odstranimo profil tudi iz prečnih možnosti za drugo ceno.

| Profil | Matrik | Največja leva stran |
|---|---:|---:|
| (44,40,20) | 3.269 | −557.969.025 |
| (44,39,21) | 4.063 | −101.662.323 |

Obe vrednosti sta strogo negativni na celotnem seznamu matrik. Za (44,38,22) mi izključitev ni uspela. Obstoj te razdelitve v NC104 ostaja odprt.

[Certifikat iskanja](izbris17.json) vsebuje za vsak Y zapis točk, število leg, število preživelih parov, števili vozlišč in listov ter največji končni in začetni |H|. [Drugi certifikat](meja38.json) vsebuje profila, velikosti pregledov, največji vrednosti in celi uteži po koordinatah. [Izpis](rezultati/izbris17.txt) združuje pregled in končno primerjavo. Za ponovno preverjanje ob predhodnih lemah uporabimo

    python -I -S -B -X utf8 izbris17.py 6
