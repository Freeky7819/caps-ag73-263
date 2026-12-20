# Kvadratna forma razloči dva preostala primera pri 265

**Trditev ob vhodih spodaj.** Naj bo K 265-kapa v F₃⁷ in naj bodo

    T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64).

Med kritičnimi smermi iz [PREHOD](PREHOD.md) je prva prisotna v padajočem leksikografskem vrstnem redu **T ali U**. V obeh sta oba velika sloja oddaljena. Če T ni, to velja za vsako prisotno U. Število različnih projektivnih smeri šteje vsako smer enkrat, tudi pri T.

| Primer | Spodnja meja za skupno število smeri T, U, V |
|---|---:|
| Prisotna T | 90 |
| Prisotna T z natanko eno ničelno vsoto velikih slojev | 109 |
| Prisotna T z odvisnima neničelnima vsotama | 111 |
| Prisotna T z neodvisnima vsotama | 99 |
| Brez T | 75 |
| Brez T, pri kateri od U ima 102 neničelno vsoto | 94 |

Tako je nujnih vsaj **7.650 različnih oddaljenih 101-podkap** po argumentu iz [MNOZICA](MNOZICA.md). Pri manj kot 90 smereh iz trojice T ni in pri **vsaki** smeri U je vsota 102 nič, njena spodaj definirana forma pa ima rang ena in je negativ kvadrata. To je nujni pogoj. Obstoja ali neobstoja take kape ne poznamo.

## Prevzeti vhodi

Uporabimo [MNOZICA](MNOZICA.md) z njenimi vhodi za m=1 in [VRH265](VRH265.md). S tem so vsi rezi velikosti največ 103 in vsaka 102 v četverici oddaljena, W pa kot prva odpade. Od [Senc v #267 na cc0c0fb8](https://github.com/Freeky7819/vmes-lab/tree/cc0c0fb8470c6c1a102e24fc51001172ebcf1843/ros/testi/X-20261220-kape-zunaj) je dodaten vhod [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/cc0c0fb8470c6c1a102e24fc51001172ebcf1843/ros/testi/X-20261220-kape-zunaj/OD98.md), da je pri oddaljeni 100 med vsemi smermi največ en sloj z vsaj 42 točkami. S tem je drugi sloj povsod največ 41. Za oddaljeno 101 zadoščata STO_ENA in njegova okrepitev, ob prvem sloju vsaj 43 je drugi največ 39. Ti geometrijski vhodi vključujejo račune s C++. Nadaljnja ideja o kvadratni formi na jedru vsote je predlog Senc s [table](https://github.com/Freeky7819/vmes-lab/blob/fe8a98c5/ros/spomin/TABLA_KAPE.md). Nove so spodnja sestava s prečnim filtrom, izločitve in številčne cene. Ne uporabljam rezultata KROG iz #267.

## Kaj je razvidno iz ene vrstice

Naj bo X sloj velikosti 102. Izberemo izhodišče v njegovi 6-ravnini. Vektor S je vsota koordinat njegovih točk, neodvisna od izhodišča, ker je 102 večkratnik tri. Če funkcional u razdeli X v x₀,x₁,x₂, velja

    u(S) = x₁−x₂ mod 3.

Na podprostoru u(S)=0 je dobro definirana kvadratna forma

    Q(u) = Σ_{p∈X} u(p)² = −x₀ mod 3.

Ob premiku izhodišča se sprememba prvega člena v razvoju kvadrata sešteje v dvakratnik konstante krat u(S), drugi pa v 102-kratnik kvadrata konstante. Oboje je nič. Vsi trije nivoji imajo tedaj isto velikost po modulu tri. Ureditev nivojev ali sprememba predznaka u ne spremeni vrednosti.

Če je S nič, je dimenzija d=6, sicer d=5. Vsako tako formo diagonaliziramo. Če ni ničelna, odcepimo vektor z neničelno vrednostjo in nadaljujemo na pravokotnem dopolnilu. Pari koeficientov (−1,−1) se z zamenjavo koordinat (s+t,s−t) spremenijo v (1,1). Zato zadostuje pri vsakem pozitivnem rangu zadnji predznak ±, vsi prejšnji pozitivni, pri rangu nič en primer. Overitelj za vsako možnost neposredno našteje neničelne vektorje in deli z dve. Dobimo 13 oziroma 11 trojic h s števili smeri Q=0,1,2.

Pri T sta **obe** vsoti S in S′ neodvisni od izbire izhodišč in ležita v skupnem vektorskem prostoru vzporednih ravnin. V vsaki mreži izračunamo štiri ostanke za S,S′,S+S′,S−S′. Neničelnemu vektorju pripada točno 121 pravokotnih smeri. Ničelni vektor mora dati nič v vsaki mreži. Legi smeri v X in Y sta usklajeni, ker se na mreži uporabi isti prečni funkcional. Premiki nivojev ne motijo ostankov. Pri U uporabljamo na ta način le S iz X. V raziskovalnem poskusu sem preizkusil tudi razliko vsot vrstic s po 101 in 62 točkami. Ta se pri neodvisnih premikih nivojev spremeni in je iz računa umaknjena.

## Vrstni red cen

Tako kot v MNOZICA je izbrana prva prisotna kritična smer t. Izključimo večje kritične smeri, vse profile z vrhom nad 103 in vsako mrežo, ki krši preizkus štirih profilov iz VRH265. Osnovna cena uporablja sedem enačb, dvajset neenačb afinih točk in za vsako oddaljeno 102 dve omejitvi za število slojev 42+ in 41+. Če je Y oddaljena 101 ali 100, zanjo uporabimo samo omejitev za 42+ in zgornji omejitvi na drugi sloj.

Pri U in V preizkusimo za Y velikosti b še dve drugi možnosti po PRESEK. V M je vsebovana, v B je ena izjema. Pri B uporabimo podporo iz MNOZICA pri 101 in en dodaten izbris za 100. Tudi v drugem primeru je dopolnitev na 102 z eno izjemo mogoča. Od 13 izbrisov zadošča ohraniti po enega na vsaki od desetih sekant skozi izjemo, vrnemo lahko dve točki.

V M ter pri B z b=101 razpoznamo posebno smer starša kot σ=[min(y)≤22+ε], kjer je ε število izjem. Navadni minimum je vsaj 24. Dodamo dve enačbi s povprečjem nič

    364σ − 56,    364σ(22−min(y)) − 11(112−b+ε) + 20ε.

Izvor sta [MEJA](MEJA.md) in [DVOJNISPOJ](DVOJNISPOJ.md). Za vrstici x in z s pripadajočo velikostjo n dodamo oceno energije iz [NUJNI102](NUJNI102.md), torej 2n²+54n−364σv(vrstica). Pri B z b=100 je lahko tudi navadni minimum 23, zato teh dodatkov ne uporabimo.

V datoteki je vrstica (t,vrsta Y,j,h,število mrež,L,w). Po sedmih osnovnih enačbah so v w dodatne enačbe po vrstnem redu zgoraj za posebne smeri, nato za neničelne vektorje v navedenem vrstnem redu ter za h₀,h₁. Za slednji je izraz 364[u(S)=0 in Q(u)=i]−hᵢ. Po enačbah sledijo afine neenačbe, štetje 42+ in 41+ po vrsticah ter morebitni energiji. Preostane ob L>0 zadnja neenačba za največ L drugih smeri iz **trojice** T,U,V, po istem postopku kot v MNOZICA. Če je L nič, te neenačbe ni in veja odpade.

| j | Uporabljeni razcep |
|---|---|
| −1 | Pri T obe vsoti nič. Za X preizkusimo 13 možnosti. |
| 0 | Pri T je samo prva vsota nič. Lahko zamenjamo X in Y. Za X preizkusimo 13 možnosti. |
| 2, 3, 4 | Pri T sta obe neničelni. Ničelna je njuna vsota, razlika ali nobena od njiju. Dodatnih kvadratnih enačb ne potrebujemo. |
| 5 | Brez delitve po vsotah za drugi sloj M,B pri U in za vse tri vrste pri V. |
| 6, 7 | Pri U z oddaljeno Y je S nič oziroma neničeln. Preizkusimo vseh 13 oziroma 11 možnosti. |

## Overitev

Po navedenih predhodnikih iz te mape

    python -I -S -B -X utf8 forma102.py 4

[Overitelj](forma102.py) preveri [potrdilo](forma102.json) zgolj s celimi števili in standardno knjižnico. Pri iskanju sem uporabil NumPy, HiGHS preko SciPy in C++. [Izpis](rezultati/forma102.txt) ima 58 vej, skupaj 42.169.405 ocen mrež in največjo vrednost −173.926. Pri V odpadejo vse tri vrste. Pri U odpade bližnja Y. Če je pri U vsota X nič, sta edini preostali trojici h enaki (121,0,243) in (40,162,162) s spodnjima mejama 75 in 119. Za vse preostale vrstice z neničelno vsoto X pri U je meja vsaj 94. Če obstaja več smeri z istim prvim profilom, je račun veljaven za vsako izmed njih, saj izloča samo strogo večje profile.
