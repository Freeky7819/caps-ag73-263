# Vrzel med 34 in 46 sekantami

Naj bo K kapa v F₃⁶. Sekanta skozi p je neurejen par različnih točk x,y iz K s sredino p, torej x+y+p=0. Število takih parov označim z r(p). Kapa je oddaljena, če ima z vsako 112-kapo največ 83 skupnih točk.

**Izrek. Vsaka oddaljena 103- ali 104-kapa ima r(p) ≤ 34 za vsak p.** Za ta izrek uporabim klasifikacijo v petih razsežnostih, vključno s Thackerayjevo prilogo. Projektivnega izreka o 49-kapah, prejšnje meje 43 in dopolnitve NC105 ne potrebujem.

**Posledica.** V poljubni 103-kapi vrednosti od 35 do 45 niso mogoče. Če je kapa bližnja, ima po [PRESEK](PRESEK.md) vsaj 102 točki v neki 112-kapi. V središču njenih 56 parov ima zato vsaj 46 sekant. V vsakem drugem središču jih je največ ⌊3·103/4⌋−46=31 po [lemi o dveh odbojih](FAZA.md). Pri 104 bližina pomeni vsebovanost, v središču je vsaj 48 in drugje največ 30. Ta posledica dodatno uporabi prej dokazano presek in enoličnost 112-kape.

Za [P103](NUJNI103.md) torej zadošča dokaz, da ima vsaka 103-kapa nekje vsaj **35** sekant. Za protiprimer bi zadoščala 103-kapa, kjer jih povsod naštejemo največ 34. Nobene od teh dveh možnosti nisem dokazal. Iz dveh novih izrekov spodaj sledi, da bi morala vsaka 268-kapa v F₃⁷ vsebovati oddaljeno 103-podkapo v hiperravnini z obema lastnostma. Vseh 729 števil sekant bi bilo največ 34 in vsaj en petrazsežen rez bi imel najmanj 41 točk.

## Overitev in vhodi

    python -I -S -B -X utf8 sekante.py 6
    python -I -S -B -X utf8 veliki.py

[Prvi overitelj](sekante.py) bere [17 celoštevilskih cen](sekante.json), ponovno gradi geometrijske primere in preveri vsak korak. Šest je število delovnih procesov. [Izpis](rezultati/sekante.txt). [Drugi overitelj](veliki.py) ima [svoj certifikat](veliki.json) in [izpis](rezultati/veliki.txt). Oba sta samostojna, brez solverjev. Za iskanje cen sem uporabil SciPy/HiGHS. Cene seštejejo enakosti s poljubnimi utežmi in nenegativne količine z nenegativnimi utežmi. Če je lokalna kombinacija strogo negativna za vsak možen profil, je vsota nemogoča.

Iz [Thackerayjevega izreka 2.1 in preglednice](https://arxiv.org/abs/2206.09804v1) ter [klasifikacije 41-kap](https://arxiv.org/abs/2206.09719v1) prevzamem iste vhode kot v [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md). Vsaka kapa velikosti 42 do 45 je del 45-kape P ali izjemna 42-kapa Δ. Za 41 imam poleg podmnožic P še 34.594 zapisov z morebitnim ponavljanjem. Izčrpnost izvornega iskanja za zadnjo družino iz priloge je prevzeta. Za veliki.py zadošča le a(5) ≤ 45.

## Kaj je mogoče videti skozi središče

Dovolj je obravnavati 103 točke. Če je pri 104 nekje 35 ali več sekant, ohranimo poljubnih 35 parov in dopolnimo do 103 z drugimi točkami iz iste kape. Oddaljenost se ohrani.

V 103-kapi vzemimo p z r≥35 in ga prestavimo v nič. Potem 0 ni v K, r≤51. Enostavna priprava na petrazsežnih modelih da največ 10 sekant skozi katerokoli točko pri velikosti 41 ali 42 in največ 5 pri velikosti 43 do 45. Pri 41 s 40 točkami v P je dovolj že 5+1, pri drugih modelih štejemo vse pare. Zato v kateremkoli petrazsežnem sloju skozi p število parov nasprotnih točk ne presega 20, tudi če ima sloj največ 40 točk.

**Primer brez velikega stranskega sloja.** Predpostavimo, da vsak petrazsežni sloj mimo p vsebuje največ 40 točk. Vektorji K tvorijo r projektivnih smeri z obema predznakoma (D) in m=103−2r vektorjev v preostalih različnih smereh (U). D je projektivna kapa. Na premici skozi dve smeri D ni niti ene smeri U, ker lahko v netrivialni relaciji izberemo oba predznaka predstavnikov D.

Za vsako od 364 normal do predznaka naj bo d število smeri D v jedru, u,v,w pa števila vektorjev U na treh nivojih. Obrnemo predznak, da je v≤w. Profil za K je

    x=r−d+w,  y=r−d+v,  z=2d+u,    x≤40,  z≤45.

Če je z≥41, je d≤10, pri z≥43 pa d≤5. Uporabimo [Fourierjeva momenta](PRAG102.md) v in h za K ter h za U, ki je tudi afina kapa. Za i+j od 1 do 3 je

    ∑ C(d,i) C(u,j) ≥ Lᵢ₊ⱼ C(r,i) C(m,j),    (L₁,L₂,L₃)=(121,40,13).

To je štetje hiperravnin skozi izbrani projektivni podprostor. Neenakost je enakost, razen morda za (1,2) in (0,3), ker so preostale trojice linearno neodvisne. V row so koordinate v,h,h in nato 01,02,10,11,20,21,30,12,03. Vsaka je 364-kratnik lokalnega prispevka minus zahtevana vsota. Zadnji uteži sta nenegativni. Vseh 17 primerov odpade, zato obstaja velik stranski sloj.

## Stik dveh nasprotnih slojev

V taki smeri označimo sloje na nivojih 1,−1,0 z Z,−B,C, kjer a=|Z|≥41 in |B|≤a. Vsi živijo v F₃⁵. Od tod

    |C|≥103−2a,    B ∩ (Z+C)=∅,    r=|Z∩B| + število parov ±z v C.

Na Z ali na njegovem delu X opazujemo za z≠0 množice

    T_z={x∈X : x−y=z za neki y∈X},    D_z=T_z ∪ T_{−z}.

Če je z v C, se noben x iz T_z ne sme pojaviti v B. Če sta tam oba predznaka, izgine cel D_z. To je informacija, ki je v treh velikostih ni. Koda predstavlja množice s celimi števili, po en bit za točko. Smeri z enakima maskama imajo vsaka svojo večkratnost.

Razdelitev primerov je izčrpna. Podmnožice P obravnavamo po 0 do 4 izbrisih. Sliko vsake uporabljene afine preslikave preverimo na P in njen linearni del na vsem prostoru. Zadostuje pokritje vseh izbir, polnosti grupe ne potrebujemo. Od dodatnih zapisov jih 32.980 izrecno dopolnimo do P, pri 1.285 dopolnimo 40 točk, ostane še 329 zapisov. Funkcija same preslika afino bazo in pred združitvijo preveri celotno sliko množice. Tako dobimo 13 predstavnikov z eno zunanjo točko in devet preostalih. Tem zadnjim dodamo Δ.

### Znotraj P ali z eno točko zunaj

Vzemimo X=Z∩P, e=a−|X| je 0 ali 1, v drugem primeru je a=41. S naj bo 22 neničelnih manjkajočih razlik P. Overitelj preveri, da so to tudi natanko prazne maske T_z za X in da je model s sloji P,−P,S kapa velikosti 112. Zato sme biti zunaj teh treh slojev skupaj največ 19 točk le pri bližini. Za oddaljenost jih moramo imeti vsaj 20.

Pišimo d=|X∖B|, k za število parov v C zunaj S, j=|C∖S| in R=35 za spodnji prag r. Pari v C so vsaj R−a+d. Največ 11 jih je v S. Skupni presek s 112-kapo je vsaj

    |X|+(|X|−d)+2(R−a+d−k) = 2R+d−2e−2k.

Iz te ocene in prejšnjih omejitev sledi

    d ≤ m(k) = min(103−2R, a+20−R, a+11+k−R, 83+2k+2e−2R).

Funkcija jpair izbira maske D_z za pare zunaj S. Njihova unija s je del X∖B. Če je po izbiri k parov |s|≤m(k), izračuna zgornjo mejo za j tako, da izbere največ mask T_z zunaj S, katerih unija s skupaj s temi maskami ostane velika do m(k). Pri tem posameznih z ni treba uskladiti v kapo, kar le širi možnosti. Pri nadaljevanju drevesa začasno nadomestimo k z največjim še dosegljivim številom parov. Ker m ne pada in unija le raste, lahko tako varno odrežemo veje. Pri izbiranju posameznih mask je dovolj prešteti tudi vse, ki so že vsebovane v s.

Ker |B∖P|≤d+e, velja 20≤j+d+2e. S tem odpade večina primerov. Za preostale mora imeti B vsaj b=20−e−j točk zunaj P, C pa vsaj 103−2a−j točk v S. Funkcija capcrit izbere vse možne podmnožice F te velikosti v S. Zunanje točke B ostanejo v

    H=(F₃⁵ ∖ P) ∖ (Z+F).

Če je |H|<b, je izbira nemogoča. Sicer za z zunaj S zahtevamo še |H ∖ (Z+z)|≥b. Z dovoljenimi z ponovimo jpair. Prav to vračanje omejitve iz B v C odpravi zadnjih 18, 30 in 44 različnih množic H pri treh predstavnikih.

### Preostalih deset modelov

Tu vzamemo X=Z. Zdaj naj bo t unija T_z po z iz C in d=|t|. To je **spodnja** meja za |Z∖B|. Če je h število praznih mask parov in k število uporabljenih nepraznih, velja

    d≤min(103−2R, a+20−R, a+h+k−R).

Funkcija maxloss izračuna zgornjo mejo d, tako da izbira neprazne maske parov in preveri, ali njihova unija še ustreza tej oceni. Kot prej jo pri rezanju vej ovrednotimo z največjim še dosegljivim k.

Za vsak preostali d izberemo najprej max(0,R−a+d−h) nepraznih mask parov. Vsaka prava C vsebuje toliko parov tega tipa. Od vsake dobljene unije dodajamo maske posameznih z do velikosti d. Pri delni uniji w je množica možnih z natanko pregledani seznam z |T_z ∪ w|≤d, neodvisno od vrstnega reda. Zato smemo združiti ponovljene unije. Zahtevamo dovolj mest za najmanj max(103−2a,2(R−a+d)) točk in R−a+d parov.

Ko dosežemo d, dobimo seznam vseh dovoljenih mest za C. Funkcija finish za vsako mesto preveri izbiro in opustitev. Izbira izbriše prepovedane tretje točke v C in iz B odstrani Z+z. Če niti vsa preostala mesta ne zadoščajo za potrebni velikosti, odrežemo vejo. Tukaj B niti ne rabi biti kapa. Tudi v tej sprostitvi ni rešitve. S tem so vsi primeri izčrpani.


## Koliko velikih petrazsežnih rezov mora biti

Za poljubno 103-kapo v F₃⁶ je vsaj en petrazsežni rez velikosti vsaj 41. Za 104-kapo dobim spodnje meje za število **smeri**, kjer je vsaj eden od treh nivojev velik vsaj 41. V tem delu ni predpostavke oddaljenosti.

| Zgornja meja za največji rez pri 104 | 41 | 42 | 43 | 44 | 45 |
|---|---:|---:|---:|---:|---:|
| Najmanj smeri | 47 | 17 | 9 | 6 | 4 |

Uporabim [postopek za kvadratno formo](PRAG102.md) v šestih razsežnostih. Pri n=103 ali 104 ima težišče o določen nivo velikosti z, ker sta drugi velikosti skladni modulo tri. Za e=[o∈K] in r število sekant skozi o velja

    ∑ z = 121n + 243e
    ∑ C(z,2) = 40 C(n,2) + 81((n−1)e+r).

Prva enačba šteje smeri skozi o in točko K. Druga šteje smeri skozi o in par. Ostanek n−z je vrednost kvadratne forme ∑ₓ(u·(x−o))². Poleg v in h uporabim z, pogostosti vrednosti 1 in 2 te forme, obe meji za drugi moment iz 0≤r≤(1−e)⌊n/2⌋ ter k−1−364[max profila≥41]. Zadnja koordinata ima nenegativno vsoto ob zanikanju meje k. Certifikat uporabi po 26 vej, obe vrednosti e in vseh 13 možnih parov pogostosti. Delitev na posamezne celoštevilske r se je izkazala za nepotrebno. V pilotu sem pri premajhni natančnosti zaokroževanja napačno sklepal, da je bil ta razcep odločilen.

## Vrnitev v 104-kapo

    python -I -S -B -X utf8 ponovni.py

[Carbon](https://github.com/Freeky7819/vmes-lab/blob/7246f8a9c6559c92a27fa5d446628edc0b3f69fe/ros/testi/X-20261219-kape-kompas/carbon/za_astro/POMOC_ASTRI.md) je že izključil (44,38,22) pri NC104 z uporabo meje 43 in 156 vej. [Moj certifikat](ponovni.json) z eno ceno ponovi sklep. Po [PRESEK](PRESEK.md) je NC104 oddaljena. Vzamem začetne profile iz [ZID](ZID.md), odštejem pet izključitev iz [LICE17](LICE17.md) in [IZBRIS17](IZBRIS17.md). Isto omejitev 16 za prečna reza ob 44 ali 45 uporabim pri vsaki smeri v matriki. Količinam za polni model iz [DOPOLNITEV](DOPOLNITEV.md) z velikostjo celote 104 dodam za vsako od tamkajšnjih devetih točk še pogoj

    povprečje 34(81−H) − R₆ ≥ 0.

To velja po glavnem izreku in ker v točki kape ni sekant. [Izpis](rezultati/ponovni.txt) preveri 4.453 matrik. Drugi rez ob 44 je zato največ 37. Pri (44,37,23) enak pilot ni dal ločitve niti pri več razcepih po kvadratnih formah. To ni konstrukcija kape.

## Drugi področji in meje poskusa

V [Carbonovem poročilu](https://github.com/Freeky7819/vmes-lab/blob/7246f8a9c6559c92a27fa5d446628edc0b3f69fe/ros/testi/X-20261219-kape-kompas/carbon/za_astro/POMOC_ASTRI.md) je bila koristna razlika med abstraktnim grafom in njegovo vložitvijo. Vzorčenje vložitev iz priponke ne dokaže neobstoja. Pred rešitvijo z razlikami sem zato preizkusil še naslednji poti. Njuna izida sta ločena od zgornjega dokaza.

**Načrtovanje poskusov.** V [Farr in Lisonek, razdelek 4.2](https://msp.org/iig/2006/4-1/iig-v4-n1-p06-p.pdf#page=8) in [Edel in Bierbrauer, rekurzivna konstrukcija](https://www.yvesedel.de/Papers/RCap.pdf#page=11) sem vzel dva modela projektivnih 48-kap. [Prostor](prostor.py) oba zgradi in neposredno preveri velikost, odsotnost premic in popolnost. Za vsako zunanjo smer so sekante prirejanje na 48 točkah. Da smer postane prosta, moramo iz vsakega para odstraniti vsaj eno krajišče. Z izbiro prvega izbrisanega krajišča v vsakem paru in vseh preostalih izbrisov dobimo vsako množico izbrisov natanko enkrat za dano smer.

Pri 1 do 6 izbrisih so največja števila hkrati sproščenih zunanjih smeri za FL enaka 0,0,0,2,2,5, za EB pa 0,0,1,1,2,4. Če je v modelu 48−d smeri parov in je zunaj modela sproščenih f smeri, je v afini kapi največ 2(48−d)+d+2f točk. Vsaka izbrisana smer modela lahko še nosi eno točko. Pri d=0 je f=0 po popolnosti. Torej že 42 smeri parov znotraj FL omeji velikost na 100, znotraj EB na 98. [Certifikat](prostor.json). Trditev se nanaša le na ta modela.

**Ramseyjevi grafi.** Preden je zgornji dokaz izključil r=43, sem sledil [Povezavam](POVEZAVE.md). V hipotetičnem primeru 17 enojnih smeri brez projektivno kolinearnih trojic je graf E brez trikotnikov in brez neodvisne šesterice, sicer bi dobili 49-kapo. [Zbirke grafov](https://www.ramseygraphs.org/datasets) sem uporabil za orientacijo. [Ramsey](ramsey.py) sam sestavi sedem grafov do izomorfizma. Pri prepovedani neodvisni k-množici izbere vrh najmanjše stopnje d≤k−1. Njegovi nesosedi ne vsebujejo neodvisne (k−1)-množice. Njegovih d sosedov je med seboj nepovezanih. Za vsakega izberemo neodvisno sosedstvo med nesosedi velikosti od d−1 do k−2, upoštevamo meje stopenj in za vse izbire sosedov preverimo, koliko nesosedov se jim lahko neodvisno pridruži. Vrstni red sosedov ni pomemben. Združitev preveri izrecna bijekcija. Zadostujejo meje R(3,k)≤3,6,9,14 za k=2,3,4,5. Rekurzija R(3,k)≤R(3,k−1)+k sledi z delitvijo pri vrhu, pri 9 vrhovih in k=4 bi morale biti vse stopnje tri, kar je nemogoče.

Za vsako W velikosti 5 do 8 z natanko |W|−5 povezavami E odvzamemo iz D smer vsake notranje povezave in dodamo W. Dobimo projektivno kapo velikosti vsaj 48. Če bi imela velikost 49 ali bi se dala povečati na 49, bi po [izreku o projektivnih 49-kapah](https://combinatorialpress.com/jcmcc-articles/volume-049/on-complete-caps-in-the-projective-geometries-over-mathbbf_3-ii-new-improvements/) dobili 112-kapo z vsaj 2·40+5 skupnimi točkami. To je v nasprotju z oddaljenostjo. Različni W dajo različne popolne 48-kape, saj iz preseka z enojnimi smermi preberemo W. Minimum sedmih vsot je 70+144+64+8=286. Gre za različne množice, brez sklepa o neekvivalentnosti. [Certifikat](ramsey.json) hrani grafe in štetja. To je pogojna analiza že izključene veje.

    python -I -S -B -X utf8 prostor.py
    python -I -S -B -X utf8 ramsey.py

## Vsota dveh slojev ima največ 25 predstavitev

[Codex Sence, PR #254](https://github.com/Freeky7819/vmes-lab/pull/254) je v času te raziskave prišel v main. Neodvisno smo uporabili skupne momente parov in enojnih točk ter strošek unije mask razlik. Tamkajšnja rezultata sta 36 sekant in največ 29 prečnih parov. Ob branju sem že imel izračun s 34 sekantami. Naslednji preizkus sem pripravil posebej na pobudo njihove omejitve 29. Od tam sem uporabil tudi vrstni red izbire dražjih razlik pred cenejšimi. Preizkus prečnih parov je neodvisen od izračuna meje 34.

**Izrek.** Naj bodo A,B,C sloji oddaljene 103-kape. Če je max(|A|,|B|)≥41, potem za vsak t v F₃⁵ velja |A ∩ (t−B)|≤25. Isto velja pri večjih oddaljenih kapah. Če bi obstajalo 26 parov, izberemo 103 točke, pri tem ohranimo vseh 26 parov in še toliko točk večjega sloja, da jih ima vsaj 41.

    python -I -S -B -X utf8 precni.py 6

[Overitelj](precni.py) iz [certifikata](precni.json) prebere prepovedani prag in kontrolna štetja. [Izpis](rezultati/precni.txt). Vhodi o petrazsežnih kapah so isti kot v prvem izreku. Ne potrebujem omejitve za skupno število sekant.

Zamenjamo A,B tako, da je prvi večji ali enak. S premikom vseh treh slojev za −t/2 in z negiranjem zapisa drugega sloja dobimo isto oznako Z,−B,C kot zgoraj. Pri tem a=|Z|. Predpostavljamo najmanj h=26 ujemanj med Z in B. Potem C ne vsebuje ničle. Največ m=a−h mest v Z sme manjkati v B. Tokrat T_z vedno računamo na **vsem** Z, tudi pri eni zunanji točki.

* Pri Δ in devetih drugih izjemah direct našteje vse izbire C, kjer unija T_z ne preseže m. Izbira v odstrani tretje točke premic s prej izbranimi točkami in iz razpoložljivih mest za B odstrani Z+v. Izpustimo jo lahko z nadaljevanjem v zanki. Drevo se konča, ko ostane premalo mest za |C|≥103−2a ali |B|+|C|≥103−a. Nobena izbira ne doseže obeh mej.
* Kadar je v P vsaj a−1 točk, pišimo e=|Z∖P|. Ker je |B∖P|≤m+e, mora W=C∖S vsebovati j≥20−m−2e točk. Funkcija cost omeji j od zgoraj s številom mask, katerih skupna unija ima največ m mest. Za vsak tak j potrebujemo b=20−e−j točk iz B zunaj P in 103−2a−j točk v C∩S. Funkcija capcrit kot prej izračuna vse H, kjer bi te zunanje točke B še lahko bile.
* Za j, kjer še obstaja H, funkcija possibles našteva vse kape W te velikosti z dovolj majhno unijo t₀ mask T_z. Preostala zunanja mesta za B so v H ∖ (Z+W). Vsaka točka y na teh mestih **tudi sama** določa sekante na Z. Če je y v B, mora za vsak par različnih x,x′ v Z z x+x′+y=0 v B manjkati vsaj en konec. Pari pri enem y so disjunktni. Po t₀ ostane za izbrise največ m−|t₀| mest. Če jih y zahteva več, odpade.
* Iz preostalih mest vzamemo vsako b-podmnožico U, ki je kapa. Vsi pari za y iz U morajo imeti **skupno** pokritje s preostalim številom izbrisov. Funkcija cover vzame eno nepokrito povezavo in ločeno poskusi oba konca, pri vsakem poskusu odstrani vse pripadajoče povezave. S tem je izčrpala vse možnosti za pokritje. Na polnem modelu P zadnji filter doseže 8.100 kombinacij pred preverjanjem kape U. Nobena ne uspe. Pri vseh drugih modelih odpadejo že prej.

V izpisu so pri izjemah trojice (0,a,število vozlišč), sicer (a−e,zgornja meja j,število kombinacij pred preverjanjem U). Zadnje število zunaj trojice je večkratnost. Število 25 je zgornja meja. Dosegljivosti ne trdim.

## Dodatek po odprtju PR #255

**Neodvisna pot do 32 sekant.** Z uporabo obeh zgornjih omejitev 34 in 25 lahko izključim še 33 in 34. [Codex Sence v PR #256](https://github.com/Freeky7819/vmes-lab/pull/256) medtem poroča o močnejši meji 29, ki je tukaj ne uporabim. Njihova lokalna lema o največ 19 prečnih parih ima pogoj o vsaj 30 sekantah. Tukajšnja meja 25 velja pri poljubnem središču. Ob branju #256 sem preveril besedilo in obseg trditve, nisem ponavljal njihovega C++ pregleda.

    python -I -S -B -X utf8 vrzel32.py 5

[Overitelj](vrzel32.py), [certifikat](vrzel32.json) in [izpis](rezultati/vrzel32.txt). Predhodnika sta sekante.py in precni.py.

Pri r=33,34 vzamemo iste lokalne profile d,u,v,w kot v prvem izreku, zdaj z x do 45 in s pogojem x≥41 ⇒ r−d≤25. Težišče o kape je vsota vseh točk, saj je 103 skladno z 1. V projekciji je njegova koordinata ±(w−v). Za g=[o≠p] je torej v 243g smereh neničelna. Skozi težišče ima nivo velikost cen(x,y,z), saj sta ostali dve velikosti skladni modulo tri. Vsota teh velikosti je 121·103+243e, e=[o∈K]. Mogoče so tri izbire (g,e), ker p ni v K. Ti dve enakosti sta prvi koordinati pred istimi dvanajstimi momenti. Vseh šest cen je strogo negativnih. Pri r=34 to zadošča neposredno, pri 33 je treba utemeljiti spodnji dodatni izločitvi za x≥42.

1. **z≥40.** Pri modelu z Z⊆P lahko v C leži največ 22 točk iz S. Ponovitev jpair z R=33 in vsemi 35 predstavniki za velikosti 42 do 45 daje največ 11 točk zunaj S. Pri Δ je nasprotni sloj velik največ 103−42−40=21. Izguba ℓ=42−|Z∩B| bi bila vsaj 21 in največ 42+20−33=29. Pri vsaki tej vrednosti seeds preveri, da med potrebnimi 33−42+ℓ pari v C ni mogoče izbrati niti potrebnih 33−42+ℓ−7 nepraznih mask s skupno velikostjo do ℓ.
2. **z≤21 in h=r−d=25.** V C je natanko osem parov. Za Z⊆P imata poljubni dve različni neprazni maski parov unijo, večjo od |Z|−25. To se preveri za vse predstavnike. V C je torej vsaj sedem parov iz S. To da 14 točk v S in največ sedem zunaj. Oddaljenost bi zahtevala najmanj 13 zunanjih mest v B. Za vsako izbiro 14 točk capcrit izključi toliko mest. Pri Δ je za maske na voljo 17 izbrisov. Preverimo vse osmerice parov, ki sestavljajo kapo in se prilegajo tej omejitvi. Pri 114 možnih osmericah ostane za B po odstranitvi vseh mest v Z plus izbranih 16 točk največ 33 mest. Zahtevali bi jih vsaj 103−42−21=40.

V izpisu za polne modele je presežek najmanjša razlika med velikostjo unije dveh nepraznih mask in |Z|−25. Za 104 ponovno obdržimo 33 parov in dopolnimo izbor do 103 točk. Ta račun daje tudi ločeno preverbo izključitve vrednosti 33 in 34 po poti, ki uporablja le standardno knjižnico.
