# Dva sloja v oddaljeni 102-kapi

Raziskovalni dodatek k [prvotnemu poskusu](REZULTATI.md), po predregistraciji. Oddaljena kapa ima z vsako 112-kapo največ 83 skupnih točk.

> V oddaljeni 102-kapi v F₃⁶ je v vsakem padajočem profilu (a,b,c) drugi sloj velik največ 41. Če je a ≥ 42, velja celo b ≤ 40.

Uporabljam klasifikacijske vhode iz REZULTATI in postopke za preverjanje. Ne uporabljam zaključka P103. Prva različica na 71cb9b26 je prevzela [DVOJICA, lemo B iz #268](https://github.com/Freeky7819/vmes-lab/blob/4c0afba0e0016925b932c33161ea453b9590fd92/ros/testi/X-20261219-kape-kompas/astra/DVOJICA.md). V tej različici so tudi te veje obdelane neposredno. Pri 41 in 42 poleg geometrijskih modelov uporabim tudi tabele histogramov iz [#264](../X-20261219-kape-pogledi/DOKAZ.md), vključno s tam navedenimi vhodi.

## 1. Nevzporedna sloja

V oddaljeni 102-kapi se poljubni nevzporedni plasti velikosti vsaj 42 in vsaj 41 sekata v največ 14 točkah. Uporabimo razdelke 2 do 4 iz REZULTATI. [stik102.py](stik102.py) na novo zgradi 261 razredov celic z vsaj 15 točkami. Za velikosti 45, 44 in 43 dobesedno preveri, da uporabljene afine preslikave ohranjajo P, in izračuna predstavnike izbrisov. Za 42 uporabi oba izvora in za 41 ponovno zgradi vseh 278 modelov. Včasih osi zamenja glede na ceno preiskave. Pri skupni celici vedno razgrne vse slike druge strani pod stabilizatorjem prve celice. Pri oznaki 102 [program](presek.cpp) v vsaki celici dopušča do 20 točk in na vsaki premici mreže do 45. Pri iskanju priče M za bližino je potrebnih 102−83 = 19 točk zunaj M za morebitno oddaljeno rešitev.

| Večji sloj | Pari leg | Po prvih mejah | Vozlišča | S pričo M | Odprto |
|---:|---:|---:|---:|---:|---:|
| 42 | 65.006.190 | 65.005.202 | 1.522.674.302 | 13.781.228 | 0 |
| 43 | 6.936.282 | 6.935.967 | 141.175.340 | 1.466.498 | 0 |
| 44 | 480.958 | 480.948 | 8.147.260 | 102.293 | 0 |
| 45 | 16.104 | 16.103 | 217.233 | 3.444 | 0 |

Ponovitev vseh 481 blokov se ujema. V [arhivu](rezultati/stik102.txt) so najprej indeks, oznaka osi, velikost preseka, začetek bloka in obe dolžini seznamov. Sledi zadnjih pet stolpcev.

## 2. Vzporedna sloja

Izčrpamo vse pare a ≥ 42, b ≥ 41, a ≥ b do vključno 45. Prvi sloj velikosti 42 je lahko podmnožica P ali izjemna Δ. Tako dobimo [šestnajst primerov](rezultati/cena102.txt).

[cena102.py](cena102.py) obnovi mreže s pomočjo layouts iz dopolni.py. V vsaki od 121 smeri v sloju smemo urediti prvo vrstico, drugo do cikličnega premika, tretjo na vse načine. Za vsako od treh družin prečnih smeri preveri možne trojice velikosti celic za 41 in 42 ter prvi razdelek z mejo 15 ali šibkejšo 16. Uporabi vektorja E,L iz coefficients po [DOPOLNITEV](../X-20261219-kape-kompas/astra/DOPOLNITEV.md). Seštevek koordinat E je nič, L je po koordinatah nenegativen.

Če sta vsaj dve velikosti neničelni po modulu 3, njuni težišči določata tri izhodišča, po eno v vsaki vrstici. Uporabimo tudi tri premike za k-kratnik odklona vsote tretje vrstice od njenega izhodišča, k ∈ F₃, po [DVE](../X-20261219-kape-kompas/astra/DVE.md). V fixed uporabimo H, r5, r6−r5 in min(nⱼ,nₖ)(81−H)−(r6−r5) v notaciji prag43.py. Njihova povprečja so 81-kratniki indikatorja zasedenosti te točke, števila notranjih sekant, števila prečnih sekant in neporabljene kapacitete za slednje. Iz disjunktnosti parov sledi še nenegativnost povprečja ⌊nᵢ/2⌋(81−H)−r5. V tej stopnji nikjer ne potrebujemo posebne meje pet za število sekant.

Vsaki vrstici velikosti 41 ali 42 priredimo še funkcijo f na urejenih trojicah velikosti njenih celic. V [potrdilu](rezultati/cena102.json) so najprej uteži za E, nato za L in na koncu vrednosti funkcij po vrstnem redu iz groups. Overitelj preveri nenegativno vsoto f na vsakem dovoljenem histogramu njene vrstice in nenegativne uteži za L. Na vsaki preostali mreži je celotna cena strogo negativna, zato se po vseh 121 mrežah ne morejo sešteti v zahtevane vsote.

## Ponovitev

Iz te mape s prevodom iz REZULTATI, tokrat z različico programa, ki pozna tudi velikost 102.

    python -I -S -B -X utf8 stik102.py presek.exe 3
    python -I -S -B -X utf8 cena102.py

## 3. Štirirazsežni rez velikosti 17 ob 43 ali več

Za a = 45−d, d ∈ {0,1,2}, sta v oddaljeni 102-kapi oba sosednja sloja velika največ 40 po razdelku 2. Če eden od njiju, B, vsebuje 17 točk Y v kaki 4-ravnini, za drugega C velja

    |C| ≥ 17+d,   |B|+|C| = 57+d.

Tudi pri teh pragovih dobimo bližino. Uporabimo dokaz razdelka 2 iz [prejšnjega poskusa](../X-20261219-kape-sence/znotraj/REZULTATI.md) z istimi klasifikacijskimi vhodi za 17, P in njegove simetrije. [pregled102.py](pregled102.py) uvozi generator leg in preveri število primerov z vsaj 20 luknjami pri d = 0,1. [rez17.cpp](rez17.cpp) vsebuje naslednje spremembe glede na pogled.cpp.

* Pri d=0,1,2 je treba v komplementu H vsote A+Y po izbrisih imeti vsaj 17,18,19 točk. Če je vsot s tremi ali več predstavitvami več kot 224, tudi po dveh izbrisih ne dobimo 19 lukenj. Pri enem izbrisu zadošča več kot 225 vsot z vsaj dvema predstavitvama. Filtri s številom enojnih predstavitev in največjo večkratnostjo razlike se premaknejo za ena.
* V vozlišču je r = |H|−17−d. Potrebujemo vsaj max(17,40−r) točk v L. Pri izbiri točke v s stroškom k = |H ∩ (A+v)| zahtevamo vsaj 40−r+k. Tako kot prej po vsaki izbiri odstranimo A+v iz H. Za zadnje tri ocene s pomočjo disjunktnih premic uporabimo zgornji meji za velikost kape v L in H ter nova pragova za |C| in za skupno velikost.
* Na listih preverimo vse t ∈ F₃⁵ do prvega uspeha. Zadošča |L ∖ (t−P)| + |H ∖ (t+S)| ≤ 18. Tedaj so zunaj 112-kape s sloji P, t−P, −t+S kvečjemu 18 točk. V prvem zagonu sem t omejil na P+y₀ kot pri 103. Pri tipih 124 in 125 je tako ostalo po 64 listov. Oba tipa sem za arhiv ponovil z vsemi t. Pri vseh drugih tipih je prvi izbor že zadoščal, izbira priče na listu ne spreminja drevesa.

| d | Dosežen prag | Obiskana vozlišča | Listi s pričo | Odprto |
|---:|---:|---:|---:|---:|
| 0 | 15.590 | 1.286.684 | 8.913 | 0 |
| 1 | 3.947.277 | 39.817.754 | 68.212 | 0 |
| 2 | 444.961.549 | 1.289.535.853 | 506.107 | 0 |

[Arhiv](rezultati/rez17.txt) ima isti format kot pri 103. Celotna ponovitev z vsemi izhodišči je potrdila vseh 143 vrstic. Torej sta ob a ≥ 43 v obeh sosedih velikosti **vseh 4-rezov največ 16**. Po lemi za 40-kapo iz istega vira je zato tudi **b ≤ 39**.

    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17.cpp
    python -I -S -B -X utf8 pregled102.py rez17.exe 3

Za GCC uporabimo še -pthread. Možnost --log-only zgolj preveri arhiv in ne ponovi iskanja.

## 4. Opazovanje iz obeh izbrisov

**Sklep. Vsaka hiperravnina oddaljene 102-kape vsebuje največ 42 točk.** Tu sledi zadnji korak. Uporablja razdelke 1 do 3, postopke iz [DVE](../X-20261219-kape-kompas/astra/DVE.md) in zgornje klasifikacijske vhode. Dokaz za 102 ne potrebuje 103.

Naj bo a globalni maksimum, vsaj 43, in t=(a,b,c) pripadajoči profil. [veliki102.py](veliki102.py) izčrpa b od ⌈(102−a)/2⌉ do 39. V matrices iz prag43.py prečne profile omejimo z največ a in z razdelkom 2. Ta funkcija zavrže tudi mreže, kjer je v prečni družini z vsaj 43 v enem sloju v drugem, manjšem od 43, celica z vsaj 18 točkami. To velja po razdelku 3, uporabljenem v prečni smeri. V obeh sosedih osnovnega sloja so vse celice do 16. Skupni presek s prečnim slojem velikosti vsaj 41 je po razdelku 1 največ 14.

Za vsako mrežo začnemo z E,L iz sam104.row po DVE.

**Popravek za 44.** Prvotna različica je iz sam104.row v načinu rich prevzela napačen podatek o petih sekantah. Če izbrišemo točko p iz P, potem je težišče preostalih 44 prav p, saj je vsota P nič in 44 ≡ −1. Skozi p ne gre nobena sekanta preostalih 44, ker je P kapa. Zato pri 44 zdaj kličemo row z rich=False in dodamo samo intervale L iz fixed. Števila sekant skozi izbrisano točko sploh ne predpišemo. Vseh enajst potrdil za 44 smo zamenjali. Za 43 ostajajo štiri sekante skozi sredino izbrisanega para. Ta sredina je zunaj P, od prvotnih petih sekant smo izgubili natanko izbrisani par.

Pri 45, pri 43 z b ≥ 35 in pri 44 z b zunaj {29,32} zadoščajo navedene vrstice cen. Pri 44 z b=29 ali 32 so vse tri velikosti enake 2 po modulu 3. Uporabimo spodnji razcep na ničelni in neničelni δ. Pri neničelnem zadošča dodatna enačba za število neničelnih odčitkov. Pri ničelnem uporabimo še 26 neenačb. Za vsak sloj i pri centriranih izhodiščih je Qᵢ(u)=nᵢ−hᵢ po modulu tri kvadratna forma. Za vsak neničelni vektor v s tremi koordinatami je tudi vsota vᵢQᵢ kvadratna forma. Če njeno vrednost r vzamemo kot celo število 0,1,2, je po 121 normalah vsota r največ 162. To overitelj preveri za vse diagonalne oblike s forms(5). Dodamo 162−121r v L. Pri obeh primerih so uteži za L nenegativne in vse cene strogo negativne.

Za preostale profile sta vsaj dve velikosti neničelni po modulu 3. Prestavimo izhodišča vseh treh vrstic na premico skozi prvi dve določeni težišči. Naj bo δ vsota točk preostale vrstice v njenih novih koordinatah. Če je δ = 0, obdržimo le mreže z d = u·δ = 0. Sicer mora biti projekcija d različna od nič v natanko 81 od 121 smeri, kar dodamo k E. Pri b=33 to že zadošča, pri b=32 ali 30 ostane δ ≠ 0, pri b=34 ali 31 le δ = 0.

### Kje sta izbrisani točki

V prvem sloju imamo P brez dveh točk. Vsota P je nič, kar overitelj preveri po vseh smereh. Ker je 43 ≡ 1, je težišče prvega sloja sredina izbrisanega para. Po centriranju manjkata prav točki ±p za neki p ≠ 0. Za vsako smer u sta velikosti nivojev P zunaj središčnega skupaj deljivi s tri, ker je vsaka velikost deljiva s tri. Če je h število preostalih točk s projekcijo 0, dobimo

    43−h ≡ −2(u·p)² ≡ (u·p)²  (mod 3).

Ne poznamo predznaka, poznamo pa neurejeni par ±u·p. V vsaki vrstici i in za vsak r ∈ F₃ zato spremljamo **oba konca iste premice** skozi rδ v smeri p. Kadar je δ nič, zadošča r=0.

Za katero koli fiksno točko v vrstici velikosti n naj bo g njena projekcija, h število točk te vrstice na tem nivoju. Uporabimo

    H = 121h − 40n,
    R = 363 binom(h,2) − 39 binom(n,2) − (n−1)H,
    T = 121 ∑ⱼ yⱼ z₋g₋ⱼ − 40 |Y||Z|,

kjer sta Y,Z drugi dve vrstici. Povprečja so 81-kratniki zasedenosti, števila notranjih in prečnih sekant. Posamezna različna točka ima enako projekcijo kot opazovalec v 40 smereh. Par s projekcijama na nivoju opazovalca se šteje v 13 smereh, na premici skozi njega v 40. Pare z opazovalcem kot krajiščem odšteje člen (n−1)H. Pri T štejemo ujemanje vsote projekcij z −g v 40 ali 121 smereh.

Uporabimo iste meje kot pri fixed. V prvem sloju je največ pet notranjih sekant, ker to velja že za P. Posebej dodamo W = 81·19n + 36H − 81·121h [min(x) ≤ 9], kjer je x prva vrstica mreže. Po geometry iz prag43.py je povprečje W enako 81·9-kratniku števila točk opazovane vrstice, ki se od opazovalca razlikujejo za element S. Uporabimo interval od 0 do 81·198. Vse meje seštejemo za oba konca premice. Vsota vseh treh povprečnih H na premici je največ 162, ker kapa ne vsebuje cele premice. V prvem sloju pri r=0 sta oba konca izbrisani točki P, zato je za oba H in R v povprečju nič. Dodamo še dva pojava trojice (18,18,7), preverjena z mbank na predstavnikih vseh izbrisov. Tako odpadata b=32 in 30.

### Druga smer iz skupne kvadratne forme

Pri preostalih dveh profilih uporabimo na istem petrazsežnem dualnem prostoru formo

    Q(u) = ∑ᵢ ∑_{v v sloju i} (u·v)² = ∑ᵢ (nᵢ − hᵢ) mod 3,

kjer hᵢ šteje nivo skozi izhodišče vrstice i. Diagonalizacija po [PRAG102](../X-20261219-kape-kompas/astra/PRAG102.md) da 11 možnosti za frekvenci vrednosti 1 in 2. Pri desetih cene že nasprotujejo tema frekvencama. Ostane (0,81). Zato ima diagonalna oblika natanko eno dvojko. Enica sama bi dala vrednost 1, prav tako dve dvojki skupaj. Sledi Q(u) = −(u·m)² za neki m ≠ 0.

Funkcija mbank na štirih predstavnikih P brez dveh točk in za vseh 242 možnih m izračuna **13 skupnih histogramov** urejene trojice prvega sloja in oznake [u·m ≠ 0]. Afina preslikava obeh izbrisov prenese m s svojim linearnim delom, zato zadoščajo predstavniki. Posamično zahtevamo točne frekvence vsakega histograma in uporabimo še par opazovalcev ±m skozi izhodišče vseh vrstic. Ne predpostavljamo, da sta m in p neodvisna. Tako odpadata še b=34 in 31.

[Potrdila](rezultati/veliki102.json) so cele uteži v vrstnem redu E,L, z nenegativnimi utežmi za L. [Izpis](rezultati/veliki102.txt) ima za vsako vejo število preverjenih mrež in največjo ceno. Vseh 216.408 cen je strogo negativnih.

    python -I -S -B -X utf8 veliki102.py

## 5. Kvečjemu ena smer z 42

**Dodatna posledica.** V oddaljeni 102-kapi je kvečjemu ena afina hiperravnina z vsaj 42 točkami. Po razdelkih 2 in 4 zadošča izključiti nevzporedni 42-kapi. Preseke z vsaj 15 točkami pokrije razdelek 1.

[ena42.py](ena42.py) uporabi isti postopek za vse preostale preseke iz Δ in 29 predstavnikov treh izbrisov. Za vsako celico s pod desetimi točkami preveri afino razpetje s ponavljanjem operacije −x−y. Po premiku ene točke v izhodišče zaprtost za to operacijo pomeni zaprtost za negacijo in seštevanje. Za celice polnega razpetja dobimo 203 predstavnike in uporabimo stik102.jobs brez sprememb.

V sedmih primerih v Δ ima celica šest točk in razpenja le tri dimenzije. Štirikrat imata soseda velikosti 18 in 18, trikrat 20 in 16. Pri prvem sloju obdržimo vseh sedem primerov. Za vsakega po vrsti poskusimo pripeti vseh sedem primerov drugega sloja. Izberemo afini okvir štirih točk v izvorni celici, skozi vse urejene četverice ciljne celice poiščemo slike tega okvira in preverimo sliki preostalih dveh točk. Četrti bazni vektor preslikamo na vse možne vektorje izven dobljenega trirazsežnega podprostora. Šele nato odstranimo podvajanja s strigom in zamenjavo. S tem dobimo dodatnih 117 parov.

[Skupni izpis](rezultati/ena42.txt) obsega 48.664.481 parov leg, 829.806 vhodov v preiskavo, prav toliko vozlišč, nič prič in nič odprtih. Enakost števila vhodov in vozlišč pomeni, da ni bilo treba nikoli razvejati. Vsi primeri s šestimi točkami v trirazsežnem podprostoru odpadejo že pred iskanjem. Ponovitev vseh 264 blokov se ujema.

    python -I -S -B -X utf8 ena42.py presek.exe 3
