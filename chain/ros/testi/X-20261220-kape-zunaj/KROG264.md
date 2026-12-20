# Koliko drugih smeri zahteva T pri 264 točkah

Raziskovalno nadaljevanje po predregistraciji. Naj bo K hipotetična kapa velikosti 264 v F₃⁷, S vsota njenih točk. Predpostavimo, da je njena leksikografsko največja kritična smer T = (102,102,60). Smer pomeni en projektivni razred normal. Vsako spodnjo mejo podajamo **skupaj s prvo T**.

| S | Šteti profili | Najmanj smeri | Najmanjša razlika |
|---|---|---:|---:|
| 0 | T | 14 | 4.629.354.708 |
| 0 | T in (101,101,62) | 47 | 3.115.931.272 |
| 0 | vsi kritični | 69 | 5.304.315.526 |
| ≠0 | T in U | 15 | 1.209.543.589 |
| ≠0 | T, U in V | 35 | 1.803.622.905 |
| ≠0 | T, U, V in (101,101,62) | 42 | 7.980.811.166 |
| ≠0 | vsi kritični | 65 | 6.628.929.877 |

U = (102,101,61) in V = (102,100,62). Vseh osem dovoljenih kritičnih profilov v vrstnem redu F je T, U, V, (102,99,63), (101,101,62), (101,100,63), (101,99,64), (100,100,64). Pri S=0 morajo biti vsi trije členi vsakega profila enaki po modulu 3. Ta sklep izhaja iz ničelne vsote velikosti in ničelnega odčitka S po modulu 3.

## Vhodi

Izrecno predpostavimo oddaljenost obeh velikih slojev X,Y v **vsaki T** in klasifikacijske vhode za P103, PRESEK, [STO_DVE](STO_DVE.md) in [DVE41](DVE41.md). Za oddaljenost glej [popravljeni SIDRO](https://github.com/Freeky7819/vmes-lab/blob/cf75e187/ros/testi/X-20261219-kape-kompas/astra/SIDRO.md), ki sem ga ponovil po popravku pri bližnjem Y. Za noben drug profil tega ne predpostavimo. Vsaka 103-kapa ima po P103 dovoljene trojice iz unije hill in one v [meja.py](../X-20261219-kape-kompas/astra/meja.py), pri 104 do 112 zadostuje hill. Pri vseh vsotah do vključno 102 razen X,Y v T dovolimo vse trojice s členi do 45. Pri nekritičnih smereh dovolimo vrh 112. Rezultat ne izključuje 264-kape.

## En šop iz vseh njegovih smeri T

Mreže in spremembe pogledov so kot v [KROG](KROG.md) s tretjim slojem Z velikosti 60. Vsak pogled z vrsticami x,y,z določa odčitke a,b,c kot razlike zadnjih dveh členov po modulu 3. To so projekcije vektorskih vsot X,Y,Z, ki zaradi deljivosti velikosti s tri niso odvisne od izhodišča. Za S=0 dovolimo samo a+b+c=0. Za S≠0 dodamo enačbo s povprečjem nič za 364·[a+b+c=0]−121, saj S leži v smernem prostoru nivojev T.

Za vsak pogled T uporabimo pet enačb iz [KROG](KROG.md) s prilagojeno velikostjo Z. To sta po dve enačbi za v in h za X,Y skupaj in za Z, ter ena za vsoto produktov na prečnih premicah mreže. Ker je v vsakem izmed X,Y skupaj največ ena hiperravnina z vsaj 41 točkami, ima 2−364·([max x≥41]+[max y≥41]) nenegativno povprečje.

Za vrstico q z odčitkom d pišemo I=364·[d=0], A=I·[q₀≡1], B=I·[q₀≡2]. Nenegativna povprečja imajo

    I−121,   2I+1−3A,   4I+2−6A−3B,   4I+2−6B−3A.

Povprečje I je 121 ali 364. Na podprostoru d=0 uporabimo [BREZT](BREZT.md) za kvadratno formo in za njen negativ. Leva člena 2P+R in 2R+P sta kvečjemu 2m za m=(2·povprečje I+1)/3. Prispevka X,Y seštejemo. Za Z uporabimo isti izračun.

Za katerikoli odčitek d iz a,b,c,a+b+c,a+b,a−b in vrstico velikosti n s kvadratnim momentom v uporabimo še par

    J = I·v − n(243−n)/2 − n(I−121),
    min(37,⌊n/2⌋)·(364−I) − J.

Nenegativnost obeh povprečij sledi iz [VLAKNA](VLAKNA.md) pri 102 in iz neposredne meje 30 na dvojna vlakna pri 60. Pri a,b združimo prispevke X pri a in Y pri b, nato X pri b in Y pri a, nato Z pri obeh. Pri ostalih štirih odčitkih združimo X z Y in dvakrat vzamemo Z. Menjava X,Y kvečjemu obrne predznak a−b.

Za vsako T v šopu dodamo še vrednost

    60·204 + 364 Σⱼ (264 |Zᵢ∩Zⱼ| − 60²),

kjer j preteče druge T v istem šopu. Za vsak pogled i presek izračunamo glede na njegov lastni mali sloj. Vsota po vseh i in vseh šopih skoznje je 364·264-kratnik kvadrata norme vsote centriranih indikatorjev malih slojev v prostoru funkcij na K, kot v [MALI](MALI.md).

## Celoštevilsko potrdilo

Za vsak šop naj bo m število njegovih T in b število njegovih smeri iz izbrane skupine brez začetne T. Zapišemo vsoto vektorjev zgornjih cen vseh m pogledov kot C. Za vsako vrstico iz [potrdila](rezultati/krog264.json) so podani veja S, indeksi skupine v F od nič naprej, prag h in uteži w. Uteži neenačb so nenegativne. [Overitelj](krog264.py) preveri

    m·10¹⁰·(364b−h) − w·C > 0.

Delimo z m, nato seštejemo po vseh T in šopih skoznje. Vsaka prisotna T ima 364 šopov in vidi vsako drugo smer natanko enkrat. Skupni prispevek cen je nenegativen, vsota b za vsako začetno T pa je število štetih smeri zmanjšano za ena. Torej je to število vsaj h+2.

    python -I -S -B -X utf8 krog264.py

Po m=1,2,3,4 dobimo 1.056.774, 2.932, 7 in 0 mrež, skupaj 1.059.713. Pri S=0 ostane 355.516 mrež. Potreben je samo standardni Python.
