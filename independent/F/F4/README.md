# F4 ter ponovni dokaz F1 in F2 v F₃⁶

**F4 — DOKAZANO za vseh pet velikosti. F1 — DOKAZANO. F2 — DOKAZANO.** Vse tri ugotovitve veljajo po umiku prejšnje premise. Izračun za F2 da močnejšo spodnjo mejo 102 za velikost preseka s primerno 112-kapo. Zahtevana meja za bližnjo kapo je 84.

## 1. Odvisnosti in obseg

Kot začetni korak uporabim v nalogi podani [Thackerayjev izrek 3.9, arXiv:2206.09804](https://arxiv.org/abs/2206.09804), po katerem je vsaka 110-kapa vsebovana v 112-kapi. Uporabljam še podane vrednosti a(4) = 20, a(5) = 45 in a(6) = 112 ter svoj prejšnji katalog petdimenzionalnih kap z vsaj 40 točkami. Edina potrebna vsebinska lastnost kataloga je popolnost do afine ekvivalence. V tem nadaljevanju je bila ta razvrstitev izrecno dovoljena. Vse izpeljave iz kataloga sem znova preveril. Razvrstitve same od začetka nisem ponavljal. Enoličnost 112-kape ni potrebna. V dokazu ni predpostavk o sedmi dimenziji.

Prejšnja predpostavka za velikosti od 105 navzgor je umaknjena. V novi verigi trditev o 105 točkah prvič dobimo po končanem koraku za 106. Za vsak n od 109 do 104 dokazujem, da je **vsako n-kapo mogoče povečati za eno točko**. Ta del računa je neodvisen od izreka o 110 točkah. Izrek pride na vrsto šele pri sklepu o vsebovanosti. Za vsak n vzamem dokazano vsebovanost pri n+1 in jo uporabim na dobljeni večji kapi. Pri 103 je potreben še korak z zamenjavo točke.

| Korak | Za sklep potrebujem | Na novo izračunano |
|---|---|---|
| F4, 109 | izrek za 110 | oba momenta, pozitivni profili, celoštevilska meja, pari pri (43,17), pregled listov |
| F4, 108 | F4 za 109 | oba momenta, novi profili in meja, vsi pari pri (42,17), pregled listov |
| F4, 107 | F4 za 108 | oba momenta, novi profili in meja, ločen pregled istih položajev pri novi ciljni velikosti |
| F4, 106 | F4 za 107 | oba momenta, člen s težiščem, meja in pari pri (42,16), še druga meja in kontrolni pregled pri (41,16) |
| F4, 105 | F4 za 106 | oba momenta, novi profili in meja, pari pri (41,16) v skupnem zagonu za 105 in 106 |
| F1, 104 | F4 za 105 | oba momenta, profil s težiščem, dva izračuna meje, nov pregled parov in razširitev |
| F2, 103 | ponovno dokazana F1, torej F4 in izrek za 110 | oba momenta, težišče, 13 porazdelitev, 25 lokalnih potrdil, nov pregled parov, razširitev in zamenjav |

Zapis (T,d₀) v tabeli pomeni spodnjo mejo za velikost obeh prerezov in spodnjo mejo za velikost njunega skupnega dela na kapi. Naslednja razdelka dokazujeta, da tak par vedno obstaja. Nato ga uporabim pri izčrpnem iskanju.

## 2. Momenta in štetje prerezov

Naj ima kapa V velikost n v prostoru z q = 3ᵐ točkami. Smer je par nasprotnih neničelnih normal. Za velikosti prerezov a,b,c v eni smeri določim

- e = a²+b²+c²−ab−bc−ca,
- z = (3a−n)(3b−n)(n−3c)/2.

Obe količini sta simetrični. Za primitivni tretji koren enote ω in normalo u pišem F(u) = ∑_{x∈V} ω^(u·x). Če prereze označimo po vrednostih 0,1,2, je F(u) = a+ωb+ω²c. Množenje da |F(u)|² = e in −Re(F(u)³) = z. Vsota ω^(u·y) po vseh u je q za y = 0, sicer je 0, ker se po vsaj eni koordinati pojavi faktor 1+ω+ω². Razvitje kvadrata modula šteje urejene pare z x = y, razvitje tretje potence pa urejene trojice z vsoto nič. Pri kapi so edine take trojice (x,x,x), saj enakost dveh točk prisili tudi tretjo. Po odštetju prispevka pri u = 0 in deljenju z 2 dobimo

**E(n,q) = ∑ e = n(q−n)/2,  Z(n,q) = ∑ z = n(n²−q)/2.**

Pri q = 729 je 364 smeri. Če 3 ne deli n, v polju izračunam t = n⁻¹∑_{x∈V} x. Število h je velikost prereza skozi t. Preostala prereza imata enako velikost modulo 3, saj po premiku t v izhodišče vsota vrednosti normale izgine. To tudi enolično določa h iz neurejenega profila, ker vse tri velikosti ne morejo biti skladne in tudi ne vse tri različnih ostankov. Za vsako x ≠ t je 121 smeri, kjer sta x in t v istem prerezu, ker je anihilator razlike petrazsežen. Za x = t jih je 364. Torej

**∑(3h−n) = −n + 729 · 1[t∈V].**

Za 108 in 105 težišče v tej obliki ni definirano. Tam je njegov koeficient nič.

### 2.1 Izbira uteži in meje

V vsaki smeri uporabim g = A z − B e + C(3h−n) + K, kjer je C ≥ 0. Zato je ∑ g ≥ G = A Z − B E − C n + 364 K. S P označim vsoto pozitivnih g. Če primernega para ni, dobim spodaj izračunano zgornjo mejo U za P. Ker je P ≥ ∑ g, je G > U protislovje.

| n | T | d₀ | (A,B,C,K) | E | Z | G | U | G−U |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 109 | 43 | 17 | (1,17,0,0) | 33 790 | 607 784 | 33 354 | 17 202 | 16 152 |
| 108 | 42 | 17 | (1,15,0,0) | 33 534 | 590 490 | 87 480 | 30 348 | 57 132 |
| 107 | 42 | 17 | (1,16,0,0) | 33 277 | 573 520 | 41 088 | 25 320 | 15 768 |
| 106 | 42 | 16 | (1,16,9,−1) | 33 019 | 556 871 | 27 249 | 20 601 | 6 648 |
| 105 | 41 | 16 | (1,15,0,0) | 32 760 | 540 540 | 49 140 | 20 250 | 28 890 |
| 104 | 41 | 16 | (1,15,9,32) | 32 500 | 524 524 | 47 736 | 26 433 | 21 303 |
| 106, kontrola | 41 | 16 | (1,14,0,0) | 33 019 | 556 871 | 94 605 | 19 440 | 75 165 |
| 103 | 41 | 16 | (16,255,144,−17) | 32 239 | 508 820 | −100 845 | razdelek 3 | razdelek 3 |

Pri 104 enostavna izbira z−16e da samo G = 4 524 in U = 20 703. Pri 105 z izbrano utežjo ne uspe zaostritev na d₀ = 17. To sta omejitvi poskusnega štetja v [meje.log](rezultati/meje.log). Za 103 je G celo negativen, zato uporabim ločeno potrdilo. Pri 109–104 lokalnih potrdil iz razdelka 3 ne potrebujem.

### 2.2 Zakaj zgornja meja velja

Vzemimo poljubno podmnožico smeri s pozitivnim g. V vsaki izberemo vse hiperravnine z vsaj T točkami kape. Pri vseh uporabljenih utežeh pregled vseh trojic 45 ≥ a ≥ b ≥ c ≥ 0, a+b+c = n, potrdi, da v vsaki taki smeri izberemo eno ali dve. Naj bo m njihovo skupno število, s vsota velikosti, w število urejenih parov različnih izbranih vzporednih hiperravnin. Za točko x kape označimo z rₓ število izbranih hiperravnin, ki jo vsebujejo. Če iskanega para ni, velja za j = ⌊s/n⌋

**2js − n j(j+1) ≤ ∑ rₓ(rₓ−1) ≤ (d₀−1)(m(m−1)−w).** (1)

Leva stran sledi iz (rₓ−j)(rₓ−j−1) ≥ 0 in ∑ rₓ = s. Desna šteje preseke urejenih parov. Vzporedni pari nimajo skupnih točk. Še iz ∑(rₓ−s/n)² ≥ 0 in Tm ≤ s ≤ 45m dobimo

(Tm)²/n − 45m ≤ s²/n − s ≤ (d₀−1)m(m−1),

zato m ≤ ⌊n(46−d₀)/(T²−n(d₀−1))⌋. Imenovalec je pri vseh vrsticah pozitiven.

V [potrdilo.py](potrdilo.py) funkcija `bound` združi profile po številu k in skupni velikosti l izbranih prerezov v smeri. V razredu obdrži največji g. Po potrebi prej izloči g nad predpisano mejo. Razrede uredi padajoče po (g,a,b). Začne s stanjem (0,0,0) vrednosti 0. Vsaka dodana smer spremeni stanje (m,s,w) za (k,l,k(k−1)) in vrednost poveča za g. Za vsak razred dopusti nič ali več ponovitev ter pri vsakem vmesnem koraku preveri (1). Za vsako stanje po končanem razredu zadošča največja vrednost, ker so nadaljnji prehodi odvisni le od stanja.

Vsako dejansko družino lahko uredimo po teh razredih. Vsak začetni del je spet podmnožica in zanj velja (1). Tudi če poznejša večkratnost spet izpolni (1), je po prvi kršitvi pri istem začetku nemogoča. Zamenjava g z največjim v razredu ohrani stanja in lahko vsoto le poveča. Največja dosežena vrednost je torej zgornja meja. To dokazuje vse vrstice s pozitivno razliko v tabeli. [Surovi izpis](rezultati/potrdilo.log) vsebuje števila stanj, pozitivnih profilov in čase.

## 3. Obstoj para pri 103 točkah

Tu je n = 103, T = 41, d₀ = 16 in L = 10⁷. Predpostavimo, da ustreznega para ni. V [dual.json](rezultati/dual.json) so samo koeficienti. Prvi seznam vsebuje vrstice (a,b,λ₁,…,λ₆), drugi (F₀,F₁,F₂,u,v). [dokaz.py](dokaz.py) jih je ponovno poiskal z linearnim programiranjem in zaokrožil na cela števila. Veljavnost sledi iz ločenega celoštevilskega preverjanja v [potrdilo.py](potrdilo.py). V tem preverjanju koeficienti lahko izvirajo iz poljubnega vira, saj se zanje vse neenačbe izračunajo na novo.

### 3.1 Obstaja smer z g > 0

Če je t v kapi, je ∑ g = G+144·729 = 4 131 > 0. Če je zunaj, je ∑ g = G. Kvadratna forma na normalah je

Q(u) = ∑_{x∈V} (u·(x−t))² = n−h v F₃.

Vsaka neničelna vrednost pred kvadriranjem prispeva 1. Forma je enaka na u in −u. Diagonalizacijo dobimo induktivno. Če je forma neničelna, izberemo v z Q(v) ≠ 0 in s polarno bilinearno formo B(x,y) = (Q(x+y)−Q(x)−Q(y))/2 odcepimo smer v, tako da od x odštejemo v·B(x,v)/Q(v). Nadaljujemo na pravokotnem podprostoru. Ničelni ostanek da ničle na diagonali. Koeficienti so zato 1, −1 in 0 v nekem vrstnem redu. Obrnljiva zamenjava koordinat permutira smeri. Za vse r,s ≥ 0 z r+s ≤ 6 preštejem vrednosti na predstavnikih smeri za diagonalo z r enicami, s negativnimi enicami in ostalimi ničlami. Dobim 13 različnih trojic F = (F₀,F₁,F₂).

Če so vsi g ≤ 0, za vsako F vzamem njena u,v iz potrdila in za vsak j izračunam

wⱼ = max { Lg − u e − v(3h−n) | g ≤ 0, n−h ≡ j (mod 3) }.

Maksimum teče po vseh številčnih profilih omenjene velikosti. Seštevanje bi dalo

L G ≤ u E − v n + ∑ⱼ Fⱼ wⱼ.

Funkcija `check_q` izračuna levo stran minus desno. Vseh 13 razlik je pozitivnih, najmanjša je 49 992 201. To je protislovje.

### 3.2 Lokalno potrdilo

Izberem smer z največjim g₀ > 0 in označim njene tri plasti kot A,B,C velikosti a ≥ b ≥ c. Obstaja 25 možnih številčnih profilov. V dinamiki iz razdelka 2.2 obdržim samo pozitivne g ≤ g₀. Od tako dobljene zgornje meje odštejem g₀, s čimer dobim U za preostanek P−g₀.

Postavim A,B,C na ravni 0,1,−1. Vsaka od 121 smeri v petih koordinatah da tri smeri v šestih, ko normalo razširimo z enim od treh zadnjih koeficientov. Tako zajamemo vseh 363 preostalih smeri natanko enkrat. V izbrani petdimenzionalni smeri naj bodo X,Y,Z števila točk na treh ravneh v A,B,C. Za vsako i,j ∈ F₃ so velikosti presekov v treh razširjenih smereh

H[j,i] = X[i] + Y[i+j] + Z[i−j].

Vsi členi X,Y,Z so med 0 in 20. X uredim padajoče, saj afine permutacije treh ravni dajo vseh šest permutacij. Nato lahko ciklično premaknem Y, če za nasprotno število premaknem Z in preimenujem j. Zadoščata dve orientaciji Y. Pregledam vse označene Z. Za X vzamem vse profile iz kataloga za a. Pri b ≥ 40 vzamem za Y vse profile iz kataloga za b, pri b < 40 vse številčne možnosti. Za Z zadoščajo vse številčne možnosti z vsoto c.

Odvržem razporeditve, v katerih kak H[j,i] > 45 ali g(H[j]) > g₀. Če je H[j,i] ≥ 41, mora biti X[i] ≤ 15, saj sicer dobimo iskani par z A. Analogno pri b ≥ 41 zahtevam Y[i+j] ≤ 15. Za vsako preostalo razporeditev določim

- K = (e(Y), z(Y), e(Z), z(Z), ∑ⱼ e(H[j]), ∑ⱼ g(H[j])),
- p = ∑ⱼ max(0,g(H[j])).

Po seštevanju po 121 smereh se prvih pet komponent ujema s prvimi petimi komponentami vektorja

T′ = (E(b,243), Z(b,243), E(c,243), Z(c,243), E(n,729)−e(a,b,c), G−g₀).

Zadnja komponenta vsote je vsaj zadnja komponenta T′. To so ravno momentne identitete za B,C in za V z odšteto izbrano smerjo. Za vektor λ iz potrdila preverim λ₆ ≥ 0 in za vsak X izračunam

m(X) = min { Lp − λ·K | dopustni Y,Z pri X }.

Spekter plasti A je seznam večkratnosti s(X) njenih 121 profilov. Če v njem nastopa X brez dopustne razporeditve, je tak spekter nemogoč. Sicer iz definicije minimuma za vsak realiziran spekter sledi

**LU ≥ L(P−g₀) ≥ λ·T′ + ∑_X s(X)m(X).**

Funkcija `check_local` pri vseh 25 možnih izbranih profilih preveri vse spektre A. Pri a = 42 ima 1 od 4 spektrov nemogoč X, pri a = 41 so taki 3 od 44. V vseh preostalih primerih je desna stran strogo večja od LU. Najmanjša razlika je 93 972 447 pri (45,43,15). Protislovje zaključi dokaz para.

[Izpis iskanja koeficientov](rezultati/novi_dual.log) in [celoštevilsko preverjanje](rezultati/potrdilo.log) navajata podrobnosti. Prvi program združi enake možnosti, drugi prešteje razporeditve pred združevanjem. Šibkejši poskus [poskus.py](poskus.py) je kontroliral (1) samo po zaključku celotnega razreda. Pri (45,43,15) je dobil U = 195 372 in razliko −33 926 027 553, zato se je ustavil pri preverjanju pozitivnosti. [Poskusni izpis](rezultati/poskus.log) je priložen zaradi sledljivosti. Pri nujni kontroli vseh začetnih delov iz razdelka 2.2 dobimo U = 191 970 in potrdilo uspe. Šibkejša meja sama ne pove nič o obstoju protiprimera.

## 4. Prehod od dveh prerezov do vseh njunih položajev

Izmed ustreznih parov hiperravnin različnih smeri izberem enega z največjo vsoto velikosti prerezov. Od tu naprej njuni velikosti označujem z a ≤ b. V koordinatah (x,s,t) ∈ F₃⁴ × F₃ × F₃ sta hiperravnini t = 0 in s = 0. Tako izbiro dopušča neodvisnost normal. Osnovni prerez v celici (0,0) je D velikosti d ≥ d₀. Ostali štirje prerezi na oseh so Pₛ v (s,0) in Qₜ v (0,t) za s,t ≠ 0. Vsi so podmnožice F₃⁴.

### 4.1 Zakaj so zajeti vsi položaji

V [katalog.txt](rezultati/katalog.txt) je 6 620 predstavnikov. Po vrsti od velikosti 40 do 45 jih je 6 326, 258, 30, 4, 1, 1. Za samo združevanje potrebujemo zadnjih 294, za lokalni dokaz so potrebni tudi spektri 40-kap. Točka je zapisana kot ∑ᵢ xᵢ3ⁱ z i od 0 naprej. [jedra.cpp](jedra.cpp) za vsako kapo pregleda vseh 121 smeri in v vsaki vse tri ravni. V posamezni ravni koordinate z neničelnim koeficientom v normali ni treba hraniti, ker jo raven in druge koordinate enolično določajo. Z isto afino spremembo štirih koordinat na vseh ravneh preslikam skupni prerez na predstavnika D iz [stiri.txt](rezultati/stiri.txt). Ta datoteka služi za izbiro oznak. Program zahteva uspešno ujemanje za vsak prerez z d ≥ 16.

Vsaka taka množica D afino razpenja štiri dimenzije. V treh dimenzijah je 13 smeri premic in v vsaki ima k-kapa največ ⌊k/2⌋ parov, ker se pari iste smeri ne morejo dotikati. Torej k(k−1)/2 ≤ 13k/2 in k ≤ 14. V [geom.hpp](geom.hpp) funkcija `isos` izbere afino bazo iz D in poskusi vse neodvisne slike te baze. Filtrira le z invariantami, ki štejejo pare iste smeri in pare z isto tretjo točko, ter s pripadajočimi urejenimi seznami. Tudi ujemanje zgoščenih vrednosti privede do pregleda dejanske preslikave na vseh točkah. Spregled preslikave zaradi trka zgoščenih vrednosti tako ni mogoč. Vse identifikacije z D se od ene najdene razlikujejo za avtomorfizem D. Za predstavnika se obdelajo vse.

Preostali spremembi sta zamenjava obeh stranskih ravni in nasprotna premika za v in −v. V skupnem prostoru sta izbiri za obe osi neodvisni, saj lahko x nadomestimo z x+sv+tw ter neodvisno spreminjamo predznaka s,t. Večjo stransko množico postavim na prvo stran in jo premaknem skozi 0 na vse načine. Pri enakih velikostih preverim oba vrstna reda. Najmanjši zapis je enak za vse te izbire. Po delovanju celotne grupe avtomorfizmov D dobim orbito normaliziranih zapisov.

Orbite so urejene po padajoči velikosti kape. Pri paru lahko manjšo kapo s skupnim avtomorfizmom D prevedem na prvi zapis njene orbite. Za drugo preizkusim vse zapise prejšnjih orbit in njene lastne orbite. Pri enako velikih kapah po potrebi zamenjam osi, da je prva iz poznejše orbite. Tako vsak par nastopi vsaj enkrat. Štetja so števila obravnavanih položajev in listov z morebitnimi ponovitvami.


### 4.2 Dodatna kontrola s štetjem označenih objektov

Program [nadzor.cpp](nadzor.cpp) ima svojo tabelo aritmetike in svoj postopek za štetje avtomorfizmov. Sliko afine baze gradi po eni točki. Na vsakem že določenem podprostoru preveri pripadnost kapi in število sekant skozi vsako točko. Vsak avtomorfizem ohrani ti količini. Na koncu je določena preslikava celotnega prostora. Za petdimenzionalne kape je razpenjanje zagotovljeno z a(4) = 20.

Za vseh 25 parov (h,d) z 41 ≤ h ≤ 45 in 16 ≤ d ≤ 20 preštejem vse označene pare (kapa velikosti h, hiperravnina s prerezom velikosti d) v F₃⁵. Naj bo Aₘ = 3ᵐ ∏_{i=0}^{m−1}(3ᵐ−3ⁱ), saj izbiramo izhodišče in po vrsti vektorje izven dosedanjega razpona. Razred kape C ima Aₘ/|Aut(C)| različnih slik, ker dve afini preslikavi dasta isto sliko natanko tedaj, ko se razlikujeta za avtomorfizem C.

1. Za vsako petdimenzionalno predstavnico velikosti h preštejem hiperravnine s prerezom velikosti d in rezultat pomnožim z A₅/|Aut(C)|.
2. Po drugi poti izberem eno od 363 hiperravnin in v njej sliko D. Za vsako vrstico pripadajoče tabele s skupno velikostjo h preverim, da je kapa, da je zapis normaliziran in da ni podvojen. Za isti D je možnih 81 nasprotnih premikov. Vsak da drugačno kapo, ker neničeln translacijski stabilizator neprazne stranske plasti vsili celo premico. Po zamenjavi stranic dobimo še 81 slik, razen če sta plasti enako veliki in se zamenjani zapis normalizira na isti zapis. Vsak zapis zato prispeva 363 · A₄/|Aut(D)| krat 81 ali 162. Dveh ekvivalentnih predstavnikov D z uporabljenimi vrsticami ne more biti, saj pri enakem ključu `jedra.cpp` vedno izbere prvega izomorfnega.

Obe vsoti se za vsako (h,d) ujemata do enote. Primer pri (41,16) je 997 235 878 360 962 240 na obeh straneh. [nadzor.log](rezultati/nadzor.log) hrani rede grup in števila po posameznih predstavnikih. [kontrola.log](rezultati/kontrola.log) vsebuje vseh 25 primerjav. [kontrola.py](kontrola.py) dodatno ponovno izračuna vseh 121 profilov vsake predstavnice, oba momenta ter vseh šest seznamov spektrov. Iz dolžin orbit ponovno določi števila parov in jih preveri po posameznem D v vseh sedmih dnevnikih.

| T in d₀ | d = 16 | d = 17 | d = 18 | d = 19 | d = 20 | Skupaj |
|---|---:|---:|---:|---:|---:|---:|
| 43 in 17 | izpuščeno | 2 400 | 28 710 | 0 | 0 | 31 110 |
| 42 in 17 | izpuščeno | 403 914 | 1 841 485 | 0 | 30 | 2 245 429 |
| 42 in 16 | 19 986 | 403 914 | 1 841 485 | 0 | 30 | 2 265 415 |
| 41 in 16 | 3 595 855 | 31 589 132 | 72 853 652 | 156 | 3 750 | 108 042 545 |

Pri pragu 43 je pred izločitvijo d = 16 še 55 drugih položajev. Tabela [jedra16.txt](rezultati/jedra16.txt) vsebuje tudi nepomembne položaje iz 40-kap. Njen [dnevnik](rezultati/jedra16.log) zato navaja večje vsote.

## 5. Dopolnjevanje štirih celic in razširitev

### 5.1 Varne meje

Potrebujemo še R = n−a−b+d točk v štirih celicah (s,t) z obema indeksoma neničelnima. Iz celice (s,t) izločim vse točke množice −P_{−s}−Q_{−t}. Vsaka je tretja točka para z osi. To so vse prepovedi zaradi dveh točk z osi, saj pari na isti osi ostajajo na njej. Pri vsaki uporabi naslednjih mej je izbrani par maksimalen po vsoti velikosti med pari s pragoma T,d₀.

- Vsaka celica ima največ 20 točk.
- Nasprotni celici skupaj z D sestavljata prerez v hiperravnini skozi skupno štirirazsežno ravnino. Preseči a točk bi pomenilo boljši par s prerezom velikosti b. Torej imata nasprotni celici skupaj največ a−d točk.
- Za vrstico s skozi Pₛ velikosti x velja meja b−x za drugi dve celici, če x ≥ d₀. Sicer velja 45−x. Res bi vrstica s skupno velikostjo nad b v prvem primeru z osjo velikosti a dala boljši par. Podobno ima stolpec skozi Qₜ velikosti y mejo a−y pri y ≥ d₀ in 45−y sicer.

Vsaka od treh razdelitev celic v dva para mora po teh mejah in razpoložljivih točkah dopustiti skupaj vsaj R točk. Če so za dano celico meje za tri pare, ki je ne vsebujejo, u,v,w, je v njej potrebnih vsaj max(0,⌈(2R−u−v−w)/2⌉) točk. Vsaka od drugih treh se namreč šteje dvakrat. Pri skupnem zagonu za 105 in 106 vstavim v R manjše število 105. Tako dobljeni potrebni pogoji veljajo za oba cilja.

### 5.2 Zakaj razvejitev pokrije vse rešitve

Program [iskanje.hpp](iskanje.hpp) obravnava pare točk v različnih preostalih celicah kot nezdružljive, če je tretja točka že na fiksnem delu. V isti vrstici je ta v Pₛ, v istem stolpcu v Qₜ, pri nasprotnih celicah v D. S tem so obravnavani vsi pari iz različnih celic, ker je pri vsaj eni različni neničelni koordinati vsota nič. Če so vse tri točke v preostalih celicah in sestavljajo premico, morajo biti torej vse v isti celici.

Za zgornjo mejo program uporabi disjunktne nezdružljive pare ali večje skupine paroma nezdružljivih točk, iz katerih lahko vzamemo največ eno točko. Med ostalimi točkami iste celice vsaka od najdenih disjunktnih premic zahteva vsaj en izpust. Funkcije `upperMatch`, `cover` in `capsBound` te skupine izbirajo požrešno. Vsaka tako dobljena ocena je veljavna, tudi če skupin ne najdemo največ. Če katera od nujnih mej odpove, veja ne vsebuje rešitve.

Sicer izberem točko nezdružljivega para in raziščem obe možnosti, vključitev in izpust. Pri vključitvi izbrišem vse nezdružljive sosede in mesta, ki bi skupaj s to točko in že sprejeto točko iste celice tvorila premico. Ko parov ni več, se enako razvejim ob morebitni notranji premici. Na njej sta vsaj dve še neopredeljeni točki, saj bi bila tretja sicer izločena ob vključitvi druge. Na vsakem koraku zmanjšam množico neopredeljenih točk. Vsaka možna ciljna kapa ostane v vsaj eni veji.

Če ni več ovir, vzamem vse preostale in sprejete točke skupaj s fiksnim delom. Dobim kapo W. Ta lahko preseže za iskano kapo določene meje. Zadošča, da je vsaka ciljna kapa X, ki je prišla do tega lista, podmnožica W. [veriga.cpp](veriga.cpp) preveri različnost točk in za vsak neurejeni par v W izračuna tretjo točko ter preveri, da je zunaj W. S tem hkrati označi vsa prepovedana mesta za enotočkovno razširitev.

### 5.3 Sklep na listih

Če je |W| > n, obstaja točka iz W ∖ X in jo lahko dodam. Uporabim le velikost n+1, tudi če ima W več točk. Če je |W| = n, je X = W. Neoznačena zunanja točka da neposredno razširitev. Pri vsaki velikosti od 109 do 104 je ta preizkus na vseh enako velikih listih uspel. S tem dobimo zaporedoma vsebovanost pri 109, 108, 107, 106, 105 in 104.

Pri n = 103 in neuspešni neposredni razširitvi preštejem za vsako zunanje mesto z pare v X s tretjo točko z. Če je tak par en sam, postane z dovoljeno po izbrisu enega njegovega krajišča x. Poiščem dve različni taki mesti y,z za isti x in preverim še −y−z ∉ X ∖ {x}. Potem je (X ∖ {x}) ∪ {y,z} 104-kapa. S tem so izključene vse premice z eno ali z obema novima točkama. Za vsak x program hrani eno prejšnje mesto. Že taka izbira je dala pričo v vseh potrebnih primerih. Če priče ne bi našel, bi list zapisal med nerešene. Po F1 je dobljena kapa v neki 112-kapi M in je |X ∩ M| ≥ 102 > 83. To dokazuje F2 brez predpostavke, da se vsaka 103-kapa da povečati za eno točko.

### 5.4 Dejanski izpisi

| n in dnevnik | Vsi listi | Večji od n | Točno n | Neposredno dodana točka pri enakosti | Zamenjava 1 za 2 | Nerešeni |
|---|---:|---:|---:|---:|---:|---:|
| [109](rezultati/v_109_109_43_17.log) | 210 | 172 | 38 | 38 | 0 | 0 |
| [108](rezultati/v_108_108_42_17.log) | 4 807 | 2 153 | 2 654 | 2 654 | 0 | 0 |
| [107](rezultati/v_107_107_42_17.log) | 103 639 | 13 291 | 90 348 | 90 348 | 0 | 0 |
| [106](rezultati/v_106_106_42_16.log) | 218 840 | 160 823 | 58 017 | 58 017 | 0 | 0 |
| [105](rezultati/v_105_106_41_16.log) | 3 131 419 | 843 197 | 2 288 222 | 2 288 222 | 0 | 0 |
| [104](rezultati/v_104_104_41_16.log) | 16 216 370 | 6 883 218 | 9 333 152 | 9 333 152 | 0 | 0 |
| [103](rezultati/v_103_103_41_16.log) | 37 890 108 | 32 013 864 | 5 876 244 | 5 859 688 | 16 556 | 0 |

Kontrolni pregled za 106 pri (41,16) v skupnem zagonu ima 459 017 listov velikosti 106 in 384 180 večjih. Vseh 459 017 je bilo neposredno razširljivih. Listi velikosti 105 pri tem cilju ne prispevajo. Kontrolnega pregleda ne prištevam še enkrat. Oba pregleda za 106 sta bila uspešna neodvisno glede izbire pragov.

Vrstica `STATS` po vrsti navaja število parov, preživele po osnovni diagonalni meji, po omejitvah velikosti, po disjunktnih premicah, po nezdružljivih nasprotnih parih, po začetni oceni s skupinami, nato število listov in število vozlišč rekurzije. Zadnji dve količini se nanašata na razvejitev. `LEAF` razčleni liste po velikosti. `END` vsebuje tudi število nerešenih in čas. Vsaka datoteka `odprti_*.txt` je prazna. Preverjanje dnevnikov ponavlja seštevke in nadzira pokritje orbit. Samo razvejitev ponovi ukaz za celoten zagon.


## 6. Ponovitev, izvor podatkov in čas

Vse relativne poti so podane glede na mapo F4. [Izvorna naloga](naloga.md) vsebuje spremenjeni seznam premis. Za polni račun sta potrebna Python 3.10 ali novejši in prevajalnik C++17 z OpenMP. Na tem računalniku sta bila uporabljena Python 3.12.10 ter Visual Studio 2022 Build Tools z nastavitvami iz [prevedi.cmd](prevedi.cmd). Za Linux je v skripti dodana veja g++, ki je v tem okolju nisem preskusil. Vsi dokazni zagoni morajo ohraniti preverjanja `assert`.

V čisti kopiji mape [ponovi.py](ponovi.py) zgradi novo tabelo in ponovi vseh sedem iskanj. Ustvari podmapo `zagon` ter vanjo shrani nove izpise. Izhaja iz dovoljenega kataloga, priloženih spektrov, oznak za D in celoštevilskih koeficientov, ki jih znova preveri. Vrstni red nalog je enak kot v tabeli rezultatov.

```powershell
python ponovi.py
```

Če je prisotna že izdelana tabela `rezultati/jedra16.txt` iz celotnega arhiva, lahko brez prevajanja in samo s standardno knjižnico Pythona ponovimo račun potrdil ter kontrolo shranjenih rezultatov.

```powershell
python ponovi.py --pregled
```

[Izpis preizkušenega krajšega ukaza](rezultati/pregled.log) vsebuje ponovljeno preverjanje. Postopek prebere shranjene dnevnike iskanja. Za samostojno reprodukcijo listov je treba izvesti polni račun. V tem nadaljevanju sem polni račun izvedel po korakih, nato sem preveril krajši ukaz. Za polni račun skupaj z branjem tabele zadošča približno 1 GB prostega prostora poleg datotek arhiva. Pomožna podmapa `tmp` je znotraj F4.

Podrobni ukazi, ki jih zajema polni račun, so spodaj. Programi v C++ pričakujejo trenutno mapo z imenikom `rezultati`. Pri ročnem zagonu uporabimo ločeno kopijo, ker se del izhodov zapisuje v ta imenik. [ponovi.py](ponovi.py) vse to že uredi in usmeri standardna izhoda v ločeni datoteki.

```powershell
New-Item -ItemType Directory -Force -Path .\tmp | Out-Null
$env:TEMP = (Resolve-Path .\tmp).Path
$env:TMP = $env:TEMP
$env:PYTHONDONTWRITEBYTECODE = '1'
.\prevedi.cmd jedra
.\prevedi.cmd veriga
.\prevedi.cmd nadzor
python potrdilo.py
$env:OMP_NUM_THREADS = '12'
.\build\jedra.exe 16 20
.\build\nadzor.exe
$env:OMP_NUM_THREADS = '10'
.\build\veriga.exe 109 109 43 17
.\build\veriga.exe 108 108 42 17
.\build\veriga.exe 107 107 42 17
$env:OMP_NUM_THREADS = '5'
.\build\veriga.exe 106 106 42 16
$env:OMP_NUM_THREADS = '11'
.\build\veriga.exe 105 106 41 16
$env:OMP_NUM_THREADS = '12'
.\build\veriga.exe 104 104 41 16
.\build\veriga.exe 103 103 41 16
```

Za ponovno iskanje koeficientov po želji v ločeni kopiji uporabimo `python dokaz.py make` in nato `python potrdilo.py`. Prvi ukaz prepiše `dual.json` ter potrebuje NumPy in SciPy. Drugi preveri izključno celoštevilske neenačbe. Različni koeficienti so sprejemljivi, če uspe preverjanje. Datoteki `dual.json` in `predhodni_dual.json` sta bili tukaj enaki. [Okolje in SHA-256](rezultati/okolje.log) izkazujejo tudi enakost ponovno izračunane tabele `jedra16.txt` s prvotno.

### 6.1 Izvor dovoljenega kataloga

V [vir5](vir5/) so moje prejšnje izvorne datoteke in surovi izpisi za nastanek kataloga. Iz te mape je [izvor.py](izvor.py) v tem nadaljevanju ponovno združil tri sezname s programom [vzorci.cpp](vzorci.cpp), izračunal vse razširitve ter še enkrat združil novi in priloženi katalog do afine ekvivalence. Prvi izračun je dal enak vrstni red in enake koordinate. Unija ima spet 6 620 razredov in vsi spektri so enaki. [Izpis združevanja](rezultati/izvor.log) se konča z `AFFINE UNION 6620 OK full_reclassification False`. Oznaka `False` pomeni uporabo že obstoječih treh delnih seznamov.

- `python izvor.py` ponovi prav to kontrolo iz treh delnih seznamov.
- `python izvor.py --vse` najprej znova izdela tudi delne sezname. Ta dodatna možnost obsega usklajene klice `stiri`, `visoki`, `petb 40 2 165` in `pet 40 165 913`. Ta del je bil opravljen v prvotni nalogi. Njegovi izpisi so v mapi vir5. Novi račun F4 ga uporablja kot dovoljeno razvrstitev. Oba načina ustvarita lastno podmapo v `tmp`.

Za orientacijo pri teh izpisih povzemam argument nastanka seznamov. Pri razsežnosti 4 vsaka kapa z vsaj 15 točkami po argumentu iz razdelka 4.1 razpenja prostor. [stiri.cpp](vir5/stiri.cpp) začne s standardno afino bazo in dodaja vse mogoče točke ter sproti odstranjuje afino ekvivalentne kape. Pri razsežnosti 5 zadošča začeti pri 40 točkah. Iz razdelka 2 je za neko smer z e > 0 nujno 203z ≥ 1357e. Kadar je e = 0, je namreč tudi z = 0. [Pregled profilov](vir5/profili5.txt) s [kodo](vir5/profili5.py) pri a ≥ b ≥ c da (a,b) = (16,16), (17,16–17), (18,15–18), (19,15–19) ali (20,15–20).

Pri a = 19,20 [visoki.cpp](vir5/visoki.cpp) za fiksno prvo plast preskuša relativne linearne položaje druge plasti do delovanja stabilizatorja prve, nato izbere tretjo iz komplementa negativnih vsot. Dve plasti je mogoče neodvisno premakniti z x ↦ x+u+sv, kjer s označuje plast. Pri a = 16,17,18 programa [petb.cpp](vir5/petb.cpp) in [pet.cpp](vir5/pet.cpp) izbereta najmanjšo možno oznako urejene razlike v tretji plasti pod delovanjem linearnih delov stabilizatorja prve. Nato pregledata vse tretje plasti, ki v tej normalizaciji vsebujejo ničlo in izbrano razliko, ter vse dopustne druge plasti. Različica z brisanjem točk pri proračunu k izbrisov nujno odstrani točko na več kot k preostalih premicah, ker so pari preostalih krajišč disjunktni. Druga možnost je razvejitev po prvi odstranjeni točki na nepokriti premici. Na koncu je vsaka večja kapa dosegljiva z zaporednimi enotočkovnimi razširitvami kake 40-kape. V tem postopku ni rezultata o kapah v razsežnosti 6.

### 6.2 Sled računanja

- V [rezultati](rezultati/) so vhodi, koeficienti, surovi izpisi in prazne datoteke za morebitne nerešene primere. [Seznam s kontrolnimi vsotami](SEZNAM.txt) zajema priložene datoteke razen arhivov in seznama samega. [paket.py](paket.py) izdela arhiva in ju preveri. Celotni vsebuje tudi 298 361 227 bajtov dolgo tabelo. V manjši različici je mogoče to tabelo ponovno izdelati s priloženo kodo.
- Priloženi so tudi razvojni izpisi. [meje.py](meje.py) in [poskus.py](poskus.py) sta opisana v razdelkih 2 in 3. Prvi bralnik [kontrola_poskus.py](kontrola_poskus.py) je v vrstici `LEAF` poskusil pretvoriti besedo `added` v število. [Surovo sporočilo](rezultati/kontrola_poskus.err) je ohranjeno. Popravljeni bralnik preveri oznaki stolpcev in nato prebere števila. [Končna kontrola](rezultati/kontrola.log) je uspela pri vseh sedmih dnevnikih.
- [Prevajalnik](rezultati/prevod_jedra.log) je pri pogoju `k <= (p.size()==q.size())` izpisal C4804. Desna stran se v tej primerjavi pretvori v 0 ali 1, zato je za različni velikosti en prehod, za enaki pa dva. Ta primera pokriva tudi ločeni pregled normalizacije v `nadzor.cpp`.
- Skupna izdelava tabele položajev je trajala 41,1921 s. Ponovno iskanje uteži za F1 in F2 skupaj s prvim preverjanjem je trajalo 4,3312 s. V ločenem preverjanju [potrdilo.log](rezultati/potrdilo.log) so časi po n navedeni spodaj. Dodatno dvojno štetje je trajalo 12,495 s in končna kontrola 2,6902 s. Ponovitev združevanja kataloga in preverjanje unije sta po prevajanju trajala 1,8966 s in 1,9280 s. Časi so izmerjeni stenski časi na AMD Ryzen 7 5700X. Nekatera opravila so se prekrivala.
- Vsota sedmih časov iskanja je 721,58166 s, od tega za F4 141,13566 s. Pri 105 je vštet tudi kontrolni pregled 106. V tabeli je pri 106 prikazan ločeni strožji zagon. Dodatna meja za 106 pri (41,16) je vzela 0,012080 s. Za nobeno zahtevano trditev ni ostal odprt strežniški izračun.

## 7. Končna tabela

| Trditev | Izid | Kako preverjeno | Celoštevilsko potrdilo | Iskanje po parih |
|---|---|---|---:|---:|
| F4, n = 109 | DOKAZANO | 31 110 položajev, povečanje na 110, izrek 3.9 | 0,008237 s | 3,70359 s |
| F4, n = 108 | DOKAZANO | 2 245 429 položajev, povečanje na 109 | 0,071964 s | 5,65793 s |
| F4, n = 107 | DOKAZANO | 2 245 429 položajev, povečanje na 108 | 0,031305 s | 5,45134 s |
| F4, n = 106 | DOKAZANO | 2 265 415 položajev, povečanje na 107 | 0,004232 s | 12,1788 s |
| F4, n = 105 | DOKAZANO | 108 042 545 položajev, povečanje na 106 | 0,008270 s | 114,144 s |
| F1, n = 104 | DOKAZANO | 108 042 545 položajev, povečanje na 105 in F4 | 0,006255 s | 251,979 s |
| F2, n = 103 | DOKAZANO | 108 042 545 položajev, F1 za 104-kapo z vsaj 102 skupnima točkama | 14,934779 s | 328,467 s |

## 8. Izpis git status

Iz korena repozitorija sem ukaz omejil na mapo tega nadaljevanja. [Surovi izpis](git-status.txt) pomeni, da nova mapa še ni dodana v indeks. Ničesar nisem potrdil ali objavil.

```text
git status --short -- ros/testi/X-20261220-neodvisno-f123/F4/
?? ros/testi/X-20261220-neodvisno-f123/F4/
```
