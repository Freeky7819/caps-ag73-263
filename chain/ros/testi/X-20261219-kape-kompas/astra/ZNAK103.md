# Bližino 103-kape razberemo iz histograma velikosti rezov

V F₃⁶ naj bo K kapa s 103 točkami. Za vsako od 364 smeri normale zapišemo padajoče urejene velikosti treh vzporednih slojev (a,b,c). Kapa je **bližnja**, če se z neko 112-kapo seka v vsaj 84 točkah. Sicer je oddaljena.

**Merilo.** Ob spodaj navedenih klasifikacijskih vhodih je K bližnja natanko tedaj, ko velja vsaj en od naslednjih pogojev.

1. V vsaj eni smeri je b ≥ 42 ali pa a ≥ 43 in b ≥ 41.
2. V vsaj dveh smereh je profil (45,40,18).

Zadošča histogram brez oznak normal. Med bližnjimi kapami je natanko **en afini razred** brez prvega pogoja. Njegov [predstavnik](izjema103.txt) je podkapa 112-kape in ima natanko šest smeri (45,40,18). Zato pri odsotnem prvem pogoju tudi pogostosti 2, 3, 4 in 5 niso mogoče.

**Povezava z izvirnim vprašanjem.** Po [NUJNI103](NUJNI103.md) bi imela vsaka 268-kapa v F₃⁷ v neki hiperravnini oddaljeno podkapo velikosti 103. Zanjo veljata negaciji obeh pogojev. To prevede P103 v vprašanje o 364 trojicah velikosti. Obstoja kape, ki bi se izognila obema pogojema, ta izračun ne razreši. Globalne meje ostajajo nespremenjene.

## Prevzeti rezultati in ponovitev

Iz [MEJA](MEJA.md) prevzemam klasifikacijske izreke v razsežnostih do pet, iz [LICE](LICE.md) tudi posledico Thackerayjevega izreka 6.3 in tabele 2 za 41-kape. Iz [PRESEK](PRESEK.md) in [BLIZU](BLIZU.md) vzamem delitev bližnjih 103-kap na podkape 112-kape in 18 razredov z eno zunanjo točko. Pri 112 uporabljam afino enoličnost in razrez iz [PARI](PARI.md). Iz [SEKANTE](SEKANTE.md) potrebujem izrek precni.py o največ 25 prečnih parih v oddaljeni kapi s stranskim slojem velikosti vsaj 41. Tam je med vhodi tudi popolnost Thackerayjeve računske priloge za 41-kape. Njegovega izčrpnega iskanja ne ponavljam. O P103 ali dopolnitvi NC104 ne predpostavim ničesar.

Novi koraki so znižanje ciljnih pragov na 103 v treh geometrijskih pregledih, kombinacija dveh smeri, iskanje in enačenje izjem ter merilo iz histograma. Štetje sledi pobudi ob Carbonovem poskusu, opisani v [ODMEV](ODMEV.md). Vmes je nastal tudi [ločen predlog Senc za sloj velikosti 19](https://github.com/Freeky7819/vmes-lab/pull/261). Ta ni vhod v noben korak tega dokaza.

Iz mape astra zaženemo

    python -I -S -B -X utf8 par103.py 6
    python -I -S -B -X utf8 delta103.py
    python -I -S -B -X utf8 rez103.py 6
    python -I -S -B -X utf8 znak103.py
    python -I -S -B -X utf8 rob103.py

Število 6 je število delovnih procesov. Vseh pet overiteljev uporablja samo standardno knjižnico in celoštevilsko aritmetiko. Geometrijski certifikati so [okviri](okviri.txt), model Δ v [face.py](face.py), predstavniki z eno zunanjo točko v [razredi.txt](razredi.txt), točke izjeme in preslikava baze v [znak103.py](znak103.py). Kjer je pregled kratek, overitelj sam obnovi celoten seznam. Izpisi so kontrolni in niso vhod.

## Zakaj v oddaljeni kapi drugi sloj ne doseže 42

Če sta a,b vsaj 42, sta oba sloja del 45-kap ali je vsaj eden izjemna 42-kapa Δ. Uporabimo skupne koordinate iz F₃⁵. Za sloje A,B,C mora biti −C v komplementu A+B.

**Dva starša velikosti 45.** Skupaj je e=90−a−b ≤ 6 izbrisov, zato potrebujemo 13+e prostih vsot. [Par103](par103.py) uporabi isti pregled 3.936 okvirjev in obeh seznamov po 22 translacijskih razredov kot [MEJA, A](MEJA.md). Cilj je tokrat za eno nižji. Zrcalni par P, v−P ima po izbrisih še vedno natanko 22 prostih vsot v+S, kjer je S množica 22 manjkajočih razlik P. Vsaka druga vsota je imela vsaj devet disjunktnih predstavitev. Tako K leži v 112-kapi s sloji P, v−P, −v+S.

Pri nezrcalnem paru ima vsaka vsota z seznam disjunktnih robov, ki predstavljajo vse zapise z=x+y. Vzame se le vsote z največ šestimi robovi. Uporabimo dodaten filter. Če želimo odpreti vsoto s k robovi, mora biti vsaj k izbrisov med njenimi 2k krajišči. Pri vsaki drugi vsoti w od njenega števila robov odštejemo vse incidence s temi 2k krajišči. Dvojno odštevanje je varno. Preostanek mora biti največ 6−k, če se tudi w odpre. Če tako ostane manj kot 13+k možnih vsot skupaj s prvo, prvo črtamo. Funkcija scan to izvede hkrati v 243 bajtih, z začetno vrednostjo 134−k, s prištetimi največ 12 incidencami in odštetimi največ 45 predstavitvami, brez prenosa. Če ostane manj kot 17 možnih vsot, zadošča pregledati tiste s k≤3, saj pri štirih izbrisih potrebujemo že 17 lukenj. Filter lahko preskočimo, če je že vsot s k≤3 vsaj 17.

V split je free že doseženo število lukenj minus porabljeni izbrisi. Pri izbiri najzgodnejše dodatne luknje z d preostalimi robovi plačamo d in iz vseh naslednjih seznamov odstranimo vse robove, ki se dotikajo kateregakoli od njenih 2d krajišč. Za pravo rešitev od njenih izbrisov rezerviramo po eno krajišče na vsakem izmed d robov. Sproščeni izračun odstrani vsaj vse, kar so pokrila ta izbrana krajišča. Če je seznam pri tem postal prazen, prištejemo še eno luknjo. Za ostale uporabljamo tudi pohlepno izbiro med seboj disjunktnih robov iz različnih seznamov, kjer vsak izbran rob zahteva svoj izbris. S tem je dosežen zgornji preizkus iz [MEJA](MEJA.md) pri cilju 13. Med 1.905.024 pari je 22 zrcalnih, 1.904.868 jih odpade pri štetju možnih vsot in 134 jih obravnava razvejanje. [Izpis](rezultati/par103.txt).

**Primer Δ.** V Δ izberemo smer s profilom (20,16,6). Vzporedni sloj pred brisanjem naj ima tri nivoje F z velikostmi t. Pri Δ v drugem sloju ni izbrisov, pri 45-kapi jih je do tri. [Delta103](delta103.py) preizkusi vsako razdelitev izbrisov d. Na vsak nivo tretjega sloja postavi zgornjo mejo zᵢ iz vseh treh pripadajočih prečnih petrazsežnih profilov po fits5 iz [MEJA](MEJA.md). Obe razporeditvi 16 in 6 ob 20 pokrijeta izbiro predznaka, ker lahko izhodišče nivojev v obeh prvih slojih izberemo neodvisno. Če je vsota mej premajhna, razdelitev odpade.

Nato pritrdimo 20-rez v vseh linearnih legah do premika, kot pri [MEJA, B](MEJA.md). Ob drugi Δ zadošča zgornja meja bound z odstranjevanjem disjunktnih premic. Ob 45-kapi uporabimo njeno oceno s cenami in po potrebi še natančni score. Na nivoju i da score največje možno število nepokritih mest sᵢ po dᵢ izbrisih. Potrebujemo

    ∑ max(0,zᵢ−sᵢ) ≤ 42 + ∑(tᵢ−dᵢ) + ∑zᵢ − 103.

Pri (18,18,9) je v vseh preživelih razporeditvah d₂=0 in desna stran nič, zato lahko najprej preverimo mali nivo. Vse razporeditve odpadejo. [Izpis](rezultati/delta103.txt).

## Zakaj poleg 43 ni 41

Predpostavimo oddaljenost. Naj ima A velikost 45−d, kjer je d med 0 in 2. B in C naj imata največ 41 točk vsak. Če je v B kak 18-rez ali več, iz njega izberemo 18 točk Y. Po [LICE](LICE.md) in tam preverjeni klasifikaciji vseh 18-kap zadostuje 20 tipov Y. Uporabimo isti pregled leg Y glede na starša P prvega sloja, z možnostjo neodvisnega premika B. To je skupaj 15.625.311 leg po obeh simetrijah.

Spremenimo cilj v [rez103.py](rez103.py). Potrebujemo |B|+|C|=58+d in |C|≥17+d. Funkcija screen uporablja enak argument za enkratne in dvakratne predstavitve kot v LICE, s pragovi 17, 18 in 19. Funkcija cases obnovi vse dopustne izbire do dveh izbrisanih točk in maske H prostih mest zunaj A+Y. Dobimo 890.163 leg po prvem filtru in skupaj 1.924.066 izbir lege in izbrisov.

V vsakem vozlišču vodimo seznama L za možne točke B in H za možne točke −C. Potrebujemo vsaj m=58+d−|H| točk B. Začetni L izpusti zaključke sekant Y. Vključitev b stane izgubo (A+b)∩H. Dopustna izguba je največ |H|−17−d. Pri proračunu nič ali ena isti test izvedemo najprej v obratni smeri. Za vsak z v H označimo vse b iz z−A. Če ni dovolj točk b, označenih največ toliko krat, kolikor dopušča proračun, veja odpade.

V walk izločimo predrage kandidate in izbiramo po padajoči ceni. Ob vključitvi takoj zmanjšamo H in ponovno filtriramo. Izbrani b ostane med kandidati, njegova izguba je po tem nič. Ob izključitvi ga odstranimo iz L. Izračun sme pozabiti obveznost izbire b, saj to poveča množico rešitev. Zahtevamo dovolj točk tudi po vsaki izgubi. Ko nimamo več pozitivnih cen, ustreza ena preostala dvojica seznamov vsem podizbiram. Dodatna testa sta naslednja.

* Za vsak v z Y ⊆ v−P je polna kapa s sloji P, v−P, −v+S prava 112-kapa. Te v najdemo iz vseh 45 partnerjev prve točke Y. Če je v L zunaj v−P in v H zunaj v+S skupaj manj kot 20 točk, bi bil presek z njo vsaj 84.
* Za poljuben v je v oddaljeni kapi |B∩(v−P)| ≤ 25+d. Sicer po odstranitvi d točk ostane vsaj 26 parov z vsoto v, v nasprotju z [omejitvijo prečnih parov](SEKANTE.md). Če je zunaj v−P v seznamu L manj kot m−25−d mest, veja odpade. Na koncu testiramo vseh 243 vrednosti v. Za to ni potrebno, da je Y podmnožica v−P.

[Izpis](rezultati/rez103.txt) da 67.007.007 rekurzivnih vozlišč. Zadnji test na poljubnem v zapre 416 listov. Prav tu prvi poskus s testiranjem samo tistih zrcal, ki pokrivajo Y, ni zadoščal. Noben list ne ostane odprt.

Po zamenjavi B in C je v obeh največji štirirazsežni rez velik največ **17**. Vsaka 41-kapa ima rez z vsaj 18 točkami. To sledi iz primerov v [LICE](LICE.md) in pri podkapi P tudi iz spodnjega pregleda za 40. Zato pri a≥43 velja b≤40. S tem je prvi pogoj v oddaljeni kapi nemogoč.

## Dve smeri s 45 točkami

Naj b in b′ označujeta drugi največji velikosti v dveh smereh s prvim slojem 45. Za oddaljeno kapo sta obe do 40. Razrežimo kapo po obeh smereh v mrežo 3 × 3, z obema 45-rezoma v prvi vrstici in prvem stolpcu. Izven prvega stolpca v prvi vrstici ne more biti 18, saj bi to pomenilo 18-rez v manjšem sloju druge smeri. Zato ima prva vrstica profil (15,15,15), ker je druga možnost (18,18,9). Prav tako prvi stolpec.

Zadnja vrstica je velika 58−b. Po odvzemu 15 v prvem stolpcu ji ostane skupaj 43−b. V drugem največjem stolpcu je od prve vrstice 15, od druge največ 17 in od zadnje največ 43−b. Torej

    b + b′ ≤ 75.

To že izključi dve smeri (45,40,18). Za samo to izključitev je dovolj, da v obeh smereh vnaprej poznamo b=b′=40, brez uporabe rezultata za par dveh slojev od 42.

## Zakaj bližnja kapa pokaže vsaj en znak

[Znak103](znak103.py) najprej uporabi histogram vsakega od 18 razredov z eno zunanjo točko prek naboj.ones. Vsi imajo prvi znak v vsaj šestih smereh. Za podkape 112-kape obravnavamo vse možne izbire devetih izbrisov.

V 56 posebnih smereh ima 112-kapa profil (22,45,45) z malim slojem skozi središče. V drugih je največ 40, zato tam noben od znakov ne nastane. Overitelj preveri, da je vsaka točka na 11 malih slojih in vsak par na vsaj dveh. Če je u število izbrisov v malem sloju, je po 56 smereh

    ∑u = 99,     ∑ binom(u,2) ≥ 72.

Če bi bil u vedno do 2, bi bila druga vsota največ 99/2. Izberimo torej smer z u≥3. Naj bosta i≤j izbrisa na velikih straneh. Odsotnost prvega znaka pomeni, da ni niti j≤3 niti i≤2 in j≤4. Ker je i+j≤6, ostanejo za (u,i,j) le (3,0,6), (3,1,5), (4,0,5).

Vsako izbrano posebno smer smemo zapisati kot S,P,−P. Središče premaknemo v nič, 45-kapo v stranskem sloju afino normiramo, isti linearni del in nasprotni premik uporabimo na drugem stranskem sloju. To je dovoljeno s strigom po prvi koordinati. Strani sta nasprotni in srednji sloj zapolni vseh 22 manjkajočih razlik. Prvi trije izbrisi v S imajo do simetrij iz spomin.auto devet predstavnikov. Vsaka uporabljena simetrija je linearni del afine simetrije P, zato deluje na S in se z ustreznim strigom razširi na polno kapo. Pri u=4 izberemo poljubne tri izmed štirih.

Na strani z več izbrisi vzamemo prve tri po vrstnem redu modela. Zadnji trije izbrisi tvorijo eno od treh družin. V prvi družini so vsi na isti strani, v drugi sta dva na tej in eden na nasprotni strani, v tretji sta dva na tej strani in eden v S. Za vsako smer in za vsak možen prispevek začetnih šestih točk v obeh stranskih slojih pripravimo bitno masko vseh zadnjih trojic, ki se še izognejo prvemu znaku. Presek vseh 56 mask in končna kontrola vrstnega reda ter različnosti točk pokrijeta vse možnosti.

| Družina | Začetki | Končne trojice na začetek | Preostali zapisi |
|---|---:|---:|---:|
| 6 | 127.710 | 14.190 | 2 |
| 5+1 | 127.710 | 44.550 | 2 |
| 5+0 | 127.710 | 21.780 | 21 |

Teh 25 zapisov še ni seznam različnih razredov. Vsak ima natanko dve smeri z (u,i,j)=(3,0,6). Izberemo eno teh smeri na novo. Po isti normalizaciji mora biti rezultat med prvima dvema zapisoma. Funkcija bridge na šestih neodvisnih vektorjih določi linearno preslikavo med njima. Preveri vseh 729 različnih linearnih kombinacij, sliko vseh 112 točk in sliko vseh devetih izbrisov. Izrecno preveri tudi datoteko [izjema103.txt](izjema103.txt). Vsi zapisi imajo natanko šest smeri (45,40,18). To dokazuje obstoj in enoličnost izjeme ter drugo smer merila. [Izpis](rezultati/znak103.txt).

## Kaj to pomeni za Carbonov profil (44,40,19)

Pri tem profilu je bližina enakovredna obstoju vsaj enega 18-reza v sloju velikosti 40. Za oddaljeno kapo smo ga zgoraj izključili. Bližnja ima v staršu v tej smeri profil (45,45,22), ker bi druga vrsta profila tudi po dodatku ene točke imela največ 41 točk na nivoju. Pri eni zunanji točki je treba odstraniti natanko eno krajišče vsake od desetih disjunktnih sekant skoznjo. Če bi bila dodana v stranski sloj, bi v njem odstranili natanko pet točk, ker ima zunanja točka pet notranjih sekant 45-kape. Ostalo bi 41 točk. Če je dodana v srednji sloj zunaj središča, ima v njem eno notranjo sekanto, saj ima S pri vsaki točki zunaj S in 0 eno sekanto. Središče polne kape je izključeno že zaradi 56 sekant. V malem sloju bi torej ostalo 22 točk. Oboje je v nasprotju s profilom. Zato je K podkapa polne kape. Vsakih 40 točk iz 45-kape ima vsaj štiri 18-reze, kar faces40 preveri na vseh 1.221.759 izbirah.

Za iskalni LP v veji oddaljene 103-kape je mogoče odslej zahtevati maksimum 17 v obeh manjših vrsticah pri a≥43 in enako preveriti v vseh prečnih smereh. Profil (44,40,19) sam po sebi še ni izključen. Poskus z običajnimi linearnimi cenami zgolj iz tega pogoja ni dal izključitve. Za ta rezultat tudi nisem ponovil celotnega Carbonovega LP.

## Linearna oblika in ostrejša omejitev za dve smeri

Naj m šteje smeri prvega pogoja in n smeri s profilom (45,40,18). Potem je

    6m + n ≤ 1 za oddaljeno kapo,
    6m + n ≥ 6 za bližnjo kapo.

Za preizkus na celotnem histogramu uporabimo funkcijo score103 v [rob103.py](rob103.py). Njena domena so histogrami **dejanskih** 103-kap. Praznina 2 do 5 se ne prenese na konveksne kombinacije obeh družin. V LP za oddaljeno kapo se lahko neposredno zahteva m=0 in n≤1. [Neodvisno štetje na sedmih pričah](rezultati/rob103.txt) da za izjema103 vrednost 6 iz (m,n)=(0,6) in za energija103 prav tako 6 iz (1,0). Za zgled (44,40,19) iz ODMEV je rezultat 72.

Kratki dokaz b+b′≤75 pri dveh prvih slojih po 45 lahko še izostrimo. Pregledamo vse mreže dveh smeri s prvima velikostma a,d≥43. Prvi dve trojici po nivojih prve vrstice in prvega stolpca morata biti podprofila (18,18,9) ali (15,15,15) z isto začetno celico, preostali vnosi do 17. Ko predpišemo drugi velikosti b,e in osrednjo celico x, so ostale celice določene.

    i   j   k
    m   x   y
    n   z   w

Tu m in n pomenita lokalni velikosti celic. V obeh diagonalnih razporeditvah uveljavimo fits5 za posamezne premice, kapaciteto 45 in že dokazane omejitve za celotno smer. To pokrije vse dejanske pare smeri, saj je vsaka permutacija treh nivojev afina. Funkcija grid izračuna zgornje meje za b+e.

| a | d | b+e največ |
|---:|---:|---:|
| 43 | 45 | 75 |
| 44 | 45 | 74 |
| 45 | 45 | 73 |

Pri a=d=44 in b+e≥77 mora biti v skupni celici natanko 18 točk. Tako se na primer ob dveh profilih (44,40,19) oba 44-reza sekata prav v 18-kapi. O dosegljivosti teh kombinacij ne sklepam. Isti overitelj preveri še števila notranjih sekant S in P ter 44 histogramov velikosti 41 iz tipi41.py.
