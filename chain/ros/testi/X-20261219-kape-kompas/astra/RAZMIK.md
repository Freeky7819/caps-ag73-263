# Pogoj za 267 in velikost preseka s Hillovo kapo

Ta del potrebuje PARI.md, BLIZU.md, PRESEK.md in dodatna pregleda v dalje.py z modulom dva.py ter razmik.py. Za štetje smeri uporabimo še dopolnitev od 106 in pri 272 izključitev prvih 198 profilov iz MEJA.md. Za samo redukcijo pri 268 poleg lokalnih geometrijskih pregledov zadostujeta maksimalnost in enoličnost 112-kape v šestih razsežnostih.

## Ciljna implikacija

**P99.** Vsaka 99-kapa v F₃⁶ se s kakšno 112-kapo seka v vsaj 84 točkah.

Iz P99 bi sledilo a(7) ≤ 267. P99 tukaj ostaja odprto vprašanje. Protiprimer P99 mora imeti z vsako 112-kapo največ 83 skupnih točk. Krajši dokaz te implikacije v nadaljevanju sploh ne uporabi H3. Ne predpostavljamo, da bi se vse 99-kape dopolnile do 112. To bi bilo napačno, saj lahko iz ene od kap v BLIZU.md pri 103 obdržimo zunanjo točko in 98 notranjih. Morebitna druga dopolnitev bi imela s prvo vsaj 98 skupnih točk.

### Skupni strošek treh izbrisov

Uporabljamo zapis iz PARI.md. Polni kapi sta X,Y. Iz njiju izbrišemo a in b točk, a ≥ b, skupaj e. Označimo z m(z) število upodobitev pred brisanjem. Luknja je vsota brez preostale upodobitve, tudi kadar je bila prazna že na začetku.

**Trije različni premiki iste Hillove kape imajo največ pet skupnih točk.** To dejstvo uporablja že [R, hill/SEVEN_HOLES.md]. Po premiku in spremembi koordinat zadošča za standardno M preizkusiti M, M+x, M+y za vseh 264.628 neurejenih parov različnih neničelnih x,y. Preverba triple vrne 85.372 presekov velikosti nič, 18.480 velikosti ena, 138.600 velikosti štiri in 22.176 velikosti pet.

Za vsako izgubljeno vsoto izberimo po en izbris na vsakem njenem robu. Vsi so različni, saj tvorijo robovi pri eni vsoti prirejanje. Obdržimo lahko tudi samo m izmed njih, m ≤ m(z). Če je na prvi strani r izbranih izbrisov, je cena pri utežeh p,q ≥ 0 vsaj

    g(m) = min_r (p·binom(r,3) + q·binom(m−r,3)),
    max(0,m−b) ≤ r ≤ min(m,a).

Vsota cen čez vse luknje je največ

    B = 5·(p·binom(a,3) + q·binom(b,3)).

Vsaka trojica izbrisov na isti strani je lahko izbrana za največ pet vsot po zgornjem presečnem dejstvu. Uteži so pripomoček pri dokazu. Za vsako razdelitev a,b zadošča najmočnejša veljavna neenakost.

### Od 11 do 21 izbrisov

Poceni vsote imajo m(z) ≤ 11. V dalje.py pokrijemo iste pare kot v PARI.md. Za vsako lego poskusimo prirejanje po nasprotnih vsotah, nato po potrebi razvejanje po izbrisih. Pri cilju t in proračunu e mora biti za uporabo samega prirejanja t > e+1, saj ničle ne pokriva. Preizkusimo tri vprašanja.

* Ali lahko izgine vsaj 16 poceni vsot s 14 izbrisi?
* Ali lahko izgine dovolj poceni vsot s 16 izbrisi, da bi pri 15 ali 16 izbrisih dosegli skupno 12+e lukenj? Tu se cilj izračuna posebej za vsako lego.
* Ali lahko izgine vsaj 23 poceni vsot z 21 izbrisi?

Za prvo in tretje vprašanje združimo negativen odgovor s količnikom ⌊B/g(12)⌋ za dražje vsote. Preverimo p od 1 do 100, q=100−p, preskočimo ničelni imenovalec. Najprej izberemo najmanjši količnik, nato najslabšo razdelitev izbrisov. Manj izbrisov kot v preizkusu ne more sprostiti več poceni vsot.

| e | Največ poceni | Zgornja ocena dražjih | Največ vseh | Največ v kapi |
|---:|---:|---:|---:|---:|
| 11 | 15 | 0 | 15 | 228 |
| 12 | 15 | 5 | 20 | 232 |
| 13 | 15 | 6 | 21 | 232 |
| 14 | 15 | 9 | 24 | 234 |
| 15 | skupni test | | 26 | 235 |
| 16 | skupni test | | 27 | 235 |
| 17 | 22 | 18 | 40 | 247 |
| 18 | 22 | 23 | 45 | 251 |
| 19 | 22 | 28 | 50 | 255 |
| 20 | 22 | 34 | 56 | 260 |
| 21 | 22 | 40 | 62 | 265 |

Pri srednjem vprašanju strosek.py za cilj T=12+e upošteva števila vseh vsot z m(z) ≤ 6, 8, 9. Če bi bile vse drage, bi potrebovali T·g(12). Za poceni lahko to ceno zmanjšamo. Pri večkratnosti do šest dovolimo ceno nič, pri sedem ali osem ceno g(7), pri devet g(9), ostalim poceni g(10). V vsakem razredu imamo največ toliko izbir, kolikor je takih vsot. Za spodnjo mejo števila potrebnih poceni vsot jemljemo največje popuste najprej, dokler ne pridemo do B. Če niti vse ne zadoščajo, za to možnost ni rešitve. Za vsak a,b vzamemo največjo tako spodnjo mejo po utežeh, nato najmanjšo po razdelitvah in e. Vrednost 30 je oznaka nemogočega primera, v vsakem primeru cilj varno zmanjšamo na največ 18.

Za hitrejši prvi test pri u vsotah z m(z) ≤ 8 lahko vsem u dovolimo ceno nič in vsem drugim poceni ceno g(9). Števce odrežemo pri 28, v posameznem primeru pri T, saj več lukenj ne potrebujemo. Negativen odgovor tudi na ta olajšani test pri proračunu 16 zadošča za obe velikosti.

### Dve posebnosti pregleda

V legi z enakima kapama ima 112 vsot po eno predstavitev, vse preostale vsaj 20. Enojne so vsote x+x za x iz kape, saj bi vsak drug par z vsoto 2x=−x skupaj z x določal premico. Robovi teh 112 vsot so disjunktni. Do 16 izbrisov zato manjka največ toliko vsot, kot je izbrisov. Tudi pri 21 ali 22 izbrisih število poceni lukenj ne more preseči števila izbrisov. Za ta primer se tako izognemo prešibki splošni oceni pri 15 in 16.

Pri dveh skupinah na skupni kvadriki je hitrejša funkcija special. Med poceni vsotami imenujmo kratke tiste do vključno šest predstavitev, druge dolge. Pri proračunih 14, 16, 21, 22 s funkcijo possible najprej preverimo, da izgine največ h dolgih, kjer je h zaporedoma 2, 2, 6, 7. Vsaka kratka ima med svojimi robovi vsaj enega, katerega obe krajišči nastopata le enkrat v celotni družini kratkih. To preverimo neposredno. Če je cilj t, za najmanj t−h kratkih potrebujemo toliko različnih izbrisov na takih zasebnih krajiščih. Vse robove, ki se dotikajo zasebnih krajišč, nato zanemarimo. Na preostalih robovih še vedno potrebujemo pokritje za vsaj t−h kratkih, tokrat s proračunom e−(t−h). Ta test izključi vse preostale veje obeh skupin.

### Dve mejni razdelitvi pri 22

Pri (a,b)=(11,11) ali (12,10) manjka največ 63 vsot. Cilj je izključiti 64. Izberimo morebitnih 64 lukenj. Za vsako drago v njih izberemo 12 izbrisov. Pri (12,10) vzamemo uteži (40,60) in dobimo B=80.000, g(12)=2.000, torej največ 40 dragih.

Pri (11,11) z utežema (50,50) dobimo B=82.500 in sprva največ 41 dragih. Delimo z 50. Če bi jih bilo 41, bi po 40 trojk na luknjo ostalo samo 10 prostih mest od 1.650. Zato je razdelitev izbranih krajišč povsod (6,6), razen največ dvakrat (5,7) ali (7,5), ki staneta po pet več.

Na obeh straneh skupaj je 110 parov izbrisanih krajišč z iste strani. Vsak par pripada devetim trojkam, zato ima za pojavitve v izbranih trojkah zgornjo mejo 9·5=45. Par, ki ni v nobeni izjemni izbiri, porablja po štiri pojavitve na izbor šesterice, ki ga vsebuje. Ostane mu vsaj eno mesto, ker je 45 skladno z 1 modulo 4. Vsaj 110−2·(10+21)=48 parov ni v nobeni izjemi. Toda deset prostih mest pri trojkah pomeni le 30 prostih mest pri parih. To je protislovje.

Naj bo zdaj L število poceni lukenj med izbranimi 64. Dokazali smo L ≥ 24. Ob vrnitvi katerega koli od 22 izbrisov ostane največ 22 poceni lukenj po pregledu za 21 izbrisov. Vseh 22 vrnitev skupaj zato znova zapre vsaj 22(L−22) poceni lukenj, šteto s ponovitvami. Za vsako upodobitev lahko vrnitev ene točke pomaga največ enkrat, saj mora biti drugo krajišče že prisotno. Zato je vsota prvotnih večkratnosti teh L vsot vsaj 22(L−22).

V obeh shemah je g(m) ≥ 400m−3000 za m ≤ 11. Sledi

    400·22(L−22) − 3000L + 2000(64−L) ≤ 82500,

zato L ≤ 38. Naj bo cⱼ število vseh vsot z večkratnostjo do j. Poceni vsoti z m=10 ali 11 pripišemo najmanj 1.000, pri 9 vsaj 640, pri 8 vsaj 400, nižje vsaj nič. Iz tega nujno sledi

    360c₉ + 240c₈ + 400c₇ ≥ 1000·38 + 2000·26 − 82500 = 7500.

Program dalje.py za vsako lego, ki doseže ta prag, preveri nemožnost 24 poceni lukenj pri 22 izbrisih. To sklene zadnji lokalni test.

## Iz lokalnega pregleda nazaj v sedem razsežnosti

Označimo z δ(X) število točk, ki jih moramo najmanj odstraniti iz reza X, da bo ostanek v neki 112-kapi. Pri profilu (a,b,c) velikosti n od 268 do 272 je c ≥ n−224 ≥ 44. Vzemimo optimalna ostanka prvih dveh rezov. Če sta skupaj velika vsaj 203, lahko uporabimo meje za luknje iz tabele ali PARI.md. Tretji rez velikosti c mora ostati dovoljen. Zato je

    R(c) = max({202} ∪ {224−e : 17≤e≤21, zgornja ocena za luknje pri e je vsaj c}),
    δ(A)+δ(B) ≥ max(0,a+b−R(c)).

Pri e ≤ 16 je lukenj največ 27, kar nikoli ne zadošča. V kodi se zadnja spodnja meja imenuje required. Ko je pozitivna, oba reza ne moreta biti dopolnljiva.

Recimo, da sta a,b vsaj 99 in se vsak od rezov z neko 112-kapo seka v vsaj 84 točkah. Po PRESEK.md lahko obdržimo vsaj u=a−[a<104] in v=b−[b<104] točk. Če u+v preseže R(c), je to nemogoče. Prav tako je nemogoče, če je c ≥ 64 in lahko iz ostankov izberemo 102 in 100 ali pa dvakrat 101 točko. Tedaj uporabimo izrek o 22 izbrisih. Funkcija far preveri ravno ta zadostna pogoja za obstoj velikega reza, katerega presek z vsako 112-kapo je največ 83.

Za n=268 ima vseh 91 kritičnih profilov po dveh momentih vrednost far enako res. Le pri (103,101,64) in (102,102,64) potrebujemo dodatek z 22 izbrisi. Ker se vsaj en kritični profil pojavi, dobimo rez velikosti vsaj 99 s presekom največ 83 z vsako 112-kapo. Vsaka njegova 99-podkapa je protiprimer P99. Če velja P99, odpade velikost 268, z njo pa vse večje.

Obratno lahko iskalec protiprimera P99 izhaja iz popolnih šestdimenzionalnih kap. Poljubno 99-kapo razširimo do take, ki ji ne moremo več dodati točke. Če je začetna kapa protiprimer, niti razširjena ne more imeti s kakšno 112-kapo vsaj 84 skupnih točk. Sicer po PRESEK.md zunaj te 112-kape ostane največ ena točka, kar bi veljalo tudi za izhodiščno 99-kapo. Po dopolnitvi od 106 torej zadošča iskati popolne kape velikosti od 99 do 105 z vsemi preseki največ 83.

### Štetje različnih smeri

Za močnejše številčne sklepe odstranimo tudi profile, pri katerih je required pozitiven in b ≥ 106. Pri 272 omejimo a na 105 po MEJA.md. Za vsako nenegativno funkcijo f na preostalih profilih izberemo najmanjši naklon s=(h−h₀)/(v−v₀) med neenakomernimi profili s f=0. Naj bo J=s(v−v₀)−(h−h₀). Potem je J ≤ 0 pri f=0. Pri ostalih postavimo U=max J/f. Za pozitivno skupno vrednost J je U pozitiven in

    ∑f ≥ ⌈ (s(V−1093v₀)−(H−1093h₀)) / U ⌉.

Pri nepozitivnem števcu obdržimo trivialno ničlo. Overitelj razmik.py uporablja točne ulomke in preverja neenakost za vsak profil.

| Velikost | Smeri z nedopolnljivim rezom | Vsota δ prvih dveh rezov po smereh | Presek do 83, velikost ≥99 | ≥100 | ≥101 | ≥102 | Različne 99-podkape s presekom do 83 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 268 | 6 | 71 | 1 | 0 | 0 | 0 | 1 |
| 269 | 11 | 141 | 6 | 0 | 0 | 0 | 6 |
| 270 | 17 | 212 | 12 | 4 | 0 | 0 | 408 |
| 271 | 24 | 300 | 19 | 12 | 0 | 0 | 1.207 |
| 272 | 78 | 542 | 70 | 70 | 62 | 37 | 6.479.950 |

Vnosi so spodnje meje. Pri prvem stolpcu za smeri uporabimo indikator required > 0, pri naslednjem required. Štirje stolpci o preseku so za indikator far skupaj z zahtevo b ≥ navedeni prag. Vsaka taka smer da vsaj en ustrezen rez. Za zadnji stolpec pri velikosti reza s štejemo binom(s,99) podmnožic, z razlikami zaporednih binomskih koeficientov do praga 102. Različne smeri se sekajo v največ 45 točkah kape in ne morejo dati iste 99-podmnožice. Število ne pomeni števila afinih razredov.

## Cene z upoštevanjem težišča in kvadratne forme

V nadaljevanju je oddaljen rez tisti z vsaj 99 točkami, ki z vsako 112-kapo v svojem prostoru deli največ 83 točk. Kapa z vsaj 99 točkami v šestih razsežnostih afino napenja svoj prostor, saj gre v pet razsežnosti največ 45 točk. Zato je za podmnožico pripadajoči prostor nedvoumen.

Uporabimo iste dovoljene profile P kot v prejšnjem pregledu, skupaj z dodatnimi koordinatami. Za vsako smer s profilom p=(a,b,c) imamo stolpce 1, v, h s skupnimi vsotami 1093, V, H iz MEJA.md.

Če 3 ne deli n, uporabimo težišče g in še stolpec cen(p) z vsoto 364n+729i, kjer je i indikator, da je težišče v kapi. Namreč vsaka druga točka se z g ujema v 364 projekcijah. V smeri u ima kvadratna forma

    Q(u) = ∑_{x v kapi} (u·(x−g))²

vrednost n−cen(p) modulo 3. Dodamo indikatorja vrednosti 1 in 2 in razvejimo po njunih skupnih frekvencah. Začetni histogram v nič spremenljivkah je (1,0,0). Ob dodajanju spremenljivke z diagonalnim koeficientom a preide histogram q v histogram s členi qᵢ+2qᵢ₋ₐ, indeksi modulo 3. Po sedmih ponovitvah delimo števili za vrednosti 1 in 2 z dva, saj normalo štejemo do predznaka. Kot pri šestdimenzionalnem računu lahko vsako formo diagonaliziramo. Tako dobimo 15 možnih parov frekvenc.

Pri n=270 števec [a≢b mod 3] označuje, da je vsota projekcij točk neničelna. Če je vektorska vsota točk neničelna, je skupna vrednost tega stolpca 729. Sicer je nič, vse tri velikosti nivojev so skladne po modulu 3 in vrednost forme brez odštevanja g je −a modulo 3. Spet uporabimo istih 15 parov frekvenc.

Za vsako tako vejo in ciljno funkcijo f poda cene.json vektor celih uteži w. Za stolpce G(p) s skupnimi vsotami T preverimo na vsakem profilu

    w·G(p) ≤ 10¹⁰ f(p).

Zato je vsota f vsaj ⌈w·T/10¹⁰⌉. To velja tudi pri neizvedljivih vejah. Od vseh vej vzamemo najmanjši rezultat. Uteži imajo vrstni red iz utezi.py. Cilji so indikator far, večje od required in [far]·(b−83) ter [far]·binom(b,99). Drugi cilj velja, ker je pri far vsaj eden od prvih dveh rezov oddaljen in ima vsaj b točk.

Pri 272 za tretji cilj ločimo dva primera iz MEJA.md. Če je v kritični smeri kršitev H3 v rezu velikosti 105, je ta rez NC in zato po PRESEK.md oddaljen. Še najmanj sedem drugih kritičnih smeri ima oddaljene reze velikosti vsaj 104. To da vsaj binom(105,99)+7·binom(104,99) podkap. Tudi če je takšna kršitev le v nekritični smeri, imamo še najmanj osem kritičnih slabih smeri. Če take 105-kršitve ni nikjer, označimo natanko 17 kritičnih smeri s 104-kršitvijo. Pri njih uporabimo binom(104,99) kot ceno in ločen indikator označene smeri s skupno vsoto 17. Preverimo navadne in vse dovoljene označene profile.

| Velikost | Smeri z oddaljenim rezom | Vsota δ prvih dveh rezov | Oddaljene 99-podkape |
|---:|---:|---:|---:|
| 268 | 2 | 144 | 18 |
| 269 | 8 | 269 | 87 |
| 270 | 13 | 383 | 3.295 |
| 271 | 20 | 543 | 10.261 |
| 272 | 76 | 1.752 | 1.619.161.731 |

Ti rezultati so le iz cen na profilih. [Dodatni pregled](PRISILA.md) posebej za 268 izboljša zadnji stolpec tudi za velikosti do 271 in nadomesti P99 s šibkejšim pogojem P102.
