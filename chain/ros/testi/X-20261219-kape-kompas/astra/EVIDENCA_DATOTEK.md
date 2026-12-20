# Evidenca datotek

kontekst: polni-repo

To je odprta iskalna faza. Izvajalec je OpenAI Codex v vlogi Astra, eno okno, brez drugih agentov. Seme je Damjanovo sporočilo »Seme — kape v F₃⁷ s ključi kot kompasom (Astra)« z dne 19. decembra 2026. Ob začetku pripetih datotek ni bilo. V tretji fazi je Damjan dodal Carbonov povzetek, lastni pobudi in Neonovo priponko, opisano v ODBOJI.md. Dovoljeni so bili javni viri, repozitorij in obstoječi dokazi. Slepe presoje B ali C ni bilo. Vsi rezultati tega okna so avtorski izračuni ali ponovitve in potrebujejo zunanjo presojo.

Delovna veja je `run/X-20261219-kape-kompas-astra`, osnova `3d80adcb`. Prvi načrt je shranjen v `7289380b`. Izvirni obseg naloge velja tudi za mesto izhodov. Vsi so pod `ros/testi/X-20261219-kape-kompas/astra/`. Zato tu ni sprememb osrednjega kazala, dodatnih zapisov drugod v ROS ali dodeljenih T-številk. Izhod je za Damjana.

## Brano

- V tem vrstnem redu `ros/KLJUCI_v3.md`, `ros/KLJUCI_v2.md`, `ros/KLJUCI_MATRIKA.md`, `ros/KLJUCI.md`. Prebrana so tudi navodila repozitorija in metoda belina-ledger.
- Gradivo testa 03 je bilo ob začetku v lokalnih delovnih kopijah `t03_astra_motor/work` in `t03_astra_brez/work` pod D:\Projekti. Uporabil sem poročila, dokaze, izbiro momentov in `B_mnozica.json` iz prve kopije. V izhodišču te veje ni bilo navedene zbirne poti testa 03. Rezultatov ostalih oken nisem pripisal lastnemu pregledu.
- Seznam objav in natančni izvori podatkov iz projekta petershao666 so v POROCILO.md. Delovne kopije zunanjih člankov in arhiva niso del repozitorija.

## Izhodi in povezave med njimi

| Vsebina | Certifikat ali podatki | Overitelj |
|---|---|---|
| Znana 236-kapa, relativne lege, do deset izbrisov | kapa236.txt, oblike.txt | overi.py, geometry.py, forms.py, pairs.py |
| Presek, ostrost pri 98 in razredi pri 102 ter 103 | kapa98.txt, razredi.txt | blizu.py, presek.py |
| Afini razredi od 99 in prepoznava pri 102 ter 103 | stevila.txt, podpisi.txt | burnside.py, histogrami.py |
| Točke pri 11 izbrisih in vsi predstavniki | kapa226.txt, tocke_razredov.txt | tocke.py |
| Pari 45-kap in skupni rezi | okviri.txt, točke P₀ in Δ v kodi | stars.py, face.py, devet.py |
| Krajša pot do 273 | sest.json, klasika.json | meja.py z možnostjo --klasika |
| Ponovitev 272 | d106.json, ponovitev.json | sest.py in meja.py z možnostjo --ponovi |
| Priče pri 272 in meja 271 skupaj s H3 | meja.json, price.json | meja.py |
| Skupni 18-rez, H3 | lice.json | lice18.py, spomin.py |
| Profili pri 104 in 105 | prag43.json | prag43.py |
| Izrek 6.3 s prilogo [F] | podatki41.txt, izvori v DOPOLNITEV.md | tipi41.py, dodatna revizija vir41.py |
| Dopolnitev 105 | d105.json | dopolni.py |
| Sedem razsežnosti do 270 | k270.json, dvig.json | zid.py, meja.py |
| P103, nato štetje smeri | p103.json, naboj.json, vzporedna.json | sto_tri.py, naboj.py, vzporedna.py |
| Stroški za več izbrisov | oblike.txt, točni pragi v kodi | strosek.py, dalje.py, dva.py |
| Razdalje, težišča in števila podkap | cene.json | razmik.py, utezi.py |
| Pogoj P102 in izjemne smeri | p102.json, prisila.json | sto_dve.py, prisila.py, meja.py |
| Ločen zagon za 11–14 | oblike.txt | razsiritev.py |
| Prečni 17-rez pri 45 | sedemnajst.json, meja36.json | sedemnajst.py, prag43.py, odboji.py |
| Povratek po dveh odbojih | vrnitev.json, vrnitev7.json, podatki41.txt | vrnitev.py, vrnitev7.py |
| Pet izmed petnajstih smeri | sled00.xz, sled10.xz, sled20.xz, sled30.xz do sled32.xz, sled40.xz in sled41.xz | pet.py, kontrole_pet.py, neobvezna priprava namigov z namig.cpp in hitro_pet.py |
| Rez z vsaj 103 točkami pri 268 | prag102.json | prag102.py, meja.py |
| Oddaljen rez z vsaj 103 točkami pri 268 | nujni103.json, prag102.json, razredi.txt in predhodne leme | nujni103.py, prag102.py, meja.py, naboj.py |
| Prečni 17-rez pri 44 | izbris17.json, meja38.json | izbris17.py, sedemnajst.py, spomin.py, prag43.py, dopolni.py |
| Dodatne kontrole pete faze | pokvarjene kopije v pomnilniku in neposredna štetja | kontrole_peta.py |
| Središče odboja | ogledalo.json, razredi.txt | ogledalo.py |
| Kontrole in primerjava s Carbonom | testni vhodi v pomnilniku, Carbonov certifikat.json iz 00746ade za dodatno primerjavo | kontrole_odboji.py, primerjaj.py |
| Dodatne kontrole in skupni zagon | isti vhodi, kontrolno pokvarjeni v pomnilniku | kontrole.py, preveri.py |

- PREDREG.md je prvotni načrt. Sprotni odkloni in poskusi so v KOMPAS_LOG.md. VMESNO.md je časovni prerez. POROCILO.md je sklepno poročilo.
- PARI.md, BLIZU.md, PRESEK.md, MEJA.md, RAZMIK.md in PRISILA.md so matematične utemeljitve. Besedila in koda sodijo skupaj.
- Nadaljevanje po 3dbce841 je odgovor na Damjanovo pobudo o povezavah med matematiko in fiziko. NADALJEVANJE.md navaja gitovske revizije. LICE.md, DOPOLNITEV.md, ZID.md in P103.md so pripadajoči dokazi.
- Četrta faza je odgovor na Damjanov predlog branja pogovora »Podaj mnenje o ideji«. POVEZAVE.md opisuje prenos ideje, dokaz in obliko certifikata. Izvorni pogovor ni vključen.
- Peta faza izhaja iz Damjanovega vprašanja o dejanskem rekordu. Matematični zapisi so PRAG102.md, NUJNI103.md in IZBRIS17.md. Izvore idej iz novejših vej navaja POROCILO.md.
- Šesta faza sledi Damjanovi priponki in Carbonovi reviziji iz veje run/X-20261219-kape-kompas-carbon pri 7246f8a9. Popravek je v DOPOLNITEV.md, prag43.py, prag43.json in kontrole.py. Novi dokazi so v SEKANTE.md in STIK.md. Pari skripta in certifikat imajo imena sekante, veliki, ponovni, prostor, ramsey, precni, vrzel32 in stik. Priča iz zadnjega je stik103.txt. Dodatni preizkus je kontrola_sekant.py. Zunanje vire in prevzete rezultate ločujeta POROCILO.md in SEKANTE.md.

- Mapa rezultati vsebuje izpise overitev. Dokaz ne bere teh izpisov. Začasne datoteke iskanja z numeričnimi optimizatorji in izvršne datoteke niso del izhoda.

- Za preverjanje ROS sem pognal check in nato build z izhodom v začasno mapo tega poskusa. Preverjanje je bralo dejanske vhode repozitorija. Osrednjih ros/INDEX.md in ros/ros.db nisem spreminjal.

## Preizkus Carbonovega predloga o sekantah

Damjanova priponka s povzetkom poskusa search_distant_6d.cpp je vir treh momentov in hipotez. Lastni izračuni so v ODMEV.md, odmev.py, odmev.json, mrzla90.txt, druga90.txt, vmesna94.txt, energija103.txt in štirih datotekah energija103_*.txt. Izpis je v rezultati/odmev.txt. Naključno iskanje linearnih slik in numerično iskanje histogramov s SciPy/HiGHS sta služili izbiri prič. Overitev uporablja točke in cele številke.

## Prepoznavanje bližine iz 364 velikosti profilov

Po združitvi #258 sem na veji run/X-20261219-kape-kompas-astra posodobil osnovo do 3d354e30. ZNAK103.md razločuje prevzete rezultate in nove korake. Novi overitelji so par103.py, delta103.py, rez103.py, znak103.py in rob103.py. Izpisi so v rezultati pod enakimi imeni s končnico txt. Nova priča je izjema103.txt, ena šestmestna trojiška točka na vrstico. Preostali vhodni certifikati in moduli so v isti mapi iz prejšnjih faz. Končna overitev je brez zunanjih paketov. Za neuspešni poskus linearne ločitve pri maksimumu 17 sem uporabil SciPy. Strojna ponovitev in presoja drugega bralca sta ločeni od avtorskega zagona.

## Prečni rezi in gostota

DVE.md nadaljuje ZNAK103.md v #262. Stici.py in stici42.py (imeni na disku se začneta z malo črko) ter dve103.py generirajo končne geometrijske preglede iz modelov v isti mapi. Sam104.py, gosta104.py in sosed16.py imajo vsak istoimenski JSON z utežmi. Vsi izpisi so v rezultati z istim imenom in končnico txt. Iskanje je uporabilo SciPy/HiGHS. Za overitev zadošča standardna knjižnica. Samo sosed16 potrebuje dodatni rezultat Senc iz #263 na d94b299d. Nobenega zunanjega programa nisem dodal v mapo. V tej fazi sem ponovil svoje nove preglede, pri starejših lemah uporabljam navedene rezultate.

## 20. december, prenos na 7D

Nova [PREHOD.md](PREHOD.md) in prehod.py z utežmi v prehod.json. V rezultati/prehod.txt je končni izpis. Ponovitev close.py in audit.py iz #264 je v rezultati/ponovitev264.txt in rezultati/audit264.txt. Pri iskanju sem uporabil NumPy, SciPy/HiGHS in lokalno pripravo vzorcev s C++. Za ponovitev dokaza jih ne potrebujemo. Premise so v PREHOD.md.

## 20. december, pari pri 100 do 102 in zgornja meja

[DVOJICA](DVOJICA.md) navaja odvisnosti, par102.py in par100.py uporabita obstoječe okviri.txt, delta102.py obstoječi model iz face.py. Za dvojica.py so uteži v dvojica.json. Izpisi imajo ustrezno ime v rezultati s končnico txt. Iskanje uteži je uporabilo SciPy/HiGHS in lokalno pripravo vzorcev s C++. Pri overitvi uporabljamo izključno standardno knjižnico.

## Prisilen par velikih prečnih rezov pri 103

[GOSTA103](GOSTA103.md), gosta103.py, gosta103.json in kratko103.json. Izpisa sta v rezultati/gosta103.txt in rezultati/kratko103.txt. Prevzamem generatorje iz #264, obstoječe modele in prilogo iz DOPOLNITEV. Novi korak je v celoti celoštevilsko preverjen s standardno knjižnico. Za iskanje uteži sem uporabil NumPy in SciPy/HiGHS. Za prenos na P103 je treba posebej preveriti še geometrijsko izključitev.

## Histogram v dveh razsežnostih

[NUJNI102](NUJNI102.md), [VRH102](VRH102.md) in [SPOJ102](SPOJ102.md) imajo istoimenske overitelje in certifikate v malih črkah .py in .json. Dodatna overitelja sta par99.py za okviri.txt ter lega.py za lego središča iz modela in iz razredi.txt. Izpisi so v rezultati/par99.txt, nujni102.txt, vrh102.txt, spoj102.txt in ponovitev267.txt. Zadnji ponovi nujni103.py. Zunanji geometrijski vhodi so navedeni v SPOJ102. Za iskanje uteži sem uporabil NumPy, SciPy/HiGHS in lokalno pripravo vzorcev s C++. Vsi novi koraki preverbe v tej mapi so Python brez zunanjih paketov in brez plavajoče vejice.

## Odboja in dvojni spoj pri 266 točkah

[ODBOJ](ODBOJ.md) in [DVOJNISPOJ](DVOJNISPOJ.md). Geometrijske konstante preveri odboj.py iz obstoječih modelov. Legasest.py obnovi histograme iz lega.py. Tri datoteke s potrdili prva266.json, vrh266.json in dvojnispoj.json imajo istoimenske overitelje .py in izpise .txt v rezultati. V tej mapi za vsako novo preverbo zadošča standardna knjižnica in celoštevilska aritmetika. Meja.py omogoča izrecno zavrnitev mreže, kadar so v novem geometrijskem preizkusu vsi dvigi nemogoči. Privzeti način prejšnjih preverjanj ostane nespremenjen. Izpis končnih geometrijskih konstant je rezultati/odboj.txt. Povezave do zunanjih vhodov so v obeh spisih.

## Nujni pogoj pri velikosti 265

[PRAG101](PRAG101.md) in [NUJNI101](NUJNI101.md) imata istoimenski datoteki v malih črkah .py in .json ter izpisa v rezultati. Skupni modul prva266.py ima za 265 dodatne neobvezne parametre. Vsi novi koraki so v standardni knjižnici in celih številih. Pri iskanju so bili v uporabi NumPy, HiGHS preko SciPy in C++ za pripravo vzorcev. VMESNO.md ima ločen zapis za to rundo.

## Enaka orientacija

[ISTA](ISTA.md), ista.py, ista.json in rezultati/ista.txt. Razširitev prva266.py za neobvezni filter echo pri 265, privzeto izklopljen. Izhodi so iz standardne knjižnice s celimi števili. Iskanje je uporabilo NumPy, HiGHS preko SciPy in C++. Dodatni računski geometrijski vhod Senc je OD98 §1. Prejšnje veje niso bile spremenjene.

## Množica in vrh pri 265

MNOZICA.md in VRH265.md, istoimenski datoteki .py in .json v malih črkah ter izpisa v rezultati. Skupni modul prva266.py dobi dva neobvezna parametra za delno vračanje izbrisov in pregled prečnih smeri. [PONOVITEV](PONOVITEV.md) in rezultati/pregledSenc267.txt ter rezultati/pregledSenc101.txt so iz ponovitve računov Senc na dveh arhivih #267. Pri teh sta v uporabi Python in MSVC. Potrdili za nove korake sta celoštevilski s standardno knjižnico Pythona.

## Kvadratna forma

FORMA102.md, forma102.py, forma102.json, rezultati/forma102.txt. Standardna knjižnica s celimi števili, iskanje s SciPy/HiGHS, NumPy in C++. Dodatni geometrijski vhod Senc je OD98 §5.

## Majhni sloji

MAJHNI.md, majhni.py, majhni.json in rezultati/majhni.txt. Celoštevilski račun v Pythonu. Geometrijski vhodi so isti kot v FORMA102. Priprava cen je uporabila C++, NumPy in SciPy/HiGHS.

## Sestava za 264

MEJA264.md, skupaj264.py, meja264.py, meja264.json, rezultati/skupaj264.txt, rezultati/meja264.txt, rezultati/brezt_ponovitev.txt. Prispevek Senc v #267 a0ab52e2 obsega cene za T in štiri funkcije iz brezt.py, natančno navedene v MEJA264. Izvirni in drugi zagon T uporabljata standardno knjižnico. VMESNO.md dopolnjen po tretji uri.

## Projekcije s središčem

SIDRO.md, prva264.py, prva264.json, sidro.py, sidro.json, rezultati/prva264.txt, rezultati/sidro.txt. Dopolnjeni prva266.py dovoljuje N=264 ter za to velikost zahteva ničelno ceno za nedoločeno skupno težišče. V dokazih so le cela števila in standardna knjižnica Pythona. Pri pripravi sta bila uporabljena tudi SciPy/HiGHS in NumPy ter priprava mrež s C++.

## Kvadratne forme v vrsticah

KOREN.md, koren.py, koren.json in rezultati/koren.txt. sidro.py sprejme dodaten neobvezen člen cene. Osnovni način je nespremenjen. Matematični vhodi so isti kot v SIDRO, iskanje s SciPy/HiGHS in NumPy ter pripravo s C++, overjanje s standardno knjižnico in celimi števili.

* `sidro.py`, `rezultati/sidro.txt`, `SIDRO.md` vsebujejo popravek konstante, novo ponovitev in sled spremembe. `prva266.py`, `vrh265.py` podpirata še velikost 101 pri N=264 in izbirno dodatno ceno. Obstoječi klici uporabljajo iste izraze.

* [TRI264](TRI264.md), `tri264`, `stiri264`, `druga264`, `dve101` imajo vsaka svoj .py, .json in [besedilni izpis](rezultati/). Izvedeni s popravkom cf75e187. Zadnji trije uporabljajo samo prvega izmed teh štirih kot predhodni sklep.

* `naslednji.py`, `profilF.json`, `profilG.json`, `zadnjiFG.py`, `zadnjiFG.json` in istoimenski trije izpisi v [rezultati](rezultati/) sodijo k [NASLEDNJI](NASLEDNJI.md). [VMESNO](VMESNO.md) vključuje pregled ob četrti uri.

* [KRATEK103](KRATEK103.md), `kratek103.py`, `kratek103.json`, `rezultati/kratek103.txt` vsebujejo krajši samostojni prehod na P103.

* [STIK40](STIK40.md), `stik40_astra.py`, `stik40.json`, `rezultati/stik40.txt` vsebujejo lokalne pogoje za 102, uteži, 33 blokov in overitev.

### Popravek po opozorilu Senc

Spremenjeni sam104.py, sam104.json in rezultati/sam104.txt sodijo s popravljenim DVE.md. Uporabljajo 0 sekant pri težišču 44 in zunanji vhod iz STO_ENA §1 pri 103 za 44/41 s stikom 18. Stari sam104.json je za te veje neveljaven.

### KRAJSA264

Krajsa264.py, skupniUV.py in istoimenska JSON v tej mapi se sklicujejo na obstoječe cene in modele, navedene v [KRAJSA264](KRAJSA264.md). Referenčna izpisa sta v rezultati. Oboje je preverjeno s standardno knjižnico in celoštevilsko aritmetiko. Geometrijska vhoda CISTA43 in TOCKE41 sta iz #267, različica a262939d.

[PETQQ](PETQQ.md) vsebuje dokaz in vhodne pogoje. `petqq.py`, `petqq.json`, `rezultati/petqq.txt` so overitelj, pet mrež s ceno in izpis za alternativo brez P.

[SKUPAJ102](SKUPAJ102.md) opisuje skupno ceno. `skupaj102.py`, `skupaj102.json`, `rezultati/skupaj102.txt` so overitelj, seznam številčenih tipov stikov z utežmi in izpis.

Alternativi `manj102.json`, `rezerva102.json` gresta kot prvi argument v `skupaj102.py`. Izpisa sta `rezultati/manj102.txt` in `rezultati/rezerva102.txt`.

[POLNI40](POLNI40.md), `polni40.py`, `polni40.json` in `rezultati/polni40.txt` pokrivajo razcep pri dveh dopolnitvah.

[G263](G263.md), `g263.py`, `g263.json`, `rezultati/g263.txt` so dokaz, overitelj, ceni in izpis za prvi profil G pri 263 točkah.

[BREZ17](BREZ17.md), `brez17.py`, `brez17.json` in `rezultati/brez17.txt` pokrivajo alternativni seznam 76 pri neničelni vsoti.

[CE102](CE102.md) in `ce102.py` sta dokaz implikacije in skupni zagon lokalnih overiteljev iz obeh PR.

[Skupni izpis](rezultati/ce102.txt) za zaporedni zagon ce102.py 1 in [primerjava s posamičnimi izpisi](CE102.md).

[MASA64](MASA64.md), `masa64.py`, `kapa20.txt` in `rezultati/masa64.txt` so neodvisna kontrola predstavnikov in dokaz a(4). `rezultati/arhivi64.txt` vsebuje izpisa most64 za obe izbiri v #267 pri 2cb0978b2.

[VERIGA](VERIGA.md) je vstopna točka za zaključek, fiksni različici, vrstni red in ponovitev.

[ISTI_OBJEKT](ISTI_OBJEKT.md), `isti_objekt.json`, `sop13.py` in `rezultati/sop13.txt` so poskus z orientiranimi šopi in skupnim vlaknom.

`sredina101.py` preveri še oba histograma v `isti_objekt.json` in sam izračuna pokritje. Izpis `rezultati/sredina101.txt`.

[SKUPNA101](SKUPNA101.md) z `skupna101.py`, `skupna101.json`, `isti_objekt.json` in `rezultati/skupna101.txt` je dokaz skupne priče s končnim certifikatom kapacitete in drugim protiprimerom.

[PRVIG263](PRVIG263.md), `trije263.py`, `prviG263.py`, `prviG263.json`, `rezultati/prviG263.txt`. Uporabljajo tudi `g263.py`, `g263.json`, `sredina101.py` in geometrijo iz prejšnjih korakov.

[BLIZUEF263](BLIZUEF263.md) z `blizuEF263.py`, `blizuEF263.json` in `rezultati/blizuEF263.txt` uporablja `trije263.py`.

[OBE263](OBE263.md), `obE263.py`, `obE263.json`, `rezultati/obE263.txt`. Uporaba `trije263.py` in `sidro.py`.

[IZJEMA263](IZJEMA263.md), `izjema263.py`, `izjema263.json`, `rezultati/izjema263.txt`. Uporaba `trije263.py`, `blizu.py` in `lega.py`.

[VRH263](VRH263.md), `vrh263.py`, `vrh263.json`, `rezultati/vrh263.txt`. [NEKRIT263](NEKRIT263.md), `nekrit263.py`, `nekrit263.json`, `rezultati/nekrit263.txt`. Skupno jedro uporablja tudi `obE263.py`, `trije263.py`, `sidro.py`, `vrh265.py`, `razmik.py` in njihove vhode.

[PRESEK98](PRESEK98.md), `presek98.py`, `presek98.json`, `rezultati/presek98_prvi.txt`. Uporaba `presek.py`, `blizu.py` in `lega.py`.

[BB262](BB262.md), `center262.py`, `bb262.py`, `bb262.json`, `rezultati/center262.txt` in `rezultati/bb262.txt`. Uporaba `vrh263.py` in `izjema263.py`.

- VRH262.md, vrh262.py in vrh262.json, rezultati/vrh262.txt. MESANICA262.md, mesanica262.py in mesanica262.json, rezultati/mesanica262.txt. Ponovljeni izpis rezultati/presek98.txt.

- H262.md, h262.py, h262.json, rezultati/h262.txt za mešani H pri N=262.

- VRH107.md, vrh107.py, vrh107.json, rezultati/vrh107.txt za pomožni profil 103,103,56 in vrh 107.

- DVE102.md, dve102.py, dve102.json, rezultati/dve102.txt za dvojico velikih vzporednih rezov.

- BLIZU101.md, blizu101.py, blizu101.json, rezultati/blizu101.txt. Skupni zaključek veriga262.py z rezultati/veriga262.txt za N=263.

- VERIGA262.md je zbirni dokument z ukazi. VERIGA.md ohranja prejšnje poti.

- VRH106.md, vrh106.py, vrh106.json, rezultati/vrh106.txt. MESANI101.md, mesani101.py, mesani101.json, rezultati/mesani101.txt. vrh107.py dovoljuje še nove šestdimenzionalne kvadratne cene, prejšnji rezultat ponovno preverjen.

- VRH105.md, vrh105.py, vrh105.json, rezultati/vrh105.txt. VRH104.md, vrh104.py, vrh104.json, rezultati/vrh104.txt. Skupni korak vrh107.py uporablja shranjevanje vrednosti po ostankih.

- OBA103.md, STIRI103.md, NEKRIT262.md, ROB104.md s pripadajočimi datotekami .py, .json in rezultati/*.txt v malih črkah. vrh107.py dopušča dodatne velikosti in kombinacije form.
