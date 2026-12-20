# Pogoj P102 in 28 smeri pri velikosti 268

Po [dopolnitvi 105](DOPOLNITEV.md) se spodnji razpon za preverjanje P102 konča že pri 104. Za močnejše štetje pri 269 in 270 glej [P103](P103.md).

Oddaljena naj bo šestdimenzionalna kapa z vsaj 99 točkami, ki ima s prav vsako 112-kapo v svojem prostoru skupnih največ 83 točk. Kape s tako velikostjo afino napenjajo prostor dimenzije šest. Vsaka njihova podkapa z vsaj 99 točkami je spet oddaljena. Po PRESEK.md ostane oddaljena tudi vsaka razširitev v istem prostoru. Sicer bi prvotna kapa imela največ eno zunanjo točko glede na neko 112-kapo.

**Nujni pogoj.** V vsaki 268-kapi v F₃⁷ obstaja oddaljen rez z vsaj 102 točkama. Velja celo naslednja alternativa.

* Vsaj en oddaljen rez ima vsaj 103 točke.
* Ali pa je vsaj 28 različnih smeri z oddaljenim 102-rezom.

**P102.** Vsaka 102-kapa v F₃⁶ se z neko 112-kapo seka v vsaj 84 točkah.

Iz P102 sledi **a(7) ≤ 267**. To je pogojna meja. Tudi če P102 odpove, alternativa ostane nujna za morebitno 268-kapo. Ne uporabljamo H3. P102 je dovolj preveriti na popolnih kapah velikosti 102 do 105, ker po dopolnitvi iz MEJA.md pri 106 ali več ni oddaljenih kap. Vsak protiprimer P102 se lahko razširi do popolnega v tem obsegu. Če vse 103-kape izpolnijo pogoj, mora biti vsak protiprimer velikosti 102 že popoln.

Enakovredno lahko P102 zapišemo kot seznam popolnih kap v razponu 102 do 105. V njem je natanko 18 razredov pri 103 in nobene kape pri drugih treh velikostih. Res se vsaka bližnja 102-kapa razširi vsaj do 103, bližnji 104- in 105-kapi pa do 112. Za bližnje 103-kape uporabimo BLIZU.md. V nasprotni smeri bi oddaljena 102-kapa po maksimalni razširitvi dala dodatno popolno kapo. Popolnost tukaj pomeni, da v istem šestdimenzionalnem prostoru ne moremo dodati nobene točke.

## Prvi dokaz z neposredno izključitvijo

Potrebujemo omejitve za pare iz PARI.md in RAZMIK.md, geometrijo iz BLIZU.md in PRESEK.md ter matrike in dodatne koordinate iz MEJA.md. Za ta dokaz ni treba uporabiti nedokazanih trditev o velikih rezih. Predpostavimo le zaradi protislovja, da v dani 268-kapi ni oddaljenega reza velikosti vsaj 102.

Pri urejenem profilu (a,b,c) z b ≥ 102 lahko v prvih dveh rezih obdržimo po u=a−[a<104] in v=b−[b<104] točk v dveh 112-kapah. Če je u+v ≥ 203, je število izbrisov e ≤ 21, preostane pa vsaj 266 točk cele kape. To je nemogoče, ker je pri teh izbrisih zgornja meja največ 265. Če je u+v=202, je profil (102,102,64). Potrebovali bi vsaj 64 lukenj pri 11+11 izbrisih, dovoljenih je največ 63. Tako odpadejo prav vsi profili z b ≥ 102, tudi nekritični. Overitelj sto_dve.py pri c ≥ 64 neposredno uporabi test za dve 101-podkapi.

Pri vsaki od devetih prečnih trojic iz MEJA.md zahtevamo naslednje. Če je njena vsota vsaj 104, mora biti dominirana z enim od polnih profilov Hillove kape. Če je vsota 102 ali 103, dovolimo še en dodatek. Za urejeno trojico (r,s,u) je zato nujen pogoj

    u ≤ 23  ali  (r ≤ 41 in s ≤ 37).

Prva možnost izhaja iz (45,45,22), druga iz (40,36,36). Gre le za nujen pogoj. Za vse prečne profile Pᵣ cele kape velja prejšnja prepoved b ≥ 102.

Pri 268 je po dveh momentih 91 kritičnih profilov. Po izključitvi 66 ostane 25 z a ≥ 103 in b ≤ 101. Preverimo jih po vrsti v p102.json. Vsakega že izključenega prepovemo tudi na Pᵣ. Kadar je a ≥ 104, je prvi rez v 112-kapi. Uporabimo del iz MEJA.md, drugi in tretji rez vrste any. Pri (103,101,64) obravnavamo še eno možnost.

### Posebna vrstica s 103 točkami

Prvi rez ima lahko eno zunanjo točko in deset izbrisov. Za to stanje uporabimo vrsto one v meja.py.

* Druga največja velikost v katerikoli smeri je največ 41. To preveri histogrami.py na vseh 18 predstavnikih iz BLIZU.md.
* Pri posebnih smereh je najmanjša komponenta med 12 in 23. Ostali dve sta vsaj 35. Pri navadnih je najmanjša vsaj 26. Zato netipični minimum do 23 enolično določi posebno smer in osrednji nivo v njej.
* Posebnih smeri je 56. Če je m njihov minimum, je vsota 22−m po njih enaka 10·11−20=90. Vsak izbris je v 11 osrednjih nivojih, dodatek pa v 20 po formuli za h_M iz MEJA.md. Dodatek ni središče, ker ima središče 56 disjunktnih sekant.
* V omejitvi za negativ vsote iz preostalih dveh vrstic uporabimo največ deset izbrisanih točk v M. Energijski oceni ostaneta isti, ker se računata na smereh M. Uporabimo različico extra brez momentov izbrisov.

Za vejo z vsebovanostjo 103-reza delujeta običajna prepoznava minimuma do 22 in različica del, saj v navadni smeri ostane vsaj 27 na vsakem nivoju. V 26 vejah skupaj overimo 16.397.549 matrik, največja leva stran je −886.742. To je protislovje nujnemu obstoju kritične smeri.

## Drugi dokaz s štetjem kršitev

V tem pregledu predpostavimo le, da **ni oddaljenega reza velikosti vsaj 103** in da ima oddaljen 102-rez največ 27 smeri. Takim smerem recimo izjemne. Profil z b ≥ 103 je spet nemogoč po parih. Profil z b=102 je nujno izjemen. Sicer bi isti argument dovolil obdržati vsaj 203 točke ali v mejnem primeru dvakrat 101.

V prisila.py so v prečnih trojicah velikosti vsaj 103 enake zahteve kot prej. Velikost 102 je prosta. Za dano matriko štejemo vsako od treh smeri Pᵣ največ enkrat, če izpolni enega od pogojev.

1. Druga komponenta urejenega Pᵣ je 102.
2. V enem njenih 102-rezov profil krši pogoj u ≤ 23 ali (r ≤ 41 in s ≤ 37).

V drugem primeru je rez nujno oddaljen po PRESEK.md. V prvem primeru to vemo ne glede na prečno trojico. Funkcija charge prepozna natanko unijo teh dveh testov na dovoljenih profilih. Naj bo m število prepoznanih smeri v matriki. Vse smeri razen izhodiščne nastopijo po enkrat, torej je vsota m po 364 matrikah največ 27.

Certifikat prisila.json najprej izključi 24 profilov z a ≥ 107 brez tega štetja. Nato za a od 106 do 103 uporabi še člen

    λ(27−364m),   λ ≥ 0,

z zadnjo utežjo λ. Ker je njegova skupna vsota nenegativna, ostaja stroga negativnost za vsako matriko protislovje. Tudi če je izhodiščna smer sama izjemna, je dovoljeno uporabiti proračun 27. Pri a=103 obravnavamo obe vrsti prvega reza. V 26.256.906 matrikah je največja leva stran −5.834.880.

Med kritičnimi ostane samo (102,102,64). V delu dual certifikata uporabimo 30 možnosti težišča in kvadratne forme iz RAZMIK.md, z isto enoto 10¹⁰. Cilj je indikator kritičnega profila. V vsaki možnosti mora biti kritičnih smeri vsaj 28. Vsaka je izjemna, zato to nasprotuje proračunu 27. Izračun ne trdi, da bi ob 28 ali več izjemnih smereh še vedno veljala izključitev istih profilov.

## Podmnožice v večjih kapah

Če obstaja oddaljen rez z vsaj 103 točkami, v njem že dobimo binom(103,99) različnih oddaljenih 99-podkap in 103 različne oddaljene 102-podkape. V drugi možnosti imamo vsaj 28·binom(102,99) in 28. Med različnimi smermi podvajanja ni, saj presek dveh hiperravnin različnih smeri sprejme največ 45 točk kape. Vzamemo manjše od obeh števil za vsako velikost.

Če ima vsaka (n−1)-kapa vsaj D oddaljenih s-podkap, jih ima n-kapa vsaj ⌈nD/(n−s)⌉. To sledi iz štetja po vseh izbrisih ene točke. Vsako podkapo ohrani natanko n−s takih izbrisov.

| n | Različne oddaljene 99-podkape, vsaj | Različne oddaljene 102-podkape, vsaj |
|---:|---:|---:|
| 268 | 4.421.275 | 28 |
| 269 | 6.996.018 | 46 |
| 270 | 11.046.345 | 74 |
| 271 | 17.404.416 | 119 |
| 272 | 27.364.169 | 191 |

Pri 272 daje dodatna uporaba prič proti H3 v RAZMIK.md za prvi številski stolpec še močnejšo spodnjo mejo 1.619.161.731. Vsa ta števila štejejo različne podmnožice iste sedemdimenzionalne kape. Ne zahtevajo toliko neekvivalentnih afinih razredov.
