# Velikost 267 zahteva oddaljeno 102-podkapo

**Izrek ob spodaj navedenih vhodih.** Vsaka 267-kapa K v F₃⁷ vsebuje v neki hiperravnini 102-točkovno podkapo, ki ima s prav vsako 112-kapo v tej hiperravnini skupnih največ 83 točk. Tako 102-kapo imenujem oddaljena. Zato iz P102, da nobena oddaljena 102-kapa v F₃⁶ ne obstaja, sledi **a(7)≤266**. P102 v tem dokazu ostane odprt.

**Ožja različica.** Privzemimo P103 in še, da je v oddaljeni 102-kapi drugi največji od treh vzporednih slojev v vsaki smeri velik največ 41. Potem je pri 267 točkah prva kritična smer nujno ena od naslednjih dveh.

* T=(102,102,63) z obema 102-rezoma oddaljenima.
* U=(102,101,64) z oddaljenim prvim rezom.

To še ni izjava o leksikografsko največjem profilu. Poseben korak je v [VRH102](VRH102.md). Vhoda za ožjo različico sta rezultata Senc v [#267](https://github.com/Freeky7819/vmes-lab/pull/267), ob tam navedenih premisah. V prvem izreku teh dveh rezultatov ne uporabim.

## Overitev in izvor

    python -I -S -B -X utf8 par99.py 2
    python -I -S -B -X utf8 nujni102.py 5

[Par99](par99.py) uporabi [okviri.txt](okviri.txt), že masno preverjen s par102.py. [Overitelj](nujni102.py) z [lego središča](lega.py) in [certifikatom](nujni102.json) znova izračuna vse dovoljene profile, mreže in izbire središča. Oba ukaza uporabljata standardno knjižnico in samo cela števila. Pri iskanju sem uporabil NumPy, SciPy/HiGHS in lokalno pripravo mrež s C++. Obe preverbi sta neodvisni od numeričnega iskanja. Rezultata sta v [prvem](rezultati/par99.txt) in [drugem izpisu](rezultati/nujni102.txt).

Prevzemam naslednje lokalne leme in njihove navedene zunanje klasifikacijske vhode.

* [MEJA](MEJA.md) in [PARI](PARI.md) za 45-kapo v F₃⁵, zgornjo mejo in enoličnost 112-kape v F₃⁶, model M, posebne smeri in osnovni način preverjanja mrež.
* [PRESEK](PRESEK.md), [BLIZU](BLIZU.md), [RAZMIK](RAZMIK.md) za strukturo bližnjih kap pri 99 in več, predstavnike z eno zunanjo točko ter število prostih vsot pri dveh velikih podkapah 112-kap. Bližnja ima vsaj 84 skupnih točk s kako 112-kapo.
* [DVOJICA](DVOJICA.md), samo lokalni lemi A in B z njunimi vhodi. Iz [PREHOD](PREHOD.md) uporabim dvojico momentov in kritične smeri, iz [NUJNI103](NUJNI103.md) hkratno označitev središča in izbrisov, iz [ZID](ZID.md) afine kombinacije.

Za prvi izrek ni treba privzeti dopolnitve pri 104, P103, izida pri 268 ali nove geometrije Senc. Novi deli so račun pri 99, dodatne enačbe iz števila nasprotnih izbrisov, histogrami z lego središča ter sestava vseh 48 vej.

## Lokalna lema pri 99

V profilu (r,s,u) 99-kape z r+s≥88 sta oba velika sloja podkapi 45-kap, z e=90−r−s≤2 izbrisoma. Potrebujemo kapo velikosti u=9+e v komplementu vsote, po spremembi predznaka. Pri zrcalnih starših je celotna kapa v 112-kapi po DVOJICA. Pri nezrcalnih overitelj izključi to možnost celo za e≤3, kadar imata sloja taka starša.

V vsakem od 1.905.024 parov preštejemo predstavitve vsot. Za e izbrisov pridejo v poštev samo vsote z največ e predstavitvami, saj so njihovi robovi disjunktni. Če je takih vsot manj kot 9+e, je ta e nemogoč. Sicer za proračun vzamemo največji preostali e. Med 22 zrcalnimi in vsemi nezrcalnimi ostane za podroben pregled 280 nezrcalnih parov.

Rekurzija ima množico prostih vsot, seznam še odpravljivih seznamov robov in preostali proračun. Po d izbrisih preveri, ali proste vsote vsebujejo kapo z 9+d točkami. Ob vsaki premici je treba izpustiti eno od njenih treh točk, zato zadoščajo tri podveje. Če bi obstajala uspešna nadaljnja izbira, bi morala sprostiti še vsaj eno vsoto. V vrstnem redu jemanja s konca izberimo prvo, ki bi jo ta izbira sprostila. Na vsakem od njenih robov mora izbrisati vsaj eno krajišče. Izberemo po eno in preverimo vse kombinacije. Vse zadete robove odpravimo v vseh kasnejših seznamih. Prazne prištejemo k prostim vsotam, predrage izločimo. Prej preskočenih vsot uspešna izbira ni sprostila, zato jih lahko pozabimo. S tem je pokrit tudi primer, ko je uspešna izbira izbrisala obe krajišči istega robu. Kadar dodatno krajišče ne sprosti ničesar več, ga je dovolj izpustiti in cilj se zniža.

## Redukcija v sedmih razsežnostih

Za prvi izrek začnimo s predpostavko, da v K ni oddaljene 102-podkape v nobeni hiperravnini. Potem je vsak hiperravninski rez z vsaj 102 točkama bližnji. Če bi bil oddaljen, bi bila oddaljena tudi poljubna njegova podkapa na 102 točkah. Za ožjo različico začnemo s P103, torej isti sklep velja od 103 naprej. V obeh primerih PRESEK da vsebovanost v 112-kapi od 104 in pri 103 kvečjemu eno zunanjo točko.

Pri 267 točkah je med 432 profili 98 kritičnih po merilu iz PREHOD. Uravnotežen profil (89,89,89) ima v=h=0, zato vzamemo h(p)∑v≤v(p)∑h in v(p)>0. Pri b≥103 sta prva dva sloja bližnja. Po že uporabljenem izračunu s številom izbrisov 224−a−b+[a=103]+[b=103] v prehod.init tretji sloj ne bi imel dovolj prostora. To odstrani 55 kritičnih profilov. Med ostalimi izberemo prvo prisotno kritično smer po padajočem leksikografskem vrstnem redu. V vsaki od 364 mrež preverimo vse tri prečne profile. Nobeden ne sme biti že izločen. Pri vsoti vsaj 104 mora petrazsežni razrez ustrezati hill iz PREHOD, pri 103 pa hill ali členu unije vseh 18 histogramov z eno zunanjo točko.

Za prvi sloj velikosti vsaj 104 velja tip hill. Pri 103 in 102 za bližnje rezine razdelimo na hill in near, slednja oznaka pomeni natanko eno zunanjo točko. Pri T lahko bližnjo 102-kapo, če obstaja, izberemo za prvo, zato druga ostane brez pogoja. Pri U je morebitni bližnji 102-rez že na prvem mestu. Tako pri ožji različici po obeh izključitvah ostaneta le navedeni veji z oddaljenimi rezinami. Pri (101,101,65) ostanejo vse vrstice brez dodatnih pogojev.

Za drugo vrstico v osmih vejah p2 zadošča r+s≤87 po lemi A in zgornjem koraku za 99. V veji p3a zahtevamo r+s≤86 pri 102 po lemi B, saj pri r+s≥87 velja s≥43 ali (45,42,15). Res bi sicer tudi drugi sloj ležal v 112-kapi. V vsaki od teh vej overitelj izračuna 224−a−b in preveri, da po RAZMIK ne bi bilo dovolj prostih vsot. Posebna veja lean je (106,102,59). Tu bi že bližnji drugi rez dal kvečjemu 17 izbrisov iz dveh 112-kap in največ 40 prostih vsot. V prvem izreku ta veja zato odpade. Za ožji sklep v oddaljenem drugem sloju uporabimo s≤41.

## Lego središča delimo med vsemi izrazi

Pri prvem sloju v 112-kapi M s središčem nič ima vsak polni profil p obliko (45,45,22) ali (40,36,36) do permutacije. Prva vrsta je posebna. Osrednji indeks i je položaj 22 v posebni in 40 v navadni smeri. Za znani x uporabimo vse možnosti p z xⱼ≤pⱼ. Naj bo d=112−a, δⱼ=pⱼ−xⱼ, h=δᵢ in σ indikator posebne smeri. Pri največ desetih izbrisih tip nedvoumno določa min(x)≤22. Zdaj ena izbira i določi h in hkrati

    w = Σⱼ yⱼ z₋ᵢ₋ⱼ.

Po izpeljavi v MEJA in NUJNI103 dodamo razlike od obeh robov za R in 27T₀−4R, kjer

    R = Σ w ∈ [121bc,121bc+243c],
    T₀ = Σ σw,    27T₀−4R ∈ [56bc−243dc,56bc].

Vsota negativov parov iz B×C lahko v M pade le na izbrise. Takih zadetkov je največ dc, skozi središče jih je največ c. Za vrsti y in z velikosti n dodamo še zgornji meji 2n²+54n za vsoti σv. Pri eni zunanji točki velja isto z d=113−a in prepoznavanjem posebne smeri po min(x)≤23. Zunanja točka ne poveča zgornje ocene dc. V vsaki od teh formul v overitelju lokalni člen pomnožimo s 364 in odštejemo predpisano vsoto, pri zgornji meji pa obrnemo predznak.

### Dodatne enačbe v vejah core

Označimo Dₖ=Σⱼ binom(δⱼ,k), Bₖ=binom(d,k) in s P število nasprotnih parov med d izbrisi. Velja 0≤P≤⌊d/2⌋. Poleg že znanih ΣD₂=121B₂ in ΣD₃=40B₃ uporabimo

    Σ h = 121d,                 Σ binom(h,2) = 40B₂ + 81P,
    Σ σD₂ = 20B₂ − 9P,          Σ σ binom(h,2) = 2B₂ + 9P,
    Σ binom(h,3) = 13B₃ + 27(d−2)P.

Posamezno neničelno točko izniči 121 normal, dve neodvisni 40 in tri neodvisne 13. Različni točki M sta odvisni natanko v primeru nasprotnega para. Tri različne točke brez nasprotnega para so linearno neodvisne, saj bi po spremembah predznakov sicer imeli tri različne točke M z vsoto nič. Vsak nasprotni par ima d−2 možnosti za tretjo točko.

Za v≠0 je število posebnih normal, ki ga izničijo, 20−9[v∈M] po MEJA. Pri paru x,y različnih točk M ima x−y torej 11 takih normal, ko je x=−y, sicer 20. Res bi x−y v M pri nenasprotnem paru dal nedovoljeno premico po spremembah predznakov. Število posebnih normal, ki izničijo obe nenasprotni točki, dobimo s štetjem na štirih projektivnih točkah njunega razpona. Pri x,y,x+y,x−y štejemo 11+11+20+20=62. Vsaka od 56 posebnih normal je šteta enkrat ali štirikrat, zato jih obe izničita (62−56)/3=2. Pri nasprotnem paru jih obe izniči 11. S tem dobimo tudi obe posebni enačbi.

V kodi je g=364 binom(h,2)−40B₂, torej je povprečje g enako 81P. Nadomestimo P v drugih enačbah. Dobimo šest izrazov s povprečjem nič, vključno s prvima dvema momentoma izbrisov, ter izraza g in 81⌊d/2⌋−g z nenegativnim povprečjem.

### Histograma s središčem v vejah hist in near

Oznaka je (σ, xᵢ, večji od drugih dveh števcev, manjši od drugih dveh). Oznaka pozna položaj osrednjega nivoja tudi, ko je po izbrisih neprepoznaven samo iz velikosti. Vrednost funkcije f na tej oznaki prištejemo lokalni ceni. Na vsakem možnem histogramu oznak mora biti skupna vrednost f nenegativna.

Pri 108 in 107 točkah v M zadošča generirati izbrise štirih oziroma petih točk. Funkcija actions iz grupe po BLIZU preveri, da izbrano točko lahko preslikamo na vse druge in da imajo uporabljene preslikave dejansko sliko M in so obrnljive. Prvo izbrisano točko postavimo v najmanjšo oznako. Izbiramo po naraščajočih oznakah. Pri vsakem koraku upoštevamo preostale preslikave, ki že izbrane točke fiksirajo po točkah. Naslednja oznaka mora biti najmanjša med svojimi slikami, sicer bi dobili leksikografsko manjšo urejeno množico. Tak minimum po vseh dovoljenih preslikavah obstaja. Dvojniki pri tem postopku ne škodijo. Dobimo 1.205 oziroma 54.789 izborov in **36 oziroma 486** različnih histogramov z lego središča.

Pri 103 in 102 z eno zunanjo točko uporabimo izpis razredi.txt iz BLIZU. V 18 oziroma 853 predstavnikih na novo izračunamo vseh 364 oznak, s čimer dobimo 18 oziroma 816 histogramov. V mreži upoštevamo vsako lego središča, ki je združljiva vsaj z enim takim histogramom. Histogram je invariantna količina ob skupni afini preslikavi kape in njene M. Na točkah kape se pri vsakem dvigu i ocena f in izraz w obravnavata skupaj.

## Certifikat

Pri del in base gre za stara izraza iz MEJA. Za core in hist se začne cena z devetimi utežmi za osnovni vektor iz PREHOD, pri near s sedmimi po izpustitvi dveh enačb za hill. Pri core sledi šest enačb iz izbrisov. Med neenačbami so štiri za R in 27T₀−4R, dve za energijo, pri core še dve za g. Znak + doda 18 neenačb za devet afinih kombinacij iz ZID na koncu. Pri near so te neenačbe pred drugimi, kadar je vsaj ena velikost neničelna modulo tri. Za celotno K velikosti 267 težišča ne uporabljamo. Na vseh neenačbah overitelj zahteva nenegativne uteži. Posebni tabeli f sta razvrščeni v leksikografskem vrstnem redu oznak.

Novi korak pregleda **48 vej, 40.684.573 matrik in 56.130.841 izbir z lego središča**. Največja leva stran je −112.224. Ker bi bila za pravo kapo vsota nenegativna, ni nobene dovoljene veje za protiprimer prvemu izreku. Za ožjo različico ostaneta samo izrecno navedeni oddaljeni veji. Prva cena pri vsakem profilu deluje na vse prej izbrane izločitve. Pri razcepu ene smeri na hill in near je njen prečni pojav dovoljen, dokler nismo obravnavali obeh.
