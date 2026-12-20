# Ponovitev računov

Vsi ukazi tečejo iz te mape. Uporabil sem CPython 3.12.10 pod Windows. Vsi končni matematični pregledi tečejo s standardno knjižnico. Za glavni rezultat uporabimo

    python -I -S -B -X utf8 preveri.py 7

Število 7 določa število delovnih procesov. Za dodatne pare do 22 izbrisov, pogojni meji 268 in 267 ter štetje oddaljenih podkap dodamo možnost `--razsiritev`. Izračun je lahko dolg. Posebej dragi so pari v petih in šestih razsežnostih.

## Šesta faza in popravek

Stari skupni izpis skupni270.txt dokumentira zagon pred odkritjem težave s strigom in ne potrjuje popravka. Ponovil sem prizadeti korak [prag43](rezultati/prag43.txt) in nato [dopolni](rezultati/dopolni.txt) ter [zid](rezultati/zid.txt) z enakim končnim izidom. Preveril sem tudi kontrole.continuation(), odboji.narrow(16) in izbris17.narrow(16). Celotne zgodnejše verige od začetka po popravku nisem ponovno pognal.

    python -I -S -B -X utf8 prag43.py
    python -I -S -B -X utf8 dopolni.py
    python -I -S -B -X utf8 zid.py 7

Ločena [šesta faza](SEKANTE.md) ima naslednje zagone. Prvi potrebuje klasifikacijske podatke iz mape. Tretji uporabi prvi izrek ter predhodne leme o NC104. Četrti in peti sta raziskovalni poti, šesti je dodatna kontrola, sedmi je neodvisna omejitev za prečne pare. Osmi združi izida prvega in sedmega. Zadnji preveri [vrzel pri prečnih parih](STIK.md) ob sedmem izidu in PRESEK.md.

    python -I -S -B -X utf8 sekante.py 6
    python -I -S -B -X utf8 veliki.py
    python -I -S -B -X utf8 ponovni.py
    python -I -S -B -X utf8 prostor.py
    python -I -S -B -X utf8 ramsey.py
    python -I -S -B -X utf8 kontrola_sekant.py
    python -I -S -B -X utf8 precni.py 6
    python -I -S -B -X utf8 vrzel32.py 5
    python -I -S -B -X utf8 stik.py

[Kontrola](rezultati/kontrola_sekant.txt) primerja neposredne izračune in bitne maske na majhnih izborih ter preveri zaznavo napačnih uteži. Izpis maksimuma 0 je pričakovani negativni test.

## Katere zagone sem dejansko izvedel

[Skupni izpis do 270](rezultati/skupni270.txt) je ponovitev celotnega osnovnega zagona s sedmimi procesi od 236-kape do končnih kontrol. Razširitev sem preveril po posameznih korakih. Zadnje tri izračune sem ponovil še [v enem zagonu](rezultati/skupni103.txt), da se število smeri prenese neposredno v razcep pri 270. [Stari izpis](rezultati/skupaj.txt) je sled zgodnejše faze s tremi procesi, ko je bil H3 še odprt. Noben izpis ni vhod v dokaz. Postopki niso neodvisna recenzija.

| Korak | Rezultat | Izpis |
|---|---|---|
| overi.py | Preverjena 236-kapa. 42.152 predstavnic, 27.314.496 parov in 42 leg z 12 luknjami | [pari](rezultati/pari.txt) |
| stars.py | 3.936 okvirjev, 1.905.024 parov, 22 zrcalnih | [pet](rezultati/pet.txt) |
| face.py | Pri skupnem 20-rezu največ 16 oziroma 18 | [lice](rezultati/lice.txt) |
| devet.py | Pri skupnem 19-rezu največ 17 oziroma 19 | [devet](rezultati/devet.txt) |
| meja.py 3 --klasika | 174 profilov, 196 vej, najvišja zunanja leva stran −10.215, meja 273 | [klasika](rezultati/klasika.txt) |
| meja.py 3 --ponovi | 62 profilov, 84 vej, najvišja zunanja leva stran −189.834, meja 272 | [ponovitev](rezultati/ponovitev.txt) |
| meja.py 3 | 204 profili, 244 vej, najvišja zunanja leva stran −11.812, vsaj 17 prič, skupaj s spomin.py meja 271 | [meja](rezultati/nadaljevanje.txt) |
| spomin.py 6 | 20 tipov, 15.625.311 leg, 23.013.307 vozlišč, dokaz H3 | [18-rez](rezultati/spomin.txt) |
| prag43.py | Pri NC104 ob 45 največ 39 v drugem sloju. Pri NC105 maksimum 42 | [prag](rezultati/prag43.txt) |
| vir41.py POT_DO_ARHIVA | Dodatni pregled skladnosti koordinat s prilogo [F] | [vir](rezultati/vir41.txt) |
| dopolni.py | 44 histogramov, 134 vej, 1.138.818 izračunov, dopolnitev od 105 | [dopolnitev](rezultati/dopolni.txt) |
| zid.py 5 | 227 profilov, 249 vej, 116.659.083 zunanjih in 160.649 notranjih matrik, meja 270 | [zid](rezultati/zid.txt) |
| blizu.py | Osnovni prag 94, primer pri 98, 18 in 853 razredov | [blizu](rezultati/blizu.txt) |
| presek.py 4 | Izključene dodatne možnosti od 19 do 28 izbrisov, prag preseka 84 | [presek](rezultati/presek.txt) |
| burnside.py | Vseh 14 velikosti pri velikem preseku, ujemanje pri 102 in 103 | [burnside](rezultati/burnside.txt) |
| histogrami.py in tocke.py | Podpisi ločijo vseh 871 predstavnikov, točke neposredno preverjene | [histogrami](rezultati/histogrami.txt), [točke](rezultati/tocke.txt) |
| kontrole.py | 7 napačnih vhodov zavrnjenih, kontrola profila (112,103,54), 32 neposrednih seštevkov, 1.008 majhnih primerov, vseh 32.768 grafov na šestih ogliščih | [kontrole](rezultati/kontrole2.txt) |
| razsiritev.py | Ločen predhodni pregled do 14 izbrisov | [razširitev](rezultati/razsiritev.txt) |
| dalje.py 10 | Vseh 27.314.496 parov, od tega 98 s posebnim testom in en identičen par. Od 11 do 21 izbrisov in dve razdelitvi pri 22, brez odprtih vej | [dalje](rezultati/dalje.txt) |
| razmik.py | Točni ulomki in cene za velikosti 268 do 272 | [razmik](rezultati/razmik.txt) |
| sto_dve.py | 66 kritičnih profilov odpade po parih, 25 po 16.397.549 matrikah, meja 267 ob P102 | [sto dve](rezultati/sto_dve.txt) |
| prisila.py | 26.256.906 matrik in 30 momentnih pregledov, alternativa z 28 smermi | [prisila](rezultati/prisila.txt) |
| sto_tri.py | 44 vej, 33.099.555 matrik, meja 268 ob P103 | [sto tri](rezultati/p103.txt) |
| naboj.py 4 | 53 vej, 39.647.353 matrik, alternativa z 52 smermi | [štetje](rezultati/naboj.txt) |
| vzporedna.py | Dvakrat 2.039.719 matrik, 5 primerov, najmanj 201.610.140 oddaljenih 99-podkap pri 270 | [razcep](rezultati/vzporedna.txt) |

Za samostojen del pred ime skripte iz prvega stolpca postavimo python -I -S -B -X utf8. Pregledi, ki uporabljajo število procesov, brez številke začnejo z enim.

Pri desetih procesih je dalje.py med drugimi zagoni potreboval približno pol ure. Nekateri primeri ostanejo po zadnjem vmesnem izpisu dejavni več minut. Uspeh zaznamujeta končni izpis o 63 vsotah in izhod brez izjeme.

## Tretja faza

Zagon `python -I -S -B -X utf8 odboji.py 6` je [v celoti uspel](rezultati/odboji.txt). Predpostavlja predhodne leme. Ločeno sem izvedel tudi naslednje preglede.

| Korak | Rezultat | Izpis |
|---|---|---|
| sedemnajst.py 5 | 143 predstavnikov, 376.272.675 leg, 235 zrcalnih listov | [17-rez](rezultati/sedemnajst.txt) |
| vrnitev.py | 12 preostalih profilov pri d=38, vsi izključeni | [6D](rezultati/vrnitev.txt) |
| vrnitev7.py | 12 pragov za število dvojno zasedenih premic | [7D](rezultati/vrnitev7.txt) |
| ogledalo.py | Fazni test, 871 razredov | [središča](rezultati/ogledalo.txt) |
| kontrole_odboji.py | Premiki in neposredni odboji, dva pokvarjena vhoda, uporaba dopolnitve pri 105 | [kontrole](rezultati/kontrole3.txt) |
| primerjaj.py POT_DO_CARBONOVEGA_CERTIFIKATA | Vsi histogrami so enaki, tudi po poravnavi ničelnih stolpcev | [primerjava](rezultati/primerjaj.txt) |

Za skupno ovojnico imamo še možnost `--odboji`. Obe razširitvi sta neodvisni od vrstnega reda uporabnikovih argumentov. Vseh faz po spremembi ovojnice nisem v celoti zaganjal v enem procesu. Po uvedbi dodatnega filtra sem stare izračune prag43.py preveril tudi s privzeto vrednostjo 17.

## Četrta faza

Za [POVEZAVE](POVEZAVE.md) je samostojni ukaz brez odvisnosti `python -I -S -B -X utf8 pet.py`. V tem načinu bo preverjanje trajalo občutno dlje od izračuna z namigi. Začetno formulo v obeh načinih sestavi Python. Vseh 1.793.381 členov stisnjenega certifikata sem v Pythonu preveril z dvema različnima zaporedjema namigov.

* [Prva sled](rezultati/pet_smeri.txt) uporablja indekse iz prvotnega krajšanja dokaza. Teh začasnih indeksov ni treba shraniti. Tu je tudi izračun števila projektivnih razširitev pri 43.
* [Ponovitev](rezultati/pet_hitro.txt) s prevedenim namig.cpp in ukazom `python -I -S -B -X utf8 hitro_pet.py ./namig.exe` je iz stisnjenega certifikata znova pripravila drugačne indekse. Python je še enkrat izpeljal vsak člen do protislovja v vseh petih vejah. Ta zagon je bil pred dodatkom izpisa o številu razširitev. Priprava namigov je neobvezna, dokaz vseh posledic je v pet.py.
* [Kontrole](rezultati/kontrole_pet.txt) so iz `python -I -S -B -X utf8 kontrole_pet.py`. Neposredno enotsko propagacijo brez namigov sem v celoti preizkusil pri d od 0 do 2 ter na prvih 10.000 členih vsake od dveh preostalih vej. Celotnega počasnega načina brez namigov nisem pognal do konca. Kontrola preveri tudi vse peterice v primeru na 14 ogliščih in zavrnitev treh neveljavnih dokazov.

Projektivni izrek o 49-kapah in prehod do bližine sta matematična vhoda, navedena v FAZA.md in POVEZAVE.md. Certifikat preverja končno kombinatorično lemo. Ne vključuje ponovitve tujega projektivnega iskanja.

## Peta faza

Ob predhodnih lemah, za katere so zgoraj navedeni že izvedeni računi, uporabimo

    python -I -S -B -X utf8 nujni103.py 8
    python -I -S -B -X utf8 izbris17.py 6
    python -I -S -B -X utf8 kontrole_peta.py

- [Prag 102](rezultati/prag102.txt) je samostojni zagon prag102.py 4. V tej veji je edini geometrijski vhod a(5) ≤ 45. [Skupni zagon](rezultati/nujni103.txt) po uspešni preverbi vseh 245 vej ponovi tudi prag102.py z osmimi procesi. Koda znova sestavi vse mreže, tako pri 103 in več kot pri največ 102. Predhodnih geometrijskih pregledov iz prejšnjih faz v tem zagonu nisem ponavljal.
- [En izbris](rezultati/izbris17.txt) sem izvedel v dveh delih. Prvi je celotni inspect(6) iz izbris17.py s 143 predstavniki. V drugem sem prebral vseh 143 izpisanih vrstic prvega, jih primerjal s certifikatom s funkcijo summarize in pognal narrow na obeh cenah. Zgornji ukaz za ponovitev izvede vse zaporedoma in primerja rezultate neposredno v pomnilniku.
- [Dodatne kontrole](rezultati/kontrole_peta.txt) zavrnejo vseh 123 posamičnih izpustov cen pri pragu 102, tri pokvarjene lokalne cene in eno nedopustno ceno histogramov. Neposredno preverijo še vrednosti diagonalnih form in 9.585 možnosti prvega filtra izbrisa.

## Meje overitve

Geometrijske in klasifikacijske izreke, na katerih temeljijo računi, naštevajo MEJA.md, PARI.md, BLIZU.md in DOPOLNITEV.md. Vsak posamezni zagon predpostavlja svoje predhodne leme. Matematični prehodi med koraki so opisani v dokazih.

* Do 271 uporabljamo izreke o manjših razsežnostih. Potrebne tri lokalne implikacije H3 so preverjene v spomin.py.
* Pri 270 izrecno uporabimo še popolnost Thackerayjeve računske priloge za 41-kape. Pretvorba iz izvirne datoteke in vse lastnosti uporabljenih točk so preverjene. Izčrpnosti izvirnega avtorjevega iskanja ne dokazujemo znova.
* Starejši pogojni meji iz tabele izboljša [peta faza](NUJNI103.md) na 267 ob P103. P103 in P102 ostajata odprti.
* Kontrole povečajo možnost odkritja programske napake. Ne zamenjujejo popolnih pregledov in ne preverjajo veljavnosti objavljenih vhodnih izrekov.

## Odmev

    python -I -S -B -X utf8 odmev.py

[Izpis](rezultati/odmev.txt) in [dokaz](ODMEV.md) pokrivata 8 kap, 5 navideznih histogramov, preizkus prepoznavanja središča v modelu S in pogojne meje za matrike pri 19. Oddaljenost obeh popolnih kap uporablja središčno simetrijo 112-kap iz FAZA.md. Pri neenačbi (2) mora biti prag za notranje sekante posebej utemeljen.

## Merilo iz histograma pri 103

[Izrek, vhodni rezultati in dokaz](ZNAK103.md). Ukazi predpostavljajo delovno mapo astra in CPython 3.12. Pri izpisu rez103 se vrstni red tipov lahko spremeni.

    python -I -S -B -X utf8 par103.py 6
    python -I -S -B -X utf8 delta103.py
    python -I -S -B -X utf8 rez103.py 6
    python -I -S -B -X utf8 znak103.py
    python -I -S -B -X utf8 rob103.py

Vseh pet pregledov je uspelo. Za uporabo v iskalnem modelu glej score103 v rob103.py. Vsota 6m+n pri oddaljeni 103-kapi ne preseže 1. Vsaka bližnja doseže vsaj 6. Funkcija za podan histogram ne preverja obstoja ustrezne kape. Pri starejšem dokazu NUJNI103 in pri globalni meji ni sprememb.

## Prečne smeri in gostota pri 104

Po [ZNAK103](ZNAK103.md) zaženemo

    python -I -S -B -X utf8 stici.py 6
    python -I -S -B -X utf8 stici42.py 5
    python -I -S -B -X utf8 dve103.py
    python -I -S -B -X utf8 sam104.py
    python -I -S -B -X utf8 gosta104.py

[Dokaz in tabela po vejah](DVE.md). Pri oddaljeni 103-kapi ob a≥43 imajo vsi prečni sloji največ 41 točk in a=44 ni mogoč. Oddaljena 104-kapa ima maksimum do 42 ter najmanj 32 kritičnih smeri. Za ločeni dodatek ob lemi iz #263 zaženemo še

    python -I -S -B -X utf8 sosed16.py

Vseh šest pregledov je uspelo. Za 103 ob a=45 dodatni izračun zniža drugi sloj na največ 36 in izloči tudi 35.

## Kandidat za 269

Za preverbo novega dela po prejšnjih korakih glej [PREHOD.md](PREHOD.md). Ponovljena sta tudi oba glavna pregleda #264.

    python -I -S -B -X utf8 ../../X-20261219-kape-pogledi/close.py
    python -I -S -B -X utf8 ../../X-20261219-kape-pogledi/audit.py
    python -I -S -B -X utf8 prehod.py 5

Ob predhodnikih je izid 269 z 38 vejami. Potrebna je neodvisna recenzija.

## 20. december, izločitev 269

Po vhodih v [DVOJICA](DVOJICA.md) zaženemo

    python -I -S -B -X utf8 par102.py 3
    python -I -S -B -X utf8 par100.py 3
    python -I -S -B -X utf8 delta102.py
    python -I -S -B -X utf8 dvojica.py 5

Skupaj s predhodniki, vključno z dopolnitvijo od 104, dobimo 268. Izpisi so v mapi rezultati.

## Prisiljeni presek pri 103 v F₃⁶

Po [GOSTA103](GOSTA103.md) zaženemo

    python -I -S -B -X utf8 gosta103.py
    python -I -S -B -X utf8 gosta103.py --kratko

Obe različici izpišeta vsaj 20 širokih in 28 kritičnih smeri. Prva zahteva skupno vsaj 16, druga dovoljuje še skupno 15 pri paru 41. Oba izpisa sta v rezultati.

## Prehod do 266, kandidat v skupnem pregledu

Ob geometriji Senc iz #267 na a1bb4995 in vseh drugih vhodih iz [SPOJ102](SPOJ102.md) dobimo 266. Za nove korake zaženemo

    python -I -S -B -X utf8 par99.py 2
    python -I -S -B -X utf8 nujni102.py 5
    python -I -S -B -X utf8 vrh102.py 5
    python -I -S -B -X utf8 spoj102.py

Novi strukturni korak je 48 vej, nato 208 dodatnih vej in v zaključku 97.216 notranjih ter 8.003.903 zunanjih preizkusov. Samo pri prvem ukazu in v prvem sklepu drugega ne potrebujemo geometrije iz #267. Skupni P103 s starejšim [NUJNI103](NUJNI103.md) da tudi 267, ponovitev je v [izpisu](rezultati/ponovitev267.txt).

## Prehod do 265, kandidat v skupnem pregledu

Po [ODBOJ](ODBOJ.md) in [DVOJNISPOJ](DVOJNISPOJ.md), s tam navedenimi vhodi

    python -I -S -B -X utf8 odboj.py
    python -I -S -B -X utf8 prva266.py 4
    python -I -S -B -X utf8 vrh266.py 3
    python -I -S -B -X utf8 dvojnispoj.py

Nova geometrijska merila in 10.968 histogramov šestih izbrisov. Preverjeno 55 vej z največjo vrednostjo −133.475, 208 z največjo vrednostjo −168.674 in končni preizkus na 454.538 notranjih in 17.762.502 zunanjih mrežah. Preverbe uporabljajo izide iz #267 na a1de6b98 kot ločene vhode. Skupni rezultat je 265.

## Nujni pogoj pri velikosti 265

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 nujni101.py 4

[PRAG101](PRAG101.md) ob #267 izloči prva kritična profila (101,101,63) in (101,100,64) s 55.420 notranjimi mrežami in 19.948.147 dvigi. [NUJNI101](NUJNI101.md) doda 59.212.303 dvige in potrebuje samo veje za bližnje iz prvega ukaza. Brez oddaljene 101 v kateri koli hiperravnini 265 točk ne more obstajati. Sklep 264 je pogojen s P101.

## Prva kritična smer pri 265 ima oddaljeno 102

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 ista.py 4

Po [ISTA](ISTA.md) je prva kritična smer pri 265 ena od štirih s prvim slojem 102. Rezultat uporablja geometrijo iz #267 na 19bad208. V 60 vejah je po filtru 81.594.207 dvigov, najvišja cena −89.819. Za sklep 264 bi zadoščalo P102.

## Vrh in število kritičnih smeri pri 265

    python -I -S -B -X utf8 mnozica.py 3
    python -I -S -B -X utf8 vrh265.py 4

[MNOZICA](MNOZICA.md) pri vhodih #267 s cc0c0fb8 dobi najmanj 38 smeri, pri šibkejši omejitvi 37. [VRH265](VRH265.md) uporabi samo oddaljenost v teh smereh ter s≤40 in preveri 174 vej, preostalih mrež 113.278.262, maksimum −148.806. Največji rez ima 102 ali 103 točke. [Ponovitev računov #267](PONOVITEV.md) navaja ukaze in dve verziji izvora.

## Kvadratna forma pri 265

    python -I -S -B -X utf8 forma102.py 4

[FORMA102](FORMA102.md) ob dodatnem OD98 §5, z 58 vejami in 42.169.405 ocenami, daje prvo smer T ali U. Najvišja cena je −173.926. Če T ni, je v vsaki U poleg X oddaljena tudi Y. Skupaj je vsaj 75 smeri T,U,V in ob prisotni T vsaj 90.

## Majhni sloji

    python -I -S -B -X utf8 majhni.py

[MAJHNI](MAJHNI.md) izloči U brez T, 1.498.660 mrež z največjo vrednostjo −4.680.741. [Sence na a0ab52e2](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md) izločijo T z največjo ceno −590.624.510. Ob vseh predhodnih vhodih je to skupni kandidat za a(7)≤264.

## Skupni kandidat za 264

    python -I -S -B -X utf8 skupaj264.py 3
    python -I -S -B -X utf8 meja264.py

[Pot do izpisa 264](MEJA264.md) in [osem lokalnih pregledov](rezultati/skupaj264.txt). Drugi ukaz ponovi samo zaključek. Vhodov pri Sencah v #267 in zunanjih klasifikacij s tem ne preverimo. Nova izvedba T s 6.535.056 ocenami in največjo −590.624.510, enaka v vseh 14 vejah kot pri BREZT.

## Prva kritična smer pri 264

    python -I -S -B -X utf8 prva264.py 3
    python -I -S -B -X utf8 sidro.py 3

[SIDRO](SIDRO.md) ima v prvem delu 59 izločitev in najvišjo ceno −352.385. V drugem 23 vej in največ −16.866. Za prvo kritično nad 102 morajo biti velikosti 104,98,62, skupna vsota neničelna in drugi sloj nevsebovan. Geometrijski vhodi so isti kot v [MEJA264](MEJA264.md).

## Osem kritičnih profilov pri 264

    python -I -S -B -X utf8 koren.py 2

Po PRVA264 in SIDRO izloči [KOREN](KOREN.md) tudi zadnji prvi profil nad 102, v osmih vejah s 4.194.500 mrežami in 5.617.946 dvigi, maksimum −1.902.162. Izid je strukturni, brez spremembe številčne meje.

* Opravek [SIDRO](SIDRO.md) nadomesti prejšnji overitelj za N=264. Pri istih 23 cenah sta se povečala dva posamična maksimuma. Skupni maksimum −16.866, geometrijski sklep in števci ostajajo enaki.

* [TRI264](TRI264.md) pri N=264 in vhodih SIDRO, KOREN in PRAG101. V vseh kritičnih smereh so 102 oddaljene, pri U=(102,101,61) in E=(101,101,62) tudi vse 101. Štirje preverjeni maksimumi −3.638.822, −1.687.190, −5.354.457, −782.417.

* [NASLEDNJI](NASLEDNJI.md) izloči kot prvi kritični smeri pri 264 tako F=(101,100,63) kot G=(101,99,64). Za F je dodatni vhod OZKI101 iz PR #267 pri a5e0cbdf. Za G zadoščajo izrecno navedeni vhodi TRI264 in OD98. Končnih šest cen za ti dve smeri ima skupni maksimum −10.366.

* [KRATEK103](KRATEK103.md) s 92 profili in 128.856 mrežami iz dveh vhodov pri 101 izpelje P103 brez klasifikacije stikov pri 102 ali 103. Geometrijo pri 101 še vedno predpostavlja.

* [STIK40](STIK40.md) zahteva pri 102 ob obeh lokalnih hipotezah vsaj 28 smeri iz para (40,40,22) in (40,39,23) ter stik dveh 40-rezov v vsaj 16 točkah. Ločeni koraki so obdelali 97.816 mrež.

### Popravek sam104 pri 44

Po STO_ENA §1 iz #267 in vhodih v [DVE](DVE.md) ponovimo `python -I -S -B -X utf8 sam104.py`. [Popravljeni izpis](rezultati/sam104.txt) vsebuje 262.801 preizkusov. Od desetih zamenjanih cen je največja vrednost −9.586.668. Pri 104 ostaja največji rez oddaljene kape do 42. Pri 103 je rez 44 izključen ob popravljenih vhodih.

### Krajši dokaz 264

Po [KRAJSA264](KRAJSA264.md) zaženemo `python -I -S -B -X utf8 krajsa264.py 1`. [Popolni lokalni izpis](rezultati/krajsa264.txt) ima pri 240 vejah največjo vrednost −89.819 in skupno 235.419.928 dvigov po filtru. U,V sta [preverjeni tudi posebej](rezultati/skupniUV.txt), T ima enakih 14 maksimumov kot prej. Izhodna koda 0, ob navedenih vhodih meja 264.

[PETQQ](PETQQ.md) pri 102 brez P in ob vhodih STIK40 prisili eno od petih mrež QQ. [Izpis](rezultati/petqq.txt) pokrije 40.526 mrež. To je lokalna alternativa brez geometrijske odločitve o teh petih primerih.

[SKUPAJ102](SKUPAJ102.md) pri 102 daje alternativo 41 PP, 29 PQ, 16 QQ. [Preverba](rezultati/skupaj102.txt) je obiskala 80.334 mrež, zunaj izbranih stikov ima 80.065 mrež maksimum −3.084.869. Potrdilo je neodvisno od že izvedenih geometrijskih izključitev.

[Krajši pregled](SKUPAJ102.md) pri 102. Ceno in nujnost seznama je isti celoštevilski overitelj ponovil za [64](rezultati/manj102.txt), [82](rezultati/rezerva102.txt) in [86](rezultati/skupaj102.txt) stikov.

[POLNI40](POLNI40.md) v 102-kapi s predpisanimi velikimi rezi izključi dve dopolnitvi do 45. [Izpis](rezultati/polni40.txt) za obe veji ima maksimum −9.927.197 oziroma −2.944.248.

[G263](G263.md) ob prvi smeri (101,99,63) izključi oddaljeni prvi sloj za obe vrsti drugega. [Izpis](rezultati/g263.txt) daje 6.933.872 mrež z največjo ceno −1.420.864.

[Alternativa 76](BREZ17.md) ob S≠0. Dve PP pri 17 lahko izpustimo, najvišja cena v [izpisu](rezultati/brez17.txt) je −989.484.

[CE102](CE102.md) poveže preglede iz obeh PR. P102 zadostuje ob drugih vhodih. Lokalni del ne potrjuje geometrije.

[Zaporedni zagon CE102](rezultati/ce102.txt) je uspel do izpisa 263 pod navedenimi pogoji. Izračun v koraku zadnjiFG ima 15.713.452 mrež in maksimum −10.366.

[MASA64](MASA64.md) in [izpis](rezultati/masa64.txt) potrdita popolno pokritje predstavnikov. [Primerjava arhivov za 64 in 76](rezultati/arhivi64.txt) s programom most64 iz #267 na 2cb0978b2 je uspela pri obeh.

[Celotna veriga](VERIGA.md) po obeh različicah. Skupni pregled od modelov do zadnjega izpisa, vključno s krajšo potjo do 264 in kandidaturo za 263.

[ISTI_OBJEKT](ISTI_OBJEKT.md) in [izpis](rezultati/sop13.txt). Trinajst izvedljivih šopov brez skupne celoštevilske projekcije. Priče so tri postavitve iste kape.

[Skupna sredina](ISTI_OBJEKT.md) in [celoštevilski izpis](rezultati/sredina101.txt). Vseh 357.760 trojic natančnih frekvenc je dosegljivih, skupna četverica ni.

[SKUPNA101](SKUPNA101.md) in [izpis](rezultati/skupna101.txt). Vse 3D projekcije z istima A in y zagotavljajo eno skupno 101, 102 ali 103. V enem 3D prostoru sama celoštevilskost ob pravih šopih ne zadostuje.

[Nosilca 41 in 45](ISTI_OBJEKT.md) zmanjšata število potrebnih frekvenc za isto sredino s štiri na dve pri danih A,y. [Ponovitev](rezultati/sredina101.txt).

[Prva G pri 263](PRVIG263.md) je izključena ob navedenih vhodih. [Celoten izpis](rezultati/prviG263.txt) združi G263 in šest novih cen brez P102.

[Bližnje veje E in F](BLIZUEF263.md) in njihov [izpis](rezultati/blizuEF263.txt).

[F in G ob prvi E](OBE263.md) in [izpis za 14 vej](rezultati/obE263.txt).

[Označena izjema](IZJEMA263.md), [izpis](rezultati/izjema263.txt).

[Kritični](VRH263.md) z [izpisom](rezultati/vrh263.txt) ob R98 in [nekritični](NEKRIT263.md) z [izpisom](rezultati/nekrit263.txt) brez R98.

[Presek 98](PRESEK98.md) zapre R98, posebej [prvi pregled 28 izbrisov](rezultati/presek98_prvi.txt).

[Kritična cena](rezultati/center262.txt), [dve bližnji](rezultati/bb262.txt), skupaj v [BB262](BB262.md).

- [VRH262](VRH262.md) in [MESANICA262](MESANICA262.md) pri 262. Na seznamu iz BB262 je a≤107 v vsaki prisotni smeri s seznama, z dvema racionalnima pričama omejitve skupne cene.

- [H262](H262.md) pri 262. V prvi H sta ob BB262 oba velika reza oddaljena. Za mešana primera zadošča P103.

- [VRH107](VRH107.md) pri 262. Na spremenjenem seznamu je v vsaki prisotni smeri a≤106. Pomožna veja potrebuje en skupni histogram prve 103.

- [DVE102](DVE102.md) pri katerikoli smeri in vsaj 262 točkah je drugi največji nivo velik največ 101.

- [BLIZU101](BLIZU101.md) za vsaj 262 izloča možnost dveh bližnjih nivojev s po vsaj 101 točko. Skupni [izpis](rezultati/veriga262.txt) za 263 točk je uspešen.

- [VERIGA262](VERIGA262.md) za celotno sestavo do pogojne meje 262.

- [VRH106](VRH106.md) in [MESANI101](MESANI101.md) pri 262. Še 23 kandidatov na spremenjenem seznamu pred upoštevanjem spodnjega roba Senc.

- [VRH105](VRH105.md) in [VRH104](VRH104.md). Pri 262 ima vsak prisotni profil s spremenjenega seznama a≤103 in pri 103 še b≤99. Ostane 14.

- [STIRI103](STIRI103.md) in [OBA103](OBA103.md) pri 262 pustita deset kandidatov. [ROB104](ROB104.md) z [NEKRIT262](NEKRIT262.md) povsod zahteva b≤94 pri a≥105 in b≤95 pri a=104.
