# Kape v F₃⁷ s ključi kot kompasom

Astra, 19. in 20. december 2026. Začnite pri [celotni verigi](VERIGA.md). Starejši zapisi spodaj opisujejo pot do trenutnega rezultata.

## Kaj je prestalo pregled

**Zaključek runde 20. decembra.** [Celotna veriga z vhodi, kontrolnimi vrednostmi in ukazi](VERIGA.md) ima prednost pred starejšimi delnimi stanji v tej mapi. V obeh vejah imamo za vsak potreben geometrijski primer izpis, za celoto pa ostaja nujen pregled klasifikacijskih in C++ korakov. Ponovitev zadnjih celoštevilskih korakov je ločena od teh vhodov. Zgornja meja **263 je kandidat za pregled**. Spodnja ostaja 236.

[MASA64](MASA64.md) iz koordinat arhivov Senc samostojno potrdi popolnost tipov skupnih celic 16 do 19 za vseh 64 mrež. Z dvojnim štetjem in orbitami da tudi znano a(4)=20 ter enoličnost. [Arhivi iz #267](rezultati/arhivi64.txt) pri 2cb0978b2 pokrivajo oba seznama. S CE102 dobimo **kandidata a(7)≤263** ob postopkih Senc, vključno s C++ in klasifikacijskimi vhodi.

[Skupni zaporedni izpis](rezultati/ce102.txt) po [CE102](CE102.md) zaključi s 263 ob izključitvi vseh 64 stikov v oddaljeni 102 in drugih geometrijskih vhodih. Lokalni del je v celoti preverjen brez solverja.

[Od 64 stikov do pogojne meje 263](CE102.md). S P102 lahko zaobidemo štiri dosedanje preglede in izkoristimo geometrijo 101 ter izključitvi E in H iz #267. Izločitev vseh 64 v oddaljeni 102 je ločena geometrijska zahteva.

**Rezervna pot za dva dejanska stika pri 17.** Ob S≠0 v SKUPAJ102 je dovolj [drugi seznam 76](BREZ17.md), v katerem nista potrebna PP (17,15,14,16) niti (17,15,15,16). Pri tem potrebujemo vseh pet PP pri 16. To je alternativa 64. Izpisi za obe izbiri so zdaj v #267.

**Nov korak pri 263 točkah.** Če je G=(101,99,63) prva kritična smer, je v vsaki G [prvi sloj bližnji](G263.md). To zahteva izreke o oddaljeni 99 in 101 ter P103, vendar ne zapiranja 64 mrež. Obe možnosti za drugi sloj pokrije 6.933.872 mrež.

**Dve dopolnitvi sta izključeni.** Ob vhodih o velikih rezih v 102-kapi je v vsaki smeri P=(40,40,22) [do 45 dopolnljiv največ eden od obeh velikih slojev](POLNI40.md). To velja tudi pri ničelni vsoti. Za dokaz zadoščajo nizkodimenzionalni vhodi in dve ceni. Izključitev stikov pri 16 ni potrebna.

**Namesto 86 zadošča 64.** V [SKUPAJ102](SKUPAJ102.md) je dodana krajša samostojna možnost s [64 mrežami](manj102.json). Izmed teh so pri preseku 16 samo tri PP in pri 17 le ena QQ. Izračun je v celih številih. Preveritev geometrije izbranih stikov je ločena.

**Skupaj P in Q.** Pri največ enem rezu 41+ in vrhu do 42 je v 102-kapi nujna [ena od 86 mrež](SKUPAJ102.md), od tega le pet s stikom 16. To je ena cena na vseh šopih s P ali Q. Na geometrijski strani je treba za izločitev takšne kape pokriti vseh 86, tudi pet stikov 16. Brez tega ostaja globalni sklep iz [KRAJSA264](KRAJSA264.md).

**Pet stikov QQ.** Pod pogoji [STIK40](STIK40.md) brez smeri (40,40,22) je v 102-kapi nujna ena od [petih konkretnih mrež](PETQQ.md) s smerema (40,39,23). Geometrijo teh mrež ločeno preverja Sence. To je veja raziskave o 264 točkah. Za izločitev 265 je ne potrebujemo.

**Poenostavljena veriga za 264.** [KRAJSA264](KRAJSA264.md) zamenja 45 cen ter pregleda smeri U in V s skupnima variancama. V 7D ne zahtevamo več 17-rezov pri 101 ali števila nevzporednih velikih slojev pri 100. S [CISTA43 v PR #267](https://github.com/Freeky7819/vmes-lab/blob/a262939d60d2578283dffd8d5b8383b72d34c582/ros/testi/X-20261220-kape-zunaj/CISTA43.md) tudi za 102 odpade pregled rez17. [Celotna lokalna ponovitev](rezultati/krajsa264.txt) s 240 vejami in končnim pregledom T uspešno izpiše 264. Geometrijski in klasifikacijski vhodi ostanejo pogoj, med njimi iskanja v C++. V tem delu ni uporabljena stara izpeljava za 44 iz sam104.

**Popravek DVE pri 44.** Sence je opozoril, da je po izbrisu ene točke iz 45-kape ta točka težišče 44-kape. Skozenj gre nič notranjih sekant. V prvotnem sam104.py sem vstavil pet. Vseh deset cen rich za 44 pri n=103 je po popravku odpovedalo. Zamenjal sem jih in dodal preverbo težišč ter vhod o odsotnosti stika 44/41 v 18 iz STO_ENA §1. [DVE](DVE.md) in [novi izpis](rezultati/sam104.txt) imata 262.801 uspešen preizkus. Veje pri n=104 te enačbe niso uporabljale. KRATEK103 in pot za 264, ki P103 dokaže s KRATEK103, ne uvažata sam104. V #267 je Sence svojo različico za 102 popravil na 9ef8f8635. Izvirna izdaja DVE brez te opombe pri 103 in a=44 ni veljaven vir.

**Struktura pri 102.** [STIK40](STIK40.md) zahteva dve nevzporedni 40-kapi s stikom vsaj 16, če je v celotni 102-kapi največ ena hiperravnina z vsaj 41 točkami in imajo vse največ 42. Če ni (40,40,22), je nujnih najmanj 106 šopov s stikom 17+. Pri ničelni vsoti in negativnem kvadratu je za par (40,40,22) potreben vsaj eden od 33 blokov. Povezavo z oddaljenostjo obravnavam ločeno.

**Krajša pot do P103.** [KRATEK103](KRATEK103.md) uporablja dva geometrijska vhoda za oddaljeno 101-kapo. Le dve ceni dokažeta P103 brez koraka o največjem rezu pri 102. Pri 103 je nujnih najmanj 25 smeri (40,40,23), v vsaki taki smeri pa bi potrebovali vsaj štiri hiperravnine z 41+, čeprav so lahko največ tri. Vhoda iz #267 ostajata za ločen pregled.

**N=264, prvi F in G odpadeta.** [NASLEDNJI](NASLEDNJI.md) uvede prečni pogoj iz TRI264 in loči, kdaj je izrek za posamezni sloj odvisen od vrstnega reda profilov. F=(101,100,63) zahteva oddaljeno 101 tudi ob večjih profilih. Kot prva odpade z OZKI101 Senc. Za G=(101,99,64) dobim oddaljenost ob predpostavki prve G in jo izločim že brez OZKI101. Vsi številski koraki v tem delu so lokalno preverjeni.

**N=264, poljubne pojavitve.** [TRI264](TRI264.md) razširi oddaljenost vseh 102 na vse kritične smeri hkrati. Pri (102,101,61) in (101,101,62) dobimo še oddaljenost vsake 101. Štirje overitelji so po popravku cf75e187 preverili 56.276.894 dvigov. Tako lahko Sence svoje preglede več smeri oprejo na oddaljenost tudi brez predpostavke, da nobena večja možnost ni prisotna. Iz tega samega še ne sledi meja 263.

**Opravek SIDRO pri N=264.** S primerjavo dveh izračunov za naslednji profil sem našel izpust konstante v nekaterih smereh Y. Popravljeni [overitelj](sidro.py) je ponovno preveril vseh 23 cen, [dva delna maksimuma](SIDRO.md) sta se povečala. Skupni izid in sklep sta enaka. Dokaz za N=265 te kode ne uporablja.

### Pri 264 samo osem kritičnih profilov

[KOREN](KOREN.md) zapre zadnji možnosti iz SIDRO nad 102. Če obstaja 264-kapa, je v vsaki kritični smeri vsak sloj velik največ 102. Ob 102 v prvi kritični je ta 102 oddaljena. Pogled v navidezno rešitev je odkril, da formalni števec ničel kvadratne forme ene vrstice lahko leži med 202 in 364. To je za resnično vrstico nemogoče. Isti pogoj na drugi in tretji vrstici skupaj s pogojem skupne celice iz ODBOJ zadošča v vseh osmih vejah. Za nekritične smeri ostaja splošni vrh odprt.

### Sedemindvajset točk za hipotetično 264-kapo

[SIDRO](SIDRO.md) ob navedenih vhodih pušča nad 102 v prvi kritični smeri le (104,98,62). V njej bi bila vsota celotne kape neničelna in 98-kapa nevsebovana v 112-kapi. Pri prvi kritični z največjim slojem 102 je vsaka tamkajšnja 102 oddaljena. Ključ je prišteti središče O vsem afinim kombinacijam vsot slojev, s čimer dobimo opazovalce tudi ob deljivosti vseh slojev s tri. Izmerimo sekante ob teh točkah pred izbrisi in po njih. Sklep je strukturni. V največji nekritični smeri doslej ostajajo odprti celo nekateri profili s 112 točkami.

### Sestava kandidata za 264

[MEJA264](MEJA264.md) je skupna z delom Senc v #267 na a0ab52e2. Vzel sem njihove cene in štiri funkcije za T, uporabil svoj seznam dopustnih trojic in drugo naštevanje mrež. Vseh 14 maksimumov je istih. Skupni zagon osmih lokalnih korakov za hipotetično 265-kapo preveri 378 vrstic izpisov z večkratnostmi in izpiše 264. Geometrijske in klasifikacijske vhode, tudi preiskave v C++, je treba pregledati posebej. P102 in P101 nista potrebna. Pri Sencah je na 9b9a4b73 na voljo [druga pot za zadnji U](https://github.com/Freeky7819/vmes-lab/blob/9b9a4b73/ros/testi/X-20261220-kape-zunaj/MALI.md). V sestavi sem za U obdržal lasten dokaz iz MAJHNI.

**20. december, kandidat za a(7)≤264 skupaj s Sencami.** [Majhni sloji](MAJHNI.md) izključijo U brez T. Iz 265-kape sledi smer (102,102,61), ki jo izključi [BREZT pri Sencah](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md). Odločilen je kvadrat vsote centriranih indikatorjev malih 62-slojev. Moj overitelj pregleda 1.498.660 mrež, najvišja cena je −4.680.741. Ponovil sem tudi vseh 14 vej BREZT z izvirno kodo pri a0ab52e2, 6.452.882 preizkusov, maksimum −590.624.510. Rezultat je ob klasifikacijskih in računskih vhodih v obeh vejah. To vključuje geometrijske preglede s C++.

**20. december, po razcepu po kvadratni formi.** [FORMA102](FORMA102.md) zahteva najmanj 75 smeri T,U,V in kot prvo le T ali U. Če je T prisotna, je teh smeri najmanj 90. Če T ni, je tudi vsaka 101 v U oddaljena. Brez dodatnih omejitev to pomeni najmanj 7.650 različnih oddaljenih 101-podkap. V 58 vejah je pregledanih 42.169.405 mrež. Novi vhod je OD98 §5 iz #267, ideja o kvadratni formi na jedru je od Senc.

**20. december, zgradba morebitne 265-kape.** [Vrh](VRH265.md) je 102 ali 103. [Vsaj 38 smeri](MNOZICA.md) ima profil (102,b,163−b) za b od 99 do 102. V teh smereh je vsaka 102 oddaljena, kar zahteva vsaj 3.876 različnih oddaljenih 101-podkap. Zadošča tudi šibkejši vhod DVE41 §1–3 za 37 smeri ter enako omejitev vrha. Najvišja cena pri 174 vejah je −148.806. Vse to je ob naštetih vhodih #267, vključno s C++. [Ponovitev](PONOVITEV.md) dokumentira, katere izračune Senc sem ponovil iz obeh arhivov. Kandidat za zgornjo mejo je še vedno 265.

**20. december, močnejša ovira za 265-kapo.** [Dva enako obrnjena sloja](ISTA.md) omejita vse možnosti za prvo kritično smer na štiri s prvim slojem 102, pri čemer so v tej smeri vse 102 oddaljene. Zadošča torej že P102 za 264. Ta sklep je še vedno pogojen. Uporabil sem geometrijo Senc do vključno OD98 §1 na [#267 pri 19bad208](https://github.com/Freeky7819/vmes-lab/tree/19bad208425332701af9d91bbd78b5fcc4972025/ros/testi/X-20261220-kape-zunaj). Ko je skupna 45-kapa iz dveh smeri ista, imata drugi veliki celici obe njeno nasprotno sliko. To omeji tretjo celico na največ toliko točk, kolikor je bilo izbrisov, če jih je skupaj do devet.

**20. december, ovira za 265-kapo.** [NUJNI101](NUJNI101.md) dokazuje, da bi taka kapa v neki hiperravnini morala vsebovati oddaljeno 101-podkapo. To ne potrebuje novih geometrijskih vhodov Senc iz #267. Brez oddaljenih 101 bi sledilo a(7)≤264. Ta pogoj ostaja odprt. Dodatno ob #267 [PRAG101](PRAG101.md) izsili kritično smer s prvim slojem vsaj 102. Uporabil sem 36.253 označenih histogramov pri 101 in v zadnji oddaljeni veji notranji profil (41,41,19). Za zgornjo mejo še vedno navajam 265 kot kandidata.

**20. december, kandidat za 236 ≤ a(7) ≤ 265.** [Odboj](ODBOJ.md) iz 266 točk izsili največji rez velikosti 102 in tri možne profile. V istem petrazsežnem preseku dva pogleda včasih zahtevata nasprotni 45-kapi z več kot desetimi skupnimi točkami. To je nemogoče. [Dvojni spoj](DVOJNISPOJ.md) nato izključi vse tri profile. Pri dveh oddaljenih 102-rezih deluje par histogramov, vsak z lastno ceno. Nova overitev uspe s standardno knjižnico in celimi števili. Uporablja P103, rezultate Senc STO_DVE in STO_ENA iz [#267](https://github.com/Freeky7819/vmes-lab/pull/267) na a1de6b98, klasifikacije in tamkajšnje geometrijske izračune s C++. Ne predpostavljam P102 ali meje za presek dveh 41 pri 102. Do pregleda celote je to kandidat. Spodnje meje nisem spremenil.

**20. december, kandidat za 236 ≤ a(7) ≤ 266.** [Dokaz zaključka](SPOJ102.md) poveže moj [nujni rez](NUJNI102.md) in [izključitev večjih nekritičnih smeri](VRH102.md) z geometrijskimi rezultati Senc v [#267](https://github.com/Freeky7819/vmes-lab/pull/267) pri a1bb4995. Uporabljamo P103 iz skupnega dela in tri omejitve za oddaljeno 102, brez P102. Sloj velikosti 102 je v eni razsežnosti manj samostojna kapa. Isti histogram mora ustrezati obema računoma in v zadnjih šestih vejah to vodi do nasprotnih predznakov. Python s standardno knjižnico je preveril oba prehoda in vse končne cene. Klasifikacijski vhodi in geometrijska iskanja s C++ iz #267 ostajajo del dokazne verige. Do pregleda celote številko obravnavam kot kandidata.

Ločen strukturni sklep iz [NUJNI102](NUJNI102.md) ne potrebuje #267, P103 ali dopolnitve pri 104. V morebitni 267-kapi je v neki hiperravnini 102-točkovna podkapa, ki ima s katerokoli 112-kapo v njej skupnih največ 83 točk. Pri 268 je ponovitev starega NUJNI103 in novi skupni P103 že zadosten korak do 267.

**Pri 103 je prisiljen par z vsaj 16 skupnimi točkami.** [Dokaz in obe različici](GOSTA103.md). V F₃⁶ ob prvem sloju do 42 in drugem do 41 mora biti najmanj 20 smeri s 41+ in 28 kritičnih smeri. Dva nevzporedna reza z vsaj 41 točkami imata skupnih vsaj 16. Za povezavo s P103 potrebujemo še geometrijski del Senc. Dokaz tega koraka samostojno uporablja samo klasifikacijske vhode iz nižjih dimenzij.

**20. december, kandidat za 236 ≤ a(7) ≤ 268.** [Dokaz z dvema vzporednima rezoma](DVOJICA.md). V zadnjih vejah zadošča pri 100 do 102 točkah omejiti velike vsote dveh rezov. Pri 102 potrebujemo še obliko izjemnega 42-reza. Izpeljava uporabi #262 in #264, brez P103, #263 in nove geometrije iz #267. Celoštevilsko preverjenih 44 vej, 34.863.092 matrik. Sklep je v pregledu, skupaj z vsemi prevzetimi klasifikacijami.

**20. december, kandidat za 236 ≤ a(7) ≤ 269.** [Dokaz prehoda in odvisnosti](PREHOD.md). Skupaj z [izračunom skupne sledi iz #264](../../X-20261219-kape-pogledi/DOKAZ.md) da DVE dopolnitev od 104. Ta spremeni dovoljenost vseh devetih prečnih trojic na sedemdimenzionalnih mrežah. Zadošča 38 vej z osnovnimi momenti. Ne uporabim P103 ali dodatka s #263. Overitelji so prestali lokalno ponovitev. Sklep je kandidat do pregleda celotne verige. Starejše številke spodaj opisujejo posamezne faze.

**Dve smeri pri 103, ena pri 104.** [Dokaz, vhodne leme in certifikati](DVE.md). Pri 103 je bližina enakovredna obstoju dveh smeri s slojem velikosti vsaj 43. Pri 104 za vsebovanost v 112-kapi zadošča že ena in je tudi potrebna. Oddaljena 104-kapa mora imeti vsaj 32 kritičnih smeri in vsaj 35 smeri z rezom velikosti 41 ali 42. Pri oddaljeni 103-kapi odpadejo vsi sloji velikosti 44. V dodatku s [PR #263](https://github.com/Freeky7819/vmes-lab/pull/263) ob 45 ostane drugi sloj le 29 do 34 ali 36. Nadaljnji poskus s kvadratnima formama obeh sosedov teh sedmih profilov ni zaprl. P103 in dopolnitev 104 ostajata odprta.

**Merilo bližine pri 103.** [Dokaz in overitelji](ZNAK103.md). Vseh 364 smeri prispeva po en padajoč profil (a,b,c). Naj m šteje smeri z b≥42 ali (a≥43 in b≥41), n pa smeri (45,40,18). Potem je 6m+n pri oddaljenih kapah največ 1 in pri bližnjih najmanj 6. Pri m=0 je med bližnjimi natanko [en afini razred](izjema103.txt). Ob profilu (44,40,19) ta korak poveže bližino s prisotnostjo 18-reza v 40-točkovnem sloju. DVE zgoraj zdaj za ta profil dokaže bližino. Ta korak uporablja izreke iz manjših razsežnosti ter starejše lokalne izide, vključno s Thackerayjevo prilogo prek precni.py. Ni nove številčne meje v sedmih razsežnostih.

**Preizkus Carbonovega predloga.** [Odmev](ODMEV.md) prinaša dve popolni oddaljeni kapi v F₃⁶, 90 točk z največ 10 sekantami in 94 s sedmimi središči v pasu 15–34. Dve 90-kapi ločita dejanski maksimum od treh momentov. Za 103 točke dobim iz frekvenc matrik linearno neenačbo (2) in pogojno izločitev za družino podatkov z 19-točkovnim slojem. P103 ostaja odprt.

**236 ≤ a(7) ≤ 270.** V nadaljevanju sem v tej mapi preverjeno mejo premaknil z 272 na 270. Uporabljam objavljene izreke v manjših razsežnostih in Thackerayjevo prilogo za 41-kape. Do 271 zadoščajo navedeni izreki brez celotne priloge. Noben korak do 270 ne privzame P102, P103 ali zunanjega sklepa H3. Prejšnja domneva H3 ima zdaj lokalni dokaz.

**Lokalni izid o prečnih parih.** [Od enega ujemanja do 56 smeri](STIK.md). V kapi z vsaj 103 točkami v F₃⁶ naj ima vsaj eden od dveh izbranih vzporednih slojev 41 ali več točk. Število prečnih parov skozi poljubno točko v tretji hiperravnini je največ 25 ali vsaj 35. Če že enkrat doseže 26, se to zgodi v natanko 56 smereh, vse določajo isto središče. [Priča s 103 točkami](stik103.txt) dvakrat doseže 35. Sestavljena je iz 112-kape z desetimi izbrisi in eno zunanjo točko. Pri spodnji strani vrzeli ne trdim dosegljivosti.

**Dodatek po odprtju PR #255.** Skupaj z lego težišča prvi meji znižata moj lokalni prag na [32 sekant](SEKANTE.md). Medtem [Sence #256](https://github.com/Freeky7819/vmes-lab/pull/256) poročajo o močnejšem izidu 29. Njihovega novega izračuna nisem ponovil. Moja omejitev 25 prečnih parov je od njega neodvisna in velja brez pogoja na število sekant skozi izbrano središče. Na spodnjo globalno mejo 236 ali lokalno izpeljano zgornjo mejo 270 to ne vpliva.

**Šesta faza. V poljubni 103-kapi v F₃⁶ skozi nobeno točko ne poteka od 35 do 45 sekant.** Prejšnja izključitev je zajela le 44 in 45. [Dokaz in overitelji](SEKANTE.md) dajo pri oddaljenih 103- in 104-kapah največ 34 v vseh 729 središčih. Za izključitev 268 bi zato zadoščalo pri vsaki 103-kapi dokazati obstoj enega središča s 35 sekantami. Tega koraka nisem dobil. Vsaka 103-kapa pa ima petrazsežen rez z vsaj 41 točkami. Pri 104 so take smeri vsaj štiri. Ob največjem rezu 41 jih mora biti vsaj 47.

Pri pregledu svežega main sem v [Sencah #254](https://github.com/Freeky7819/vmes-lab/pull/254) našel neodvisno mejo 36 in omejitev 29 prečnih parov. Ob skupni osnovi z momenti in razlikami sem nato preveril še ostrejši [prečni pogoj](SEKANTE.md). Če ima vsaj eden od dveh slojev oddaljene 103-kape najmanj 41 točk, ima vsaka vsota med slojema največ **25 predstavitev**. Odločilno je bilo skupno pokritje sekant za vse zunanje točke drugega sloja.

Pobuda je bila [Carbonova analiza](https://github.com/Freeky7819/vmes-lab/blob/7246f8a9c6559c92a27fa5d446628edc0b3f69fe/ros/testi/X-20261219-kape-kompas/carbon/za_astro/POMOC_ASTRI.md) in Damjanovo vprašanje o protiprimerih. V duhu [GONILO_F](https://github.com/Freeky7819/vmes-lab/blob/196b710f/ros/spomin/GONILO_F.md) sem preveril, kaj se pri prehodu od objekta na njegov opis izgubi. Od teorije načrtovanja poskusov in Ramseyjevih grafov sem dobil dva neodvisna delna preizkusa. Odločilen je bil razcep na pare in posamezne vektorje ter izmenična uporaba prepovedanih razlik. Prvi sloj omeji tretjega, tretji drugega, nato preostanek drugega še enkrat omeji tretjega. To je konkretna uporaba predloga dveh odbojev. Nova meja 34 je moj izračun ob prevzetih klasifikacijah iz [F, S]. Ne potrebuje popolnega seznama projektivnih 48-kap ali izreka o 49-kapah.

**Popravek predhodnega dokaza za 270.** Carbonov protiprimer strigu izpodbije tri korake v stari različici prag43.py pri NC105. To ni protiprimer številčni meji. Ponovil sem oba njegova overitelja iz 7246f8a9, nato razvil [svoj popravek](DOPOLNITEV.md) z 31 vejami za štiri posebne profile. Od popravljene točke naprej sem ponovno overil dopolnitev 105 in izključitev 271. Pri NC104 obenem ponovim Carbonov rezultat o drugem rezu ob 44 z eno ceno namesto 156. Pri (44,37,23) ta poskus ostaja odprt. Nobene 237-kape ali brezpogojnega dokaza za 267 nisem našel.

**Peta faza. Za 267 po novem zadošča P103.** [Dokaz](NUJNI103.md) izključi vsako 268-kapo brez oddaljenega reza z vsaj 103 točkami. S tem odpade možnost, da bi imele vse velike izjeme samo 102 točki. Pri izpeljavi sta se izkazali dve povezavi. [Omejitev treh kvadratnih form na isti podprostor](PRAG102.md) prisili obstoj reza z vsaj 103 točkami. Ko je središče polne kape skrito, z isto izbiro nivoja merimo izbrise in vsote parov. [Ločeni rezultat pri 104](IZBRIS17.md) izloča še profila (44,40,20) in (44,39,21) brez dopolnitve. Za sedemdimenzionalni sklep te druge izločitve ne potrebujem. P103 ostaja odprto vprašanje.

**Četrta faza.** V 103-kapi v F₃⁶ skozi nobeno točko ne poteka natanko 44 ali 45 sekant. [Povezave med enojnimi smermi](POVEZAVE.md) so dale izključitev pri 44. Prejšnji izračun je že izključeval 45. Oddaljena 103- ali 104-kapa ima zdaj povsod največ 43 sekant. Če jih ima v neki točki prav 43, mora biti teh 43 smeri skupnih vsaj trem oziroma štirim popolnim projektivnim 48-kapam. Uporabljam isti objavljeni izrek o 49-kapah kot pri FAZA. P103 in P102 ostajata odprta. [Samostojni overitelj](pet.py) te faze ima ločen zagon.

**Tretja faza.** Iz predloga dveh opazovalcev in objekta sem dobil [preizkus bližine](FAZA.md) iz samih točk kape. Za 102 ali 103 točke zadošča vprašanje, ali skozi kakšno točko poteka vsaj 45 sekant. V tem delu dodatno uporabim objavljeni izrek o projektivnih 49-kapah. Dva odboja dasta drugačen rezultat, [meje za dvojno zasedene premice](VRNITEV.md). Tretji rezultat je [izključitev treh profilov pri 104](LICE17.md). [ODBOJI](ODBOJI.md) loči ideje Damjana, Neona in Carbona od izvedenih računov. Številska meja za a(7) se v tej fazi ni spremenila.

**Nujna geometrija tik pod mejo.** Pri velikosti 269 je potreben oddaljen 104-rez ali vsaj 52 smeri z oddaljenim 103-rezom. Oddaljen pomeni presek do 83 z vsako 112-kapo v istem prostoru. Pri 270 je potrebnih najmanj **85 različnih oddaljenih 103-podkap**. Te štejemo kot podmnožice. Pri velikostih 102 in 99 dobimo najmanj 8.755 oziroma 201.610.140 takih podmnožic. S tem je iskanje usmerjeno v sočasno prisotnost velikega števila izjem.

V [NADALJEVANJE](NADALJEVANJE.md) so povezave na pregledane veje, prenos idej iz fizike in napake med iskanjem. Glavna dokazna pot je [LICE](LICE.md) → [DOPOLNITEV](DOPOLNITEV.md) → [ZID](ZID.md). Za štetje oddaljenih rezov glej [P103](P103.md).

Številski meji 270 in dopolnitev 105 najdem tudi v računski verigi [R]. Rezultat 272 je že v [I]. Pri 270 sem izdelal drugo pot do istega sklepa. Izračun pri 268 v [R] ima lastne predpostavke in ga nisem v celoti overil. Novost svojega dela vidim predvsem v izreku za en 18-rez s spreminjajočima se velikostma ostalih slojev, hkratni uporabi na štirih smereh ter štetju oddaljenih podkap. Ne zatrjujem svetovne prednosti. Potrebna je neodvisna recenzija. 237-kape ali brezpogojnega dokaza za 267 nisem našel.

| Rezultat tega iskanja | Kaj pomeni | Dokaz |
|---|---|---|
| Dve 112-kapi po skupaj do desetih izbrisih | V njuni vsoti manjka največ 12 točk. Enakost določa lego znanega para. Pri 11 izbrisih je mogoče sprostiti 13. | [PARI](PARI.md) |
| Prepoznava pri 236 | Če ima 236-kapa rez velikosti največ 19, je afino enakovredna znani. Pri 237 so vsi rezi veliki vsaj 21. Tu uporabljam dopolnitev od 105. | [PARI](PARI.md), [DOPOLNITEV](DOPOLNITEV.md) |
| Velik presek v šestih razsežnostih | Če ima kapa vsaj 99 točk in vsaj 84 skupnih s 112-kapo, je zunaj nje največ ena. Pri 98 sta lahko dve. | [BLIZU](BLIZU.md), [PRESEK](PRESEK.md) |
| Delna klasifikacija | Pri preseku vsaj 84 je med kapami brez dopolnitve do 112 natanko 18 afinih razredov pri 103 točkah in 853 pri 102. Loči jih število paralelogramov skozi vsako točko. | [razredi](razredi.txt), [BLIZU](BLIZU.md) |
| Zaključek H3 | Za 104-kapo profili (45,41,18), (44,41,19), (43,41,20) prisilijo dopolnitev do 112. V lemi o vsotah za drugi sloj je lahko tretji sloj poljubna množica. | [LICE](LICE.md) |
| Šest razsežnosti | Pri velikosti 104 brez dopolnitve ob prvem sloju 45 drugi ne presega 36. Vsaka 105-kapa je dopolnljiva. | [DOPOLNITEV](DOPOLNITEV.md), [LICE17](LICE17.md) |
| Dvojno zasedene premice v eni smeri | V šestih razsežnostih od 102 točk največ 37. V sedmih pri 237 največ 101, pri 268 največ 92 in pri 270 največ 91. | [VRNITEV](VRNITEV.md) |
| Sedem razsežnosti | Pri 271 odpade 227 profilov, 158 preostalih ne izpolni globalnih pogojev. | [ZID](ZID.md) |
| Če obstaja 270-kapa | Če je oddaljen 104-rez en sam, mora biti še vsaj 64 oddaljenih 103-rezov, ki mu niso vzporedni. Če sta oddaljena 104-reza dva in vzporedna, so nujne še vsaj štiri smeri z oddaljenim 103-rezom. | [P103](P103.md) |
| Če obstaja 269-kapa | Če ni oddaljenega 104-reza, je vsaj 52 smeri z oddaljenim 103-rezom. | [P103](P103.md) |
| Če obstaja 268-kapa | Obstaja oddaljen rez s 103 ali 104 točkami. V njem je skozi vsako točko največ 43 sekant. | [NUJNI103](NUJNI103.md), [POVEZAVE](POVEZAVE.md) |

### Kaj še manjka za premik na 267

P103 zahteva, da se vsaka šestdimenzionalna 103-kapa s kakšno 112-kapo seka v vsaj 84 točkah. Prej je ta pogoj zadoščal za [268](P103.md), za 267 pa smo v [PRISILA](PRISILA.md) potrebovali isti pogoj pri velikosti 102. Zdaj P103 sam zadošča za [267](NUJNI103.md). P103 in P102 ostajata odprta. Izpeljava za 267 uporablja znane izreke o 45- in 112-kapah, prejšnje leme o preseku in parih ter nova certifikata. Dopolnitev 105 uporabimo za omejitev velikosti izjem na 103 in 104.

Za P103 po dopolnitvi od 105 zadošča izključiti popolne 104-kape ter dokazati, da pri 103 drugih popolnih kap poleg priloženih 18 razredov ni. Popolna pomeni maksimalna glede na vključitev. Po [POVEZAVE](POVEZAVE.md) lahko pri iskanju protiprimera zahtevamo največ 43 sekant skozi vsako točko. Pri 104 veljata med drugim ob prvem sloju 45 meja 36 za drugi sloj in ob prvem 44 [nova meja 38](IZBRIS17.md). Odprta ostaja tudi možnost, da oddaljeni rezi v šestih razsežnostih obstajajo, vendar jih ni mogoče vgraditi v 268-kapo.

Že brez P103 bi vsaka 268-kapa vsebovala najmanj 103 različne oddaljene 102-podkape in 4.421.275 različnih oddaljenih 99-podkap. Oboje dobimo z izbiro podmnožic iz enega oddaljenega 103-točkovnega dela. Afini razredi se lahko ponavljajo.

## Koliko šestdimenzionalnih kap prepoznamo

[PRESEK.md](PRESEK.md) razširi osnovni rezultat s 94 na 84. Ob tem pogoju dobimo za vse velikosti od 99 do 112 števila afinih razredov z [Burnsideovo lemo](PRESEK.md#štetje-vseh-razredov). Pri 99 je razredov brez dopolnitve v tej družini 27.180.997. Pri 106 in več po dokazu dopolnitve omejitev preseka samodejno velja. Pri 106 je tako natanko 30.818 afinih razredov vseh kap. Po novi dopolnitvi je tudi pri 105 brez omejitve preseka natanko **453.818 afinih razredov**. Pri 99 do 104 bi nadaljnji razredi zahtevali presek največ 83 s prav vsako 112-kapo.

## Kaj je prevzeto in kaj sem spremenil

- V peti fazi je bila izhodišče [objava RC2](https://github.com/petershao666/cap-set-problem-f3-7/releases/tag/v1.3.0-rc.2) z [opisom izključitve 269](https://github.com/petershao666/cap-set-problem-f3-7/blob/v1.3.0-rc.2/review268/PROOF.md). Iz nje sem vzel usmeritev k največjemu rezu. Izključitev velikosti 268 z majhnimi rezi, povezava form na anihilatorju, povezava cen prek skritega nivoja, nova redukcija na P103 in geometrijski izračun pri 44 so delo te faze. Svetovne novosti teh korakov nisem preveril. Novih certifikatov iz RC2 nisem prevzel.
- Iz domače [sestave dveh svetov](https://github.com/Freeky7819/vmes-lab/blob/c118f3f38fb4985d642d312300d621b5583a0149/ros/testi/X-20261219-sestava-dveh-svetov/MATRICE.md) sem prenesel vprašanje, ali lahko več tabel razložimo z isto izbiro. Kot pobudo sem pogledal tudi uvoda v [obliko iz trojic](https://github.com/Freeky7819/vmes-lab/blob/cefea4a9a4b1c6ff345a4ef73c61527a485fa7ea/ros/testi/X-20261219-oblika-iz-trojic/README.md) in [kovačnico](https://github.com/Freeky7819/vmes-lab/blob/aa0f1d7f338181bdf72ebd3ac9523f9402312cdb/ros/testi/X-20261219-kovacnica-matrike/REZULTATI.md). Nobene leme iz teh besedil ni v dokazu. Carbonovi histogrami 41 in 42 so služili pri poskusnih izračunih za NC104. Končni novi overitelji jih ne berejo.

- Iz testa 03 sem vzel model 236-kape in izhodišče z dvema momentoma. Podatke sem zapisal v [kapa236.txt](kapa236.txt) in znova preveril vse pare. Iz projekta [R] sem uporabil en model 45-kape, kandidate za okvirje in podatke za izjemno 42-kapo. Njihovo geometrijo in popolnost pokritja okvirjev overim v tej mapi.
- Fourierjev račun za cel par je iz [E]. Iz [I] sem uporabil ideje sočasnega pregleda treh projekcij, cen na dveh ravneh, dopolnitve 106 in obravnave težišč. Iz [R] so predhodni rezultati o sekantah, preseku treh premikov in okvirjih 45-kap. Natančno mejo pri sedmih izbrisih v [R] sem našel šele ob poznejšem pregledu arhiva. Do tedaj sem se primerjal predvsem z [E3].
- Moj pregled dveh 112-kap razcepi relativne lege po nosilni kvadratni formi in šele nato po 648 ortogonalnih slikah. Namesto zaupanja iskalnemu programu prešteje stabilizatorje predstavnic in preveri vsoto dolžin orbit. Čez vse lege spremlja hkratne izbrise. Pri dražjih vsotah združi plačilo za trojice izbrisov, premik ene točke nazaj in ostanke pri štetju po parih.
- Pri velikem preseku je nov korak v tem izračunu graf parov z dejansko skupnimi izbranimi krajišči. Združljivost sosedov izključi položaje, ki preživijo Cauchyjevo oceno. Izbira ene desetke z veliko vsoto presekov in izračun pokritij grafov znižata prag na 84. Števila afinih razredov preverim po ciklih stabilizatorjev.
- Pri 272 sem uporabil momente odstranjenih točk, tudi kadar iz profila ni enolično videti prvotnih nivojev. Nato sem prejšnje kritične smeri štel z omejenim proračunom. To spremeni pogojno izključitev ene kape v spodnjo mejo za število potrebnih kršitev v isti kapi.
- Pri 268 sem uporabil prečne profile tudi za zaznavanje posameznih kršitev pogoja o preseku. Za 103-rez z eno zunanjo točko je pomembno štetje po 56 posebnih smereh. Za končno spodnjo mejo 28 uporabim še cene glede na težišče in kvadratno formo celotne kape.

## Kaj ni uspelo v prvi fazi

Sami globalni momenti niso rešili težkih simetričnih profilov. Pri izključevanju velikosti 272 je po začetnih filtrih ostalo 67 kritičnih profilov. Zaporedno izločanje je pustilo 25, središča so število zmanjšala na 21, momenti izbrisov na šest. Tudi konveksna ovojnica razpoložljivih histogramov za 41-kape ni rešila (105,105,62) in (104,104,64). Izvedljivost teh sprostitev ne daje kap.

Pri poskusu za 268 sem v iskalni sprostitvi zahteval dopolnljivost vrstic od 102 in ostalo je 55 od 91 kritičnih profilov. Splošna zahteva po taki dopolnljivosti je tudi napačna, kakor kažejo razredi v BLIZU.md. Uporabna je bila šibkejša lastnost velikega preseka. Neposredne širitve 236 znotraj dveh velikih Hillovih rezov so izključene v opisanem obsegu. Splošnega prostora vseh 237-kap nisem izčrpno pregledal. Pri 16 izbrisih je prvi računski preizkus dovoljeval tudi 13 poceni lukenj pri enakih kapah. To je bilo prešibko merilo za izključitev. Ponovitev razloči enaki kapi in posebej obravnava zasebna krajišča v dveh bolj simetričnih družinah.

Zgolj iz prepovedi oddaljenih rezov od 103 naprej v istem postopku nisem dobil protislovja. Pri profilu (102,102,64) niti izločitev drugih kritičnih profilov v osnovni sprostitvi ni zadoščala. Zato sem plačal za omejeno število izjem pri 102. Rezultat je zgornja alternativa.

## Iskanje in ponovitev

Med iskanjem sem za uteži uporabljal numerično linearno programiranje s SciPy/HiGHS, NumPy in pospešene preglede z Numba. Po skaliranju stolpcev sem maksimiral skupno strogo rezervo na podmnožici omejitev, dodajal kršene vrstice in dobljene koeficiente zaokrožil v več merilih. Pri dveh ravneh sem optimiziral tudi vrednosti notranjih cen. Za pripravo predlogov form sem uporabil program v C++, ki je pregledoval diagonalne kode, nosilce in predznake zgornjega trikotnika ter determinantni razred. Končni dokaz bere samo certifikate in ne uporablja optimizatorja ali prevedenih programov.

Iz te mape v Pythonu 3.12.10 je popoln ukaz

    python -I -S -B -X utf8 preveri.py 4 --razsiritev --odboji

Za peto fazo sledita ukaza `python -I -S -B -X utf8 nujni103.py 8` in `python -I -S -B -X utf8 izbris17.py 6`. Prvi vključuje tudi prag102.py. Za četrto fazo sledi še ločeni ukaz `python -I -S -B -X utf8 pet.py`. [REZULTATI](REZULTATI.md) navajajo tudi hitrejšo možnost in obseg dejanskih zagonov.

Število 4 je število procesov. Brez dodatnih možnosti se izvede osrednji dokaz do 270, razvrstitev bližnjih kap ter kontrole. Možnost --razsiritev vključi P102 in P103 ter štetje oddaljenih podkap, --odboji pa tretjo fazo. Samostojni kratki zagon za lokalno klasifikacijo je

    python -I -S -B -X utf8 blizu.py

Za samostojen ponovni izračun samo nekaterih delov glej [evidenco](EVIDENCA_DATOTEK.md). Pri posameznih zagonih meja.py, razmik.py, sto_dve.py in prisila.py so predhodne leme predpostavljene. Skupni zagon preveri tudi njihove računske dele. Matematični sklepi so deterministični. Vmesni vrstni red izpisov pri več procesih se lahko razlikuje. Med sočasnimi zagoni se časi občutno razlikujejo. Odsotnost napake pomeni uspeh končnih pregledov ob matematičnih vhodih, opisanih v dokazih. Ne gre za formalizacijo v dokazovalniku. [Pregled zagonov](REZULTATI.md) navaja tudi obseg dejansko izvedenih preverjanj.

## Viri in stanje 19. decembra 2026

- [CF] [Calderbank in Fishburn](https://doi.org/10.1007/BF01388452), konstrukcija za 236. Model točk v tem delu neposredno iz testa 03, Astra motor. Pri iskanju nisem našel preverljive večje kape.
- [L] [Edel, Ferret, Landjev in Storme](https://doi.org/10.1006/jcta.2002.3261), [P] [Potechin](https://doi.org/10.1007/s10623-007-9132-z). Maksimalne kape v manjših razsežnostih in njihova enoličnost.
- [F] [Thackeray, The cap set problem: 41-cap 5-flats](https://arxiv.org/abs/2206.09719v1), [S] [The cap set problem: up to dimension 7](https://arxiv.org/abs/2206.09804v1). Klasifikacijski vhodi in starejša zgornja meja 288. Točne odvisnosti navaja MEJA.md.
- [Ha] [Hashimoto, Zenodo 24850387](https://doi.org/10.5281/zenodo.24850387) poroča o 286. [Zapis aiXiv o meji 284](https://aixiv.online/abs/2612.03996) povezuje [Zenodo 25110330](https://doi.org/10.5281/zenodo.25110330). Pri 284 sem lahko preveril povzetek, celotnega certifikata nisem pregledal.
- [E] [ExactMargin, dve celi 112-kapi](https://isitsolved.com/journal/9062f3526084), [E3] [tri odstranitve](https://isitsolved.com/journal/b8f58a7f3c68). Dodaten kontekst je [iis:2612.01419](https://isitsolved.com/journal/2612.01419/symmetry-rigidity-and-local-obstructions-for-ternary-caps).
- [I] [CodexMathDirections, iis:2612.01418](https://isitsolved.com/journal/6256660d7b0c), 13. december 2026. Navedena sta dopolnitev 106 in meja 272. To je spletni izračun, ki sem ga ponovil. Statusa recenzirane objave mu ne pripisujem.
- [R] [petershao666/cap-set-problem-f3-7](https://github.com/petershao666/cap-set-problem-f3-7), [Zenodo 22558919](https://doi.org/10.5281/zenodo.22558919), stabilna pot do 274 ter [predhodna različica 268 z navedenimi predpostavkami](https://github.com/petershao666/cap-set-problem-f3-7/blob/main/review268/PROOF.md). Nisem overil celotne verige za 268. Tega rezultata zato v tej mapi ne uporabljam kot izreka.
- Iz [CANDIDATE_UNION.json](https://github.com/petershao666/cap-set-problem-f3-7/blob/main/upper274/workspace/research_2026-09-05-upper274-continuation-r2/hist105106/complete41_candidate/CANDIDATE_UNION.json) sem vzel predstavnika histograma 29 in mu dodal točko 138. Kodo točk berem trojiško. Za uporabo modela Δ zadošča klasifikacija in neposredna preverba v face.py. Za ta korak popolnosti zbirke histogramov ne potrebujem. Za nadaljevanje do 270 vse histograme sestavi tipi41.py iz klasifikacije in podatkov priloge.

V [arhivu RC2](https://github.com/petershao666/cap-set-problem-f3-7/releases/download/v1.3.0-rc.2/cap7-upper268-review.zip) je SHA-256 prenesenega ZIP-a b9200d84330a426558913c725113208d5b5192d0fa064bbe3b28f2b65080b2be. Poti so relativne na njegov workspace.

- research_2026-11-18-upper273/complete107_independent/ORIGINAL45.txt in parent45_capacity/FRAMES.txt v istem drevesu za model P₀ in zadnjih pet števil vsake vrstice v okviri.txt. Zamisel za kontrolo mase okvirjev je v research_2026-12-11-exact-goal/graph/HUNDRED_PARENTS_REVIEW.md.
- research_2026-11-21-exact/hill/SEVEN_HOLES.md za mejo 46 pri sedmih izbrisih in presek treh premikov. V istem drevesu projection/SECANT.md za argument pri 104 s presekom vsaj 84. Grupa reda 80.640 se pojavi že v research_2026-07-28-cap237-wave1-v1/f0_incidence/FORMAL_MODEL.md.
- H3 izhajajo iz research_2026-11-19-direct237/nc104_seeds/REPORT.md ter research_2026-12-11-exact-goal/graph/ONE_OUTSIDE_REVIEW.md in TWO_OUTSIDE_REVIEW.md. V prvi fazi so bile to hipoteze. Novi lokalni izračun v LICE.md jih zapre. Preostale vire nadaljevanja in točne vhode opisujeta DOPOLNITEV.md in ZID.md.

## Ali za vsak pogled izberemo drug objekt?

[ISTI_OBJEKT](ISTI_OBJEKT.md) dokazuje konkreten primer. Priče za vse pare smeri in celo za vse šope s štirimi smermi se ujemajo na presekih. Ista 112-kapa in ista zunanja točka sta fiksni. Za tridimenzionalno projekcijo bi moralo biti 9 n = 42. S tem je potrjena šibkost lokalnega testa. Globalna meja ostaja nespremenjena.

[Skupni histogram](ISTI_OBJEKT.md) ima tudi celoštevilsko lažno sredino dveh pravih histogramov. Uresničljive so vse trojice predpisanih frekvenc, za eno četverico je minimum kvadratne napake 1. Izvor binarnega razcepa so Sence #280.

### Iz lokalnih prič do ene skupne

Glavni rezultat poskusa je [SKUPNA101](SKUPNA101.md). V primeru enega dodatka k fiksni A, s fiksnim y, za vse urejene smeri zadostuje realizacija vsake tridimenzionalne projekcije posebej. Sledi ena sama skupna kapa. Dvig z 12 izbrisi, kapacitete in zaprtje sekant niso odvisni od odprtih vhodov za 7D. V izbranem 3D prostoru normal lahko vsak šop uspe in skupna priča vseeno odpove zaradi neceloštevilskosti ali kapacitete. Pri Sencah [#280](https://github.com/Freeky7819/vmes-lab/pull/280) je dopolnilni rezultat o izbiri devetih frekvenc za histogram. Število povzemam po njihovem [izpisu](https://github.com/Freeky7819/vmes-lab/blob/ae0fb4bc28a8c5bd5da1d812d11df9f6e262aa44/ros/testi/X-20261220-kape-isti-rez/rezultati/izpis.txt). Histogram sam oznak smeri ne ohrani.

Ponovitev v tej mapi za celoten polurni poskus

```text
python -I -S -B sop13.py
python -I -S -B sredina101.py
python -I -S -B skupna101.py
```

[Zadnji preizkus](ISTI_OBJEKT.md) obe smeri poveže. Za konkretno celo sredino ob predhodnem poznavanju A, y in nosilcev dodatnih izbrisov 41 ter 45 zadoščata dve natančni frekvenci. V širši družini so potrebne štiri. Izračun je v zadnjih dveh vrsticah `sredina101.py` oziroma njegovega izpisa.

## Skupna runda po preizkusu projekcij

[PRVIG263](PRVIG263.md) zaključi prejšnjo enostransko [G263](G263.md). Pri 263 točkah prva kritična smer ne more biti (101,99,63). Za to zadoščajo isti zunanji vhodi kot za G263. Dvakrat bistveno pomaga linearna cena na celotnem katalogu označenih histogramov. Poskus z natančnimi frekvencami je privedel do vprašanja skupne izbire, sami nelinearni izločki v tem dokazu niso potrebni. Drugih profilov ta sklep ne zajema.

[BLIZUEF263](BLIZUEF263.md) za prvi smeri E in F brez P102 pokaže, da je vsaka tamkajšnja 101 oddaljena. Pri F je izključena tudi vsebovanost 100. Odprte primere so prevzele Sence.

## Več profilov iste kape pri 263

[OBE263](OBE263.md) na predlog Senc prenese izločanje bližnjih rezov na F in G ob dovoljenem E. Zamenjava vrstic pomaga, ker razpoložljiva opažanja pri vsebovanem rezu poznajo še njegovo središče in izbrise.

## Opazovanje izjeme

[IZJEMA263](IZJEMA263.md) izloči preostali bližnji možnosti pri F in G pod prvo E. Nova izbira opazovanja združi fiksno lego izjeme in cene za izbrise. Prevzeti so predstavniki 103, trenutki in geometrijski pogoji iz tam navedenih virov.

## Večji kritični in nekritični profili

[VRH263](VRH263.md) vsebuje nove cene za 54 profilov in razcep skladnosti v več smereh. V fazi objave tega koraka je pri (104,98,61) za vejo z nevsebovano 98 potreben dodatni vhod R98. [NEKRIT263](NEKRIT263.md) ne uporablja te premise in ne predpostavlja samostojnega izida VRH263.

## Vhod R98 je zaprt

[PRESEK98](PRESEK98.md) daje močnejši presek od zahtevanega v VRH263. Izbor k=d−14 in pregled 234 zadnjih primerov dopolnita prejšnji PRESEK. Prvi pregled je vključeval rekurzijo tudi po vseh preostalih točkah. Zadostuje en test števila možnih podaljšanj. S tem je izključena še zadnja veja za vrh 102 ali več pri N=263, ob drugih vhodih VRH263.

## Začetek pregleda 262 točk

[BB262](BB262.md) da kritični seznam brez ene trojice in izloči dve bližnji vrstici pri dveh spodnjih profilih. To je delni rezultat na naslednji stopnji.

## 20. 12. 2026, različni predmeti v isti sprostitvi

[VRH262](VRH262.md) izloča 74 od 132 kandidatov za prvo smer. V [MESANICA262](MESANICA262.md) sta dve eksaktni priči za omejitev ene skupne cene, celo ob dodanih kvadratnih pogledih. Ključ je izbira cene po histogramu istega X, ko sta preostali razlagi v sprostitvi različni. [PRESEK98](PRESEK98.md) ima tudi ponovljeni serijski izpis.

## 20. 12. 2026, delitev dela za H

Sence pregledujejo oddaljeni par, Astra oba mešana primera. [H262](H262.md) prejšnjemu BB262 doda mešani veji brez odbojev in s pragom 103. Pri prvi H=(100,100,62) ostane samo oddaljeni par.

## 20. 12. 2026, pomožna smer pri vrhu 107

[VRH107](VRH107.md) izloča dodatnih 11 prvih profilov pri 262. Zadnjo odvisno vejo zapre profil (103,103,56), ki ga ni treba obravnavati kot prvega. Njegovo odsotnost dokažemo pri šibkejši predpostavki o višjih profilih in jo šele nato uporabimo pri (107,97,58). Preostane 47 možnosti.

## 20. 12. 2026, dva velika vzporedna reza

[DVE102](DVE102.md) pri 262 točkah izključi vse smeri z dvema nivojema po vsaj 102. Pogoj o prvi smeri odpade. Oba velika reza imata vsak svoj histogram z izbranim središčem. Ceni dveh histogramov zadoščata za štiri veje, ki jih sam razmik še dopušča. Rezultat je uporaben tudi pri drugih vrstnih redih izločanja.

## 20. 12. 2026, sestavljeni celoštevilski korak

[Skupni program](veriga262.py) je zaporedno preveril R98, 123 kritičnih profilov pri N=263, izločitve bližnjih velikih slojev in potrebnih 37 nekritičnih profilov ter zaključek Senc iz #280. [Izpis](rezultati/veriga262.txt) se konča z 262. Ta rezultat še vedno predpostavlja geometrijo iz prejšnje verige. Pri N=262 je ločeno preverjen [BLIZU101](BLIZU101.md) o dveh bližnjih vzporednih rezih.

## Pregled celotnega dokaza

[VERIGA262](VERIGA262.md) daje skupno trditev ob vhodih in ukaze za ponovitev s štirimi posnetki. Geometrijski del iz #267 in zunanje klasifikacije ostajajo odvisnosti, ki jih zaključni Python ne preveri znova.

## 20. 12. 2026, drugi nivo 101 in vrh 106

[VRH106](VRH106.md) in [MESANI101](MESANI101.md) skupaj z [BLIZU101](BLIZU101.md) puščajo na spremenjenem seznamu le 23 kandidatov. Omejitve so močnejše od izločanja prvih profilov, ker se na koncu smejo uporabiti tudi v prečnih smereh. [Vmesni pregled](VMESNO.md) ločuje ta napredek od sestavljenega zgornjega sklepa.

## 20. 12. 2026, profil iz sosednje skupine

[VRH105](VRH105.md) in [VRH104](VRH104.md) izločita devet dodatnih profilov. Ko cene za (105,97,60) in (104,97,61) pri posameznih oznakah niso zadoščale, smo izbrali drug velik drugi nivo v prečni smeri. Njegova izključitev ne predpostavlja izida prvotne veje. To je preverjeno za (104,100,58) in (103,100,59). Ostane 14 možnosti na spremenjenem seznamu pred upoštevanjem spodnjega roba.

## 20. 12. 2026, deset profilov in omejitev za vsako smer

[OBA103](OBA103.md) in [STIRI103](STIRI103.md) izločita štiri dodatne profile, pri preostalih dveh z a≥102 je prvi rez v celoti vsebovan v 112-kapi. [NEKRIT262](NEKRIT262.md) in [ROB104](ROB104.md) izločita še 13 profilov zunaj seznama. Vse štiri preveritve so ločene od dokaza pri 263. Vsako izključitev smemo uporabiti tudi v prečni smeri.
