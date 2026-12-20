# Dva velika reza v sedmih razsežnostih

## Izrek o desetih izbrisih

Naj bosta X in Y poljubni afini sliki spodaj opisane 112-kape v V = F₃⁶. Iz njiju skupaj izbrišimo e ≤ 10 točk, ostaneta A in B. Potem velja

    |V ∖ (A+B)| ≤ 12.

Enakost je možna natanko za lege, ki so po neodvisnih premikih in skupni linearni preslikavi par iz datoteke kapa236.txt. Za te lege enakost velja pri vsaki taki izbiri izbrisov. Izrek je o celi manjkajoči množici, tudi če ni kapa.

V sedmih razsežnostih zapišimo tri vzporedne reze kot C, A, B po vrsti na nivojih 0, 1, 2. Poleg pogoja, da so vsi trije kape, je edini pogoj C ∩ (−A−B) = ∅. Premik A in B za u in v ter C za −u−v se razširi do afine preslikave, saj so trije premiki afina funkcija nivoja. Zato za omenjeni par rezov dobimo |K| ≤ 236−e. Pri 236 je e = 0, C je prisiljena in K je do afine ekvivalence znana kapa.

Ostrina ima konkreten razlog. Koordinati zadnjega reza damo vrednost 0, drugi dve sta 1 in 2. V znanem paru je najmanjša pozitivna večkratnost 11. Izberemo z = (1,1,1,1,1,1), izbrišemo vseh enajst x z z−x ∈ Y ter dodamo −z v C. Tako je tudi v kapi mogoč tretji rez velikosti 13. Celota je manjša od 236. Funkcija witness v overi.py preizkusi vse pare točk prvotne kape in pogoje za z. V [kapa226.txt](kapa226.txt) je celotna tako nastala kapa. Še enkrat jo izračuna in preveri tocke.py.

### Posledice ob dopolnitvi

Naj bo s prag, od katerega je vsaka šestdimenzionalna kapa podmnožica neke 112-kape. Tu uporabimo še znano maksimalnost in enoličnost 112-kape. Če je |K| = n ≥ 237, je vsak rez velik vsaj n−111−s za s iz spodnje tabele. Sicer imata druga dva skupaj vsaj 112+s točk. Ker posamezni ne preseže 112, se oba dopolnita, manjka pa največ 112−s ≤ 10 točk. To da protislovje. Pri 236 enak račun da prepoznavo kape.

| s | Vsak rez pri 237 ima vsaj | Pri 236 za prepoznavo zadošča rez do | Utemeljitev praga |
|---:|---:|---:|---|
| 110 | 16 | 14 | Thackeray, [S] |
| 107 | 19 | 17 | krajša pot v MEJA.md |
| 106 | 20 | 18 | [I], lastna ponovitev v MEJA.md |
| 105 | 21 | 19 | [DOPOLNITEV](DOPOLNITEV.md), [izračun](rezultati/kontrole3.txt) |

Tako so na primer pri 237 izključeni (110,110,17), (112,106,19) in (108,106,23). Zadnja dva uporabljata dopolnitev od 106. Pri manjših rezih, za katere nimamo izreka o dopolnitvi, moramo pogoj o vsebovanosti izrecno obdržati.

## Model in simetrije

Vektorji so vrstice. Zapis točke je število v bazi tri, najpomembnejša cifra je prva koordinata. Iz para ±v izberemo manjšega. Ločimo M, polno simetrično množico, in njeno projektivizacijo z 56 točkami, ki ima v geometry.py ime M.

Iz testa 03 je prevzet naslednji model. V M vzamemo točke z nosilci 123, 124, 135, 146, 156, 236, 245, 256, 345, 346 in vse točke na šestih koordinatah s sodo mnogo dvojkami. Druga kapa uporablja komplementarnih deset trojic in isti del na šestih koordinatah. Tretji rez je ±eᵢ. Koda preveri njihove velikosti, odsotnost premic in prečne pogoje. Obe veliki množici sta 112-kapi. Da sta tudi linearno ekvivalentni, sledi že iz uspešne primerjave vseh preživelih slik spodaj.

Za q(x)=xxᵀ velja M ⊂ {q=0}. Poiščemo podgrupo H podobnosti q, ki ohranja M. Uporabimo monomske matrike iz 60 permutacij in 32 izbir predznakov s produktom 1 ter dodatna generatorja F,G iz geometry.py. Overitelj preveri njihove učinke. Z množenjem z desne generira 42 okvirjev, iz njih z monomskimi množenji z leve 80.640 različnih elementov. Vsak je produkt generatorjev. Preveri še, da je vsak okvir po množenju s katerimkoli generatorjem v dobljenem seznamu. Ker so leve množice monomski odseki, to dokazuje zaprtost celotnega seznama. Od teh matrik jih je 40.320 ortogonalnih. Za račun zadošča že ta podgrupa.

## Kako pokriti vse lege

Drugo kapo pišemo M t⁻¹ za t ∈ GL(6,3). Njena nosilna forma je D=ttᵀ. Izbira korena pri fiksnem D ostane prosta do desnega ortogonalnega faktorja. Skupni premik z elementom H spremeni D s kongruenco hDhᵀ. Tudi −D je enakovredna izbira, saj ima H element F s FFᵀ=−I in tF daje isto kapo. S tem je problem razdeljen na dva krajša pregleda.

1. Na standardni kvadriki ustvarimo 648 različnih ortogonalnih slik M. Vse generatorje preverimo. Velikost ortogonalne grupe je 26.127.360. Izračun je produkt števil vektorjev norme 1 v dimenzijah od 1 do 6. Res je vsako tako vrstico mogoče preslikati v prvo koordinatno s pomočjo odboja v razliki ali odboja v vsoti in spremembe predznaka. Vsaj ena od njunih norm je neničelna. Nato nadaljujemo v ortogonalnem komplementu. Ker je stabilizator velik vsaj 40.320, je 648 že zgornja meja orbite.
2. Datoteka oblike.txt vsebuje po vrstici eno decimalno kodo D. Število beremo v bazi tri z 21 ciframi, najprej šest diagonalnih, nato strogi zgornji trikotnik v leksikografskem vrstnem redu indeksov. Za vsako formo preverimo koren z neposrednim produktom in kanoničnost za H × {±1}. Maksimiziramo po vrsti diagonalo, bitno masko neničelnih izvendiagonalnih mest in masko dvojk na njih. Prvi par je najnižji bit. Po 42 okvirjih upoštevamo permutacije in globalni faktor, za izenačene kandidate vse relativne predznake. Vsaka izbira z zadnjim predznakom +1 pokriva še istočasni obrat vseh predznakov, zato dvakratnik števila zmagovalcev da stabilizator. V tabeli za kongruenco vsak bajt sprejme največ 21·4 = 84 pred redukcijo, prenosov ni.
3. Različni kanonični zapisi so disjunktne orbite. Za 42.152 zapisov je vsota 161.280/|stabilizator| enaka 3.219.981.336. To je točno |GL(6,3)|/|O(6,3)|, saj so vlakna preslikave t ↦ ttᵀ ortogonalni odseki. Tako popolnost seznama preverimo brez generatorja.

Pregledamo torej 42.152 · 648 = 27.314.496 parov. Ponovljene lege ne škodujejo.

## Vrednost posamezne vsote

To je Fourierjev račun po ExactMargin [E], prirejen zapisu s formami. Za polno M ima Fourierjeva transformiranka pri neničelni frekvenci v vrednost 4−27·1_M(v). Res je v nivoju nič 22 ali 40 točk, po simetriji imata druga nivoja enako število. Druga kapa je N=Y t⁻¹, kjer je Y ortogonalna slika M. Njene posebne frekvence so Ytᵀ. Naj bo D₀ projektivni presek teh frekvenc s posebnimi frekvencami M, k=|D₀| in h(z)=|D₀∩z⊥|. Število urejenih upodobitev z=x+y je

    m(0) = 2k,
    m(z) = 16 + 4(1_M(z)+1_N(z)) + 3h(z) − k      za z ≠ 0.

To dobimo z množenjem transformirank in inverzijo. Vsak par nasprotnih skupnih frekvenc prispeva 2 ali −1. Vrednost pri frekvenci nič je pri obeh 112. V pairs.py je shranjenih 364 sedembitnih polj. Velja h≤20, ker je v hiperravnini največ 40 točk M. Pred odštevanjem k ima polje največ 16+8+60, po njem največ 16+8+40=64 in najmanj nič. Zato pri primerjavi s pragom 10 lahko odštejemo od 64+10 in pogledamo visoki bit vsakega polja.

## Skupna cena

Za vsak z tvorijo predstavitve prirejanje v dvodelnem grafu s posebnima kopijama točk obeh kap. Izguba z stane vsaj m(z) izbrisov. Če za vsak kandidat razen nič izberemo po en rob in so vsi ti robovi disjunktni, izgubimo največ e+1 vsot. Funkcija direct_pairs poskusi to hkrati za z in −z.

Kadar to ne zadošča, possible ureja sezname robov po dolžini in razveji po prvi izbrani vsoti. Za njenih d robov potrebujemo vsaj d izbrisov. Za vsak rob rezerviramo po en dejanski izbris, iz vseh preostalih seznamov pa odstranimo kar vse robove, ki se dotikajo kateregakoli od obeh krajišč. Tako iskanje olajšamo. Če je obstajala rešitev, jo po tem koraku še vedno pokrivamo s preostalimi izbrisi. Prazne sezname štejemo takoj. Predolge zavržemo, ker prirejanja z več robovi od proračuna ni mogoče pokriti. Če najdemo disjunktne robove za vse razen r seznamov, izgubimo največ še r plus preostali proračun.

Pri cilju 12 in proračunu 10 ostane 42 parov. Koda jih vse prepozna kot slike druge kape iz kapa236.txt z okvirji H in preveri tudi obratno vsebovanost. Tam že prvotno manjka 12 vsot in naslednja stane 11. To sklene dokaz.

Oznake virov so razvezane v POROCILO.md.
