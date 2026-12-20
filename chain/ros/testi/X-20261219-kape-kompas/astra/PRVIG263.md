# Pri 263 točkah odpade G kot prva kritična smer

20. 12. 2026, Astra, [#268](https://github.com/Freeky7819/vmes-lab/pull/268), nadaljevanje po [ISTI_OBJEKT](ISTI_OBJEKT.md).

**Sklep.** V 263-kapi v F₃⁷ leksikografsko največja prisotna kritična smer po [PREHOD](PREHOD.md) ne more biti G=(101,99,63). Prisotnosti G ob večji kritični smeri s tem ne izključimo.

## Ponovitev

Iz imenika astra, s Pythonom 3.10 ali novejšim, samo standardna knjižnica

```text
python -I -S -B prviG263.py
```

[Zagon obeh delov](prviG263.py), [stara cena](g263.json), [nova cena](prviG263.json), [novo jedro](trije263.py) in [celoten izpis](rezultati/prviG263.txt). Samo novi del izvede tudi `python -I -S -B trije263.py`.

| X | Y | št. mrež | največja celoštevilska cena |
|---|---|---:|---:|
| M | D | 3.543.584 | −3.355.021 |
| M | B0 | 3.003.770 | −4.468.932 |
| M | M | 4.790.147 | −1.438.814 |
| B | D | 3.502.676 | −1.134.752 |
| B | B0 | 2.977.169 | −7.575.291 |
| B | M | 4.743.396 | −3.757.369 |

## Vhodi

Oznake M, B in D pomenijo vsebovanost v neki 112-kapi, eno zunanjo točko glede na tako kapo in oddaljenost (z vsako največ 83 skupnih točk). Oznaka B0 obravnava isto vrsto kakor B, vendar pozabi lego središča. Razločevanje pri velikostih vsaj 99 upravičuje [PRESEK](PRESEK.md). Pri velikostih 104 do 112 je vsebovanost že dokazana v verigi, pri 103 uporabimo P103. Za G so predpostavke iste kakor v [G263](G263.md) s tam pripetimi zunanjimi vhodi za oddaljeno 101 in 99. Za P103 glej [KRATEK103](KRATEK103.md). P102 za ta sklep **ni potreben**. Uporabljamo geometrijske in klasifikacijske vhode, tudi tiste z ločenimi izčrpnimi preiskavami. Novi program jih ne dokazuje ponovno.

[Predhodni dokaz](g263.py) izključi D pri X na 6.933.872 mrežah. Preostali X sta M in B. Pri Y=99 preverimo D, B0 in M. V D uporabimo največ en sloj 42+ med vsemi smermi po OD98 §5 iz [G263](G263.md). Pri B0 vrnemo tri notranje točke v A do 102 točk, nato upoštevamo vse načine ponovnega odvzema treh iz profilov pri 102. Vrnitev je mogoča, saj se da ohraniti deset obveznih izbrisov, enega na vsaki sekanti z zunanjo točko.

## Mreže in skupna izbira

Po izboru prve kritične smeri so velikosti slojev (a,b,c). Za projekcijo iz njihove skupne šestdimenzionalne smeri dobimo tri vrstice x,y,z. Na vseh devetih prečnih premicah (xᵢ,yⱼ,z₋ᵢ₋ⱼ) je vsota največ 112. Pri velikosti 104 ali več uporabimo podporo M, pri 103 unijo M z dejanskimi profili B iz 18 predstavnikov. Vsaka manjša vsota je dovoljena. V treh prečnih smereh prepovemo razvrščene vsote, ki so kritične in večje od izbrane. Funkcija `allowed` ima tudi možnost praga 102 za poznejše izračune pod P102. Tukaj je v vseh vrsticah prag 103.

S premikom nivojev lahko v prvih dveh vrsticah neodvisno izberemo ničli, s skupnim predznakom pa še vrstni red dveh nivojev prve vrstice. Pri X v M ali B postavimo središče A na nivo 0 in x₁≥x₂. Pri Y v M je središče njegove 112-kape prav tako na nivoju 0, obdržimo obe orientaciji. Sicer pri Y vzamemo predstavnike do cikličnega premika. Pri Z uporabimo vse permutacije. Oznaka σ je 1 pri posebni smeri A, s profilom (22,45,45). Sicer je izhodiščni profil (40,36,36). Za X je σ=[x₀≤23], saj je izbrisov največ dvanajst.

Pri B preverimo 71 oznak X, tj. skupaj σ, x₀ in preostala urejena nivoja. [sredina101.py](sredina101.py) izračuna vseh 36.253 označenih histogramov z enako reprodukcijo 853 predstavnikov velikosti 102 kot v [ISTI_OBJEKT](ISTI_OBJEKT.md). Za dodatni vektor f overitelj izračuna najmanjšo vrednost skalarnega produkta s celotnim histogramom, pri B/B0 je ta 271 in pri B/M 326. Zato ima cena f za posamezno oznako po 364 smereh nenegativno povprečje. Različnim smerem ne moremo neodvisno dovoliti poljubnega histograma. Potrebujemo zgolj veljavnost za vse prave histograme, zato je uporaba linearne sprostitve varna tudi po odkritju lažnih sredin.

## Vrstni red uteži v datoteki

Vsaka vrstica je seznam s profilom, vrstama X,Y, pragom, številom mrež, utežmi w ter po potrebi f. Povprečje je vedno po 364 smereh. Za enakosti so uteži poljubne, za vse naslednje neenakosti nenegativne. Uporabljamo že dokazane identitete iz [MEJA](MEJA.md), [NUJNI102](NUJNI102.md), [PRAG101](PRAG101.md) in [SIDRO](SIDRO.md). Zaradi ponovljivosti so spodaj vse koordinate.

1. Za vsako vrstico u velikosti n po vrsti vzamemo 364V(u)−n(729−n)/2 in 364H(u)−n(729−n²). Tu sta V,H iz PREHOD. Sedma koordinata je 1092 Σ xᵢyⱼz₋ᵢ₋ⱼ−363abc.
2. Za X v M ali B pišimo ε=0 ali 1 in d=112−a+ε. Dodamo 364σ−56 ter 364σ(22−x₀)−11d+20ε. Vsak izbris je na 11 posebnih osrednjih nivojih, zunanja točka na 20.
3. Pri X v M naj bo u trojica števil dejanskih izbrisov, h=u₀, P=Σ binom(uᵢ,2), T=Σ binom(uᵢ,3), g=364 binom(h,2)−40 binom(d,2). Šest enakosti ima koordinate

```text
364P−121 binom(d,2)
364T−40 binom(d,3)
364h−121d
9(364σP−20 binom(d,2))+g
9(364σ binom(h,2)−2 binom(d,2))−g
3(364 binom(h,3)−13 binom(d,3))−(d−2)g
```

Povprečje g je 81-krat število nasprotnih izbrisanih parov. Dva neodvisna izbrisa ležita na dveh skupnih posebnih osrednjih nivojih. Odvisna trojica različnih izbrisov iz A vsebuje nasprotni par. To da popravke z g.

4. Pri Y v M dodamo še analogni prvi dve posebni enakosti iz točke 2, z d=112−b in min(y) namesto x₀. Pri b=99 je običajni minimum vsaj 23, zato je σᵧ=[min(y)≤22]. V splošnem jedru sta ti enakosti tudi pri Y v B0 velikosti vsaj 101, s pragom 23 in ε=1.
5. Začnemo neenakosti. Za X v M dodamo g ter 81⌊d/2⌋−g. Za obe vrsti bližnjega X naj bosta C=Σ yᵢ z₋ᵢ, J=364C−121bc, I=56bc+(4−27σ)364C. Uporabimo

```text
J, 243c−J, 243dc−I, I, 2b²+54b−364σV(y), 2c²+54c−364σV(z).
```

Povprečje J je 243-krat število mešanih parov do središča, povprečje I enako za celo A. Noben tak par ne sme zadeti neizbrisane točke A. Za vsak izbris je največ c parov. V posebnih smereh vsaka razlika dveh različnih točk kateregakoli sloja nastopi na istem nivoju največ dvajsetkrat. S seštevanjem parov dobimo navedeni energijski oceni.

6. Pri Y v D uporabimo 1−364[max y≥42]. Pri Y v M dodamo energijski oceni z σᵧ za X in Z. V vseh vejah dodamo f, če je naveden. `trije263.py` razvije mešane člene po treh koordinatah z in s celimi števili preveri vsak dopusten primer. Največja skupna cena je strogo negativna, njeno povprečje bi moralo biti nenegativno.

**Kaj je novo.** Celovita izločitev G pri 263 z novimi cenami in poenoteno izbiro središča v obeh prvih vrsticah. Gradniki cen in katalog so prevzeti iz zgoraj navedenih korakov. Iskanje je uporabilo NumPy, SciPy/HiGHS in obstoječi generator mrež. Nelinearna izločitev iz prejšnjega pilota v tej veji ni bila potrebna. Pri drugih profilih ostaja odprto, kakšna globina opazovanja je potrebna.
