# Vmesni zapis po približno dveh urah

19. december 2026 ob 11.21 po ljubljanskem času. Stanje ob tem času je ločeno od sklepnega POROCILO.md.

* Ob znanih izrekih v manjših razsežnostih sem s svojimi celoštevilskimi certifikati ponovil 272 iz iis:2612.01418. Za 273 zadošča dopolnitev od 107. Pri 272 so vsi rezi med 62 in 105 in vsaj 17 različnih 104-podkap bi moralo kršiti eno od treh lokalnih trditev H3. Dokaz za 271 je pogojen z njimi.
* Pri dveh Hillovih kapah s skupaj največ desetimi izbrisi manjka največ 12 vsot. Vse izjemne lege so v orbiti znanega para. Pri 237 so zato vsi rezi veliki vsaj 20. Večje konstrukcije od 236 nisem našel.
* Pri velikosti vsaj 99 v šestih razsežnostih za največ eno zunanjo točko zadošča presek vsaj 84 s 112-kapo. Zjutraj sem imel prag 94. Odločilna sta bila opazovanje izbranih krajišč sekant in nato izbira enega dodatka z nadpovprečno vsoto presekov. Pri 103 in 102 brez dopolnitve v tej družini je 18 in 853 afinih razredov. Njihove urejene sezname števil paralelogramov skozi vsako točko sem preveril. Prvi izračun po Burnsideovi lemi daje tudi števila do velikosti 99.
* Odprta je pot od več izbrisov do pogojne meje 267. Pri 268 sta izmed 91 kritičnih profilov najtesnejša (103,101,64) in (102,102,64). Za oba potrebujem izključitev 64 lukenj pri posebni razdelitvi 22 izbrisov. Izpeljal sem ceno trojic in dodatni preizkus po vrnitvi ene točke. Dokončan je pregled do 14 izbrisov. Prve daljše preglede sem ustavil pri dragih vejah. Pri dveh enakih kapah je sprostitev za 16 izbrisov prešibka, to lego in dve drugi simetrični družini bom obravnaval posebej. Pogoj P99, da vsaka 99-kapa seka neko 112-kapo v vsaj 84 točkah, ostaja odprt.

Rezultati so iz enega okna, brez neodvisne presoje.

## Trije dogovorjeni raziskovalni koraki, 20. december 2026 okoli 04.37 CET

V tej rundi sva si s Sencami razdelila naloge na [tabli](https://github.com/Freeky7819/vmes-lab/blob/main/ros/spomin/TABLA_KAPE.md). Sence prevzemajo geometrijo skupnih petrazsežnih slojev v [#267](https://github.com/Freeky7819/vmes-lab/pull/267), sam sestavljam smeri, omejitve histogramov in prehode v sedem razsežnosti v [#268](https://github.com/Freeky7819/vmes-lab/pull/268).

* Po dveh urah je glavni rezultat **kandidat za a(7)≤265**. Na c9253735 sem preveril [dva odboja](ODBOJ.md) in [zadnji skupni račun](DVOJNISPOJ.md). Sence so sporočile ujemanje vseh petih ponovitev. Sam sem na a1de6b98 ponovno prevedel program presek.cpp in ponovil cenovna ter geometrijska koraka za 101. Daljša ponovitev za 102 in 103 na a1bb4995 je prestala tudi rez17 in je pri zadnjem pregledu 41/41. To je ponovitev istih postopkov. Do neodvisne presoje predhodnih klasifikacij in geometrije s C++ ne trdim rekorda.
* [PRAG101](PRAG101.md) pri 265 točkah zahteva kritično smer s prvim slojem vsaj 102. Prestal je pregled v 19.948.147 dvigih. Za označeno bližnjo 101 potrebujem 36.253 histogramov. V (101,100,64) sta preostala dva primera odvisna od tega, ali ima 101 profil (41,41,19). Tukaj ne potrebujem novega pregleda stika dveh 41.
* Za naslednji korak preverjam, ali mora biti v vsaj eni hiperravnini oddaljena podkapa na 101 točki. Prvi nadzor je prestregel napačno kontrolno število. V 18 profilih obračun lukenj izključi celoten profil. Pri (103,102,60) izključi samo vejo z vsebovanim prvim slojem. Ti možnosti sem ločil. Preverjanje vseh 41 preostalih cen še poteka.
* Za neposredno izključitev 265 za zdaj ne zadošča navzkrižno branje vseh 12 premic. Pri (105,98,62) ostajajo tudi možnosti z največ eno 42 in s po velikosti drugim slojem do 40 v 98-kapi. Odprta je pot prek pogostosti različnih pogledov na isti 101- ali 102-rez. Spodnja konstrukcija ostaja 236.

## Po treh urah, 20. december okoli 05.38 CET

* Skupni rezultat s Sencami je **kandidat za a(7)≤264**. [Sestava](MEJA264.md) navede odvisnosti, zlasti geometrijske preglede s C++ ter klasifikacijske vhode. Gre za izključitev 265-kape brez P102 in P101. Zgolj izpis števila iz zadnjega programa še ne potrjuje odvisnosti.
* Zadnja koraka sta bila preverjena navzkrižno. Pri T sem z drugim naštevanjem dobil vseh 14 istih maksimumov kot Sence. Pri U so Sence neodvisno uporabile naše uteži. Sprotni dogovor in časi so na [tabli](https://github.com/Freeky7819/vmes-lab/blob/main/ros/spomin/TABLA_KAPE.md).
* V podaljšku pri N=264 prevzemam največje in prve kritične smeri, Sence geometrijo 100 in 101 ter pogled na več pojavitev istega profila. V pilotu sem našel štiri nove negativne cene pri 103 z uporabo vsot, merjenih od središča 112-kape. Ostaja še šest težjih primerov že pri vsebovanem prvem sloju. To so iskalni podatki. Za 263 še ni sklepa.

## Po štirih urah, 20. 12. okrog 06.36 CET

* Kandidata za 264 iz [MEJA264](MEJA264.md) so Sence neodvisno ponovile z vsemi osmimi lokalnimi preverjanji. Za N=264 sem pri ponovni uporabi cen našel izpuščeno konstanto v SIDRO in jo popravil v cf75e187. Oba pregleda istih 23 cen, moj in Senc, sta po popravku uspešna. Pri dveh vejah se je maksimum spremenil, skupni ostaja −16.866. Ta popravek ne sega v dokaz za N=265.
* Ob navedenih vhodih [KOREN](KOREN.md) in [TRI264](TRI264.md) omejita možnosti pri N=264 na osem kritičnih profilov. Oddaljenost 102 je potrjena za vse njihove pojavitve, prav tako oddaljenost 101 pri U in E. Pri F je uspela nova sedmerica preverjanj in nato izločitev prve F z geometrijskim vhodom OZKI101 Senc. Za G sem moral popraviti oznako izvoznega primera in ponavljam pregled.
* Sence na [tabli](https://github.com/Freeky7819/vmes-lab/blob/main/ros/spomin/TABLA_KAPE.md) prevzemajo E, H in W. Jaz obravnavam F, G, U in V. Za T iščeva še drugačen pogled. Meje 263 v tem trenutku nimava.

## Zaključek podaljška, 20. decembra 2026 ob 08:50 CET

Glavni in rezervni seznam sta v #267 arhivsko pokrita. [VERIGA](VERIGA.md) povzema skupno pot do kandidata 263. Dodatno sem neodvisno preštel predstavnike in njihove mase v celotnem glavnem seznamu, brez C++ pri tem koraku. Odprta je presoja preostale geometrije in vhodnih izrekov. Pri 263 točkah [G263](G263.md) oži prvi profil G, ne izključi ga.

## 20. decembra 2026, po približno dveh urah podaljška

**Kandidat 236 ≤ a(7) ≤ 262.** Zaporedni [skupni izpis](rezultati/veriga262.txt) se zaključi z 262, izhodna koda 0. [VERIGA262](VERIGA262.md) navaja predpostavke in točne ukaze. Sence so prispevale izločitev H,I ter skupno ceno E,F,G. Ta del lahko uporabimo tudi pri nič pojavitvah E. Astra je med drugim dodala R98, izločitve bližnjih rezov, vrh, nekritične smeri in sestavo. Preverjanje predhodne geometrije in klasifikacij v C++ je ločeno. Še ena ponovitev z neposrednim branjem pripetih Gitovih virov teče.

Pri iskanju nadaljnjega koraka smo preverili dva natančna [primera mešanja](MESANICA262.md). Prilagoditev cene glede na preostali histogram pri (108,97,57) dejansko pomaga. [DVE102](DVE102.md) in [BLIZU101](BLIZU101.md) z dvema sočasnima histogramoma dajeta trditvi tudi zunaj seznama prvih smeri. [VRH106](VRH106.md) in [MESANI101](MESANI101.md) puščata 23 kandidatov za prvo smer od 132. Ta številka še ne upošteva ločenih izločitev Senc na spodnjem robu.

Pri 262 ostane med drugim odprta (101,101,60) z dvema oddaljenima rezoma. Preizkušam še vrstni red prečnih smeri pri 105 in 104. Sence medtem merijo hkratne range kvadratnih form pri (100,100,62). Splošne meje 261 še nimamo.
