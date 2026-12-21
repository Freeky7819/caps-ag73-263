# Kape v afinem prostoru nad F₃

## Izidi

- **E1 — DOKAZANO.** Za vsako od 64 mrež sem izčrpal možnosti za prvi dve sekajoči se 40-kapi in nato še za preostala štiri polja. Pri izločitvi sem dovolil tako dokaz bližine kot kršitev hipoteze o hiperravninah.
- **E2 — NEODLOČENO.** Dokazano je, da bi moral imeti protiprimer drugi sloj velikosti 40 ali 41. Dokazana je tudi izključitev, kadar ta sloj vsebuje 40 točk skupne 45-kape. Ostane velik, natančno določen izračun medsebojnih leg. Priložen je program za strežnik.
- **E3 — DOKAZANO.** Vzporedni in nevzporedni primer sta izčrpana ločeno. Pri nobenem ni ostala odprta veja.

Gre za računalniško podprte dokaze. Vse razvrstitve, uporabljene spodaj, so izračunane na novo. Iz naloge uporabljam zgornji meji 20 in 45 za dimenziji 4 in 5 ter definicijo bližine. Za pozitivno potrdilo bližine zadošča katerakoli neposredno preverjena 112-kapa. Ne uporabljam enoličnosti Hillove kape, razvrstitve iz literature ali hipoteze o obstoju oddaljenih kap.

Podatki in koda so v priloženem arhivu. Imena datotek v poročilu se nanašajo na korensko mapo razpakiranega arhiva. Navodila za zagon so v datoteki NAVODILA.md.

## 1. Koordinate in afina ekvivalenca

Točka $(x_0,\dots,x_{n-1})$ je zapisana s številom $\sum_i 3^i x_i$, kjer so števke 0, 1, 2. Operacije na točkah so po števkah brez prenosa. V kodi je $L(x,y)=-x-y$. Kapa ne vsebuje $L(x,y)$ za nobena različna svoja člana. Vseh možnih posameznih dopolnitev kape $A$ je natanko toliko, kot je točk zunaj $\{L(x,y):x,y\in A\}$, saj diagonala že odstrani $A$. Pred hkratnim dodajanjem dopolnitev preverim kapnost unije, kadar jo potrebujem.

**DOKAZANO.** Preslikava, ki bijektivno preuredi tri nivoje ene koordinate, je v tej koordinati afina. Vseh šest možnosti dobimo z $x\mapsto ax+b$, $a\ne0$. Dve neodvisni normali lahko dopolnimo do baze dualnega prostora. Zato smemo izbrana nivoja postaviti na nič ter poljubno izbrati vrstni red preostalih dveh. Polja dobijo indekse $3i+j$, točka v polju pa kodo $81(3i+j)+x$, $0\le x<81$.

**DOKAZANO.** Pri enakosti afinih razredov zadostuje naš preizkus iz base.h. Vsaki točki pripišem afino invariantno vrednost iz članstva in profilov hiperravnin skozi njo. Vrednost razlikuje velikost nivoja, ki vsebuje točko, preostali dve velikosti uredi. Uporabljene 64-bitne vsote se lahko prelivajo po modulu $2^{64}$. Trki lahko samo podaljšajo iskanje. Za uspeh zahteva Iso še dejansko enakost slik množic. Po izbiri slike prve točke postopno širim afino neodvisen seznam. Če je $p$ izhodišče, $S$ dosedanji afini ovoj in $x$ nova točka, se dodata $S+(x-p)$ in $S-(x-p)$. Na ciljni strani naredim isto za vsako možno sliko zunaj dosedanjega ovoja z ustrezno vrednostjo. Ta postopek izčrpa vse afine izomorfizme, tudi kadar je za razširitev baze treba izbrati točko zunaj kape. Pri izračunu avtomorfizmov obdržim vse uspehe.

## 2. Štiri dimenzije

**DOKAZANO.** Kapa v afini ravnini ima največ štiri točke. Že pri petih bi bilo deset parov, v vsaki od štirih smeri premic pa sta lahko največ dva disjunktna para. V tridimenzionalnem prostoru to da zadostno mejo 12 z razrezom na tri ravnine. Vsaka 4-dimenzionalna kapa z vsaj 13 točkami torej napenja prostor.

Program four.cpp začne z afino bazo in dodaja vse točke, ki ohranijo kapnost. Po vsakem koraku odstrani ekvivalentne množice. Vsaka napenjajoča kapa nastane iz neke svoje afine baze na ta način. Varno je hraniti le enega predstavnika na razred, ker se preostali dodatki prenesejo z istim izomorfizmom.

| Velikost | Število razredov | Od tega popolnih |
|---|---:|---:|
| 16 | 748 | 74 |
| 17 | 143 | 67 |
| 18 | 20 | 18 |
| 19 | 1 | 0 |
| 20 | 1 | 1 |

Surovi izpis je four.log. Popolna pomeni, da ni mogoče dodati niti ene točke. Za manjše velikosti izpis šteje samo napenjajoče kape.

## 3. Razvrstitev v petih dimenzijah

### 3.1 Izbira smeri iz momentov

**DOKAZANO.** Za $k$-kapo v petih dimenzijah naj $x$ teče po velikostih vseh 363 afinih hiperravninskih presekov. Štetje incidenc da

$$
\sum x=121k,\qquad
\sum x(x-1)=40k(k-1),\qquad
\sum x(x-1)(x-2)=13k(k-1)(k-2).
$$

Ena točka, dve različni točki in tri različne točke kape napenjajo prostore dimenzij 0, 1 in 2. Obseg pravokotnega prostora normal zato da zaporedoma $(3^5-1)/2$, $(3^4-1)/2$, $(3^3-1)/2$ smeri. V vsaki smeri pride v poštev natanko en nivo.

Za $y=3x-k$ iz razvoja sledi

$$
\sum y^2=3k(243-k),\qquad
\sum y^3=-3k(k^2-243).
$$

Če združimo po smereh, mora vsaj ena neuravnotežena smer izpolnjevati

$$
\sum_{x\in(r,s,t)} (3x-k)^2\big((243-k)(3x-k)+k^2-243\big)\le0.
$$

Trojico štejemo z večkratnostjo. Dokaz je, da je vsota izrazov po smereh nič, uravnotežene smeri prispevajo nič in vsota kvadratov je pozitivna. Preizkus za enakost je vključen. Program audit.py znova generira te profile z omejitvami $20\ge r\ge s\ge t\ge0$, $r+s+t=k$, $r>t$ ter primerja zahtevani seznam z dnevniki.

### 3.2 Izčrpavanje slojev

Za $k=40,42,43$ je vedno $r\ge16$. Naj bo $A$ predstavnik prvega sloja, $B$ drugi sloj in $C$ tretji. V vseh treh uporabljam iste štiri notranje koordinate. Razen kapnosti vsakega posebej je potreben in zadosten pogoj

$$
B\subseteq F_3^4\setminus\bigcup_{z\in C}(-z-A).
$$

**DOKAZANO.** Za $t\ge2$ naslednje omejitve ne izpustijo nobenega razreda.

1. Ob fiksnem $A$ lahko $C$ transliramo poljubno, ker strig $(x,i)\mapsto(x+iv,i)$ translira $B$ in $C$ v nasprotnih smereh. Uporabljamo lahko tudi linearne dele avtomorfizmov $A$ na razlikah točk.
2. Med vsemi urejenimi pari v $C$ izberemo številsko najmanjšo razliko, dosegljivo s temi linearnimi deli. Označimo jo z $x$. Dosežemo $0,x\in C$. Vsak naslednji par mora imeti razliko z najmanjšim predstavnikom vsaj $x$. Obrat para dovoljuje menjavo predznaka. Med slikami, ki ohranijo neurejeni par $\{0,x\}$, lahko tretjo točko izberemo najmanjšo. Preostale točke dodajamo v naraščajočem vrstnem redu. Dodatni test na koncu nekaterih vej ohrani leksikografsko najmanjšo sliko po translacijah in isti grupi. Taka slika izpolnjuje tudi prejšnje pogoje.
3. Med gradnjo $C$ sproti odštevamo prepovedi za $B$. Vsaka disjunktna trojica na premici v preostanku zahteva vsaj en izpust. Ko je $C$ sestavljen, postopek caps iz search.h razveji po vključitvi ali zavrnitvi točke $x$ trenutnega nabora $P$. Izbrane točke označimo s $F$. Če vključimo $x$, mora odpasti vsak $y$ z $L(x,y)\in F$ in vsaj eden iz vsakega para v $P\setminus\{x\}$ s tretjo točko $x$. To so disjunktne zahteve, ker je $y\mapsto L(x,y)$ involucija. Vrednost score je število enojnih zahtev plus dvakrat število parov. Če presega dvakrat dovoljeno število izpustov, vključitev ni mogoča.

Za $t=0,1$ pri $k=40$ ostaneta samo profila $(20,20,0)$ in $(20,19,1)$. Edini razred 19-kap se razširi do 20. Program extra.cpp generira linearno orbito centrirane 20-kape. Ker $20\equiv-1\pmod3$, ji prištevanje vsote njenih točk da vsoto nič. Elementarna prištevanja koordinat in negiranje prve koordinate generirajo splošno linearno grupo z Gaussovo eliminacijo. Zamenjavo dveh koordinat do predznaka dobimo s tremi prištevanji oziroma odštevanji, zato zadošča en začetni predznak. Dobimo 8.424 centriranih množic. Pri $t=0$ translacijo druge plasti odstrani strig. Pri $t=1$ postavimo $C=\{0\}$, pregledamo vseh 81 translacij vsake centrirane množice in vse enotočkovne izbrise, ki odpravijo presek z $-A$.

### 3.3 Izidi

| $k$ | Izbrani profili | Razredi | Lastnost |
|---|---:|---:|---|
| 40 | 18 | 6.326 | 6.323 iz prvega iskanja in še 3 novi med 26 dodatnimi |
| 42 | 13 | 30 | 29 s tremi skupno dodajljivimi točkami in 1 popoln |
| 43 | 9 | 4 | Pri vseh sta obe dodatni točki skupno dodajljivi |

Dnevniki so out40.log, extra.log, out42.log, out43.log, audit.log in arms.log. Različni razredi imajo neodvisne predstavnike v g40, extra40, g42 in g43. Datoteki g40 in extra40 se delno prekrivata. Program Cross::make preveri za vseh 29 razširljivih predstavnikov, da iz razširitev dobimo le en razred 45-kap, in skupaj pet razredov velikosti 43 in 44. Vse večje kape vsebujejo 42-kapo, zato so s tem zajete vse. Predstavnika iz g45 sem konstruiral neposredno z enim iskanjem po profilu $(18,18,9)$ in preveril njegovo kapnost. Sledi, da je vsaka 43-kapa vsebovana v afini sliki te množice.


## 4. Dve sekajoči se hiperravnini

Pišimo mrežo množic v obliki

$$
\begin{pmatrix}
T&U&V\\
W&P_0&P_1\\
Z&P_2&P_3
\end{pmatrix}.
$$

Vsaka črka predstavlja podmnožico skupnega prostora $F_3^4$. Podani sta prva vrstica in prvi stolpec. Za množici $D,E$ pišimo $K(D,E)=F_3^4\setminus(-D-E)$.

**DOKAZANO.** Dovoljeni nabori točk za štiri polja so po vrsti

$$
K(V,Z),\quad K(U,Z),\quad K(V,W),\quad K(U,W).
$$

Različni izbrani točki iz polj $i,j$ se izključujeta, kadar njuna negativna vsota leži v spodaj navedenem polju.

| Par | 01 | 02 | 03 | 12 | 13 | 23 |
|---|---|---|---|---|---|---|
| Prepoved | W | U | T | T | V | Z |

To sledi s seštevanjem indeksov vrstic in stolpcev modulo tri. Med štirimi neznanimi polji ni trojice različnih kolinearnih indeksov. Če sta dva indeksa enaka, mora biti enak tudi tretji. Zato navedeni pogoji in kapnost znotraj vsakega polja zadoščajo.

**DOKAZANO.** Za vsako kapo v petih dimenzijah označim eno smer in en nivo kot $T$. V programu za koordinate vzamem vrednost normale, premaknjeno na izbrani ničelni nivo, in štiri stare koordinate razen ene, katere koeficient v normali je neničeln. To je afina bijekcija. Označene razreze razvrstim po afinem tipu $T$. Če sta oba s preslikavama že prenesena na istega predstavnika $T$, so preostale možnosti njunega ujemanja natanko avtomorfizmi $T$.

Utemeljitev zadnje redukcije je pomembna. Afinni preslikavi obeh hiperravnin, ki se ujemata na njuni celotni skupni 4-ravnini, določata afino preslikavo vsega 6-prostora. Izberemo skupno izhodišče in bazo skupnega podprostora ter po en dodaten bazni vektor iz vsake hiperravnine. Razširitev je obrnljiva. Dovoljena sta torej neodvisna striga v obeh dodatnih koordinatah in njuno neodvisno negiranje. Če $T$ ne napenja skupne ravnine, enumeracija Iso vseeno preizkusi vse razširitve na to ravnino.

## 5. E1 — DOKAZANO

V vseh treh tipih je vsota prve vrstice in prvega stolpca po 40. Prvi polji profilov imata zato na voljo celotni katalog iz razdelka 3. Pri razrezu prve 40-kape morata biti velikosti $T,U$ enaki $a,b$, pri drugi pa velikosti $T,W$ enaki $a,c$.

Program arms.cpp obdrži oznake s $16\le |T|\le19$. To zadošča pri vseh uporabljenih četvericah. Pri istem $T$ izenačuje urejene pare preostalih slojev do skupnega avtomorfizma $T$, neodvisnega striga in zamenjave slojev. Za primerjavo obema slikama pripiše še skupni minus, kar je obrnljivo. Preizkusi obe ureditvi, pri čemer pri različnih velikostih najprej postavi večjo. V poznejši uporabi se obe ureditvi povrneta. Dobljenih je 442.441 oznak v 908 skupinah. Izpis je arms.log.

**Iskanje po mreži.** Če sta drugi vsoti vrstic in stolpcev $r_1,s_1$, morajo imeti polja $P_0,P_1,P_2,P_3$ velikosti

$$
d,\quad r_1-c-d,\quad s_1-b-d,\quad 102-80-r_1-s_1+a+b+c+d.
$$

Pred iskanjem izločim premajhne nabore. Iz zadnjega nabora lahko izločim tudi vsako točko, ki bi obvezno povzročila takšno pomanjkanje v katerem drugem polju. Nato izbiram točke v vsakem polju v rastočem vrstnem redu. Pri izbiri točke se iz drugih polj izbrišejo prepovedi iz tabele in iz istega polja vse negativne vsote z že izbranimi točkami. Polje za naslednjo izbiro določim sproti. Vsaka dopolnitev ima v tem polju najmanjšo še manjkajočo točko, zato je vsaj ena veja ne izgubi.

**Potrdila za izločanje.** Ob najdbi 102 točk lahko program preveri vseh 364 normal do predznaka in vse tri vrednosti. Kršitev zahteva nivo z vsaj 43 točkami ali vsaj dva nivoja z vsaj 41 točkami. Druga možnost je neposredna konstrukcija 112-kape $M$. Program preveri vseh deset dodatkov skupaj z izbrano kapo. Če je zunaj $M$ največ 18 točk, je presek vsaj 84. Za izločitev cele veje zadostuje zgornja meja

$$
|F\setminus M|+\sum_j \min(q_j,|R_j\setminus M|)\le18,
$$

kjer so $F$ vse že določene točke, $q_j$ število še manjkajočih točk in $R_j$ trenutni nabor. Variante s predpomnilnikom smejo preverjeno $M$ ponovno uporabiti za isti $T,W,Z$. Takrat izrecno prištejejo tudi morebitne nove točke $U,V$ zunaj $M$. Vsaka preostala dopolnitev, ki prestane oba preizkusa, bi se zapisala v accepted. Prekoračitev omejitve vozlišč bi se zapisala v timeout. Nobenega takega zapisa ni.

**Izčrpno preverjeno.** Vrstni red je natančno vrstni red iz priloge, šteto od ena. Pri mrežah 5 in 9 sta hkrati zamenjani prvi dve vrstici in prva dva stolpca. Pri 6–8 in 10–12 sta zamenjana samo prva dva stolpca. To so dovoljene permutacije PP. Zadošča obravnavati eno dovoljeno ureditev vsakega tipa, saj je mogoče ujemajoče se nivoje vedno tako označiti. Program audit.py primerja vsako obravnavano četverico z izvirno datoteko grids.

| Številke | Program | Surovi izpis |
|---|---|---|
| 1 | opt.cpp | opt.log |
| 2–4 | cache.cpp | cache.log |
| 5–12 | switch.cpp | switch.log |
| 13–30 | cache.cpp | mid.log |
| 31–59 | cache.cpp | last.log |
| 60–64 | grid.cpp | qq.log |

| Tip | Mreže | Preizkušene lege | Sprejete | Nedokončane |
|---|---:|---:|---:|---:|
| PP | 38 | 1.628.295.147 | 0 | 0 |
| PQ | 21 | 470.169.331 | 0 | 0 |
| QQ | 5 | 135.403.216 | 0 | 0 |

Števec raw vsebuje tudi ponovljene lege. Števec inspected v pospešenih različicah šteje neposredne preglede in ne vključuje dopolnitev, izločenih s predhodno pričo. Ni ga mogoče brati kot število različnih 102-kap. Vrednosti nič v zadnjih dveh stolpcih in pokritost iskanja dokazujeta E1.

## 6. Vzporedni veliki hiperravnini

### 6.1 Medsebojne lege in izbrisi

**DOKAZANO.** Vsaka plast velikosti vsaj 42 je vsebovana v 45-kapi $A$ ali pa je afina slika popolne 42-kape $D$ iz prve vrstice g42. To je preverjeno v razdelku 3. V tem razdelku sta polni množici pred izbrisi označeni z $A_0,B_0$, veliki $r_0,s_0$. V obeh plasteh lahko z enim skupnim afinim premikom in strigom odpravimo obe translaciji. Zato zadoščajo lege $A_0,f(B_0)$ za $f\in GL(5,3)$.

Program fast.cpp s fast.h preseže golo naštevanje baz z naslednjo redukcijo. Naj bosta $G,H$ grupi linearnih delov afinih avtomorfizmov obeh množic. Množenje $f$ z leve z $G$ ali z desne s $H$ ne spremeni izida, saj morebitna premika spet odpravimo. Po morebitni menjavi baze druge množice oštevilčimo orbite $G$ na urejenih neodvisnih parih vektorjev. Med slikami prvega baznega para pod $fH$ izberemo par z najmanjšo številko orbite. Z delovanjem $G$ ga postavimo na izbranega predstavnika. Tako pri zaporedni izbiri slik baznih vektorjev lahko zavrnemo vsako vejo, kjer že izračunljiva slika katerega od parov iz orbite $H$ nosi manjšo številko. Za preostale bazne vektorje izbiramo najmanjšo možno sliko še po stabilizatorju že izbranih slik v $G$. Ta ohranja vse številke orbit. Vsaka ekvivalenčna skupina ima tako vsaj enega predstavnika. Morebitne ponovitve so neškodljive.

Za točko $z$ v tretjem sloju so pari $(x,y)$ s $x+y=-z$ prirejanje. Vsaka točka se v tem seznamu pojavi največ enkrat na svoji strani. Če dovolimo največ $p,q$ izbrisov, je mogoče dobiti prazno mesto pri $z$ le, če ima seznam največ $p+q$ parov. To še ne zagotavlja sočasnosti izbrisov.

**DOKAZANO.** Rekurzija solve odloča, ali po dovoljenih izbrisih lahko nastane vsaj zahtevano število praznih mest. Na tem koraku še ne zahtevamo kapnosti praznih mest. Za izbrano mesto z $n$ nepokritimi pari moramo iz vsakega para izbrisati en konec. Razvejimo po vseh $2^n$ izbirah znotraj proračuna. Če bi rešitev izbrisala oba konca, lahko drugega izbrišemo pozneje, kadar je potreben. Zadošča iskati mesta v padajočem vrstnem redu njihovih trenutnih indeksov. V vsaki želeni množici mest lahko najprej izberemo tisto z največjim indeksom. Vse že nastale praznine štejemo takoj.

Dve pospešitvi sta zgornji meji. Pred izbiro koncev lahko od števila parov drugega mesta odštejemo največ število njegovih skupnih razpoložljivih levih koncev z izbranim mestom, omejeno s $p$, in ustrezno desnih, omejeno s $q$. Po izbiri koncev je število novih pokritij spet največ vsota obeh presekov z dejansko izbranimi konci. Če še ta precenitev ne zadostuje, drugo mesto odpade. Sicer se preostali pari neposredno preštejejo. Za odgovor »ne« torej ni potreben hevristični sklep.


### 6.2 E3 za vzporedna nivoja — DOKAZANO

Za kapo z vsaj 98 točkami in dvema vzporednima hiperravninama s po vsaj 42 točkami dobimo naslednje nujne pogoje. Prvi prag je namerno šibkejši od zahteve pri dejanskem številu izbrisov.

| Polni plasti | Največ izbrisov | Prvi prag | Pregledane lege | Preživele | Dnevnik |
|---|---|---:|---:|---:|---|
| 45, 45 | 3, 3 | 8 | 2.009.172 | 4 | fp8.log |
| 42, 45 | 0, 3 | 11 | 2.761.465 | 0 | fm11.log |
| 42, 42 | 0, 0 | 14 | 7.218.331 | 1 | ff.log |

Pri zadnji vrstici je natanko 14 dovoljenih mest. V njihovem seznamu je trojica 90, 94, 98 z vsoto nič po števkah. V celotnem prostoru so to kode 576, 580, 584. Vseh 14 zato ni mogoče uporabiti.

Pri treh legah iz prve vrstice sta brez izbrisov samo dve prazni mesti. Program refine.py začne z nič izbrisi in za vsako želeno dodatno mesto ponovno pregleda vse minimalne izbire koncev njegovih še nepokritih parov. Obiskana stanja so pari množic dejanskih izbrisov. Iz vsakega cilja lahko odstranimo nepotrebne izbrise. Natančneje, če ima cilj pri $d$ izbrisih vsaj $8+d$ praznin, z izbiranjem teh praznin in koncev iz ciljne množice dosežemo podmnožico njegovih izbrisov z vsemi želenimi prazninami. Zahtevani prag se pri tem ne poveča. Zato zadošča preveriti dosežena stanja. Za vsako od treh leg je bilo 16.901 stanj, pri nobenem ni dosežen prag $8+d$. Nič pri enem izbrisu v refine.log pomeni, da takega stanja postopek ni potreboval.

Pri četrti legi tvorita polni plasti z vsemi 22 prazninami 112-kapo. Neposredna kontrola vseh parov in celoten seznam točk sta v verify.log. Že prvotni dve plasti si z njo delita vsaj $42+42=84$ točk. Tako je vzporedni del E3 dokazan brez uporabe nevzporednega dela.

## 7. E3 za sekajoči se hiperravnini

Prvi dve hiperravnini obdržim v njuni **dejanski velikosti** od 42 do 45. Povečanje ali zmanjšanje samo skupnega preseka bi lahko spremenilo nalogo. Če bi obstajala oddaljena kapa, bi lahko zunaj unije hiperravnin odstranjevali točke do velikosti 98, saj ima unija največ 90 točk in se oddaljenost pri odvzemu ohrani.

### 7.1 Prvi preizkus

**DOKAZANO.** V cross.h označim v vsaki možni veliki kapi vsa njena hiperravninska polja $T$. Praznih ni, ker lahko preostali dve polji skupaj vsebujeta največ 40 točk. Če avtomorfizem velike kape preslika označeno podmnožico v leksikografsko manjšo, je dovolj obravnavati sliko skupaj s sliko celotne označene hiperravnine. Izenačenje samih podmnožic pri različnih označenih hiperravninah samo po sebi ne povzroči izločitve. Pri istem tipu $T$ preizkusim neurejene pare oznak s ponavljanjem in vse avtomorfizme $T$ po razdelku 4. Vrstni red dveh velikih hiperravnin je poljuben.

Najprej zahtevam vsaj $n=98+|T|-|A_1|-|A_2|$ mest v štirih preostalih poljih skupaj, kjer sta $A_1,A_2$ obe veliki kapi. Program clique.cpp nato pokriva možnosti z razredi po parih nezdružljivih točk. Iz vsakega takega razreda smemo izbrati največ eno. Ko ostane manj razredov, kot je treba izbrati točk, veja odpade. Razrede pregleduje v obratnem vrstnem redu in odstranjuje obravnavane točke. Vsako možno dopolnitev pokriva veja, ki najprej izbere njeno zadnjo točko v tem vrstnem redu oštevilčenja. Ob izbiri točke se upoštevajo tudi prepovedi v istem polju. Meja 20 točk v posameznem polju velja po nalogi. Omejitev na 500 vozlišč v tej fazi pomeni prenos nerešene veje v nadaljnji izračun, nikoli njene izključitve.

| Faza | Število |
|---|---:|
| Lege po izbiri oznak, s ponovitvami | 37.091.254 |
| Zadostna skupna velikost štirih naborov | 9.064.950 |
| Za nadaljnji pregled od začetka | 2.125.668 |

To je izpis clique.log. Datoteka hard3 vsebuje po eno vrstico na preneseno lego. Prvi števili sta skupina in števec vozlišč. Sledijo vse točke v uniji prvih dveh hiperravnin.

### 7.2 Drugi preizkus

Program server3.cpp prebere vsako preneseno lego. Če se da, poišče večjo kapo, ki vsebuje njeno unijo. Poskusi dodati posamezno dovoljene točke obeh plasti in dopolniti štiri polja do 112. Na tej poti uspeh pomeni točno 112 različnih točk, pri katerih je neodvisno preverjena kapnost. Če poskus ne uspe ali doseže omejitev, se nadaljuje z izvirnima plastema.

Ob uspehu označimo preverjeno kapo z $M$. Oddaljena 98-kapa bi morala izbrati vsaj 15 točk zunaj nje. Zadošča torej izključiti že možnost izbire 15 združljivih točk v štirih naborih zunaj $M$. Uporablja se isti postopek z razredi nezdružljivosti. Če ta hitri korak ne zadošča, nadaljujemo s celotnimi nabori. Ker so vse fiksne točke v $M$, se lahko med iskanjem uporabi tudi zgornja meja za število še dosegljivih točk zunaj $M$.

**DOKAZANO.** Pri neposrednem razvejanju po štirih poljih so naslednje omejitve varne. Pišimo $s_i$ za končno število v polju $i$, $c_i$ za že izbrano število in $m_i$ za manjše od 20 ter vsote izbranih in še razpoložljivih točk. Velja $c_i\le s_i\le m_i$. Za vsak par velja $s_i+s_j\le D_{ij}$, kjer je $D_{ij}$ enako 45 minus velikost polja iz tabele v razdelku 4 pri nasprotnih poljih in 41 minus ta velikost pri ostalih parih. V prvem primeru gre za splošno mejo 5-kape. V drugem primeru bi plast z vsaj 42 točkami skupaj z že fiksno vzporedno veliko plastjo kršila dokazani vzporedni del E3.

Iz $\sum s_i=n$ izhajata spodnji meji $s_i\ge n-\sum_{j\ne i}m_j$ ter $s_i\ge n-D_{ab}-m_j$ za vse štiri med seboj različne indekse $i,j,a,b$. Če je spodnja meja večja od zgornje, dopolnitve ni. Sicer izberemo neizčrpano polje in izčrpamo možnosti za prvo njegovo novo točko, vključno z možnostjo, da ne dodamo nobene, kadar spodnja meja to dovoljuje. Preverjanje vseh parov in trojic je tako kot v razdelku 4. Če že dosežena 98-kapa ne dobi potrdila bližine, se primer zapiše med odprte. Enako velja ob prekoračitvi omejitve vozlišč.

**DOKAZANO.** Polni zagon je obravnaval vseh 2.125.668 vrstic. Med njimi je pri 1.279.148 uporabil preverjeno 112-kapo. Pri preostalih 846.520 je izključil iskano dopolnitev po upoštevanju vzporednega dela. Zabeleženih je 90.460.397.661 obiskov v neposredni rekurziji. Izpis final3.log se konča z open 0. Ker pri nobeni legi ni ostala neobdelana veja, je E3 dokazana tudi za sekajoči se hiperravnini.

## 8. E2 — NEODLOČENO

**DOKAZANO.** Iz vzporednega dela E3 je $s\le41$. Če je torej E2 napačna, je $r\in\{43,44,45\}$ in $s\in\{40,41\}$. V tretji plasti je vsaj $101-45-41=15$ točk. Za iskanje nujnega pogoja obdržim 43 točk prve plasti, 40 druge in najmanj 15 tretje. Noben korak tu ne uporabi predpostavke, da protiprimer obstaja.

Če lahko izbranih 40 točk druge plasti vstavimo v 45-kapo, uporabimo preverjanje iz razdelka 6 z dvema 45-kapama in izbrisoma največ 2 in 5. Zadošča že prag 11. Izmed 2.009.172 leg preživi le ena. V njej tvorita obe polni plasti z 22 dovoljenimi mesti 112-kapo. Vsako od preostalih mest pokriva 9 ali 45 parov. Sedem posameznih izbrisov nobenega od teh mest ne more odpreti. Vse točke tretjega sloja so zato v isti 112-kapi. Presek je vsaj $43+40+15=98$. Izpisa sta fp11.log in verify.log.

**Preostanek.** Program sweep.cpp izloči iz kataloga 6.326 razredov samo tiste, pri katerih preveri, da vseh pet možnih dodatkov skupaj da kopijo izbrane 45-kape. Tako ostane 4.564 razredov, med katerimi so lahko še nekatere razširljive kape. Njihovo ponovno preverjanje je varno. Označimo izbrano 45-kapo z $A$ in poljubno preostalo 40-kapo z $B$. Zadošča preizkusiti $A,f(B)$ po odstranitvi obeh translacij.

Linearni deli avtomorfizmov $A$ imajo red 720. Delovanje na urejenih bazah je prosto, ker linearna preslikava, ki fiksira bazo po točkah, fiksira vse. Ni netrivialne translacije, ki bi ohranila neprazno kapo, saj bi dobili celo premico. Izbiranje najmanjše naslednje slike po stabilizatorju prejšnjih slik da po enega predstavnika na orbito. Zato je baz

$$
\frac{242\cdot240\cdot234\cdot216\cdot162}{720}
=660.508.992.
$$

Za vsak $z$ izračunamo število parov $m(z)$ s $x+y=-z$, $x\in A$, $y\in f(B)$. Z bitnimi množicami sledimo pragovom 0, 1, 2. Po dodajanju nove točke druge kape je množica s števcem največ $j$ presek stare množice za $j$ z unijo stare množice za $j-1$ in komplementa novih zadetkov. Za $j=0$ uporabimo prazno množico za prag $-1$. Če ostane manj kot 15 mest s števcem največ 2, nobena izbira dveh izbrisov ne zadošča. Sicer se za vsak par izbrisanih točk natančno seštejejo že prazna mesta, mesta z enim od obeh kot edinim zadetkom ter mesta z obema kot edinima zadetkoma.

Ob zadostnem številu mest lahko program najde pričo na naslednji način. Izbere $z$ z največjim $m(z)$ in poskusi $B^*=-z-A$. Prvima polnima plastema $A,B^*$ doda vsa njuna dovoljena mesta v tretji plasti. Rezultat uporabi le ob neposrednem preizkusu velikosti 112 in kapnosti. Če je $q$ število mest s števcem največ 2 zunaj te tretje plasti, ima izvirna kapa s pričo skupnih vsaj $43+m(z)+15-q$ točk. Vsi primeri, ki ne dobijo potrdila s tem preizkusom, se izpišejo. Njihov obstoj sam po sebi še ne bi bil protiprimer.

**Dejansko preverjeno.** Prvi od 19.578 odsekov je obsegal 34.992 baz in 159.703.488 parov baza–razred. Prvi filter je prepustil 1.100 parov, natančno štetje je pri 94 zahtevalo nadaljnji preizkus, vseh 94 je dobilo pričo bližine. Izpis sweep.log ima risks 0. Celota ima 3.014.563.039.488 parov. Preverjeni odsek predstavlja približno 0,0053 % celote in ni statistični dokaz. Dokler ni preverjena celota in razrešena vsaka morebitna preostala lega, E2 ostaja odprta v tem poročilu.


## 9. Povzetek in časi

Časi so iz dnevnikov na istem računalniku. Gre za pretečene čase programov, ki so uporabljali več niti in so deloma tekli sočasno. Seštevki niso procesorske ure. Izključeni so prevajanje, diagnostični poskusi in ponovitve. Skupni koraki so navedeni posebej. Razvrstitev napenjajočih kap v štirih dimenzijah je trajala 1,60 s. Za izdelavo predstavnika 45-kape je bilo potrebnih 0,22 s.

| Trditev | Izid | Kako preverjeno | Čas računanja |
|---|---|---|---|
| E1 | DOKAZANO | Katalog 40-kap, označeni razrezi in vseh 64 mrež | 710,61 s + 19,33 s + 1.239,84 s |
| E2 | NEODLOČENO | Vzporedni del E3, razvrstitev 43-kap, dve razširitvi na 45 in prvi odsek splošnega izračuna | Poleg skupnih rezultatov 0,77 s + 42,83 s + 9,04 s |
| E3 | DOKAZANO | Vzporedne plasti in vsi pari sekajočih se velikih hiperravnin | 14,79 s + 43,62 s + 121,47 s + 551,37 s in kratki kontrolni izračuni |
