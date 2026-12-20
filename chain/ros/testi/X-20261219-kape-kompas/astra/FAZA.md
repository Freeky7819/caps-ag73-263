# Bližina iz odboja kape same vase

**Najnovejši lokalni izid.** [SEKANTE](SEKANTE.md) pri oddaljenih 103- in 104-kapah zniža zgornjo mejo na 34 ob uporabi klasifikacije 41-kap.

**Poznejša izboljšava pri 103 in 104.** [POVEZAVE](POVEZAVE.md) zniža največje možno število sekant pri oddaljenih kapah s 44 na 43. Pri 103 je zato spodnja meja fazne vsote pri oddaljenih zdaj 4.131. Spodaj je ohranjen krajši dokaz šibkejšega rezultata.

Za kapo X velikosti n = 102 ali 103 v F₃⁶ imenujmo X bližnjo, če obstaja 112-kapa, s katero ima vsaj 84 skupnih točk. To je ista definicija kot v [P103](P103.md). Tukaj jo lahko preverimo brez naštevanja afinih slik 112-kape.

**Izrek.** X je bližnja natanko tedaj, ko obstaja točka p, skozi katero poteka vsaj 45 sekant X. Enakovredno je dovolj najti p s

    |X ∩ (−p−X)| ≥ 90.

Če tako središče obstaja, je enolično. Pri 103 je v njem vsaj 46 sekant. Vse oddaljene 102- in 103-kape imajo v vsaki točki največ 44 sekant. Pri 104 in več isti test loči vsebovanost v 112-kapi od odsotnosti dopolnitve.

## Vhodi

* [Barát, Edel, Hill in Storme, JCMCC 49 (2004), 9–31](https://combinatorialpress.com/jcmcc-articles/volume-049/on-complete-caps-in-the-projective-geometries-over-mathbbf_3-ii-new-improvements/) dokazujejo, da je vsaka 49-kapa v PG(5,3) vsebovana v 56-kapi. Prevzemam njihov objavljeni računski izrek. Iskanja iz [članka](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf) nisem ponovil. Ta vhod je potreben za tukajšnji prehod iz projektivnih smeri in ga v [dokazu meje 270](ZID.md) ni.
* Iz [PRESEK](PRESEK.md) uporabim, da ima bližnja kapa največ eno zunanjo točko. Pri vsaj 104 točkah je v celoti vsebovana v 112-kapi. Po enoličnosti 112-kape in modelu iz [PARI](PARI.md) ima vsaka 112-kapa 56 nasprotnih parov okoli svojega središča. Tako ima bližnja X vsaj n−1−56 parov. To že dokaže eno smer.

## Druga smer s projektivnim jedrom

Prestavimo p v nič. Če je skozi p vsaj ena sekanta, p ni v X. Naj bo r število nasprotnih parov v X. Njihovih r projektivnih smeri tvori kapo D. Projektivna kolinearnost treh smeri bi dala linearno relacijo s koeficienti ±1. Oba predznaka sta na voljo, tako da bi dobili tri različne točke X z vsoto nič.

Preostalih m=n−2r vektorjev U je enojnih. Nobena enojna smer ne more biti na premici skozi dve smeri D. Globalni predznak relacije vedno lahko prilagodimo njenemu dejanskemu predstavniku. Za dva enojna vektorja x,y je v D izključena smer x+y. Ostane nevarnost x−y. Povežimo x in y, kadar je smer x−y v D.

1. Graf je brez trikotnikov. Tri ciklične razlike dajo vsoto nič. Razlike ležijo v treh različnih smereh, ker x,y,z niso afino kolinearne.
2. Če imata x in y skupnega soseda z, je x−y razlika dveh predstavnikov D, namreč x−z in y−z. Zato niti enojna smer ne more biti smer x−y. To je dodatna informacija drugega koraka. V soseščini vsakega oglišča ni projektivne kolinearne trojice, saj bi v taki trojici po izbiri predznaka veljalo a+b=c in bi bila c−a enojna smer b.
3. Na nobeni projektivni premici niso štiri enojne smeri. Ob prisotnosti x in y bi morala tretja v smeri x+y imeti ravno predstavnika x+y. Sedaj x in x+y prepovesta x−y, y in x+y pa prepovesta y−x. Zato se dve kolinearni trojici sekata v največ enem oglišču. Iz neodvisne peterice lahko izberemo štirico brez take trojice. Na petih točkah sta največ dve trojici, ki se tedaj sekata. Odstranimo skupno točko. Enako iz neodvisne četverice dobimo ustrezno trojico.

**Pri m ≥ 12 lahko dodamo štiri smeri.** Omejimo se na 12 enojnih točk. Če ima kakšno oglišče štiri sosede, je trditev že dokazana po 2. Sicer je največja stopnja tri in pokažemo, da obstaja neodvisna peterica.

V grafu brez trikotnika na šestih točkah so tri neodvisne. Če ima vrh tri sosede, jih vzamemo. Sicer vzamemo vrh in dva nepovezana izmed vsaj treh nesosedov. Na devetih točkah dobimo štiri neodvisne. Če so vse stopnje tri, je vsota stopenj liha, kar je nemogoče. Pri večji stopnji vzamemo sosede, pri manjši sam vrh in tri izmed vsaj šestih nesosedov.

Če ima v našem grafu kakšno oglišče stopnjo do dve, uporabimo devet nesosedov in smo končali. Sicer je graf kubičen. Po odstranitvi vrha in njegovih treh sosedov ostane osem vrhov in devet povezav. Tu iščemo štiri neodvisne vrhove. Če jih ni, je minimalna stopnja vsaj dve po rezultatu za šest. Izberemo vrh stopnje dve, njegovih pet nesosedov mora tvoriti petcikel. Res ima graf na teh petih brez trikotnika in brez neodvisne trojice vsako stopnjo natanko dve. Od devetih povezav ostaneta le dve za povezavo obeh sosedov izbranega vrha s petciklom. Oba soseda sta nepovezana. Na ciklu jima lahko dodamo še dve nepovezani izmed vsaj treh nedotaknjenih točk, protislovje.

Tako pri r=45 dodamo štiri enojne smeri. Pri r=46 jih je na voljo vsaj deset, kar zagotovi neodvisno četverico in torej tri dodane smeri. Pri r=47 zadošča nepovezan par, pri r=48 ena smer. Pri r ≥ 49 že imamo dovolj. V vseh primerih projektivno 49-kapo razširimo do 56 po navedenem izreku. Njen dvig z obema predznakoma je afina 112-kapa. Tri točke z vsoto nič bi dale projektivno premico ali par nasprotnih točk in nič, ki ni v dvigu. Presek z X je vsaj 2r+max(0,49−r) ≥ 94. To zadostuje celo za krajšo [lemo pri 94](BLIZU.md).

## Čas in enoličnost

Za p ≠ q odboja Rₚ(x)=−p−x in Rq(x)=−q−x dasta Rq Rₚ(x)=x+p−q. Zunaj premice pq izmenična odboja tvorita šestcikle iz parov vzporednih premic. Na vsaki od teh dveh premic sta največ dve točki X. V ciklu s k ≤ 4 izbranimi oglišči je največ 3k/4 izbranih povezav, ker je pri k>0 vsaj ena vrzel in jih je torej največ k−1. Na sami premici pq je pri največ dveh točkah največ ena sekanta, fiksnih točk ne štejemo. Skupaj je vsota števil sekant skozi p in q največ 3n/4 < 90 tudi pri n=112. To dokaže enoličnost. Trditev, da sosednji oglišči ne moreta biti obe v X, velja za odboj s središčem v X in različni oglišči. Pri zunanjih središčih nas zanimajo prav taka sosedstva.

## Merljiva fazna vrzel

Naj bᵤ in cᵤ štejeta točke X na nivojih 1 in 2 po prestavitvi p v nič. Uporabimo po enega od ±u. Iz ortogonalnosti karakterjev, uporabljene za razliko indikatorja in njegovega odboja, dobimo

    E(p) = ∑ᵤ (bᵤ−cᵤ)² = 243 (n − |X ∩ Rₚ(X)|).

Na neničelnem karakterju je kvadrat absolutne vrednosti razlike 3(bᵤ−cᵤ)². Vsako smer štejemo dvakrat, prostorska kvadratna norma razlike pa je dvakratnik oklepaja na desni. Zato je koeficient 729/3.

| n | min E(p) pri bližnjih največ | min E(p) pri oddaljenih najmanj |
|---:|---:|---:|
| 102 | 2.916 | 3.402 |
| 103 | 2.673 | 3.645 |

P103 je torej enakovreden temu, da ima vsaka 103-kapa vsaj eno točko s 46 sekantami. P102 ustreza 45 sekantam pri 102. Obe ostajata odprti. Po [P103.md](P103.md) bi imela pri 269 vsaj ena 104-izjema ali vsaj 52 smeri s 103-izjemo **v vseh središčih največ 44 sekant**.

[ogledalo.py](ogledalo.py) iz [certifikata](ogledalo.json) in razredi.txt preveri majhne grafe ter izračuna vrzel in razporeditev za 871 razredov. Na enem predstavniku vsake vrednosti iz tabele štetja preveri tudi fazno vsoto neposredno v dveh središčih. [Izpis](rezultati/ogledalo.txt). Za konkretno kapo je dodatno na voljo `python -I -S -B -X utf8 ogledalo.py POT`, po ena šestmestna trojiška točka na vrstico. Test po parih zahteva le kvadratično mnogo seštevanj.
