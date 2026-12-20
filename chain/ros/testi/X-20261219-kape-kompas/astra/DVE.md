# Dve smeri pri 103, ena pri 104

Naj bo K kapa v F₃⁶. Bližnja pomeni, da ima z neko 112-kapo vsaj 84 skupnih točk, oddaljena pa, da ima z vsako največ 83. Za vsako od 364 smeri normale naj bo (a,b,c) padajoče urejen profil velikosti petrazsežnih slojev. Naj bo f število smeri z a ≥ 43.

> **Popravek 20. decembra.** Sence je našel napačno število sekant skozi težišče 44-kape. Prejšnjih deset cen pri (44,b,59−b), b=30,…,39, ne velja. Nove uteži in popravljeni [overitelj](sam104.py) za del pri 103 in a=44 uporabljajo še geometrijski vhod spodaj. Dokaz za 104 v tej datoteki in novi [KRATEK103](KRATEK103.md) napačne enačbe nista uporabila. Pri sklicu na starejše veje ali izdaje je treba upoštevati ta popravek.

**Izreka ob spodaj navedenih vhodih**

* Pri 103 je K bližnja natanko tedaj, ko je **f ≥ 2**. V oddaljeni kapi noben sloj nima 44 točk. Če je v kateri smeri a ≥ 43, imajo vse prečne smeri maksimum do 41. Pri a=45 odpade tudi b=38 ali 40.
* Pri 104 je K vsebovana v 112-kapi natanko tedaj, ko je **f ≥ 1**. Tedaj je celo f ≥ 2. Če se ne dopolni, ima najmanj **35** smeri z a ≥ 41, med njimi vsaj **32** iz množice
  (42,41,21), (42,40,22), (41,41,22), (41,40,23).
  Vsaj eden od prvih treh profilov se mora pojaviti.

[Dodatno s PR #263](#soseda-do-16) mora biti v oddaljeni 103-kapi ob a=45 drugi sloj velik od 29 do 34 ali 36. To so potrebni pogoji. Nimam zgleda oddaljene 103-kape ali dokaza, da je ni. Po [NUJNI103](NUJNI103.md) bi imela vsaka 268-kapa v F₃⁷ oddaljen 103- ali 104-rez ob dopolnitvi od 105. Globalne meje ostajajo iste.

## Vhodi in ponovitev

Iz [ZNAK103](ZNAK103.md) uporabim naslednje tri posledice za oddaljeno 103-kapo. Velja b≤41, ob a≥43 celo b≤40, v tem primeru imata oba manjša sloja vse 4-reze do 17. To vključuje tam navedene klasifikacijske vhode, tudi izčrpnost Thackerayjeve računske priloge za 41-kape prek [SEKANTE](SEKANTE.md). Pri 104 se ti pogoji prenesejo, ker ostane po izbrisu katerekoli točke kapa oddaljena. Za ohranitev dveh slojev brišemo v tretjem, za ohranitev enega sloja in 4-reza v drugem prav tako.

Iz [MEJA](MEJA.md) sta potrebni enoličnost 45-kape P in razvrstitev od 42 naprej. Možna sta podkapa P in pri 42 še Δ. Iz [PRESEK](PRESEK.md), [BLIZU](BLIZU.md) in [PARI](PARI.md) uporabim razvrstitev bližnjih kap ter obliko in enoličnost 112-kape. Iz [DOPOLNITEV](DOPOLNITEV.md) uporabim identitete ter za gostoto še 44 histogramov. Tam so tudi viri. Dopolnitve 105 za izreka zgoraj ne potrebujem.

Novi so pregled prečnih smeri po dejanskih točkah, merilo f, ločitve pri 103 in 104, povezava vsote 27-sloja z izbrisoma ter štetje preostalih smeri pri 104. Po iskanju s SciPy/HiGHS sem vse uteži preveril s celimi števili. Prve cene so vključevale tudi 29 sekant iz #256. Ponovni izračun je uspel brez tega vhoda. Meja 25 iz precni.py ostaja v predhodniku ZNAK103.

Po predhodnih overitvah iz ZNAK103 zaženemo v mapi astra

    python -I -S -B -X utf8 stici.py 6
    python -I -S -B -X utf8 stici42.py 5
    python -I -S -B -X utf8 dve103.py
    python -I -S -B -X utf8 sam104.py
    python -I -S -B -X utf8 gosta104.py

Prvi dve števili določata število procesov. Geometrijski certifikati so končni modeli P₀, Δ, H in predstavniki v razredi.txt iz predhodnih korakov. Overitelji sami generirajo vse postavitve in po potrebi zgradijo ter preverijo pričo H. Celoštevilske cene so v [sam104.json](sam104.json) in [gosta104.json](gosta104.json). Izpisi v rezultati so kontrolni, vrstni red vzporednih opravil se lahko razlikuje. Noben overitelj ne uvaža solverja.

## Zakaj se dva velika sloja ne moreta sekati

V oddaljeni 103-kapi izberemo dve različni smeri ter po en sloj v vsaki. Prvi ima vsaj 43 točk, drugi vsaj 42. Po izbiri koordinat sta to prva vrstica in prvi stolpec mreže

    X Y Z
    U a b
    V c d

Črke tu pomenijo množice v F₃⁴. Vsaka izmed U,V,a,b,c,d ima največ 17 točk. Če ima tudi prvi stolpec vsaj 43 točk, velja enako za Y,Z.

**Izjemni stolpec Δ.** [dve103.py](dve103.py) pregleda vseh 121 smeri Δ in vse izbire X, pri katerih U,V ne presežeta 17. X bi moral biti enak do afine preslikave enemu nivoju P z največ dvema izbrisoma. Primerjamo histogram sekant in pri ujemanju preverimo obstoj afine preslikave. V [23.763 primerjavah](rezultati/dve103.txt) ni nobenega ujemanja.

**Oba sloja v kopijah P.** V [stici.py](stici.py) imata oba do dva izbrisa. V [stici42.py](stici42.py) ima prvi do dva in drugi natanko tri. Polne trojice velikosti so (18,18,9) ali (15,15,15). Za skupno celico pri prvem pregledu zadoščajo velikosti 18,17,15,14,13,9. Pri polni 18 je treba na sosednji 18 porabiti vsaj en izbris, pri polni 9 na obeh sosedah po enega. Pri drugem pregledu je ta zahteva le za U,V, zato se pridružita 16 in 8. Polni izvor X je v vsakem primeru enolične velikosti.

1. Funkcija types vzame vse smeri P₀ s katerimkoli nivojem na prvem mestu. faces izpusti koordinato z neničelnim koeficientom normale. To skupaj z višino daje obrnljivo preslikavo. Vsaka permutacija treh nivojev je afina. Funkcija affine poišče vse afine identifikacije skupne celice. Uporablja [transforms](lice18.py), ki izbere afini okvir in pregleda vse njegove slike z istimi invariantami sekant in razlik, nato obnovi premik. Če okvir ne bi obstajal, bi izračun obstal z napako. Podpis sig sam nikoli ne odloči o zlitju.
2. Funkcija cut izbere dejanski X in prenese oba polna soseda. Ko več možnosti zlijemo z eno identifikacijo X, pod njegovim celotnim stabilizatorjem ponovno razgrnemo slike sosedov. Tako dobimo vse lege. Zamenjava Y,Z in njuna nasprotna premika sta prosta. To sta sprememba predznaka stolpca in prištetje vektorja, pomnoženega z indeksom stolpca. Za U,V to lahko naredimo neodvisno z indeksom vrstice. Pri canonical zadostujejo premiki, ki v prvo množico postavijo ničlo, saj jo vsebuje leksikografski minimum.
3. Funkcija trials preizkusi izbrise še v sosedih. Prvi par Y,Z obravnava do simetrije X, drugi par U,V pusti v vseh legah do omenjenega prostega striga in zamenjave. Simetrija X deluje na oba para hkrati. Zato ne bi smeli neodvisno izbrati po enega predstavnika vsake orbite na obeh straneh.
4. Iz a izločimo −(Z+V), iz b izločimo −(Y+V), iz c izločimo −(Z+U), iz d izločimo −(Y+U). Par mest v dveh različnih celicah je v sporu, če zasedena točka dopolnjuje premico. Za pare ab,ac,ad,bc,bd,cd so to zaporedoma celice U,Y,X,X,Z,V. Potrebujemo neodvisno množico velikosti 103 manj število točk na oseh. Premice znotraj prostih celic lahko v tem zgornjem preizkusu zanemarimo.
5. Najprej uporabimo vsoto štirih kapacitet, vsako odrezano pri 17. Funkcija proof nato razveji na izbiro ali zavrnitev vozlišča. Vsaka razdelitev preostalih vozlišč v klike omeji neodvisno množico s številom klik. To uporabimo tudi zunaj celice a, ki ji štejemo še preostalo dovoljenje do 17.
6. V delu leg hill najde 112-kapo, ki vsebuje obe osi. Dopolni X do 18, uporabi polne sosede in poskusi izbrati še 40 mest. Funkcija exact vsakič preveri velikost in vsak par točk te 112-kape. Oddaljena kapa bi potrebovala vsaj 20 točk zunaj nje. Te so vse v prostih celicah. Preverimo tudi število klik zunaj priče in pri izbiri vozlišč sledimo preostali zahtevi. Nikjer ne predpostavimo, da se vsaka neodvisna množica razširi do kape.

| Velikosti | Pari po normalizaciji | Odpade po kapaciteti | Po kapaciteti uporabljena priča H | Preživi |
|---|---:|---:|---:|---:|
| [≥43 in ≥43](rezultati/stici.txt) | 218.406 | 96.229 | 21.897 | 0 |
| [≥43 in 42 v P](rezultati/stici42.txt) | 5.253.255 | 4.045.170 | 250.845 | 0 |

Tako ima oddaljena 103-kapa ob enem sloju z vsaj 43 vse prečne sloje do 41. Enako pri 104, saj za ohranitev dveh takih slojev lahko brišemo zunaj njune unije velikosti največ 90.

## Zakaj ima bližnja 103-kapa vsaj dve taki smeri

Če ima eno zunanjo točko, [dve103.py](dve103.py) iz vseh 18 predstavnikov z uporabo naboj.ones izračuna najmanj šest. Sicer iz modela H velikosti 112 izbrišemo devet točk. Naj q šteje nasprotne pare med izbrisi glede na središče H. V 56 smereh s polnim profilom (22,45,45) označimo izbrise z u,x,y v istem vrstnem redu.

Vsaka točka je v malem nivoju 11-krat. Nenasprotni točki sta skupaj v malem nivoju dvakrat in v istem velikem 18-krat. Za nasprotni točki sta števili 11 in 0. Overitelj preveri vse pare v modelu H. Zato

    ∑u = 99
    ∑u² = 99 + 2(2·36 + 9q) = 243 + 18q
    ∑(x²+y²) = 9·45 + 36(36−q)
    ∑(x−3)(y−3) = 27q − 63.

Zadnja vrstica sledi iz x+y=9−u. Pri q≤1 je vsota največ −36, posamezni člen pa najmanj −18. Vsaj dva sta negativna, zato je v vsaj dveh smereh min(x,y)≤2. Pri q≥2 izberemo dva nasprotna para. Predstavnika iz različnih parov sta skupaj v malem nivoju dveh smeri, tam sta tudi njuna negativa. V obeh smereh je u≥4, torej x+y≤5. To dokazuje obratno smer pri 103. Pri bližnji 104-kapi, ki je po PRESEK vsebovana v H, odstranimo eno točko in uporabimo pravkar dokazano smer.

## Zakaj pri oddaljeni 104 odpade še osamljena smer

[Sam104](sam104.py) ob a≥43 in b≤40 vzame mreže treh vrstic X za 121 smeri v slojih. Vsaka od treh družin prečnih premic da profil, katerega maksimum je zdaj ≤41. Uporabimo matrices iz [prag43.py](prag43.py) z množico vseh takih profilov. Prvo vrstico x uredimo padajoče, drugo do cikličnega premika, tretjo na vse načine. To je dovolj zaradi skupne izbire predznaka ter dveh prostih premikov na različnih višinah.

Vrstica E ima po 121 smereh vsoto nič, L ima nenegativno vsoto po komponentah. Začetek je coefficients iz [dopolni.py](dopolni.py), torej momenta velikosti in tretjega reda, posebne smeri P, mešani člen, afine kombinacije težišč in energiji. Dodamo enačbe iz DOPOLNITEV za manjkajoče težišče ter oba izbrisa v istem nivoju. Pri rich dodamo še vse intervale fixed iz prag43.py za devet dejanskih točk, definiranih z dvema težiščema in vektorjem δ. Uporabimo samo količine U iz te funkcije. Na težišču je pri 44 **nič** notranjih sekant, pri 43 so štiri. Vsota P je nič. Po izbrisu x je težišče −x/44=x v F₃. V P skozi x ne gre nobena sekanta drugih dveh točk. To velja tudi po izbrisu. Po izbrisu x,y je težišče −x−y zunaj P, kjer je bilo pet sekant. Izgubimo natanko par x,y. Funkcija centers v sam104.py to preveri na vseh 45 enojnih in 990 dvojnih izbrisih. Splošna zgornja meja pet v fixed za druge točke je še vedno pravilna.

Dodatni vhod za 103 in a=44 je [STO_ENA §1 iz PR #267](https://github.com/Freeky7819/vmes-lab/blob/9ef8f863535b13ed932f024afede79b1abf9a018/ros/testi/X-20261220-kape-zunaj/STO_ENA.md). Če bi se 44 in prečna 41 srečali v 18, bi izven njune unije ostalo 36 točk. Odstranimo dve izmed njih. Tako dobljena 101 ostane oddaljena, oba sloja sta nespremenjena, presek pa krši mejo 14. Zato v tem delu izpustimo mreže z xᵢ=18 in xᵢ+yⱼ+z₋ᵢ₋ⱼ=41. Uporablja se samo ta posebna posledica. Zunanji geometrijski pregled s C++ se ponovi s stik101.py po tam navedenih navodilih. Sam104 ga ne izvaja.

Za (43,34,27) prestane osnovni preizkus vsaj numerična sprostitev. Tokrat je δ vsota točk tretjega sloja, saj 27 izgine v F₃. Ob premiku izhodišča se ta vektor ne spremeni. V smeri normale u označimo d=u·δ.

* Pri δ=0 obdržimo le d=0.
* Za δ≠0 je 81 vrednosti d neničelnih. Med 55 posebnimi smermi P je po geometry ničelnih 19 ali 10. Primer 19 preverimo neposredno z obema enakostma.
* Pri 10 leži δ v množici S manjkajočih razlik P v koordinatah iz stars.py. Vse 990 možnosti za izbrisa povežemo z vsemi 22 možnostmi za δ. Kadar je d=0, zapišemo urejen profil x. Sicer zapišemo velikosti treh nivojev prvega sloja v vrstnem redu o, o+d, o−d, kjer je o projekcija njegovega težišča. Obe vrsti imata različni oznaki. Pri preoznačitvi stolpcev l ↦ αl+β+γi se o premakne skupaj s prvim slojem in d pomnoži z α. Zato je zapis neodvisen od izbire dviga normale. Funkcija bins dobi natanko štiri histograme.
* Vsak histogram določa dovoljene oznake in njihove frekvence. Za prvega po leksikografskem vrstnem redu dodamo še frekvenci vrednosti 1 in 2 kvadratne forme ∑(u·(z−o₁))² za z v drugem sloju s težiščem o₁. Lokalna vrednost je 34 minus velikost nivoja skozi o₁ modulo tri. Diagonalizacija v petih spremenljivkah da vse možnosti s funkcijo forms iz [PRAG102](PRAG102.md).

Overitelj vsakič preveri predznake uteži za L in strogo negativnost kombinacije za vsako matriko. To nasprotuje nenegativni vsoti. [Izpis](rezultati/sam104.txt) ima 262.801 preizkusov. Pri 104 smo izčrpali a≥43. Pri 103 isti postopek izloči vse a=44 in še (45,40,18) ter (45,38,20).

## Koliko smeri ostane pri 104

Kriterij dveh momentov iz [MEJA](MEJA.md) za a≤42, b≤41 zahteva vsaj eno od štirih kritičnih smeri z začetka. Izberemo prvi nastopajoči profil po vrstnem redu iz tabele. Prvotna smer je kritična in ima a≥41. Preostalih 363 smeri se razdeli na 121 trojic po omejitvi normale na izbrani sloj. V vsaki trojici štejemo c izbranih smeri, enkrat za vse štiri kritične profile in drugič za a≥41. Prejšnjih profilov na seznamu ne dovolimo nikjer. Ko je prvi sloj velik 42, ločimo podkapo P in Δ.

[Gosta104](gosta104.py) zgradi iste mreže in osnovne E,L kot [dopolni](dopolni.py). Za vsak sloj velikosti 41 dodamo funkcijo z na njegovih profilih. Njeno vsoto neposredno preverimo kot nenegativno na vsakem izmed 44 histogramov iz tipi41.py. Ko sta taka sloja dva, lahko uporabimo različni funkciji. Tako ni treba vejiti po 44² možnostih.

Za dokaz najmanj k smeri predpostavimo največ k−1. Brez izbrane smeri ostane največ k−2, zato je vsota prispevkov k−2−121c nenegativna. Dodamo jih s pozitivno utežjo. Skupni izraz je na vsaki lokalni matriki strogo negativen. [Natančni maksimumi](rezultati/gosta104.txt) dokazujejo naslednje spodnje meje.

| Prvi prisotni profil | Vrsta prvega sloja | Kritičnih smeri vsaj | Smeri z a≥41 vsaj |
|---|---|---:|---:|
| (42,41,21) | v P | 32 | 35 |
| (42,41,21) | Δ | 39 | 49 |
| (42,40,22) | v P | 44 | 49 |
| (42,40,22) | Δ | 51 | 55 |
| (41,41,22) | katerakoli | 59 | 74 |
| (41,40,23) | katerakoli | 366 | 366 |

Zadnja veja je nemogoča, ker je vseh smeri 364. To izključi (41,40,23) **kot prvo prisotno** možnost. Pojav ob katerem od prejšnjih profilov je še odprt.

## Soseda do 16

To je ločen dodatek. Iz [Senc, PR #263 na d94b299d](https://github.com/Freeky7819/vmes-lab/blob/d94b299d8fd39eced223bb63c498ba4c038c8671/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md) prevzemam njihovo lemo o 17-rezu in posledico, da pri oddaljeni 103-kapi ob a≥43 velja b≤39, v sosedih pa so vsi 4-rezi do 16. Njihovega pregleda v C++ nisem ponovil. V glavni dokaz zgoraj ta vhod ne vstopa.

    python -I -S -B -X utf8 sosed16.py

Za a=45 uporabimo prečni maksimum 41, v vsaki mreži X zahtevamo tudi največ 16 v drugi in tretji vrstici. [Overitelj](sosed16.py) s [cenami](sosed16.json) in istim načelom kot sam104 izloči b=39,38,37,35. [Izpis](rezultati/sosed16.txt) ponovi 38 tudi zaradi neposredne kontrole. Za b=36 ter 29 do 34 sta po numeričnem preizkusu ostali odprti tudi krepitvi s kvadratnima formama obeh sosedov. Pri velikosti, deljivi s tri, sem drugo potenco štel na jedru projekcije vsote, kjer je neodvisna od premika. Preživetje sprostitve ne pomeni, da profil obstaja.
