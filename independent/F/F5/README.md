# F5. Dva velika prereza 101-kape v F₃⁶

**F5a — DOKAZANO.** Dokazujem močnejšo trditev. Če ima 101-kapa X dva nevzporedna prereza velikosti vsaj 41 z vsaj 10 skupnimi točkami, obstaja 112-kapa M, za katero je |X ∩ M| ≥ 100.

**F5b — DOKAZANO.** Oddaljena 101-kapa ima po vseh smereh skupaj največ tri afine hiperravnine z vsaj 41 točkami. To sledi iz F5a tudi v prisotnosti vzporednih parov.

Obstoj ali neobstoj oddaljene 101-kape ostane zunaj obeh sklepov. [Besedilo naloge](naloga.md) določa dovoljene predpostavke.

## 1. Logika dokaza in vhod

Za množico V naj lastnost Pₖ pomeni, da obstajata nevzporedni afini hiperravnini H in J, za kateri velja

**|V ∩ H| ≥ 41, |V ∩ J| ≥ 41, |V ∩ H ∩ J| ≥ k.**

Pₖ se ohrani pri povečanju množice. Uporabim dva računalniško dokazana koraka.

1. Vsaka 101-kapa X z lastnostjo P₁₀ je vsebovana v 103-kapi Y. To je novi izčrpni pregled pri ciljni velikosti 101.
2. Za vsako 103-kapo Y s P₁₀ obstaja 104-kapa Z, za katero je |Y ∩ Z| ≥ 102. Pri P₁₆ uporabim že preverjeni del svojega dokaza F2 o parih hiperravnin. Za P₁₀ brez P₁₆ je v tej mapi nov ločen izračun pri ciljni velikosti 103.

Po F1 iz prejšnjega nadaljevanja vsebuje Z neka 112-kapa M. Ker je X ⊆ Y in |Y ∖ Z| ≤ 1, velja |X ∩ M| ≥ 101−1 = 100. Že 84 skupnih točk zadošča za bližino. To dokazuje F5a s kontrapozicijo, ko sta dokazana oba koraka. Isti sklep bi dal tudi že dokazani močnejši rezultat F2 za vse 103-kape. Tukaj je podan njegov ožji dokaz, ki za 103 točke izhaja samo iz P₁₀ in se izogne potrebi po dodatnem izreku o obstoju velikih prerezov.

Od podanih rezultatov neposredno uporabljam a(4) = 20, a(5) = 45, a(6) = 112, lasten katalog iz F in F1. Uporabljena je različica F1 iz nadaljevanja F4 s podanim [Thackerayjevim izrekom 3.9](https://arxiv.org/abs/2206.09804) za 110 točk kot izhodiščem. P102 ni potreben. Meja 84 za 102-kapo bi po izbrisu ene točke dala le 83. Enoličnosti maksimalnih kap v nobeni dimenziji ni treba privzeti. Zunanjih klasifikacij ne uporabljam.

### 1.1 Kontrola kataloga

| Velikost | Število afinih razredov | Uporaba v pregledu F5 |
|---:|---:|---|
| 40 | 6 326 | samo štetje vrstic v vhodu |
| 41 | **258** | vseh 258 |
| 42 | 30 | vseh 30 |
| 43 | 4 | vsi 4 |
| 44 | 1 | edina vrstica te velikosti v katalogu |
| 45 | 1 | edina vrstica te velikosti v katalogu |

Vhod je [moj katalog](rezultati/katalog.txt). Kot dovoljeno dejstvo uporabim njegovo popolnost iz F. Iz [294 uporabljenih vrstic](lema16/rezultati/katalog.txt) je 258 vrstic velikosti 41 in 36 velikosti vsaj 42. Po izločitvi velikosti 40 so to vsi možni prerezi obravnavanih hiperravnin, ker je a(5) = 45. Število razredov 45-kap je zgolj podatek iz kataloga. Izračun gre skozi vse vrstice, ki izpolnjujejo prag. V razsežnosti 4 se predstavniki skupnih prerezov za novi pregled zgradijo iz samih podatkov.

## 2. Izčrpna priprava parov

Če V izpolnjuje Pₖ, izberem med vsemi ustreznimi pari takega z največjo vsoto velikosti prerezov. Zapišem velikosti kot a ≤ b. V šestih koordinatah (x,s,t) z x ∈ F₃⁴ in s,t ∈ F₃ lahko H in J vzamem za t = 0 in s = 0. Neodvisni afini enačbi namreč lahko dopolnim do afinega koordinatnega sistema. Skupni prerez v celici (0,0) označim z D in njegovo velikost z d. Zunaj D ležijo na prvi osi prerezi Pₛ v celicah (s,0) za s ≠ 0, na drugi pa Qₜ v (0,t) za t ≠ 0. Vseh pet množic obravnavam v istih štirih koordinatah x.

### 2.1 Izbira skupnega prereza

Točko (x₀,…,xₘ₋₁) zapišem kot ∑ᵢ xᵢ3ⁱ. [priprava.cpp](priprava.cpp) pregleda za vsako 5-kapo vseh (3⁵−1)/2 = 121 smeri, za vsako smer pa vse tri ravni. Na ravni izpusti koordinato z neničelnim koeficientom v normali. Izpuščena koordinata je afina funkcija preostalih štirih in številke ravni. Zato gre za eno afino menjavo koordinat na celotnem petrazsežnem prostoru.

Od 294 · 363 = 106 722 označenih izbir jih ima 90 894 velikost d ≥ 10. Pri vsaki od teh program z razlikami od prve točke postopno zgradi linearni razpon in preveri, da ima 81 elementov. Zato v vseh uporabljenih D obstaja afina baza. To je izčrpen preizkus na našem vhodu.

[geom.hpp](geom.hpp) v postopku `isos` izbere afino bazo iz izvorne množice in preizkusi vse dovoljene slike njenih točk. Slike ohranijo afino neodvisnost. Kot nujna pogoja uporabi število parov enake smeri in število parov z isto tretjo točko. Pri vsaki točki uporabi še urejen seznam teh podatkov, zapisan kot zgoščeno vrednost. Afina preslikava ohranja vse te podatke. Morebiten trk zgoščenih vrednosti dopušča dodatne kandidate. Za uspeh se preveri dejanska preslikava vseh točk. Tako se določi predstavnik D in z izčrpnim preverjanjem slik baze tudi vsi njegovi avtomorfizmi. Dve identifikaciji istega prereza z D se razlikujeta za avtomorfizem D.

### 2.2 Neodvisne izbire na oseh in skupno delovanje

Po identifikaciji D imata oba stranska prereza iste osi še nasprotna premika za v in −v ter možnost zamenjave. Za drugo os imamo neodvisno enako izbiro. Vseh teh sprememb se lahko lotimo hkrati s preslikavo x ↦ g(x)+sv+tw za afini avtomorfizem g množice D in z neodvisnima spremembama predznakov s in t. To so tudi vse preostale prostosti pri predpisanih oseh, saj je omejitev na skupno ravnino na obeh oseh ista, dodatna linearna člena pa sta določena s slikama prečnih baznih vektorjev.

Večjo stransko množico dam na prvo stran. Pri enakih velikostih preverim oba vrstna reda. Premaknem jo skozi 0 na vse možne načine in drugo stran premaknem nasprotno. Leksikografsko najmanjši zapis je enak za vse te izbire. Prva stran je neprazna, saj je a ≥ 41 in d ≤ 20. Po vseh avtomorfizmih D in ponovni normalizaciji dobim orbito zapisov.

Orbite za isti D uredim padajoče po velikosti kape. Pri izbranem paru lahko po potrebi zamenjam osi, tako da prva os pripada poznejši ali isti orbiti. S skupnim avtomorfizmom D prevedem prvo os na prvi zapis njene orbite. Za drugo os preizkusim vse zapise prejšnjih in iste orbite. Noben položaj se ne izgubi. Če so dolžine orbit ℓ₁,…,ℓᵣ, je število preizkušenih položajev ∑ᵢ ∑_{j≤i} ℓⱼ. Število vsebuje morebitne ponovitve in ne šteje afinih razredov 101-kap.

| d | Izbire v katalogu | Razredi D | Orbite | Zapisi | Položaji parov |
|---:|---:|---:|---:|---:|---:|
| 10 | 219 | 15 | 113 | 379 | 17 399 |
| 11 | 717 | 295 | 509 | 670 | 1 253 |
| 12 | 5 027 | 161 | 4 188 | 5 482 | 85 806 |
| 13 | 16 955 | 117 | 14 288 | 20 877 | 3 464 982 |
| 14 | 24 346 | 349 | 20 029 | 38 038 | 44 225 327 |
| 15 | 16 094 | 140 | 13 186 | 102 482 | 148 989 803 |
| 16 | 11 518 | 73 | 9 513 | 18 440 | 3 597 562 |
| 17 | 11 646 | 33 | 9 566 | 27 406 | 31 585 590 |
| 18 | 4 355 | 13 | 3 512 | 85 852 | 72 831 112 |
| 19 | 5 | 1 | 4 | 66 | 156 |
| 20 | 12 | 1 | 6 | 888 | 3 750 |
| **Skupaj** | **90 894** | **1 198** | **74 914** | **300 580** | **304 802 740** |

Surova [tabela položajev](rezultati/jedra10.txt) in [izpis njene priprave](rezultati/priprava.log) vsebujeta vse skupne prereze. Oznaka `D` uvaja predstavnika, `A` pa dolžino posamezne orbite. Vsak naslednji zapis vsebuje velikost prve stranske množice, njene točke in točke druge stranske množice.

### 2.3 Neodvisno dvojno štetje

[nadzor.cpp](nadzor.cpp) uporablja lastne tabele za F₃ in lasten način štetja avtomorfizmov. Sliko afine baze gradi po eni točki. Na vsakem že določenem podprostoru ohrani pripadnost kapi in število parov z dano tretjo točko. Vsak avtomorfizem mora prestati oba preizkusa. Na koncu je določena bijekcija vsega prostora, ki ohranja kapo. Razpenjanje 5-kap zagotavlja že a(4) = 20.

Za vsako kombinacijo velikosti h ∈ {41,…,45} in d ∈ {10,…,20} štejem označene pare (h-kapa, hiperravnina z d točkami te kape) v F₃⁵. Pišem Aₘ = 3ᵐ ∏_{i=0}^{m−1}(3ᵐ−3ⁱ). To je število afinosti, ker izberemo izhodišče in po vrsti vektorje izven razpona dotedanjih. Množica C ima Aₘ/|Aut(C)| različnih slik, saj imata dve afinosti isto sliko C natanko tedaj, ko se razlikujeta za avtomorfizem C.

* Prva vsota teče po razredih h-kap C. Za vsak C preštejem ustrezne hiperravnine in število pomnožim z A₅/|Aut(C)|.
* V drugi vsoti izberem eno od 363 hiperravnin in sliko D v njej. Pri vsaki normalizirani vrstici preverim, da je nastala množica kapa, da je zapis normaliziran in da se pri istem D ni ponovil. Različni nasprotni premiki dajejo 81 različnih slik. Neprazna stranska kapa ne more biti invariantna za neničeln premik, saj bi takoj vsebovala premico. Zamenjava stranic da še 81 slik, razen če sta enako veliki in se zamenjani zapis normalizira na isti zapis. Vsaka vrstica tako prispeva 363 · A₄/|Aut(D)| krat 81 ali 162.

Vseh 55 primerjav se ujema do enote. Pri (41,10) sta obe števili na primer 11 286 619 133 137 920. [Surovi redi grup in števci](rezultati/nadzor.log) se preverijo v [kontrola.py](kontrola.py), ki s celoštevilsko aritmetiko sestavi [obe vsoti](rezultati/kontrola.log). Ta program posebej prebere dolžine orbit, preveri njihovo deljivost v redu grupe in primerja števila parov s posameznimi vrsticami vseh glavnih izpisov.

## 3. Zakaj izčrpno iskanje pokrije vse ciljne kape

### 3.1 Štiri preostale celice

Za izbrani par in ciljno velikost n moramo v štirih celicah (s,t) z obema indeksoma neničelnima izbrati skupaj R = n−a−b+d točk. Iz celice (s,t) izbrišem −P_{−s}−Q_{−t}. Vsaka izbrisana točka bi z dvema točkama na oseh tvorila premico. Pari na isti osi imajo tretjo točko na tej osi. S tem obravnavamo vse prepovedi, ki izvirajo iz dveh že fiksiranih točk.

Pri uporabi Pₖ je bila vsota a+b izbrana največja med pari s skupnim prerezom velikosti vsaj k. Za ciljno kapo zato veljajo naslednje omejitve.

1. Zgornja meja v vsaki celici je 20.
2. Dve nasprotni celici skupaj z D sestavljata prerez v še eni hiperravnini skozi skupno štirirazsežno ravnino. Če bi imel ta prerez več kot a točk, bi skupaj s prerezom velikosti b dal boljši par. Vsaka nasprotna dvojica zato vsebuje največ a−d točk.
3. Vrstica s skozi Pₛ ima z osjo t = 0 skupnih x = |Pₛ| točk. Če je x ≥ k, imata njeni preostali celici skupaj največ b−x točk, sicer bi dobili boljši par z osjo velikosti a. Pri x < k uporabimo 45−x. Za stolpec skozi Qₜ velikosti y analogno dobimo a−y pri y ≥ k in 45−y sicer.

Vsaka razdelitev celic v dva para mora ob upoštevanju meja in števila razpoložljivih točk dopustiti skupaj vsaj R. Za dano celico naj bodo u,v,w meje za tri pare, ki je ne vsebujejo. Druge tri celice so v njih štete dvakrat, zato je v izbrani celici nujno vsaj max(0,⌈(2R−u−v−w)/2⌉) točk.

Pri n = 101 je k = 10 v **vseh** zagonih. Razdelitev po d ločuje le delo. Če na primer teče zagon za d = 18, se par še vedno primerja z vsemi pari za P₁₀. Pri n = 103 se k razlikuje po dveh primerih iz razdelka 5.

### 3.2 Po čem razvejimo

Točki v različnih preostalih celicah sta nezdružljivi, če je njuna tretja točka že v fiksnem delu. Tretja točka leži v isti vrstici na Pₛ, v istem stolpcu na Qₜ ali pri nasprotnih celicah na D. Res se različni neničelni koordinati v F₃ seštejeta v nič. Posledično lahko tri točke preostalih celic tvorijo premico brez točke na oseh samo znotraj ene celice.

Med še nerazporejenimi točkami program izdela disjunktne skupine paroma nezdružljivih točk, iz katerih lahko vzamemo največ po eno. Med ostalimi točkami iste celice vsaka od najdenih disjunktnih premic zahteva en izpust. Tako dobimo zgornje meje za velikost rešitve. Veljajo pri vsaki požrešni izbiri disjunktnih skupin ali premic. Če je zgornja meja prenizka, se veja konča.

Sicer izberemo krajišče nezdružljivega para in raziščemo obe možnosti, vključitev in izpust. Pri vključitvi izbrišemo vse nezdružljive sosede in mesta, ki bi tvorila premico z dodano točko in kako že sprejeto točko iste celice. Ko ni več nezdružljivih parov, podobno razvejimo ob možni notranji premici. Na njej sta vsaj dve še nerazporejeni točki, saj bi ob sprejemu druge točke že izločili tretjo. Postopek se konča, ker je pri vsaki razvejitvi manj nerazporejenih točk. Vsaka dopustna rešitev se ohrani v vsaj eni veji.

Če ni več ovir, vzamemo vse preostale točke skupaj s sprejetimi in z osema. To je kapa W, saj smo izključili vse vrste premic. Vsaka ciljna kapa te veje je vsebovana v W. Množica W sme preseči meje za izbrani par ciljne kape. Dovolj je, da je kapa in zajame celotno vejo. Tak konec veje v nadaljevanju imenujem list.

### 3.3 Dve izvedbi istega pregleda

[f5.cpp](f5.cpp) in [iskanje.hpp](iskanje.hpp) pred razvejitvijo dodatno uporabita disjunktne premice v celici in disjunktne nezdružljive pare med nasprotnima celicama. [hitro.cpp](hitro.cpp) in [hitro.hpp](hitro.hpp) izpustita ta predhodna preizkusa in si za isti D vnaprej pripravita tabele prepovedanih mest za vse zapise. Rekurzivna razvejitev in pogoj za list sta enaka. Oba programa uporabljata [bit.hpp](bit.hpp) in [prica.hpp](prica.hpp).

V vsaki skupini nalog prva stran para teče po predstavnikih orbit, druga po celotnem potrebnem začetnem delu tabele. Program zmore račun po ostankih. Vsi končni zagoni imajo modul 1 in ostanek 0. Števila so 64-bitna, kar je pomembno za število vozlišč pri d = 18. Vrstica `STATS` po vrsti navaja vse pare, pare po osnovni diagonalni meji, po omejitvah velikosti, po obeh predhodnih preizkusih, po začetni oceni s skupinami, nato število listov in vozlišč. Stolpca za izpuščena predhodna preizkusa imata v hitrejši izvedbi vrednost 0.

## 4. Novi izčrpni pregled za 101 točko

Pri |W| ≥ 103 vzamem poljubno 103-podkapo, ki vsebuje X. Pri |W| = 101 ali 102 koda na novo sestavi seznam točk in za vsak neurejeni par v W izračuna njegovo tretjo točko. Za vsako mesto z shrani število takih parov. Točka zunaj W s številom 0 je dopustna razširitev. Po dodatku ažurira števce za vse pare z dodano točko. Ob doseženih 103 točkah je dobljena Y iskana nadkapa.

**Na vseh 11 986 777 listih velikosti 101 in vseh 12 496 669 listih velikosti 102 je ta neposredna razširitev uspela.** Prvi števec za `removed` v izpisu pomeni nič odstranjenih prvotnih točk. Kontrolni program zahteva, da je enak številu vseh listov te velikosti in da je vseh nadaljnjih 16 števcev nič. Zato rezervno iskanje z brisanjem v `prica.hpp` pri dokazu ni potrebno. Pri večjih listih lastnost kape sledi iz poteka razvejitve iz razdelka 3.2. Zanje pregled pri n = 101 ne ponavlja ločenega testa vseh parov.

| d in surovi izpis | Položaji | Listi 101 | Listi 102 | Listi ≥ 103 | Nerešeni | Čas v s |
|---|---:|---:|---:|---:|---:|---:|
| [10–13](rezultati/d10_13.log) | 3 569 440 | 0 | 0 | 0 | 0 | 6,082140 |
| [14](rezultati/d14.log) | 44 225 327 | 898 | 133 | 588 | 0 | 5,202900 |
| [15](rezultati/d15.log) | 148 989 803 | 86 543 | 12 306 | 100 801 | 0 | 27,770100 |
| [16](rezultati/d16.log) | 3 597 562 | 1 329 270 | 128 819 | 3 595 188 | 0 | 22,755000 |
| [17](rezultati/d17.log) | 31 585 590 | 4 712 481 | 1 147 628 | 32 892 578 | 0 | 144,127000 |
| [18](rezultati/d18.log) | 72 831 112 | 5 857 585 | 11 207 783 | 70 676 342 | 0 | 329,725000 |
| [19–20](rezultati/d19_20.log) | 3 906 | 0 | 0 | 0 | 0 | 0,766512 |
| **Skupaj** | **304 802 740** | **11 986 777** | **12 496 669** | **107 265 497** | **0** | **536,428652** |

Pregled zajema 6 523 931 170 vozlišč in 131 748 943 listov. Gre za štetje vej v iskanju. Nič listov pri določenem d pomeni, da pod uporabljenimi nujnimi pogoji pri izbranem maksimalnem paru ni ostala rešitev. Iz tega ne sklepam ničesar o drugih, nemaksimalnih parih iste kape.


## 5. Od 103 točk s P₁₀ do 104 točk

Korak je odvisen od lastnosti Y, zato par izberem ponovno na Y. Velikosti prerezov so se po dodajanju točk lahko spremenile.

* **Če Y izpolnjuje P₁₆**, izberem maksimalen par za k = 16. Tu uporabim omejeni del lastnega izčrpnega pregleda pri F2 iz nadaljevanja F4. [Tedanja koda](lema16/veriga.cpp) in [tedanji surovi izpis](lema16/rezultati/v_103_103_41_16.log) obravnavata vse take pare pri n = 103. Pri tej uporabi je obstoj para predpostavka primera. Prejšnjih momentnih ocen, ki so zagotavljale P₁₆ za splošne 103-kape, ne potrebujem.
* **Če ima Y lastnost P₁₀ in nima P₁₆**, izberem maksimalen par za k = 10. Njegov d je od 10 do 15. [most.cpp](most.cpp) je na novo izračunal ta del pri n = 103. [Izpis](rezultati/most.log) zajema vseh 1 077 predstavnikov D v tem razponu. Delitev na primera dovoljuje višji prag 16 v prvem, saj se tam maksimum vzame le med pari s skupnim prerezom velikosti vsaj 16.

Oba programa v tem koraku preverita, da je vsaka končna množica W kapa, tudi z neposrednim pregledom vseh njenih parov. Če ima W vsaj 104 točke, izberemo 104-podkapo, ki vsebuje Y. Pri |W| = 103 velja W = Y. Najprej poiščemo neposredno razširitev. Če te ni, za vsako zunanje mesto z preštejemo pare v Y s tretjo točko z. Kadar je tak par en sam, postane z dopustno po izbrisu enega njegovega krajišča x. Poiščemo dve različni taki mesti y,z pri istem x in preverimo še −y−z ∉ Y ∖ {x}. Potem je Z = (Y ∖ {x}) ∪ {y,z} 104-kapa, saj smo izključili premice z eno in z obema novima točkama. Za vsak x program hrani eno prejšnje mesto. Že to je pri vseh potrebnih primerih zadoščalo za najdbo priče.

| Primer za Y | Položaji | Listi ≥ 104 | Dodana točka pri 103 | Zamenjava 1 za 2 pri 103 | Nerešeni | Čas |
|---|---:|---:|---:|---:|---:|---:|
| P₁₀ brez P₁₆, nov izračun | 196 784 570 | 58 994 | 0 | 445 | 0 | 44,8238 s |
| P₁₆, prejšnji dokaz F2 | 108 042 545 | 32 013 864 | 5 859 688 | 16 556 | 0 | 328,467 s |

To dokazuje |Y ∩ Z| ≥ 102 v obeh primerih. Po razdelku 1 je s tem **F5a DOKAZANO**. Dokaz ne uporablja splošne trditve, da bi se vsaka 103-kapa dala neposredno povečati.

### 5.1 Sledljivost ponovno uporabljenega dela F2

[izloci.py](izloci.py) je iz prejšnje tabele v sosednji mapi F4 izločil le vrstice, ki jih je uporabil izračun z zahtevo, da sta obe velikosti vsaj 41. Pri predstavniku D so orbite urejene po padajoči velikosti. V [prejšnjem programu](lema16/veriga.cpp) se zato odstrani celoten zaključek z velikostjo 40, druga os pa vedno ostane znotraj obdržanega začetnega dela. Predstavniki brez obdržanih vrstic se preskočijo. [Izpis izločanja](rezultati/izloci.log) navaja kontrolni vsoti izvorne in zmanjšane tabele.

V tem nadaljevanju je bila ta [zmanjšana tabela](lema16/rezultati/jedra16.txt) še enkrat izdelana s [prejšnjim generatorjem](lema16/jedra.cpp) neposredno iz 294 kap velikosti vsaj 41. Po poenotenju koncev vrstic je bila enaka izločenemu delu, kot potrjuje [surovi izpis](rezultati/lema_vhod.log). [Stare štirirazsežne oznake](lema16/rezultati/stiri.txt) za D so le koordinatni predstavniki za ponovitev številčenja. Za vsak dejanski prerez je zahtevano preverjeno afino ujemanje. Pri tem ni treba privzeti popolnosti seznama štirirazsežnih kap ali enoličnosti katerega od njegovih razredov. Prevajalnik pri starem generatorju opozori na primerjavo celoštevilskega indeksa z logično vrednostjo. Ta vrednost postane 0 ali 1, torej zanka preizkusi prvi vrstni red in pri izenačenih velikostih še drugega.

Pri d od 16 do 20 dobimo za novi pregled 101 točke 108 018 170 položajev, v starem pregledu 103 točk pa 108 042 545. Različni koordinatni predstavniki za D lahko spremenijo leksikografski vrstni red enako velikih orbit. Vsota začetnih dolžin iz razdelka 2.2 je odvisna od tega vrstnega reda. [Kontrola](rezultati/kontrola.log) ločeno prešteje pare iz vsake od obeh tabel ter jih primerja z njenim dnevnikom, po posameznem D. Starega 328,467-sekundnega iskanja nisem štel kot nov račun. V tem nadaljevanju sem ponovno izdelal njegov vhod in preveril obseg ter izid starega izpisa. Priloženi ukaz za popolno ponovitev sproži tudi to iskanje.

## 6. F5b — DOKAZANO s štetjem

Naj bi obstajale štiri različne afine hiperravnine H₁,…,H₄ z vsaj 41 točkami iste oddaljene 101-kape X. Naj bo Aᵢ = Hᵢ ∩ X. Vsaka točka, ki leži v r izmed Aᵢ, prispeva r − r(r−1)/2 k vsoti velikosti posameznih množic z odštetimi parnimi preseki. Za r = 0,1,2,3,4 so ti prispevki 0,1,1,0,−2. Zato je ta izraz spodnja meja velikosti unije, tudi če so trojni ali četverni preseki neprazni.

Če je med šestimi pari p vzporednih, imajo ti pari prazen presek, ker so hiperravnine različne. Za ostalih 6−p parov je po F5a velikost preseka največ 9. Dobimo

**101 ≥ |A₁ ∪ A₂ ∪ A₃ ∪ A₄| ≥ 4 · 41 − (6−p) · 9 = 110 + 9p > 101.**

Protislovje velja za vsako dejansko vrednost p, vključno s p = 0, enim vzporednim parom in dvema vzporednima paroma. Tri hiperravnine iste smeri z vsaj 41 točkami bi že same potrebovale vsaj 123 točk. Tako so hkrati obravnavane vse smeri.

## 7. Ponovitev in surovi izpisi

Iz mape F5 sta na voljo dva ukaza. Izvedeni krajši ukaz uporablja standardno knjižnico Pythona in preveri shranjene tabele, obe štetji, obseg vseh pregledov ter rezultate na listih po dnevnikih.

```powershell
python ponovi.py --pregled
```

[Polni postopek](ponovi.py) v novi podmapi `zagon` prevede programe, izdela tabelo iz kataloga in izvede vsa iskanja, tudi že dokazani del F2. Za ta ukaz potrebujemo čisto kopijo brez podmape `zagon`. Uporabil sem 64-bitni Python 3.12 in Visual Studio 2022 Build Tools s C++17 in OpenMP. V [prevedi.cmd](prevedi.cmd) je navedena pot do prevajalnika. Ohraniti je treba preverjanja `assert`. Skripta vsebuje tudi možnost g++ za Linux, ki je tukaj nisem preizkusil.

```powershell
python ponovi.py
```

Polne nove izračune sem izvedel po korakih in nato preveril z ukazom `--pregled`. Za orientacijo so to argumenti posameznih programov po prevajanju. Pri ročnem zagonu naj bo trenutna mapa ločena kopija F5, ker programi zapisujejo v `rezultati`. Skripta sama poskrbi za preusmeritev izpisov.

```powershell
.\build\priprava.exe
.\build\nadzor.exe
$env:OMP_NUM_THREADS = '12'
.\build\f5.exe 10 13 1 0 d10_13
.\build\hitro.exe 14 14 1 0 d14
.\build\hitro.exe 15 15 1 0 d15
.\build\f5.exe 16 16 1 0 d16
.\build\hitro.exe 17 17 1 0 d17
.\build\hitro.exe 18 18 1 0 d18
.\build\f5.exe 19 20 1 0 d19_20
$env:OMP_NUM_THREADS = '6'
.\build\most.exe
$env:OMP_NUM_THREADS = '12'
python lema16/ponovi.py
```

Za ponovitev zgolj priprave vhoda prejšnje leme zadošča `python lema16/ponovi.py --vhod`. Opravljen je bil tudi ta krajši preizkus. [Skripta](lema16/ponovi.py) za to ponovitev potrebuje samo priložene datoteke. Zgodovinsko izločanje s `izloci.py` potrebuje veliko sosednjo tabelo iz F4 in za neodvisno ponovitev dokaza ni potrebno.

V [rezultati](rezultati/) so shranjeni izpisi, datoteke standardnega toka za napake in vse prazne datoteke `odprti_*.txt`. Pri pomožnem [poskusu](rezultati/pilot.log) je bil pregledan samo ostanek 0 modulo 1024. [Poskusna koda](poskus/) uporablja ista `iskanje.hpp`, `bit.hpp` in `geom.hpp` iz glavne mape. Poskusa, [vmesne kontrole](rezultati/delno.log) in delnih časov nisem prišteval končnemu rezultatu. Končna [kontrola vseh podatkov](rezultati/kontrola.log) se konča z `VERIFIED`. [Seznam s SHA-256](SEZNAM.txt) zajema priložene datoteke razen arhiva in seznama samega. [paket.py](paket.py) ustvari in preveri arhiv.

### 7.1 Časi

Časi so izmerjeni stenski časi posameznih programov. Nekateri zagoni so se prekrivali. Priprava glavne tabele je trajala 9,45035 s, dodatno dvojno štetje 12,2811 s, ponovna izdelava vhoda prejšnje leme 6,44547 s in končna kontrola 0,4194 s. Ločeno od teh skupnih korakov je vsota časov sedmih glavnih iskanj 536,428652 s in novega dodatnega iskanja pri 103 točkah 44,8238 s. Nobena instanca ni ostala odprta.

## 8. Končna tabela

| Trditev | Izid | Kako preverjeno | Čas novih iskanj |
|---|---|---|---:|
| F5a | **DOKAZANO** | 304 802 740 položajev pri 101 točki, dodatnih 196 784 570 pri 103 točkah, že preverjeni del F2 in F1. Dobljena meja za skupne točke je 100. | 581,252452 s |
| F5b | **DOKAZANO** | F5a in spodnja meja 110 + 9p za unijo, kjer p šteje vzporedne pare | brez novega računa |

## 9. Izpis git status

Ukaz je izveden iz korena repozitorija z omejitvijo na zahtevano mapo. [Surovi izpis](git-status.txt) prikazuje novo mapo, ki še ni v indeksu. Sprememb nisem potrdil ali objavil.

```text
git status --short -- ros/testi/X-20261220-neodvisno-f123/F5/
?? ros/testi/X-20261220-neodvisno-f123/F5/
```
