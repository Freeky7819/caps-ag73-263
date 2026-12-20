# Dva velika prečna reza sta prisiljena

Naj bo K 103-kapa v F₃⁶. Naj bo v vseh 364 smereh padajoči profil (r,s,u) tak, da je r≤42 in s≤41. Ob spodaj navedenih klasifikacijskih vhodih velja naslednje.

1. Vsaj **20** smeri ima r≥41, vsaj **28** smeri je kritičnih v pomenu spodaj. Množici se smeta prekrivati.
2. Obstajata **nevzporedni** hiperravnini z vsaj 41 točkami K v vsaki in z vsaj **16 skupnimi** točkami K.
3. Krajši dokaz s šibkejšim sklepom dopušča še možnost dveh 41-rezov s presekom natanko 15. Za ta dokaz v zadnji veji zadošča ena cena namesto 44 vej. Ni treba poznati označenih histogramov.

V trditvah ni nobene predpostavke o dopolnjevanju kape, o njeni oddaljenosti ali o sekantah. V geometrijskem delu [#267, Sence](https://github.com/Freeky7819/vmes-lab/pull/267) je treba neodvisno pokazati, da oddaljena 103-kapa izpolnjuje vhodni omejitvi in da takih parov ne more imeti. Šele skupaj s tem delom bi dobili P103. Za prenos P103 na a(7)≤267 glej [NUJNI103](NUJNI103.md). Tukaj ga ne predpostavim.

## Preverjanje in izvor

    python -I -S -B -X utf8 gosta103.py
    python -I -S -B -X utf8 gosta103.py --kratko

[Overitelj](gosta103.py) prebere [celoštevilske cene](gosta103.json), krajši potek zamenja samo zadnji zahtevnejši korak s [to ceno](kratko103.json). Oba sta brez solverja, uporabljata standardno knjižnico in preverita tudi obe številski oceni. V [celotnem izpisu](rezultati/gosta103.txt) je 1.056.632 preizkusov, v [krajšem](rezultati/kratko103.txt) 454.155. Za iskanje uteži sem uporabil NumPy in SciPy/HiGHS. Plavajoče ocene in izpis iskanja niso vhod dokaza.

Iz [MEJA](MEJA.md), [DOPOLNITEV](DOPOLNITEV.md) in [#264, razdelka 2 in 3](../../X-20261219-kape-pogledi/DOKAZ.md) uporabim zgornjo mejo 20 v štirih razsežnostih, enoličnost 45-kape P, razdelitev 42-kap na podkape P in Δ ter klasifikacijo 41-kap. To vključuje [Thackerayjev izrek 6.3 s tabelo 2](https://arxiv.org/pdf/2206.09719#page=18), izčrpnost njegove računske priloge ter identifikacijo modelov in prepis vhodov v tipi41.py in podatki41.txt. Prevzamem generatorje in normalizacijo iz #264. Dopolnitve pri 104 ne uporabim.

Program na novo sestavi vseh 44 histogramov pri 41 in pri 42 vse tri histograme iz 14.190 izbrisov trojic ter histogram Δ. Preveri ujemanje s shranjenimi histogrami in model Δ. Pri 41 so indeksi od nič. Za močnejšo trditev potrebujem v osmih vejah tudi lego točk. [Tagged](../../X-20261219-kape-pogledi/tagged.py) iz modelov in predstavnikov izbrisov obnovi vse možnosti oznak. Podrobnosti o popolnosti teh seznamov so v #264. Družina (20,20,1), ki v tem delu nima nujno vseh predstavnikov, ima histogram H43. Odpade že v neoznačeni veji.

Novo v tem koraku je izbira prve kritične smeri za 103, obvezen presek, dvoje spodnjih mej, pocenitev prek aditivne oznake v eni vrsti in različica brez te oznake ob predlogu Senc za prag 15 pri paru 41. Prečni rez pomeni rez v drugi smeri.

## Prva smer in lokalne preglednice

Za v in h iz [PREHOD](PREHOD.md) imamo vsoti V=103(729−103)/2 in H=103(729−103²). Vsaj en profil p z v(p)>0 izpolnjuje h(p)V≤v(p)H. Tak profil je kritičen. Od 55 možnih profilov je sedem kritičnih. Pregledamo prvega prisotnega med njimi v padajočem leksikografskem vrstnem redu. Pri 42 posebej obravnavamo podkapo P in Δ. Tabela daje preverjeni spodnji meji ob ustreznem prvem profilu. Zadnja dva odpadata kot prvi že brez pogoja o preseku.

| Prvi profil | Vrsta prvega sloja | Smeri z r≥41 vsaj | Kritičnih vsaj |
|---|---|---:|---:|
| (42,41,20) | obe | 22 | 28 |
| (42,40,21) | iz P | 23 | 31 |
| (42,40,21) | Δ | 22 | 29 |
| (42,39,22) | obe | 24 | 29 |
| (41,41,21) | vse | 24 | 28 |
| (41,40,22) | vse | 20 | 43 |
| (41,39,23) | vse | izločeno | izločeno |
| (40,40,23) | vse | izločeno | izločeno |

Za fiksirani t=(a,b,c) in eno od 121 normal v slojih dobimo tri vrstice x,y,z lokalne preglednice X. Za vsak r∈F₃ je prečni profil padajoča ureditev trojice vsot xᵢ+yᵢ₊ᵣ+zᵢ₋ᵣ. V treh prečnih smereh smejo nastopati vsi dovoljeni profili razen že prej izločenih kritičnih. Vse 41- in 42-reze na teh štirih smereh pregledamo še po razdelitvi na celice. Vsaka taka razdelitev mora biti v katerem od ustreznih histogramov. Dovoljenost zadošča posebej, brez izbire modela za prečne reze.

Sprememba projekcijske koordinate j↦±j+h+ri na vrstici i omogoča ureditev x in do vrtenja še y. Vsi spodnji izrazi so neodvisni od izbire dviga na ta način. Vsaka od 363 drugih smeri nastopi v eni sami preglednici, ker pripada eni premici projektivnega prostora normal skozi t.

## Koordinate in cene

Uporabljam E in L iz dopolni.coefficients. Po 121 smereh je vsota vsake koordinate E nič in vsota vsake koordinate L nenegativna.

* Za vsako vrstico q velikosti n sta v E izraza 121v(q)−n(243−n)/2 in 121h(q)−n(243−n²). Pri podkapi P še 121[min(x)≤9]−55 in 121 max(0,9−min(x))−11(45−a), po posebnih smereh P in izbrisih. Pri Δ namesto tega uporabimo za vsak profil p razliko 121[sort(x)=p]−HΔ(p).
* Mešani člen v E je 363∑ᵢ,ⱼ xᵢyⱼz₋ᵢ₋ⱼ−120abc. Vsota trojice iz različnih slojev je neničelna in jo izniči 40 normal.
* Naj bo Sᵢ vektorska vsota točk i-tega sloja v petih koordinatah. Za λ·t=1 točka ∑λᵢSᵢ pripada ravnini s prvo koordinato j=bλ₁+2cλ₂. Njena projekcija je k=∑λᵢ(Xᵢ₁−Xᵢ₂). V L damo h'=121Xⱼₖ−40tⱼ in 81−h'. Čez vse normale vsaka različna točka sovpade v projekciji 40-krat, ista 121-krat. Vsoti koordinat sta torej nenegativni.
* Ob 42 iz P uporabimo še za n=b,c in pripadajočo vrstico q izraz n²+54n−121[min(x)≤9]v(q) iz energijske ocene v DOPOLNITEV.

Cena za preprost primer je skalarni produkt z E,L, pri L so uteži nenegativne. Za vsako vrstico velikosti 41 ali 42 dodamo 121-krat ceno njenega podprofila. Na vsakem dovoljenem celotnem histogramu mora biti vsota teh cen z večkratnostmi nenegativna. Zato ima celoten izraz nenegativno vsoto.

Pri štetju profilov je prvi profil t že v šteti družini. Če jih je skupaj največ k−1 in se v eni preglednici pojavijo še l-krat, ima izraz k−2−121l po vseh preglednicah nenegativno vsoto. Temu členu damo pozitivno utež. Na vsaki dovoljeni preglednici je končni izraz **strogo negativen**, kar je protislovje. Tako dokažemo najmanj k.

## Skupna celica

Za preizkus 2 pogledamo skozi vsako celico Xᵢⱼ vse štiri premice preglednice. To so njena vrstica ter troje množic celic (d,j+r(d−i)) po d∈F₃. Če imata vsaj dve premici vsoto vsaj 41 in je celica velika vsaj 16, že imamo iskani par. Če takega para ni, odstranimo vse preglednice s takim pojavom. Pri kratkem dokazu odstranimo tudi preglednice, ki imajo celico velikosti 15 na dveh premicah z vsoto 41 na vsaki. Na preostanku spet preverjamo strogo negativnost. Za prvi dve štetji teh odstranitev ni.

Pri (41,40,22) v močnejšem dokazu razdelimo po histogramu prvega sloja. Za 36 histogramov zadostuje cena zanj. Za H2, H4, H7, H9, H10, H13, H14, H15 vzamemo težišča oᵢ=Sᵢ/tᵢ. Vektor

    v = o₀ + o₁ + o₂ = −S₀ + S₁ + S₂

je neodvisen od premika in striga, ker vsota treh premikov in vsota treh indeksov izgineta v F₃. Če je njegova projekcija s neničelna, beremo števce x na projekcijah o₀, o₀+v, o₀−v v tem vrstnem redu. Če je s=0, ohranimo števec skozi težišče, uredimo druga dva in označimo izničenje. Obrat normale spremeni obe projekciji hkrati. Pri vsakem modelu preizkusimo vse vektorje, tudi nič. Tako en sam vektor v celotnem prostoru poveže vseh 121 opazovanj. Lokalne cene oznak tokrat prištejemo neposredno. Preverimo nenegativnost njihove vsote na vsakem dovoljenem označenem histogramu in strogo negativnost celotnega izraza na vsaki združljivi preglednici. Tu ni dodatnega predpostavljenega položaja težišč.
