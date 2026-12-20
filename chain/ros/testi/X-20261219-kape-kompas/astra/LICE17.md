# Sedemnajstica ob polni 45-kapi

**Če ima šestdimenzionalna 104-kapa brez dopolnitve v eni smeri sloj velikosti 45, imata oba sosednja sloja vse štirirazsežne reze velike največ 16. Drugi največji sloj v tej smeri ima največ 36 točk.** Prejšnja meja za drugi sloj je bila 39. Izločeni so še (45,39,20), (45,38,21) in (45,37,22). S tem ostane med kritičnimi primeri notranjega izračuna v [ZID](ZID.md) deset vej od enajstih, saj je le prvi od teh treh profilov tam kritičen.

## Kaj meri 17-rez

V F₃⁵ naj bo P polna 45-kapa in B naj vsebuje 17-kapo Y v štirirazsežni ravnini. B ne vsebuje tretje točke nobene sekante Y. Predpostavimo

    (P+B) ∩ (−C) = ∅,    |C| ≥ 20,    |B|+|C| ≥ 59.

Tedaj je B vsebovana v nekem v−P, zunaj P+B pa je največ 23 mest. Za ta sklep je C lahko poljubna množica. Zahteva najmanj 20 pri C je pomembna.

Za tri sloje 104-kape je C dovolj velika po [DOPOLNITEV](DOPOLNITEV.md), saj je ob 45 drugi sloj velik največ 39 pri odsotnosti dopolnitve. Enako smemo uporabiti po zamenjavi B in C. Naj bo S simetrična 22-kapa manjkajočih razlik P iz [LICE](LICE.md). Vseh 22 mest v+S je zunaj P+B. Tako je v C največ ena točka zunaj −v+S. To pomeni presek vsaj 103 z modelom (P,v−P,−v+S). Po desetih disjunktnih sekantah skozi zunanjo točko je celotna kapa v modelu. To je protislovje.

## Popolnost izračuna

[sedemnajst.py](sedemnajst.py) in [sedemnajst.json](sedemnajst.json) dopolnjujeta pregled osemnajstic iz LICE.md.

1. Za 17 v F₃⁴ da kritični kriterij iz [MEJA](MEJA.md) vsaj eno razdelitev (9,8,0), (9,7,1), (8,8,1), (8,7,2) ali (7,7,3). Največji sloj zdaj normiramo tudi pri velikosti 7. Preostala logika je enaka kot pri 18. Funkcija classes pregleda 19.532 postavitev in obdrži 143 predstavnikov. Vsaka odpravljena postavitev ima preverjeno afino preslikavo. Za dokaz potrebujemo pokritje.
2. Skupino 720 simetrij P do premika, vseh 4.077.216 linearnih injekcij do te skupine in drugi filter po simetrijah Y dobimo po isti metodi kot pri 18. Dvojnih orbit ne štejemo, pri izenačenjih ostane več pregledov. Preverimo 376.272.675 leg. Tokrat iz P ni izbrisov, zato v prvem filtru računamo le dejanski komplement H vsote P+Y. Z vsaj 20 mesti ostane 319 leg. Največja velikost H je 30.
3. Na začetku je L množica vseh točk, ki niso tretje na sekanti Y. Med razvejanjem sta L in H nadmnožici B in −C. Potrebujemo vsaj max(17,59−|H|) kandidatov v L. Element b stane izgubo H ∩ (P+b). Če po izgubi ne ostane 20 mest, b odpade. Med preostalimi razvejamo po največji izgubi. Ob vključitvi izbrišemo izgubljena mesta, ob izključitvi samo b. Izbran b v nadaljevanju stane nič. Vodimo tudi kandidate z ničelno izgubo. Prihodnja izbira lahko njihovo brezplačnost samo ohrani.
4. Ko ni več pozitivne izgube, je ob zadostnem številu kandidatov vsa množica L v nekem v−P. To overitelj preveri z vsemi kandidati za v iz ene točke Y. V vsakem takem listu preverimo velikost H z izračunom skupnega maksimuma po vseh listih in primerjavo s certifikatom. Pot, ki sledi dejanski množici B, nima nikoli izgubljenega kandidata iz B. Ker v končnem listu vsak b iz B stane nič, je H tam natanko komplement P+B. Skupaj je 134.442 vozlišč in 235 takih listov. Največja velikost H na teh listih je 23.

## Od 39 do 36

V nadaljevanju funkcija narrow v [odboji.py](odboji.py) uporabi [tri cene](meja36.json). Matrike in cene so iz [prag43.py](prag43.py), način extra iz prvega koraka DOPOLNITEV.md, s še enim filtrom. V drugi vrstici so vse vrednosti do 16. Za tretjo zadošča staro pravilo do 17. Vsak pravkar izključeni profil se odstrani iz vseh treh prečnih smeri pri naslednjem profilu.

| Profil | Matrik | Največja leva stran |
|---|---:|---:|
| (45,39,20) | 3.417 | −15.334 |
| (45,38,21) | 3.848 | −4.938 |
| (45,37,22) | 4.447 | −34.930 |

Vse neenačbe so stroge. [Skupni izpis](rezultati/odboji.txt) vključuje prejšnji geometrijski korak. Pri (45,36,23) v iskanju nisem uspel sestaviti cene. Ne sklepam, da ta profil obstaja.
