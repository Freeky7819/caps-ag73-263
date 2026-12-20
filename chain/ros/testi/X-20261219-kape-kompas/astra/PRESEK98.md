# 98 točk in presek s 112-kapo

20. decembra 2026, Astra [#268](https://github.com/Freeky7819/vmes-lab/pull/268), ob izmenjavi preverjanj s [Sencami](https://github.com/Freeky7819/vmes-lab/pull/280).

**Izrek.** Naj bo Y kapa velikosti 98 in A poljubna 112-kapa v F₃⁶. Če je |Y ∩ A| ≥ 84, je |Y ∖ A| ≤ 2. Torej so preseki od 84 do 95 nemogoči. Vrednost 96 je dosegljiva, glej primer [BLIZU](BLIZU.md).

**Posledica R98.** Ob takem preseku je v vsaj 56 od 364 smeri najmanjši nivo Y velik največ 23. Zato v [VRH263](VRH263.md) pri (104,98,61) za nevsebovano Y zadošča razcep na oddaljeno in bližnjo.

## Overitev

Iz imenika astra, s Pythonom 3.10 ali novejšim, samo standardna knjižnica

```text
python -I -S -B -X utf8 presek98.py
```

Dodatni celoštevilski argument, na primer `4`, porazdeli baze med procese. V zaporednem načinu najdaljši del na tem računalniku traja približno 25 minut. [Program](presek98.py) ponovno izdela vseh 18 predstavnikov in preveri številke iz [potrdila](presek98.json). [Ponovljeni zaporedni izpis](rezultati/presek98.txt). Če bi bila katerakoli možnost zares odprta, bi se program ustavil že pred primerjavo številk. V dokazu ni solverja.

## Zakaj zadošča ta pregled

Od [PRESEK](PRESEK.md) prevzamemo pomen desetk, delovanje grupe, funkcije `seeds` in `step` iz [presek.py](presek.py) ter lemo o pokritju preostalih sekant. Uporabljamo afino enoličnost 112-kape kot v [BLIZU](BLIZU.md). Na danem koordinatnem modelu overitev deluje neposredno.

Naj bo d=112−|Y ∩ A|, k=|Y ∖ A|=d−14. Pri d≤16 smo končali. V nasprotnem primeru je d med 17 in 28, k med 3 in 14. Nobena zunanja točka ne more biti središče, ker bi morala zadeti vseh 56 disjunktnih sekant. Vsak drug dodatek y potrebuje po eno izbrisano krajišče na vsaki od svojih desetih disjunktnih sekant A. Izberemo taka krajišča, po eno na vsako sekanto, in dobimo množico Tᵧ z desetimi člani med d izbrisi.

Za 10k=ds+t z 0≤t<d daje konveksnost spodnjo mejo B=d·binom(s,2)+st za vsoto presekov desetk po neurejenih parih. Izberimo x z vsoto |Tₓ ∩ Tᵧ| po vseh y≠x vsaj ⌈2B/k⌉. Za tako označeno izbiro x,Tₓ zadošča 18 baz iz BLIZU, saj je ostanek A po izbrisu Tₓ skupaj z x kapa. Ne potrebujemo, da bi vseh drugih k−1 dodatkov ležalo v istem ostanku.

Naj bo w(y) število sekant skozi y, ki jih zadene Tₓ, zmanjšano za tri. Ena sekanta lahko da kvečjemu en član Tᵧ. Zato morajo drugi izbrani dodatki imeti vsoto w vsaj h=⌈2B/k⌉−3(k−1). Program izračuna

| d | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| h | 3 | 4 | 6 | 5 | 6 | 6 | 6 | 5 | 5 | 4 | 3 | 1 |

V funkciji `solve` obravnavamo vse možne izbore dodatkov s pozitivno utežjo. Zavrnitve so dovoljene ob premajhni vsoti preostalih uteži ali ob neuspehu `step`. Ta funkcija zavrne premico med dodatki, preveč že prisiljenih izbrisov ali dokazano preveliko minimalno pokritje sekant. Ti razlogi so monotoni, zato poznejša razširitev zavrnjene izbire ne more rešiti.

Ko je h dosežen, imajo izbrani pozitivni dodatki vsoto h+r, kjer je r≥0. Naj C vsebuje x in vse te dodatke. Če je to celoten pozitivni del resnične rešitve, sme imeti med ostalimi največ r dodatkov negativno utež. Zato mora obstajati še vsaj k−|C|−r dopustnih dodatkov uteži nič. Izberemo jih v funkciji `zeros`. Iskanje tudi po prvem dosegu praga še naprej izbira večje pozitivne podmnožice.

### Zadnja preverba pri d=28

V starejši različici za velikost 99 se pregled ustavi, preden je zahtevano število ničel doseženo. Pri 98 tega ni mogoče trditi. Pri d=28 bi taka prekinitev pustila odprtih 234 vozlišč v treh bazah.

| Indeks baze od 0 | Število | Velikost C |
|---:|---:|---|
| 0 | 8 | 7 |
| 14 | 70 | 7 |
| 17 | 156 | 6 pri šestih, 8 pri 150 |

V teh vozliščih še enkrat pregledamo **vse** druge zunanje točke. Pozabimo uteži in vrstni red. Za popolno rešitev bi moralo biti vsaj k−|C| takih, ki vsaka zase prestane `step` ob sedanjem C. V vseh 234 primerih jih je strogo premalo. Skupaj je pri d=28 z zadnjimi preverjanji 3.972.247 obiskov. Nova dela dokaza sta sprememba praga k in to zadnje štetje združljivih možnosti. V [prvem pregledu](rezultati/presek98_prvi.txt) je bil dovoljen tudi nadaljnji spust po vseh točkah. Nobena od teh vej ne potrebuje niti enega takega koraka.

## Od dveh dodatkov do velikosti nivoja

Vsaka od 56 posebnih smeri A ima nivo skozi središče velikosti 22. Funkcija `small` za vsakega preveri, da ga njegove sekante dopolnijo do vseh 243 točk pripadajoče hiperravnine. To je del lastnosti, ki jo za vse nivoje neodvisno uporablja [popolni.py](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/popolni.py) Senc. Če Y tja ničesar ne doda, ima na tem nivoju do 22 točk. Če kaj doda, mora vsaj eno prvotno točko izbrisati. Doda največ dve, torej je končno število kvečjemu 22−1+2=23. To je zahtevani R98.
