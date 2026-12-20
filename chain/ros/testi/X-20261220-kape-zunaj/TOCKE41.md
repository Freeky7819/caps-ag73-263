# Štiri izjeme pri (41,41,20) brez iskanja relativnih leg

Ta raziskovalni dodatek nadomesti **§3 v [DVE41](DVE41.md)**. Po §§1 in 2 v 102-kapi s tem profilom in vsemi prečnimi sloji do 40 ostanejo štirje pari histogramov prvih dveh slojev X,Y. Odklon d je nič. Klasifikacija 41-kap in pokritje iz [modeli.py](modeli.py) ostaneta vhoda. Za te štiri pare zadošča celoštevilsko potrdilo brez prevajalnika in brez optimizatorja.

## Pogled iz vsake točke prvega sloja

Sloje imenujmo X,Y,Z. Vse velikosti so 2 po modulu 3. Z izbiro izhodišč vzdolž premice skozi težišči X in Y centriramo vse tri sloje, saj je d=0. Nato v vseh treh vrsticah uporabimo isto linearno spremembo koordinat, tako da je X znani centrirani model. Pri vsakem od indeksov 2, 13 in 15 ostane po en model. Afina preslikava med centriranima 41-kapama je linearna, ker prenaša težišče v težišče.

Po vseh 121 projektivnih normalah u v petih razsežnostih je prva vrstica x znana **z vrstnim redom nivojev vred**. Drugi vrstici y,z se smeta pri vsaki normali izbrati na novo. Zahtevamo le

* pravilni vsoti 41 in 20 ter pri obeh vrsticah enakost zadnjih dveh členov po modulu 3,
* urejeno trojico y iz podpore predpisanega histograma po razvrstitvi,
* xᵢ+yⱼ+zₖ ≤ 40 za vsak i+j+k=0 v F₃.

Za točko p v koordinatah izbranega sloja označimo g=u·p. Za vsak p∈X uporabimo

    J(p) = 121 Σᵢ yᵢ z₋g₋ᵢ − 40·41·20.

Vsota po u je nič. Če bi obstajal par t∈Y in s∈Z s p+t+s=0, bi imeli premico. Tako vsak par prispeva pri natanko 40 normalah. S tem dobimo **41 ločenih enačb** z ločenimi utežmi za vsako točko.

Za poljubno točko p in vrstico r=y ali z velikosti n uporabimo še

    Hᵣ(p) = 121 r_g − 40n.

Povprečje je 81, če je p v ustreznem sloju, sicer je nič. Torej sta obe družini nenegativni v povprečju.

## Kaj preverja potrdilo

V [podatkih](rezultati/tocke41.json) so za vsak par indeksov redke vrstice, na koncu vsake vrstice je celoštevilska utež. Pri oznaki p sledijo številka sloja 0,1,2, točka v zapisu z osnovo tri in oznaka funkcije. Oznaka 4 pomeni J pri sloju 0, oznaka 0 pomeni H pri slojih 1 in 2. Overitelj zahteva nenegativne uteži za H in pripadnost p prvemu sloju pri J.

Oznaka m pomeni odklona dveh momentov v in h za z iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md). Pri oznaki hist za trojico c je vrednost 121·[sort(y)=c]−f(c), kjer je f predpisana frekvenca histograma Y. Vse tri vrste odklonov imajo vsoto nič.

Pri paru (2,2) dodamo še oznako sym za dve urejeni trojici c,e. Prispevek je

    [sort(x)=c in sort(y)=e] − [sort(x)=e in sort(y)=c].

Izračun opravimo dvakrat, enkrat iz vsakega velikega sloja. Ker imata isti model, velja **ista zgornja meja** za oba izračuna. Linearna sprememba koordinat le permutira normale do predznaka. Urejene velikosti zato pri enakovrednih normalah ostanejo iste in prispevka sym se ob zamenjavi izničita. Vsota obeh cen mora biti nenegativna. Pri drugih treh parih zadošča en sam izračun brez sym.

[Overitelj](tocke41.py) za vsako normalo vzame največjo dovoljeno ceno in nato sešteje vseh 121 maksimumov. Tako lahko računsko dopustimo celo različne lege za vsako normalo posebej. Že ta zgornja meja je strogo negativna.

| X | Y | Mreže | Vsota maksimumov |
|---:|---:|---:|---:|
| 2 | 2 | 37.111 | −103.284.199.909 |
| 15 | 2 | 36.976 | −3.977.126.185.571 |
| 15 | 13 | 28.966 | −2.622.259.109.690 |
| 13 | 2 | 37.750 | −6.689.809.659.819 |

## Ponovitev

    python -I -S -B -X utf8 tocke41.py

Ukaz vključuje preverbo par41.py in ponovno sestavo banke 41-kap. Na koncu pričakujemo 140803 OK. Ta zamenjava velja za štiri izjeme pri vzporednem paru. Drugi klic programa lega41.cpp za izjemni 42-kapi pri nižjem pragu v [OD98](OD98.md) ima drug namen.
