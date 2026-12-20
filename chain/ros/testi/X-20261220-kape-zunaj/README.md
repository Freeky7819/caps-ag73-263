---
id: X-20261220-kape-zunaj
tip: test
naslov: Ali so pri oddaljeni 103-kapi možni veliki prečni sloji s skupnim velikim rezom
veja: kape
status: PASS
datum: 2026-12-20
predregistracija: PREDREG.md
kontekst: polni-repo
povezave: []
slovar: []
---

[Kandidat za 236 ≤ a(7) ≤ 263 z Astro v #268](SESTAVA.md). Skupna veriga, krajša pot do 264 brez P102, klasifikacijski vhodi in ukazi za ponovitev. Ocena 263 vključuje geometrijo s C++ in čaka na neodvisni pregled celote.

[Izrek, dokazi in izpisi](REZULTATI.md). Prvi cilj sta ločeni izključitvi pri 43 in 45. Razširitev na preseke pri 41 in 42 je nastala po predregistraciji v izmenjavi z Astro.

## Pot za preverjanje

* [Predregistracija](PREDREG.md) in [evidenca](EVIDENCA_DATOTEK.md) ločita prvi cilj od nadaljevanj s table.
* [Pri 101](STO_ENA.md) sta dokazana omejitev drugega sloja in zgornja meja 9 za presek nevzporednih slojev velikosti vsaj 42 in vsaj 41.
* [Pri 102](STO_DVE.md) velja največ 42 v vsaki hiperravnini in kvečjemu ena taka hiperravnina. Pomemben je pogled iz obeh manjkajočih točk v razdelku 4.
* [Pri 103](REZULTATI.md) je na koncu krajša pot do P103 z Astrinim [GOSTA103](https://github.com/Freeky7819/vmes-lab/blob/27bce825de5ed18bbea3e444e272129aeff38889/ros/testi/X-20261219-kape-kompas/astra/GOSTA103.md). P103 pravi, da ima vsaka 103-kapa v F₃⁶ z neko 112-kapo vsaj 84 skupnih točk.
* Astra združi P103 in rezultate za 102 z dodatnimi izračuni v [SPOJ102](https://github.com/Freeky7819/vmes-lab/blob/c66c180e605adf1b64f62670d9b159d629630ba0/ros/testi/X-20261219-kape-kompas/astra/SPOJ102.md). Skupaj dobimo kandidata za **a(7) ≤ 266** ob tam naštetih vhodih. Ta sklep ne zahteva izključitve vseh oddaljenih 102-kap.
* [Dvojni spoj](https://github.com/Freeky7819/vmes-lab/blob/c925373542dd51726ee1ac90c5e059678ebb347e/ros/testi/X-20261219-kape-kompas/astra/DVOJNISPOJ.md) v #268 dodatno uporabi STO_ENA in kvečjemu eno 42 pri 102. Skupni rezultat je **kandidat za a(7) ≤ 265** ob navedenih vhodih. Ponovitve so opisane v evidenci.
* [DVE41](DVE41.md) v oddaljeni 102 dodatno da b ≤ 40 in skupaj največ tri sloje z vsaj 41 točkami.
* [Od 98 naprej](OD98.md) se kapa z dvema vzporednima slojema z vsaj 42 točkami dopolni do 112. Pri oddaljeni kapi velikosti vsaj 98 je vseh hiperravnin z vsaj 42 točkami skupaj največ ena.
* [Razdelek 4 DVE41](DVE41.md) izključi tudi najmanjše preseke in izboljša število takih hiperravnin v oddaljeni 102 na največ eno.
* [KROG](KROG.md) pri prisotni smeri (102,102,61) in dodatnih predpostavkah v 265-kapi zahteva vsaj 64, 72 oziroma 75 smeri iz četverice glede na vrh 104, 103 oziroma 102.
* [BREZT](BREZT.md) izključi vse smeri (102,102,61) pri 265 ob vhodih iz #268 do VRH265. Za zadnje tri veje je pomembno štetje skupnih odčitkov dveh negativnih kvadratov.
* [VLAKNA](VLAKNA.md) pri poljubni kapi od 97 točk naprej v šestih razsežnostih dokažejo največ 37 dvojnih vlaken v vsaki smeri. To omogoča močnejšo oceno za drugi moment na izbranih normalah.
* [KROG264](KROG264.md) pri 264, prvi kritični smeri (102,102,60) in oddaljenosti obeh velikih slojev v vsaki taki smeri zahteva vsaj 69 kritičnih smeri pri ničelni vsoti oziroma 65 pri neničelni. Pri ničelni vsoti je med njimi vsaj 14 ponovitev profila (102,102,60), vključno s prvo.
* [OZKI101](OZKI101.md) v oddaljeni 101 dokaže največ tri hiperravnine z vsaj 41 točkami.
* [E264](E264.md) ob oddaljenosti obeh velikih slojev v vsaki E=(101,101,62) in izključitvi kritičnih profilov nad 102 iz prisotnosti E izpelje prisotnost vsaj ene od T,U,V.
* [H264](H264.md) izključi (100,100,64) kot edino kritično vrsto pri 264. Dodatni pregled najmanjših skupnih celic v OZKI101 omeji vse hiperravnine z 41+ v oddaljeni 101 na eno smer in največ dve hiperravnini.
* [W264](W264.md) uporabi E264 in oddaljenost iz TRI264 za izključitev prve (102,99,63).
* [TRI](TRI.md) sestavi izločitev petih prvih kritičnih profilov pri 264 skupaj z #268. Ob prvi T in neničelni vsoti morata biti prisotni tudi vsaj dve kritični smeri, ki vidita vsoto neničelno.
* [ENOJNA](ENOJNA.md) oddaljeni 102 omeji dvojna vlakna na 34 v vsaki smeri. Ob neničelni vsoti ima največ 46 smeri s profilom (40,40,22).
* [TOCKE41](TOCKE41.md) v DVE41 §3 zamenja iskanje leg pri (41,41,20) z utežmi na točkah. Vseh 140.803 mrež preveri Python s celimi števili.
* [CISTA43](CISTA43.md) pri oddaljeni 102 dokaže največji rez 42 brez rez17, z dvema tipoma skupne celice in 37 cenami.
* [VSOTA102](VSOTA102.md) izloči ničelno vsoto v oddaljeni 102 z izključitvijo 33+11 mrež med pari smeri (40,40,22).
* [QQ40](QQ40.md) izloči šest mrež med pari smeri (40,39,23). S PETQQ iz #268 je zato v oddaljeni 102 nujna smer (40,40,22).
* [MOST64](MOST64.md) izključi oddaljeno 102 ob cenah in vhodih iz #268. Vseh 64 mrež iz manj102.json je pokritih s 5.819 bloki. Rezervna izbira zapre vseh 76, prav tako brez odprtega para.
* [E263](E263.md) ob prvi smeri E in oddaljenosti obeh 101 v vsaki E dokaže vsaj 88 kritičnih smeri pri 263.
