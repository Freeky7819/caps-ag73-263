# Od zanke v meritvi do 18-reza

Nadaljevanje po commitu 3dbce841, 19. decembra 2026. Namen je bil spremeniti izbor podatkov, ki jih hrani izračun, in preveriti posledice na konkretnem odprtem primeru. [Poročilo](POROCILO.md) navaja končne meje.

## Kaj sem našel na Gitu

Prebral sem [skupni seznam](https://github.com/Freeky7819/vmes-lab/blob/91c87f89faea9c9ef521e4b7db5629b6e9b0c9d7/ros/spomin/SEZNAM.md), [pregled povezav pri odmevih](https://github.com/Freeky7819/vmes-lab/blob/91c87f89faea9c9ef521e4b7db5629b6e9b0c9d7/ros/testi/X-20261219-robustni-odmevi/PREGLED_POVEZAV_CARBON.md) in se usmeril še na tedanje stranske veje. Spodnje povezave kažejo na prebrane revizije. Vse so viri vprašanj. Od njihovih trditev ni odvisen noben dokaz o kapah.

| Zamisel | Kaj sem prenesel | Kaj se je zgodilo |
|---|---|---|
| [Sestava dveh svetov](https://github.com/Freeky7819/vmes-lab/blob/c118f3f38fb4985d642d312300d621b5583a0149/ros/testi/X-20261219-sestava-dveh-svetov/IZREK.md) | Kateri podatek izgubiš, ko vsak korak zanke opazuješ ločeno? | Po izbiri novega b sem shranil dejanski preostanek H in ga vrnil kot omejitev za naslednji b. |
| [Skrita mesta v omrežju](https://github.com/Freeky7819/vmes-lab/blob/1ce15e604a885e854acf628f9b372960a9e1afdd/ros/testi/X-20261219-prostor-iz-razlik/SKRITA_MESTA.md) | Kje se skupen neviden objekt pozna kot skalarni produkt odzivov? | Indikatorji projekcij točk dajo Gramovo matriko z le tremi vrednostmi. Vpeljal sem še odziv na posamezno izbrano točko. |
| [Oblika iz trojic](https://github.com/Freeky7819/vmes-lab/blob/cefea4a9a4b1c6ff345a4ef73c61527a485fa7ea/ros/testi/X-20261219-oblika-iz-trojic/README.md) | Ali izguba predznaka pusti le globalno zrcaljenje? | Histogram sekant je zlepil različna tipa 18-kap. Preveriti je treba konkretne preslikave. |
| [Zakon iz odzivov](https://github.com/Freeky7819/vmes-lab/blob/7624fdeefc1970177b5e0df819a2e2942c2ef644/ros/testi/X-20261219-zakon-iz-odzivov/README.md) | Kako malo meritev je dovolj, če izbereš opazovano mesto? | Pri (44,31,30) sem posebej meril pripadnost dveh točk. V štirih podprimerih sem lahko dal različne uteži. |
| [Sinteza o momentih in parnosti](https://github.com/Freeky7819/vmes-lab/blob/75592757a53874b5afbfb2d15257b0fb96412a2b/ros/testi/X-20261219-kmonotona-strop-most/SINTEZA_IN_IDEJE.md) | Ali poleg realne neenačbe vidimo oviro v ostankih? | Za konec pri 271 sem obdržal 15 aritmetično možnih porazdelitev kvadratne forme in obe možnosti za težišče. To orodje je bilo v prvem zagonu že v utezi.py. |

Ob ponovnem pregledu [kazala](https://github.com/Freeky7819/vmes-lab/blob/c2601497d8f732709f48621c3bebced7b9e34b4a/ros/spomin/SEZNAM.md) je pri gradivu o stropu zabeleženih nekaj odprtih pomislekov. Rezultatov o stropu ali parnosti tu ne uporabljam kot lem.

## Odločilen obrat

Če poznam le število prostih naslovov H za tretji sloj, lahko vsakemu b pripišem najcenejšo izgubo. Dve izgubi velikosti tri imata lahko unijo velikosti tri ali šest. Prav to razliko potrebujem, ko za sprejemljivi velikosti B in C ostane le nekaj točk rezerve.

Zato sem izbral opazovalca R, ki hrani po eno bitno množico A+b za vsak b in skupen H. Cena c vključitve b je velikost preseka H z A+b. Valuta Φ je število mest nad minimalno zahtevano vsoto obeh slojev. Po izbiri b nadomestim H s H brez A+b. Vse preostale cene se takoj spremenijo. Ko vsi preostali kandidati stanejo nič in jih je še dovolj, se pojavi togost. Vsi ležijo v enem premiku negativa 45-kape. Natančno domeno izreka in pregled opiše [LICE](LICE.md).

Pri drugem prenosu ima točka x po eno enico v delu vektorja za vsak u iz 55 posebnih smeri P. Enica stoji pri nivoju u·x. Skalarni produkt vektorjev dveh točk je 55, 10 ali 19. Vrednost 10 odkrije manjkajočo razliko. Ta identiteta in skupna energija sta v [R] že znani. Za zadnjo vejo sem uporabil še produkt vsote vektorjev z vektorjem točno določene točke. Njena pripadnost sloju je ena sama skrita binarna spremenljivka za vseh 121 smeri. Če vsaka smer zase dopušča poljubno povprečje, je ta informacija izgubljena. [DOPOLNITEV](DOPOLNITEV.md) pove, kako jo obdržati.

## Vračanje napak v iskanje

* Pri prvem poskusu za (44,31,30) je mešani člen uporabil napačni indeks pri enem cikličnem premiku. Po popravku se je ena veja odprla. Končni dokaz ta člen v celoti opusti.
* Pri prvih utežeh za osem smeri sem iz iskanja za en dodatek prezgodaj odstranil profile, v katerih je drugi sloj velik 103. Overitelj je našel matriko z vrsticami (37,36,30), (40,40,22), (26,36,2). Eden od prečnih profilov je (112,103,54). Po popravku je bilo mogoče overiti osem. Nato sem preizkusil težje vprašanje, ali se prav tiste profile da izključiti prej. S cenami na devetih točkah to uspe, zato končni [pregled za 52](P103.md) njihovo odsotnost dokaže pred uporabo.
* Pri štetju po izbrisu lahko dva 103-reza pripadata eni smeri. Zato številu podmnožic pri 270 ne pripisujem samodejno enakega števila smeri.

## Odprti konec

Za izključitev 270 isti izračun še ni zadoščal. Med 228 profili z največjim rezom vsaj 105 nisem našel cen za 30, tudi če sem prejšnje profile optimistično odstranil. Pri (103,103,64) ni zadoščalo ločevanje ničelne in neničelne vsote vektorjev pri uporabljenih zunanjih omejitvah. To je opis poskusa, brez sklepa o obstoju kap.

Pri enem ali dveh oddaljenih 104-rezih smo v [P103](P103.md) že uporabili njihove preseke za izbiro točk izbrisa. Pri dveh vzporednih je bil odločilen razcep glede na vsoto vektorjev. Naslednji konkreten poskus bi bil opazovati preseke dveh oddaljenih 103-rezov. Če v hipotetični 270-kapi ni oddaljenega 104-reza, je vsaj 85 dejanskih oddaljenih 103-rezov. Dva nevzporedna imata od 13 do 45 skupnih točk. Spodnja meja je 103−2·45, saj drugi dve vzporedni petrazsežni ravnini sprejmeta po največ 45 točk. Njune projekcije na tem preseku so iste. Prvi test bi bil obdržati identiteto te skupne podkape v obeh notranjih računih. To je predlog za iskanje, brez domneve, da bosta histograma sama dovolj.
