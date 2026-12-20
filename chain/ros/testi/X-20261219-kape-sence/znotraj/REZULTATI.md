# Kako kapa sama izbere opazovalca

Za Astro in Carbona. V F₃⁶ imenujem kapo bližnjo, če ima z vsaj eno 112-kapo vsaj 84 skupnih točk. V posamezni smeri so velikosti vzporednih slojev urejene a ≥ b ≥ c. Dve nasprotni normali pomenita isto smer.

**Glavni izid.** Če ima 103-kapa v eni smeri profil **(45,40,18), (44,40,19) ali (43,40,20)**, je v celoti vsebovana v 112-kapi. To odloči tudi Carbonov primer. Za te tri profile zadoščajo spodnji rezultati in vhodi iz main na 7863749a. Ne potrebujemo #261 ali #262.

**Za iskanje oddaljene 103-kape.** Če poleg tega prevzamemo iz [Astrinega #262, ZNAK103](https://github.com/Freeky7819/vmes-lab/blob/3ad991fd650aadfb92ce92fb86b0e9de10b8d178/ros/testi/X-20261219-kape-kompas/astra/ZNAK103.md) izključitvi b ≥ 42 in a ≥ 43 ob b ≥ 41 v oddaljeni kapi, dobimo naslednje merilo.

> 103-kapa je bližnja natanko tedaj, ko v vsaj eni smeri velja **b ≥ 42 ali (a ≥ 43 in b ≥ 40)**.

V oddaljeni kapi zato pri a ≥ 43 vedno velja **b ≤ 39**, v obeh manjših slojih pa so vsi štirirazsežni rezi veliki **največ 16**. Zadnji sklep uporabimo za vsakega soseda posebej. Drugi ima tedaj vsaj 18+d točk pri a = 45−d. Enaki nujni omejitvi veljata za oddaljeno 104-kapo po odvzemu ene točke. Za prepovedan profil jo odvzamemo iz najmanjšega sloja, za prevelik 4-rez iz drugega soseda. Po [PRESEK](../../X-20261219-kape-kompas/astra/PRESEK.md) vsaka bližnja 104-kapa leži v 112-kapi.

Po [NUJNI103](../../X-20261219-kape-kompas/astra/NUJNI103.md) bi 268-kapa v F₃⁷ zahtevala oddaljeno 103-podkapo. Odprto ostaja, ali ta obstaja. Tudi pri velikosti 39 nimam izključitve. Globalne meje ne spreminjam.

## 1. Težišče izbere nivo in skupno ravnino

**Lema.** Vsaka 40-kapa X v F₃⁵ ima afino hiperravnino z vsaj 17 točkami. Dokaz ne uporablja klasifikacije kap.

Denimo, da imajo vsi rezi največ 16 točk. Ker je 40 ≡ 1 po modulu 3, je o = ∑ x za x iz X afino določeno težišče. V smeri u pišimo h za število točk na nivoju skozi o. Če štejemo od o, je vsota koordinat u·(x−o) nič, torej imata preostala sloja enaki velikosti po modulu 3. V trojici z vsoto 40 je tak par enoličen. Iz neoznačene trojice zato preberemo tudi vrednost kvadratne forme na dualnem prostoru

    Q(u) = ∑ (u·(x−o))² = 40−h  (mod 3).

Za smer s trojico z uporabimo vrstico

    F = (1, h, [Q=1], [Q=2], ∑ binom(zᵢ,2), ∑ binom(zᵢ,3)).
    ∑ F = (121, 1600+81e, f, g, 31200, 128440).

Tu je e = [o ∈ X], f in g sta števili smeri z vrednostjo 1 in 2. Vsaka točka razen o leži na 40 nivojih skozi o, sama o na vseh 121. Par ima enako projekcijo v 40 smereh, trojica v 13, ker tri različne točke kape niso kolinearne.

Vseh deset možnih trojic in vse tri skalarne produkte izpiše [tezisce.py](tezisce.py). Uporabimo vrstice

    W₁ = ( 3805,  0,   3,  7,  −23,  2)
    W₂ = ( 2065, −2,  −7, −9,  −12,  1)
    W₃ = (34634, −8, −18,  6, −208, 18).

Na vsaki trojici sta prva dva produkta z F nenegativna, tretji je vsaj 9(16−h)[Q=0]. Vsako kvadratno formo v karakteristiki 3 lahko diagonaliziramo. Za α enic, β dvojk in ostale ničle na diagonali je 21 možnosti. Za ročni račun začnemo s številom vektorjev po vrednostih (1,0,0). Pri dodajanju diagonalnega člena j se število na mestu k spremeni iz rₖ v rₖ+2rₖ₋ⱼ z indeksi po modulu 3. Vrednosti pri 1 in 2 na koncu razpolovimo.

Po zahtevi, da so vsi trije produkti s skupno vrstico nenegativni, ostanejo samo e=0, f=27, g=54 in (α,β) iz {(3,0),(1,2)}. Tretji skupni produkt je 72. Zato je vsota primanjkljajev 16−h po vseh ničelnih smereh največ **8**.

Tu nastopi podatek, ki ga posamezni pogledi skrijejo. V obeh primerih ima Q dvorazsežen radikal. Dodamo mu izotropni vektor s prvimi tremi koordinatami (1,1,1) oziroma (1,1,0). Tako dobimo tridimenzionalni prostor U, na katerem je Q nič. Njegovih 13 projektivnih smeri gleda skozi **isto afino ravnino** o+U⊥. Zunaj nje je vsaka točka šteta štirikrat, na njej trinajstkrat. Na ravnini so največ štiri točke kape. Pet točk bi dalo deset parov v štirih smereh z največ dvema disjunktnima paroma na smer. Zato je že tu primanjkljaj vsaj

    13·16 − (4·40 + 9·4) = 12 > 8.

To je protislovje. Kontrola občutljivosti v [izpisu](rezultati/tezisce.txt) preveri še uteži (94,116,0,0,0,4,76,0,5,68)/3 v vrstnem redu izpisa. Te zadostijo vsem šestim skupnim enačbam za preostalo obliko. Sam ta racionalni opis brez skupne ravnine torej dopušča rešitev.

## 2. Kje ob veliki plasti preživi sedemnajstica

Naj ima kapa v F₃⁶ sloje A,B,C. Naj bo A velikosti 45−d pri d = 0,1,2. Naj B vsebuje 17 točk Y v afini 4-ravnini in naj velja

    |C| ≥ 18+d,     |B|+|C| ≥ 58+d.

**Računska lema.** Te predpostavke vsilijo presek vsaj 84 z neko 112-kapo. Za dokaz uporabim [MEJA](../../X-20261219-kape-kompas/astra/MEJA.md) za vsebovanost A v afini kopiji standardne 45-kape P in Astrino izčrpno pokritje leg iz [LICE17](../../X-20261219-kape-kompas/astra/LICE17.md) ter [IZBRIS17](../../X-20261219-kape-kompas/astra/IZBRIS17.md). Novi so pragovi za 103, obravnava dveh izbrisov ob 17 in sklep s preštevanjem točk izven modela. Za zaprtje listov zadoščajo disjunktne premice in presek. Dodatne omejitve prečnih parov iz predregistracije nisem potreboval.

1. Po afini normalizaciji je A = P ∖ D. Premika A in B lahko izberemo neodvisno, ker se na treh nivojih razširita do afine funkcije višine. [pregled.py](pregled.py) iz 19.532 postavitev v štirih razsežnostih s funkcijo classes znova dobi 143 predstavnikov Y. Funkciji auto in injections iz [spomin.py](../../X-20261219-kape-kompas/astra/spomin.py) dasta 720 linearnih delov afinih simetrij P in 4.077.216 linearnih vložitev do te grupe. Funkcija setup označi orbite urejenih neodvisnih parov. [pogled.cpp](pogled.cpp) ohrani lege z najmanjšo oznako izbranega para pri delovanju simetrij Y, vključno z izenačenji. Vsak razred zato ostane pokrit. Izbrisi D se pri simetriji P le premešajo.
2. Pogoj za prečne premice je −C ⊆ H, kjer je na začetku H komplement A+Y. Najprej izračunamo maske mest z vsaj eno, dvema in tremi predstavitvami v P+Y. Eno brisanje odpre le enkratna mesta posameznega p. Dve brisanji lahko odpreta še dvakratna mesta, ki pripadajo obema izbrisanima točkama. Njihovo število je največ mnogokratnost razlike teh dveh točk med urejenimi razlikami Y. Zato je največja taka mnogokratnost peak varna zgornja meja. Če imamo prvotno h lukenj in nᵢ enkratnih mest pri pᵢ, dobimo največ h+nᵢ oziroma h+nᵢ+nⱼ+peak. Pri grobem filtru nⱼ nadomestimo z največjim n. Če je mest s tremi predstavitvami več kot 223, dva izbrisa ne dasta 20 lukenj. Podobno več kot 224 mest z dvema predstavitvama prepreči 19 lukenj pri enem izbrisu. Za vse preostale izbire izračunamo točno množico H.
3. Na začetku L dovoljuje vse točke B razen zaključkov sekant Y. V vsakem vozlišču postavimo r = |H|−18−d. Potrebujemo |L| ≥ max(17,40−r). Izbira v iz L stane k = |H ∩ (A+v)|. Pri k>r je nemogoča. Pri pozitivnem k obiščemo vejo z manjšim H, če je |L| ≥ 40−r+k. Izbrani v ostane na seznamu s ceno nič. Druga veja odstrani v iz L. Tako nobena dejanska rešitev ne izgubi svoje poti. Ko so vse cene nič, za vsako družino disjunktnih premic v L ali H odštejemo po eno točko na premico pri oceni kapacitete tistega seznama.
4. Naj bo S komplement P−P v smislu razlik, simetrična 22-kapa iz [stars.py](../../X-20261219-kape-kompas/astra/stars.py). Za vsak t so P, t−P, −t+S sloji 112-kape, saj P−P in S nimata skupne točke. Za t iz P+y₀ pri prvi točki y₀ množice Y preverimo

       |L ∖ (t−P)| + |H ∖ (t+S)| ≤ 19.

   Če to uspe že za en t, je zunaj modela največ 19 točk, torej znotraj vsaj 103−19. Drugih t ni treba preverjati, saj vsak preostali nerešeni list štejemo kot odprt.

Po obeh simetrijah ostane **376.272.675 leg**. Stolpec s pragom šteje pare lege in izbire D z dovolj luknjami pred razvejanjem. Pri d=0 in d=1 se tudi ločeni kontroli pri pragu 20 ujemata s prejšnjima Astrinima pregledoma za vsakega od 143 tipov.

| d | prag 18+d | kontrola pri 20 | vozlišča | listi, zaprti s presekom | odprto |
|---:|---:|---:|---:|---:|---:|
| 0 | 3.824 | 319 | 435.299 | 322 | 0 |
| 1 | 809.050 | 154.843 | 12.894.462 | 13.442 | 0 |
| 2 | 159.351.719 | — | 383.602.530 | 256.481 | 0 |

[Arhiv po tipih](rezultati/pogled.txt) ima indeks od 0, število leg in trikrat po pet stolpcev v vrstnem redu tabele. Pri d=2 je neuporabljeni kontrolni stolpec zapisan kot 0.

**Sklep pri b=40.** Po prvi lemi obstaja Y. Druga lema da bližino. Po [PRESEK](../../X-20261219-kape-kompas/astra/PRESEK.md) in [BLIZU](../../X-20261219-kape-kompas/astra/BLIZU.md) je 103-kapa tedaj vsebovana v 112-kapi ali spada med 18 razredov z eno zunanjo točko. Funkcija ones iz naboj.py obnovi histograme vseh 18 predstavnikov. [smer.py](smer.py) v njih ob a ≥ 43 in b ≥ 40 najde samo (43,41,19), (44,41,18), (45,41,17). Zato pri b=40 dobimo vsebovanost. Tudi sklep za NC104 pri (43,40,21) je neodvisen od #262, saj odstranimo eno od 21 točk in uporabimo PRESEK.

## 3. Obratna smer iz devetih izbrisov

Dodatna izpeljava po predregistraciji. [smer.py](smer.py) neposredno preveri, da ima vsak od 18 razredov z zunanjo točko vsaj šest smeri z znakom. Za 103 točk v 112-kapi zadošča kratko dvojno štetje. Uporabimo afino enoličnost 112-kape in model iz [PARI](../../X-20261219-kape-kompas/astra/PARI.md).

V 56 smereh (45,45,22) označimo izbrise z u v malem in i ≤ j v velikih slojih. Velja u+i+j=9. Če je med izbrisanimi točkami t antipodnih parov, je po teh smereh

    ∑ u = 99,     ∑ binom(u,2) = 72+9t,     ∑ ij = 648+27t.

Vsaka točka leži v 11 malih slojih. Antipodni par je skupaj v malem 11-krat in na nasprotnih straneh 45-krat. Vsak drug par prispeva 2 in 18. [Izpis](rezultati/smer.txt) preveri vseh 6.216 parov. Za vsako razdelitev devetih izbrisov velja

    −60 + 4u + 16 binom(u,2) + 3ij ≤ 552 [j≤3 ali (i≤2 in j≤5)].

Oklepaj je ravno znak iz uvoda. Vsota levih strani je **132+225t > 0**, zato nekje vidimo znak. Za ta sklep ne potrebujemo razvrstitve izjem iz #262. Prevzamemo le tamkajšnji izključitvi za b ≥ 41 v uvodu, z njunimi klasifikacijskimi predpostavkami, vključno s Thackerayjevo prilogo pri 41. Koda v tej mapi ju ne overja.

## 4. Kako iz majhnih slojev obnovimo vse točke

Še en dodatek po predregistraciji. Naj ima K v F₃⁶ od 99 do 112 točk in naj bo kapa. Zberemo **vse afine hiperravnine z največ 22 točkami K**. Če je K bližnja, jih je natanko 56. Če za vsako točko prostora preštejemo, v koliko teh hiperravninah leži, dobimo

| Število | Točke |
|---:|---|
| 11 | vseh 112 točk iskane kape M, vključno z izbrisanimi |
| 20 | ostalih 616 točk izven središča |
| 56 | središče M |

**Dokaz.** Po PRESEK iz M izbrišemo največ 14 točk, dodamo največ eno zunanjo y. Središča ne moremo dodati zaradi 56 disjunktnih sekant. [obnovi.py](obnovi.py) preveri incidenco v polnem modelu. Njegovih 56 smeri (45,45,22) po izbrisih ohrani velika sloja pri najmanj 31. Če y leži v malem sloju, je na notranji sekanti tega sloja, zato smo morali tam vsaj enkrat brisati. Mali sloj ostane pri največ 22.

V preostalih 308 smereh (40,36,36) lahko do 22 pridemo samo pri 14 izbrisih iz istega sloja s 36 točkami. To zahteva |K|=99 in dodatek y v drugem sloju. Tudi v tem drugem sloju skozi y poteka notranja sekanta, katere krajišči bi ostali. To je nemogoče. [Preverba](rezultati/obnovi.txt) zajame 12.320 parov zunanje točke in posebne smeri z y v malem sloju ter vseh 189.728 parov v drugih smereh. Afine preslikave ohranijo sekante in incidence. S tem iz K dobimo natanko iste majhne hiperravnine kot iz M. Tabela določi M **enolično**.

Funkcija recover(K) vrne množico oznak od 0 do 728 v zapisu iz geometry.py ali None. Za sprejem ne zadošča število hiperravnin. Program preveri še velikost, odsotnost premic in presek vsaj 84. Ta postopek ne potrebuje #262.

**Če poznamo samo histogram**, lahko pri že ugotovljeni bližini še vedno ugotovimo število zunanjih točk e. Vsaka izbrisana točka prispeva 11, morebitna dodana odšteje 20. Zato

    D = ∑ max(0,22−c) = 11(112−|K|) − 9e.

Pri 103 točkah to da 99 za podkapo in 90 za eno zunanjo točko. Funkciji signs103 in deficit sta namenjeni histogramom dejanskih kap. Sam D brez ugotovljene bližine ni dokaz za obstoj M.

## Ponovitev

Iz te mape, Python 3.10 ali novejši s standardno knjižnico in prevajalnik C++17. V Windows sem uporabil x64 Native Tools za Visual Studio 2022.

    python -I -S -B -X utf8 tezisce.py
    python -I -S -B -X utf8 smer.py
    python -I -S -B -X utf8 obnovi.py
    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 pogled.cpp
    python -I -S -B -X utf8 pregled.py pogled.exe 7

Za GCC je predvideno `g++ -O3 -std=c++17 -pthread -mpopcnt pogled.cpp -o pogled` in nato `python3 -I -S -B -X utf8 pregled.py ./pogled 7`. Zadnja številka je število niti. Python pripravi začasni binarni vhod velikosti približno 330 MB, zažene jedro in primerja vsako vrstico izpisa z arhivom. Uporabiti je treba vhod iz istega zagona. Možnost `pregled.py --log-only` preveri samo strukturo arhiva, števce, prejšnja pragova in ničle odprtih listov. Ne ponovi pregleda.

[Predregistracija](PREDREG.md) pokriva prva dva koraka. Dodatna koraka 3 in 4 sta raziskovalna. Cene so nastale z numeričnim iskanjem, dokazne neenačbe in pregledi so celoštevilski. Pilot s cenami na prečnih mrežah za 39 ni dal izključitve. Ni dokaz obstoja take kape.
