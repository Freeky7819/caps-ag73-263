# Vsaj 38 različnih smeri z oddaljeno 102

**Posledica ob geometrijskih vhodih.** Če v F₃⁷ obstaja 265-kapa, ima vsaj 38 smeri iz spodnjega seznama K. V **vsaki** prisotni smeri iz K so vsi sloji velikosti 102 oddaljeni. Ko zanje uporabimo le nekoliko šibkejši vhod iz istega vira, še vedno dobimo vsaj 37 smeri. Nobena različica ne omejuje največje nekritične smeri na 102.

    T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64).

Štejemo projektivne smeri normal. Oddaljena kapa v F₃⁶ ima z vsako 112-kapo v tem prostoru največ 83 skupnih točk. Če v vsaki od 38 smeri izberemo en tak sloj in mu na 102 načina odstranimo po eno točko, dobimo **vsaj 3.876 med seboj različnih oddaljenih 101-podkap**. Hiperravnini iz različnih smeri se sekata v 5-ravnini, ki nosi največ 45 točk kape. Oddaljenost v isti hiperravnini se ohrani pri odvzemu.

## Od prve smeri k vsem

Uporabljam [ISTA](ISTA.md) z njenimi vhodi. Ta je že izključila vse kritične profile z največjim slojem nad 102 in obravnavala T brez izključitve U,V,W. Vseh šest novih vej za U,V,W pustimo izpostavljenih vsem štirim profilom iz K, tudi tistim, ki so leksikografsko večji. V prvi vrstici izključimo vsebovano 102 in 102 z eno izjemo. Druga in tretja sta poljubni. Ponavljamo ceni core+ in near s filtrom echo iz ISTA. Največja vrednost pri 18.097.749 dvigih po filtru je −1.118.987. To dokazuje trditev o vsaki 102 v K. Za ta del ne potrebujemo še nobenega razdelka DVE41.

## Koliko jih je

V nadaljevanju iz [Senc, #267 na cc0c0fb8](https://github.com/Freeky7819/vmes-lab/blob/cc0c0fb8470c6c1a102e24fc51001172ebcf1843/ros/testi/X-20261220-kape-zunaj/DVE41.md) uporabimo DVE41 §1–3 oziroma še §4. Pri oddaljeni 102 je v smeri (r,s,u) vedno r≤42 in s≤40, skupaj v vseh smereh največ en sloj z vsaj 42 točkami ter največ m slojev z vsaj 41 točkami. Prvi vhod daje m=3, močnejši m=1. Ta del #267 vsebuje tudi računalniško geometrijo s C++.

Izberimo leksikografsko največjo prisotno smer t iz K. Obstaja po ISTA in PRAG101. Večje smeri iz K tako izločimo v prečnih profilih. V 364 mrežah okrog t nastopa vsaka druga smer natanko enkrat med tremi prečnimi smermi. Naj bo k število teh treh, ki pripadajo K. Ob domnevi o največ L **drugih** smereh iz K ima torej

    L − 364 k

nenegativno povprečje. Štejemo smer T samo enkrat, čeprav nosi dve oddaljeni 102. W se izkaže za nemogočo kot prva že brez te neenačbe. Še vedno jo štejemo med drugimi.

Cena ima sedem osnovnih enačb iz [MEJA](MEJA.md) in 20 neenačb iz [ZID](ZID.md). Za vsako 102 v t po vrsti dodamo

    1 − 364 [r≥42],     m − 364 [r≥41].

Sledi morebitna analogna neenačba za Y v veji D in na koncu člen z L. Vsi koeficienti razen prvih sedmih morajo biti nenegativni. Na prečnih premicah uporabimo rule102 iz [ODBOJ](ODBOJ.md). Za T velja pogoj oddaljenosti na X in Y. Za U ima Y velikost 101. Preverimo naslednje tri možnosti.

* M dopušča podporo vsebovane v 112 po fits6, brez dodatnih enačb.
* B dopušča vse profile z eno izjemo iz [DVOJNISPOJ](DVOJNISPOJ.md), dobljene z enim izbrisom iz 102 z izjemo.
* D dopušča s≤41 in v vseh smereh skupaj kvečjemu en sloj z vsaj 42 točkami po STO_ENA.

Pri V in W zadoščata M in S. V S je s≤41. Če bi bil s≥42 v eni smeri, bi bila Y po OD98 §1 vsebovana, torej v M. Vse te podpore so nadmnožice potrebnih.

## Potrdilo

Po preveritvi vhodov iz te mape zaženemo

    python -I -S -B -X utf8 mnozica.py 3

[Overitelj](mnozica.py) preveri [potrdilo](mnozica.json) z neomejeno velikimi celimi števili. Prvi sklop ima obliko iz ISTA. Drugi in tretji imata vrstice (t,veja,L,število mrež,uteži). Če je največja cena h<0 in je koeficient zadnjega člena p>0, lahko L povečamo še za ⌊(−h−1)/p⌋. Sklep je L+2 plus ta popravek, ker moramo šteti tudi začetno smer. [Vseh 16.775.461 mrež v vsaki različici](rezultati/mnozica.txt) da naslednje spodnje meje.

| Prva smer in vrsta Y | m=3 | m=1 |
|---|---:|---:|
| T | 37 | 39 |
| U, M | 39 | 41 |
| U, D | 37 | 38 |
| U, B | 44 | 45 |
| V, M | 50 | 58 |
| V, S | 42 | 48 |
| W, M ali S | odpade | odpade |

Novost sta odprava predpostavke o prvenstvu pri vseh štirih profilih in kvantitativna uporaba njihovega skupnega števila. Iskanje je uporabilo NumPy, HiGHS preko SciPy in C++ za pripravo mrež. Ta orodja v overitelju niso potrebna. Trditev še ne izključuje 265-kape.
