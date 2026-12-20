# Kape z velikim presekom v F₃⁶

## Osnovni rezultat

[Močnejša različica](PRESEK.md) zniža prag 94 na 84. Spodnji dokaz do 94 in razvrstitev pri 102 ter 103 delujeta tudi brez dodatnega pregleda.

Naj bo M poljubna afina slika Hillove 112-kape, A kapa v istem prostoru. Če velja

    |A| ≥ 99  in  |A ∩ M| ≥ 94,

je zunaj M največ ena točka A. Pri |A| ≥ 104 je A ⊆ M. Prvi prag je oster. Datoteka kapa98.txt je primer z 96 točkami iz standardne M in dvema zunaj. O optimalnosti praga 94 ne sklepam ničesar.

Če za neko M velja pogoj o preseku in A ni v nobeni 112-kapi, dobimo pri 103 točkah natanko **18 afinih razredov**, pri 102 pa **853**. To je delna klasifikacija z izrecnim pogojem o preseku. Vse opisane 103-kape so popolne, torej znotraj F₃⁶ ne prenesejo dodatne točke.

Overitelj je blizu.py. Potrebuje le standardno knjižnico in lokalne module. Za sam izrek o dani M ter štetje orbit ne potrebujemo nobenega novejšega računa iz literature. Pri sklicu na vse 112-kape uporabimo njihovo znano afino enoličnost.

## Štetje izbrisanih krajišč

Označimo d=|M ∖ A| ≤ 18 in k=|A ∖ M|. Vsak zunanji y potrebuje vsaj en izbris na vsaki sekanti M skozi y. Središče je nemogoče zaradi 56 sekant. Vsak drug y ima deset disjunktnih sekant. Njihovih 20 krajišč zapišemo kot Bᵧ=M ∩ (−y−M). Za vsak y izberimo po eno izbrisano krajišče na vsaki sekanti in dobljeno desetko označimo s Tᵧ. Pri d=0 sploh ni mogoče dodati točke.

Za različna y,z je |Bᵧ ∩ B_z| ≤ 5. Če je enako pet, leži −y−z v M in je zunaj obeh blokov. To preveri koda na vseh parih 616 zunanjih točk. Izhodišče z bloki in štetjem parov je že v SECANT.md projekta [R] za 104. Dodatno uporabim, da Tᵧ ne sme izbrati obeh krajišč iste sekante.

Med k zunanjimi točkami povežimo y in z, kadar si njuni **izbrani** desetki delita pet točk. Pri takem robu je vseh pet skupnih krajišč blokov prisiljenih na obeh straneh. Če izbrisana točka i nastopa v rᵢ desetkah, je ∑ rᵢ = 10k. Za 10k=ds+t, 0 ≤ t < d, velja

    d·binom(s,2)+ts ≤ ∑ binom(rᵢ,2) ≤ 4·binom(k,2)+E,

kjer je E število robov. Prva neenakost sledi s prestavljanjem enote z večje na manjšo stopnjo, če se razlikujeta za vsaj dve. Pri enakosti so stopnje s ali s+1. Druga neenakost šteje iste pare po desetkah.

### Lokalni testi grafa

Zadošča fiksirati y v vsaki od dveh orbit, s predstavnikoma 1 in 13. Pokritost obeh orbit preverimo v istem zagonu. Potencialni sosedi so vsi z s petimi skupnimi krajišči blokov. Za seznam izbranih sosedov funkcija compatible preveri, ali prisiljena krajišča pri y ne vsebujejo obeh koncev nobene njegove sekante. Preverba da štiri potrebne lastnosti.

1. Pri dveh sosedih pri y so vse tri desetke v vsaj eni točki skupaj. Res se prisiljeni peterki v Tᵧ sekata.
2. V trikotniku vseh pet skupnih krajišč pripada vsem trem desetkam. Noben četrti blok ne vsebuje iste peterke. Zato noben rob ne nastopa v dveh trikotnikih.
3. Graf nima K₂,₃ niti kot neinduciranega podgrafa. Za vsako dopustno trojico sosedov y pregledamo vse druge potencialne skupne sosede te trojice ter preverimo pogoj na vseh petih ogliščih.
4. Iz lastnosti 2 je za vsak rob vsota stopenj njegovih krajišč največ k+1. Seštevanje po robovih da ∑ deg² ≤ E(k+1), torej po Cauchyju 4E ≤ k(k+1), tudi pri E=0.

### Konec pregleda d in k

Za k=2 je d ≥ 16. Če imata desetki manj kot pet skupnih točk, to sledi že iz velikosti unije. Sicer moramo poleg 15 točk unije izbrisati še −y−z.

Za k=3 je d ≥ 17. Če je največ en rob, je vsota parnih presekov največ 13. Pri dveh robovih je največ 14 in skupni presek vsebuje vsaj eno točko. Pri treh je skupnih pet. V vseh primerih uporabimo vključitve in izključitve za unijo treh desetk.

Za k=4 je E ≤ 4, ker bi pet robov že določilo dva trikotnika s skupnim robom. Za k=5 preverimo vseh 1.024 označenih grafov. Brez takega para trikotnikov je E ≤ 6. Pri šestih robovih dobimo K₂,₃ ali trikotnik z dodatnim sosedom pri enem od njegovih oglišč. V drugem primeru je neka stopnja rᵢ vsaj štiri, ker prisiljena peterka za tega soseda po lastnosti 1 zadene skupno peterko trikotnika. To je nemogoče, če iz prve neenakosti pri E=6 sledi enakost z največjo stopnjo tri.

Funkcija gap uporabi navedene omejitve za vse d od 1 do 18 in n od 99 do 112 pri k=n+d−112 > 0. Preostane le k=1 in d=113−n za n od 99 do 103. Pri n=112 dobimo tudi, da imata različni 112-kapi največ 93 skupnih točk.

## Zakaj gre za afine razrede

Vsaka afina simetrija M fiksira njeno težišče 0, ker 112 ni večkratnik tri. Vrednotenje 21 homogenih kvadratnih monomov na M ima rang 20 nad F₃, kar preverimo z eliminacijo. Zato je forma q iz PARI.md do skalarja edina, ki izgine na M. Vsaka linearna simetrija M je podobnost q. Na standardni kvadriki smo izračunali 648 ortogonalnih slik, torej je ortogonalni stabilizator reda 26.127.360/648 = 40.320. Faktor podobnosti ima le dve možnosti. Grupa H iz PARI.md z 80.640 elementi je torej celotna grupa simetrij M.

Če bi za obravnavano A pri n=102 ali 103 obstajali dve možni veliki kapi, bi obe vsebovali vsaj n−1 točk A. Zato bi imeli vsaj n−2 ≥ 100 skupnih točk, kar je nemogoče. Velika kapa je s tem enolično določena, prav tako zunanja točka. Vsaka afina ekvivalenca dveh zgledov v standardni legi je v H. Pri 103 je morebitna razširitev na 104 po izreku nujno v isti M, kar zunanja točka preprečuje.

Za vsako od dveh orbit zunanjih točk vzamemo stabilizator predstavnika. Deset sekant da 2¹⁰ možnosti izbrisa za 103. Pri 102 dodatno izbrišemo eno od 92 točk zunaj sekant ali oba konca ene od desetih sekant. Skupaj je 2¹⁰·92+10·2⁹ = 99.328 možnosti. Vsaka res da kapo, ker v M ni premic in smo zadeli vse sekante skozi edino novo točko.

| Zunanji y | Orbita y | Stabilizator | Razredi 103 | Razredi 102 |
|---:|---:|---:|---:|---:|
| 1 | 504 | 160 | 10 | 655 |
| 13 | 112 | 720 | 8 | 198 |

V razredi.txt vrstica vsebuje velikost, y, dolžino orbite izbrisov pod stabilizatorjem y in vse oznake izbrisanih točk v naraščajočem vrstnem redu. Oznake so decimalne vrednosti šestmestnih trojiških zapisov. Za rekonstrukcijo vzamemo M iz PARI.md, odstranimo navedene točke in dodamo y. Overitelj na novo tvori vse orbite in celotno tabelo primerja z datoteko.

## Prepoznavanje s paralelogrami

Zgolj iz točk kape X lahko izračunamo naslednjo afino invarianto. Za vsako točko x v X preštejemo nedegenerirane paralelograme v X z ogliščem x. Seznam teh števil uredimo naraščajoče, s ponovitvami. Če m(v) šteje neurejene pare različnih točk z negativom vsote v, je prispevek v x

    P(x) = ∑_{y ∈ X, y ≠ x} (m(−x−y)−1).

Primerjamo nasprotna para oglišč z enako vsoto. Odštejemo sam par {x,y}. Vsak preostali par je od njega disjunkten, tri različne kolinearne točke pa so v kapi nemogoče. Paralelogram v x ima natanko eno nasprotno oglišče y, zato ga štejemo enkrat.

Histogrami smeri za 103 točke že ločijo vseh 18 razredov. Pri 102 točkah dobimo le 816 različnih histogramov, med njimi 37 dvojnih. Če dodamo histogram števila sekant skozi zunanje točke, ostane še pet parov. Že samo urejeni seznam P(x) brez obeh prejšnjih histogramov loči vseh 853 razredov pri 102 in vseh 18 pri 103. To tudi neposredno potrdi neekvivalenco predstavnikov.

Datoteka podpisi.txt je v istem vrstnem redu kot razredi.txt. Ukaz za preverbo je

    python -I -S -B -X utf8 histogrami.py

Z dodatnim argumentom, potjo do datoteke točk v obliki šestih trojiških cifer na vrstico, program poišče številko ujemajoče vrstice. To je klasifikator le ob zgoraj navedenem pogoju o preseku in odsotnosti dopolnitve. Za splošno kapo je ujemanje podpisa potreben pogoj za afino ekvivalenco.


### Izrecne koordinate

V [tocke_razredov.txt](tocke_razredov.txt) je v vsaki vrstici množica točk enega predstavnika v istem vrstnem redu kot v razredi.txt in podpisi.txt. Točke ločijo presledki. Posamezna točka je šestmestni trojiški zapis. Program tocke.py znova sestavi vse množice in za vsako preveri vse pare.
