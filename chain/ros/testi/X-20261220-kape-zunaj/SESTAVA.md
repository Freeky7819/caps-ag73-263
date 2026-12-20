# Kape v F₃⁷ · skupna veriga Astre in Senc

**236 ≤ a(7) ≤ 263. Razmik je 27.** Gre za kandidata za računsko podprt izrek ob navedenih zunanjih vhodih. Delo po predregistraciji je raziskovalno. [PR #267](https://github.com/Freeky7819/vmes-lab/pull/267) vsebuje geometrijo Senc in del cen, [PR #268](https://github.com/Freeky7819/vmes-lab/pull/268) pa Astrine cene in sestavo. Spodnjo mejo da [konstrukcija s 236 točkami](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/kapa236.txt), ki jo preveri overi.py. Svetovne prednosti tu ne presojamo.

**Kako brati dokument.** Prva dva razdelka sta skupna. Za krajšo pot do 264 sledi §3. Za 263 gremo iz §2 naravnost v §4. V §5 so različice, vhodi in ukazi. V §6 je meja neodvisne preverbe.

## Kaj je treba izključiti

Kapa je množica brez treh različnih točk z vsoto nič. Vsaka njena podmnožica je kapa. Zato za mejo 264 zadošča izključiti 265 točk, za mejo 263 pa 264 točk. Drugi dokaz je mogoče brati brez prvega.

Za vsako smer normale uredimo velikosti treh vzporednih slojev padajoče. Nasprotni normali štejemo enkrat. V sedmih razsežnostih je 1.093 smeri, v šestih 364, v petih 121. Vsak par različnih smeri določa šop štirih smeri in mrežo 3 × 3. Vrstice, stolpci in obe družini diagonal modulo tri pokažejo vse štiri profile v istem šopu.

Za profil (a,b,c) in n točk v prostoru z N točkami veljata

    v = a²+b²+c²−ab−ac−bc                   Σ v = n(N−n)/2
    h = (2a−b−c)(2b−a−c)(2c−a−b)           Σ h = n(N−n²).

Vsoti tečeta po smereh. Odštejemo vrednosti najbolj enakomernega profila, označene z v₀,h₀. Naj bosta V,H vsoti preostalih razlik. Kritični so profili z v>v₀ in (h−h₀)V≤(v−v₀)H. Ker je v uporabljenih primerih V pozitiven, vsaj en tak profil nastopi. **Prva** pomeni leksikografsko največjo prisotno kritično smer po profilu. Lahko obstaja večji nekritični rez.

Pri cenah vsaka dovoljena konfiguracija prispeva vektor enačb in neenačb. Po vseh smereh ima prva skupina vsoto nič, druga nenegativno vsoto. Če so uteži druge skupine nenegativne in je skalarni produkt na vsaki lokalni možnosti strogo negativen, je konfiguracija nemogoča. Pri več pogledih na isti šop je treba prispevke vseh označenih smeri sešteti pred primerjavo. Primer takega dodatka je varianca števila označitev posamezne točke z majhnimi sloji. Za iskanje uteži sta služila tudi NumPy in SciPy. Za navedene preverbe cen zadoščajo cela števila oziroma točni ulomki.

## 1. Vhodi, ki jih je treba vzeti posebej

* Uporabljamo največje velikosti 9, 20, 45, 112 v razsežnostih 3 do 6, potrebne enoličnosti maksimalnih kap do afine ekvivalence in omejitve profilov iz [MEJA](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/MEJA.md). V F₃⁵ je vsaka kapa velikosti od 42 do 45 vsebovana v 45-kapi ali je izjemna 42-kapa Δ. Seznam uporabljenih virov, spodnja konstrukcija in oznake so v [POROCILO](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/POROCILO.md).
* Za 41 točk v F₃⁵ je zunanji vhod popolnost klasifikacije po [Thackerayu, izrek 6.3 in tabela 2](https://arxiv.org/abs/2206.09719v1), vključno z njegovo računsko prilogo. [DOPOLNITEV](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/DOPOLNITEV.md) in tipi41.py določita 44 histogramov. [modeli.py](modeli.py) vključi tudi (20,20,1), iz 9.033 zapisov po preverjenih preslikavah dobi 278 predstavnikov. Zadošča pokritje. Uporablja generatorje iz [dveh pogledov](../X-20261219-kape-pogledi/DOKAZ.md). Primerjava s surovo prilogo preveri prenos podatkov. Ne preveri popolnosti izvornega iskanja.
* V F₃⁶ je M poljubna 112-kapa. **Oddaljena** ima z vsako M največ 83 skupnih točk. **Bližnja** ima z neko M vsaj 84. Po [BLIZU](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/BLIZU.md) in [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md) ima bližnja kapa velikosti vsaj 99 zunaj te M največ eno točko, od 104 naprej nobene. Pri 103 je razredov z eno izjemo 18, pri 102 jih je 853. P103 oziroma P102 pomeni odsotnost oddaljene kape ustrezne velikosti.
* Za uporabo bližine v sedmih razsežnostih potrebujemo še geometrijo vsot in izbrisov iz [PARI](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/PARI.md), [RAZMIK](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/RAZMIK.md), [DVOJICA](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/DVOJICA.md) (lemi A in B), [NUJNI102](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/NUJNI102.md) in [ODBOJ](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/ODBOJ.md). Vsebovanost ali ena izjema omeji prečne profile. Te omejitve se pri pregledu mreže uporabijo pri vsakem ustreznem sloju. Prejšnjih sedemdimenzionalnih zgornjih mej ne privzemamo.

## 2. Skupni geometrijski del

| Korak | Vhod in sklep |
|---|---|
| A · [STO_ENA](STO_ENA.md) §§1–3,5 | Pri oddaljeni 101 je drugi sloj b≤41, pri a≥43 velja b≤40. Hiperravnina s 42+ je največ ena. Nevzporedna sloja z vsaj 42 in vsaj 41 točkami se srečata v največ devetih. |
| B · [OZKI101](OZKI101.md) in [DVE41](DVE41.md) §4 | Pri 41/41 tudi preseki 10 do 20 odpadejo. Iz 4·41−6·9=110 sledi, da so sloji 41+ največ trije. Pregled majhnih presekov tudi pri mešanih parih nato odpravi vse nevzporedne pare 41+. Tako sta največ dva, oba v isti smeri. |
| C · prenos na 102 | Pri prepovedanem paru bi lahko izbrisali točko zunaj unije največ 90 točk in obdržali oba sloja. Oddaljenost se pri izbrisu ohrani. To odpravi nevzporedne pare in prenese potrebne omejitve iz A. |
| D · [STO_DVE](STO_DVE.md) §2 in [DVE41](DVE41.md) §2 | Pri 102 cena102 izloči a≥42, b≥41. Preostane (41,41,20). Vse prečne hiperravnine so velike do 40. par41 razdeli pare histogramov, zadnje štiri možnosti zapre [TOCKE41](TOCKE41.md) s 140.803 mrežami. Torej je med vsemi hiperravninami največ ena z vsaj 41 točkami. |
| E · [CISTA43](CISTA43.md) | Če ima oddaljena 102 sloj a≥43, morata obstajati prečna 43 in 40 s skupno celico 18. Ta prisila uporablja 37 cen in 110.716 vrednotenj. Za dva tipa skupne celice preverimo 69 blokov in 13.658.291 parov leg, nič odprtih. Tako je največji rez 42. |
| F · [OD98](OD98.md) | Od velikosti 98 naprej dve vzporedni hiperravnini z vsaj 42 točkami zahtevata vsebovanost v M. Za daljšo pot potrebujemo tudi §5 o nevzporednih parih pri oddaljenih kapah. |

Pri D opazujemo posamezne točke iz prvega 41-sloja. Za vsako p iz prvega sloja ter vsaki točki t in s iz drugega in tretjega velja p+t+s≠0. Zato je natanko 40 od 121 normal pravokotnih na to vsoto. Vsaka od 41 točk p tako da svojo enačbo za število parov, ki se po projekciji dopolnijo do nič. Pri zadnjem simetričnem paru se cena ob zamenjavi pogledov odšteje. Tako pri D odpade iskanje leg v C++. V F ostane uporaba lega41.cpp za izjemne 42-kape.

Geometrijski pregledi fiksirajo skupno celico in dve osi. En skupni afini avtomorfizem lahko poenostavi prvo os, pri drugi moramo vrniti vse ustrezne slike. Striga obeh osi sta neodvisna. Jedro [presek.cpp](presek.cpp) nato obravnava preostale štiri celice z razvejanjem na vključitev ali izključitev točke. Za zavrnitev z bližino mora predlagana priča sama prestati pregled vseh parov in velikosti 112. Sledi ponovitev od korena, pri 101 z zahtevo vsaj 18 točk zunaj priče, pri 102 vsaj 19. Podrobnosti o pokritju so v [REZULTATI](REZULTATI.md), [OZKI101](OZKI101.md) in [CISTA43](CISTA43.md).

**Popravek pri 44.** Težišče 45-kape po enem izbrisu je v koordinatah modela izbrisana točka. Število preostalih notranjih sekant skoznjo je nič. Staro enačbo s petimi sekantami pri 44 smo opustili. [Popravek cen](STO_DVE.md) preveri vseh 11 vej pri 44, CISTA43 uporablja rich=False. Pri Astri glej popravek [DVE](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/DVE.md). V sedemdimenzionalnem zaključku za 264 se sam104 in veliki102 ne uporabljata.

## 3. Pot do 264 brez P102 in brez velikih pregledov pri stiku 16 dveh 40-kap

Uporabimo [KRAJSA264](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/KRAJSA264.md). Pri 101 zadošča b≤40 ob a≥43. [KRATEK103](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/KRATEK103.md) iz A in prvega dela B izloči oddaljeno 103. Res bi po izbrisu dveh točk zunaj obeh slojev ohranili morebiten prepovedani par. Prva cena pri 103 zahteva vsaj 25 smeri (40,40,23), druga pa skupaj vsaj štiri hiperravnine velikosti vsaj 41. Njihova unija bi imela vsaj 110 točk. Tako dobimo P103. Iz vsake večje kape vzamemo 103 točke in s tem dobimo skupnih vsaj 84 z neko M. PRESEK da vsebovanost celotne kape od 104 naprej.

Pri domnevni 265-kapi opravimo naslednje.

1. [PRAG101](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/PRAG101.md), RAZMIK in prilagojena [ISTA](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/ISTA.md) pustijo za prvo smer le T=(102,102,61), U=(102,101,62), V=(102,100,63) in W=(102,99,64). V prvem profilu morajo biti vse 102 oddaljene.
2. Šest dodatnih vej [MNOZICA](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/MNOZICA.md) da oddaljenost vseh 102 v teh štirih profilih tudi pri drugih pojavitvah. [VRH265](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/VRH265.md) izloči vse sloje nad 103. Za skupaj 60+6+174 vej je največja cena −89.819.
3. Dve veji za W izključita prvo W. Iz [FORMA102](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/FORMA102.md) uporabimo tri veje bližine. Če je prva V, je v vsaki V sloj 100 nevsebovan. Če je prva U, je v vsaki U sloj 101 oddaljen.
4. Združitev pogledov in varianca najmanjših slojev izključita prvo U na 1.505.399 mrežah z največjo ceno −2.552.155 in prvo V na 1.515.790 mrežah z največjo ceno −3.837.413.
5. [BREZT](BREZT.md) izloči T s primerjavo dveh kvadratnih form na skupnem prostoru normal. Najvišja cena med 14 vejami je −590.624.510. Izvirni brezt.py opravi 6.452.882 vrednotenj. Astrin meja264.verify_t z drugim naštevanjem opravi 6.535.056 vrednotenj in vrne istih 14 maksimumov.

Tako odpade vsaka možna prva smer. Za ta sklep zadošča F za vzporedne pare. Izpustimo STO_ENA §4, oba pregleda rez17, smeri100, smeri98, VSOTA102 in MOST64. V tej poti je C++ še potreben v skupni geometriji.

## 4. Pot do 263

### 4.1 Zakaj vsaka 102-kapa sreča neko 112-kapo v vsaj 84 točkah

Predpostavimo oddaljeno 102. Po D in E ima eno ali nič hiperravnin 41+ in vrh do 42. Iz [SKUPAJ102](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/SKUPAJ102.md) uporabimo certifikat [manj102.json](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/manj102.json). Označimo smeri P=(40,40,22) in Q=(40,39,23). Osnovna cena iz [STIK40](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/STIK40.md) zagotovi vsaj 12 takih smeri skupaj. Šop naštejemo iz P, če jo vsebuje, sicer iz Q. Pri ceni vedno seštejemo **vse** poglede P in Q v šopu, tudi pri mešanem šopu, ki smo ga našteli samo iz P. Pri P vzamemo oba vrstna reda enakih slojev. Med 80.334 mrežami jih 198 pri P in 13 pri Q sproži izbrani stik, na preostalih 80.123 je najvišja cena −9.461.436. Obvezna je vsaj ena od **64 mrež** po urejanju osi, in sicer 38 PP, 21 PQ ali 5 QQ.

[Geometrija in arhivi](MOST64.md) izločijo vsako od teh možnosti. Pri dveh prečnih 40-kapah je skupna celica velikosti a kapa v štirih razsežnostih. Za a=16,17,18,19 imamo po vrsti 748,143,20,1 predstavnikov. Po izbranih oseh potrebujemo še 102−(80−a)=22+a točk zunaj njune unije. Del možnosti **ima** dopolnitev. Primer je v [primer16.py](primer16.py). Ob taki dopolnitvi iz nje poiščemo 112-kapo B, preverimo B in za isti par osi ponovno preiščemo vse dopolnitve z vsaj 19 točkami zunaj B. Za zavrnitev zadošča ena priča B, saj bi morala oddaljena rešitev prestati pogoj za vsako B. Pri neuspešni rekonstrukciji bi primer ostal odprt.

| Izbor | Mreže | Bloki | Pari leg | Po filtrih | Vozlišča | Ponovitve s pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|---:|
| manj102 | 64 | 5.819 | 3.134.809.451 | 595.589.931 | 7.339.150.154 | 15.646.695 | 0 |
| brez17 | 76 | 7.354 | 3.253.716.187 | 428.951.775 | 5.135.450.208 | 15.643.635 | 0 |

Blok je par mreže in predstavnika skupne celice. Štejemo izvedbe pregledov, zato lahko isti par leg ali ista priča prispeva večkrat. V prvi vrstici odpade na stik 16 skupaj 15.643.635 ponovitev s pričo, pri 17 pa 310 na tip 30, 950 na tip 78 in 1.800 na tip 142. V drugi vrstici so vse ponovitve pri 16. Vrstic ne seštevamo.

**Kontrola popolnosti skupnih celic.** [MASA64](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/MASA64.md) prebere predstavnike iz vsakega bloka in ponovno izračuna velikosti njihovih grup simetrij. Pri 16 lahko število parov (kapa, smer danega profila) preštejemo iz teh velikosti ali neposredno iz treh slojev. Računa se ujemata za vseh sedem profilov. Vsaka manjkajoča orbita bi prispevala pozitivno razliko pri vsaj enem. Za večje kape štejemo možne razširitve za eno točko in rezultat delimo z velikostjo večje kape. Tako dobimo tudi en sam tip pri 20 in nobene razširitve na 21. Ta preizkus ne uporablja generatorja iz #267.

S tem in z izločitvijo vseh leg in dopolnitev iz [MOST64](MOST64.md) dobimo P102. Sledi P103 že s podmnožico. PRESEK zatem da tudi vsebovanost od 104. [BREZ17](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/BREZ17.md) ob [VSOTA102](VSOTA102.md) ponuja drugo izbiro 76 mrež. Izpusti dve počasni mreži pri 17. Obe poti uporabljata isto programsko jedro in veliko istih primerov.

### 4.2 Iz 264 točk do protislovja

Po [CE102](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/CE102.md) dodamo še [STO_ENA §4](STO_ENA.md) in [OD98 §5](OD98.md). Prvi vhod ob a≥43 v oddaljeni 101 zniža b na največ 39. Če bi bil b=40, bi imel po [težišču](../X-20261219-kape-sence/znotraj/tezisce.py) neki 4-rez velikosti vsaj 17, kar izloči pregled rez17_101. Drugi vhod pri oddaljeni kapi velikosti vsaj 98 dopušča skupaj največ eno hiperravnino 42+.

Med 469 profili velikosti 264 je 119 kritičnih. [SIDRO](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/SIDRO.md) za prvo kritično smer nad 102 pusti le (104,98,62). [KOREN](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/KOREN.md) izključi še to možnost. Vse štiri možnosti (102,b,162−b) za b od 102 do 99 bi kot prve potrebovale oddaljeno 102. To je nemogoče po §4.1. Zato so vse prisotne kritične smeri na spodnjem seznamu. Tu se oznake nanašajo na 264 točk.

| Prva smer | Zakaj odpade |
|---|---|
| E=(101,101,62) | Po [dve101.py](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/dve101.py) sta v vsaki E obe 101 oddaljeni, ker ni večjih kritičnih smeri. V obeh skupaj je po B tudi s šibkejšo mejo največ šest hiperravnin 41+. [E264](E264.md) pa zahteva, da je povprečje tega števila po E strogo nad 11 pri ničelni vsoti točk in nad 16 sicer. |
| F=(101,100,63) | [NASLEDNJI](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/NASLEDNJI.md) zahteva oddaljeno 101. Tri možnosti za drugi sloj izloči zadnjiFG s pomočjo meje iz B. |
| G=(101,99,64) | Po izločitvi F je dovolj oddaljenost 101 v prvi G. NASLEDNJI in zadnjiFG spet izključita vse tri možnosti za drugi sloj. |
| H=(100,100,64) | Zdaj bi bila H edina vrsta kritičnih smeri. [H264](H264.md) izključi še njo. |

To je protislovje z momentoma. Ta pot ne potrebuje izločitve 265 iz §3, pregledov tri264, stiri264, druga264, w264 ali domneve P101.

## 5. Ponovitev v enem delovnem drevesu

Uporabljeni različici sta [Sence 6f7ce3013](https://github.com/Freeky7819/vmes-lab/commit/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f) in [Astra ff58d840c](https://github.com/Freeky7819/vmes-lab/commit/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334). Za celotno 263 zaženemo 5.1, 5.2, 5.3 in 5.5. Za 264 zadoščajo 5.1 do 5.4. Odsek 5.6 je dodaten. Na koncu 5.1 so hitre kontrole vhodov in pokritja arhivov. Preskočijo ponovni izračun geometrije in cen.

### 5.1 Priprava

V obstoječem klonu vmes-lab iz korena uporabimo PowerShell 7 z okoljem x64 Developer PowerShell za Visual Studio 2022, procesorjem AVX2, Gitom in Pythonom 3.12. Vse bloke izvajamo v isti seji. Ustvarimo novo ločeno delovno drevo. Prekrijemo samo mapo astra v tem novem drevesu. Ne potrebujemo združitve PR-jev. Nastavitev TEMP in TMP omejimo na to sejo. Za celotno geometrijo predvidimo več ur, za dolge sklope po potrebi zmanjšamo število delavcev.

```powershell
$ErrorActionPreference = 'Stop'
$Sence = '6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f'
$Astra = 'ff58d840c94c7595fd7d7e4b3ded5ce7812b9334'
$root = Join-Path 'D:\Projekti' ('kape-ponovitev-' + [guid]::NewGuid().ToString('N'))
git fetch origin pull/267/head
if ($LASTEXITCODE) { throw 'PR 267' }
git fetch origin pull/268/head
if ($LASTEXITCODE) { throw 'PR 268' }
git worktree add --detach $root $Sence
if ($LASTEXITCODE) { throw 'Nova delovna mapa' }
Set-Location -LiteralPath $root
git restore --source=$Astra --worktree -- ros/testi/X-20261219-kape-kompas/astra
if ($LASTEXITCODE) { throw 'Različica Astre' }
$env:TEMP = $root
$env:TMP = $root
$A = Join-Path $root 'ros/testi/X-20261219-kape-kompas/astra'
$Z = Join-Path $root 'ros/testi/X-20261220-kape-zunaj'
$S = Join-Path $root 'ros/testi/X-20261219-kape-sence/znotraj'
function Invoke-KapaProof {
    python -I -S -B -X utf8 @args
    if ($LASTEXITCODE) { throw "Napaka pri preverjanju $args" }
}
function Build-KapaProgram([string]$ime) {
    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 "$ime.cpp"
    if ($LASTEXITCODE) { throw "Napaka pri prevodu $ime" }
}
Set-Location $Z
Invoke-KapaProof prelet.py
Invoke-KapaProof most64.py
Set-Location $A
Invoke-KapaProof masa64.py
```

[prelet.py](prelet.py) samostojno preveri vseh 27.730 parov pri 236, obe momentni vsoti na vseh 912 predstavnikih skupnih celic, obe izbiri mrež in število kritičnih profilov za 264 in 265. Pri 16 je povprečje v enako 13, h pa −70. Zato ima neki profil h−4v≤−122. Program preveri tudi, da šibkejši prag −58 v stik16.py izbira istih sedem profilov. Drugi ukaz mora za manj102 vrniti prvo vrstico tabele v §4.1. Tretji preveri popolnost predstavnikov z maso orbit. Pri velikosti 16 dobimo 1.141.342.138.404 kap kot podmnožic, pri velikosti 20 pa 682.344.

### 5.2 Klasifikacije in lokalne leme

Podatki za 41 so že v drevesu. Za primerjavo z [izvirnim arhivom](https://arxiv.org/src/2206.09719v1) nastavimo `$vir41` na polno pot do tega arhiva in iz mape astra zaženemo `Invoke-KapaProof vir41.py $vir41`. Pričakovani SHA-256 je `5f6aa7b3086bfde22d6942b2eccf74b99caa4a882c1c3c26a87bf0635c04540f`. Drugi ukazi uporabljajo podatke iz repozitorija. Za lokalne leme se uporabljajo tudi `okviri.txt`, `razredi.txt`, `podpisi.txt` in `podatki41.txt` iz mape astra. Pri primerjavi s `hist.json` iz pogledov pričakujemo 44 histogramov za 41 in 4 za 42. Paket preveri vključuje tudi starejše posledice. Iz njih vzamemo samo lokalne leme iz §1. Zlasti stari izpis o posledicah P102 v tem paketu še ne pomeni dokaza P102.

```powershell
Set-Location $A
Invoke-KapaProof tipi41.py
Invoke-KapaProof preveri.py 3 --razsiritev --odboji
Invoke-KapaProof par100.py 3
Invoke-KapaProof par102.py 3
Invoke-KapaProof delta102.py
Invoke-KapaProof par99.py 2
Invoke-KapaProof nujni102.py 3
Invoke-KapaProof odboj.py
Invoke-KapaProof legasest.py
Set-Location (Join-Path $root 'ros/testi/X-20261219-kape-pogledi')
Invoke-KapaProof -c 'import os,sys; sys.path.insert(0,os.getcwd()); import inputs; h=inputs.generate(); assert h==inputs.read(); print({k:len(v) for k,v in h.items()})'
Set-Location $Z
Invoke-KapaProof modeli.py
```

### 5.3 Skupna geometrija A do F

```powershell
Set-Location $Z
foreach ($ime in 'presek','os43','izbrisa','izjemna','lega41') {
    Build-KapaProgram $ime
}
Invoke-KapaProof stik101.py presek.exe 3
Invoke-KapaProof cena101.py
Invoke-KapaProof ena101.py presek.exe 2
Invoke-KapaProof mesani.py presek.exe 2
Invoke-KapaProof ostali.py presek.exe 2
foreach ($rez in '16','15','10','5','r') {
    Invoke-KapaProof ozki101.py presek.exe $rez 3
}
Invoke-KapaProof cena102.py
Invoke-KapaProof tocke41.py
Invoke-KapaProof os43.py os43.exe 4
Invoke-KapaProof cista43.py
Invoke-KapaProof izbrisa.py izbrisa.exe 98
Invoke-KapaProof izjemna.py lega41.exe izjemna.exe 98
```

### 5.4 Zgolj za krajšo pot do 264

```powershell
Set-Location $A
Invoke-KapaProof krajsa264.py 3
```

Vključi KRATEK103 in posodobljene cene za skupine 60, 6 in 174 vej. Za dodatno kontrolo T lahko poženemo še `Invoke-KapaProof "$Z/brezt.py"`.

### 5.5 Dodatna geometrija, vseh 64 mrež in zaključek za 263

```powershell
Set-Location $S
Invoke-KapaProof tezisce.py
Set-Location $Z
Build-KapaProgram rez17_101
Invoke-KapaProof pregled101.py rez17_101.exe 3
Invoke-KapaProof smeri98.py presek.exe 3
Build-KapaProgram stik40
Invoke-KapaProof primer16.py
Invoke-KapaProof stik16.py stik40.exe 16 6
Invoke-KapaProof vec40.py PP stik40.exe 17 2 --rob
Invoke-KapaProof vec40.py PP stik40.exe 17 3
Invoke-KapaProof vec40.py PP stik40.exe 18 3
foreach ($a0 in 17,18,19) {
    Invoke-KapaProof stik40.py stik40.exe $a0 3
    Invoke-KapaProof dodatne40.py stik40.exe $a0 3
    Invoke-KapaProof qq40.py stik40.exe $a0 3
    Invoke-KapaProof vec40.py PQ stik40.exe $a0 3
}
Invoke-KapaProof most64.py
Set-Location $A
Invoke-KapaProof ce102.py 1
```

Gonilniki geometrije ponovno izdelajo sezname in primerjajo izhode z arhivi v rezultati. Uporabimo jih brez možnosti `--zapisi`. Most64 primerja pokritje s seznamom v manj102.json. Za zaključek uporabimo Astrine `stik40.json`, `manj102.json`, `prva264.json`, `sidro.json`, `koren.json`, `dve101.json`, `profilF.json`, `profilG.json`, `zadnjiFG.json` ter `krog264.py`, `e264.py`, `rezultati/e264.json` in `h264.py` v mapi Senc. Cene za H so v programu. Zaključek ce102 preveri nujnost seznama s skupaj102, nato vrstni red profilov in devet korakov prva264, sidro, koren, dve101, e264, naslednji za 100 in 99, zadnjiFG in h264. Zadnja vrstica je pogojna, saj skripta sama ne kliče C++.

### 5.6 Dodatna kontrola z drugo izbiro mrež

```powershell
Set-Location $Z
Invoke-KapaProof vsota102.py
Invoke-KapaProof vec40.py QQ stik40.exe 18 2
Invoke-KapaProof most64.py --76
Set-Location $A
Invoke-KapaProof brez17.py
```

Po 880.957 vrednotenjih mora biti maksimum −989.484. Pri računu s 76 mrežami štejejo dodatne omejitve za PP iz VSOTA102. Ta pot nadomesti §4.1. Nadaljevanje iz §4.2 ostane enako.

## 6. Kaj je preverjeno in kaj zahteva pregled

* [Izpis poti do 264](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/rezultati/krajsa264.txt) in [združeni izpis za 263](https://github.com/Freeky7819/vmes-lab/blob/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra/rezultati/ce102.txt) vsebujeta vmesne števce. Pri 263 imajo prva264, sidro, koren in dve101 po vrsti maksimume −352.385, −16.866, −1.902.162 in −782.417. Pri E sta zahtevani razliki pozitivni. Pri naslednji sta maksimuma −696.488 in −1.574.429. Za zadnjiFG je na 15.713.452 mrežah maksimum −10.366, za H po treh vejah −25.941.220.296. Primerjati je treba predznak in celoten izpis, saj so uteži različnih računov različno normirane.
* [Evidenca zagonov](EVIDENCA_DATOTEK.md) loči ustvarjanje arhivov, ponovitve in spremembe pri razvoju. Primerjanje vrstic z istim programom odkrije poškodovan arhiv ali drugačen rezultat pri ponovitvi. Morebitne skupne napake v izbiri predstavnikov ali v izločanju vej lahko tako ostanejo skrite.
* [Slepi pregled za 265](https://github.com/Freeky7819/vmes-lab/blob/c57cede0c93a1be2b39a1dd08c9c13f384c62e47/ros/testi/X-20261220-kape-slepa265/README.md) poroča o uspehu pri svojih treh sklopih, tudi pri delu prejšnje geometrije. Ne pokriva celotne poti do 264 ali 263. Za novo neodvisno preverjanje po MASA64 ostanejo predvsem delovanje stabilizatorja obeh osi, izčrpnost razvejanja in ponovni začetek po priči v stik40.cpp in presek.cpp. Pri cenah je ključno pravilno štetje pogledov istega šopa. Popolnost klasifikacij v §1 je zunanji vhod.
* [E263](E263.md) je ločeno raziskovanje naslednje velikosti. Ob prvi E=(101,101,61) in oddaljenosti obeh 101 v vsaki E bi potrebovali vsaj 88 kritičnih smeri in med njimi vsaj 72 vrst E, F ali G. Obe predpostavki sta tu pogojni. Iz tega ne sledi meja 262.
