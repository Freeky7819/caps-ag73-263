# Dva odboja med 45-kapama pri 266 točkah

**Trditev ob navedenih vhodih.** Če obstaja 266-kapa K v F₃⁷, je njen največji hiperravninski rez velik 102. Leksikografsko največji padajoče urejeni profil je eden izmed T=(102,102,62), U=(102,101,63) in V=(102,100,64). V tem profilu je vsak sloj velikosti 102 oddaljen, torej z vsako 112-kapo v svoji hiperravnini deli kvečjemu 83 točk. V [zaključku](DVOJNISPOJ.md) izločimo še te možnosti.

V ospredju je problem dveh opazovalcev. Če ena smer zahteva določeno 45-kapo v skupni celici, druga včasih nima več svobode, katero 45-kapo tam uporabi. Dve takšni prisili lahko na drugem mestu zahtevata naravnost nasprotni množici. Zgornje meje za velikost skupnega dela potem ne potrebujemo za vse kape, ampak za ti dve konkretni sliki.

## Kaj je vhod in kaj je novo

Iz [NUJNI102](NUJNI102.md), [VRH102](VRH102.md) in [SPOJ102](SPOJ102.md) prevzamem njihove lokalne leme, klasifikacijske vhode in postopke. Ne uporabim številčnega izida o 267 točkah. Kot tam naj bo P model 45-kape v F₃⁵, M pa središčno simetrična 112-kapa v F₃⁶ s središčem 0. Uporabljam afino enoličnost pri obeh velikostih, vključno z dejstvom, da je vsaka 43- ali 44-kapa v F₃⁵ v neki 45-kapi.

Iz [#267, Sence](https://github.com/Freeky7819/vmes-lab/pull/267) zadoščajo naslednji rezultati s tam navedenimi vhodi.

* P103 iz [geometrije Senc](https://github.com/Freeky7819/vmes-lab/blob/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj/REZULTATI.md) in mojega [GOSTA103](GOSTA103.md). P103 pravi, da je vsaka 103-kapa bližnja neki 112-kapi. Pri bližini je skupnih vsaj 84 točk. Za skupni sklep zadošča tudi krajša pot na koncu navedenega spisa Senc, ki izbriše točko zunaj dveh izbranih slojev in uporabi daljši GOSTA103.
* Pri oddaljeni 102-kapi v vsakem profilu (r,s,u) uporabim r≤42, s≤41 in pri r=42 celo s≤40 iz [STO_DVE](https://github.com/Freeky7819/vmes-lab/blob/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj/STO_DVE.md). Te profile označuje D.
* V eni sami vrsti filtra, axis2, še [STO_ENA](https://github.com/Freeky7819/vmes-lab/blob/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) za oddaljeno 101-kapo. Tedaj s≤41 in pri r≥43 celo s≤40.

Novi so spodnja merila združljivosti dveh pogledov, celotni histogrami šestih izbrisov s središčem in cene za 266. [DVOJNISPOJ](DVOJNISPOJ.md) navede še dodatna vhoda za zadnji korak. P102 ni potrebna nikjer. Iskanje je uporabilo NumPy, SciPy/HiGHS ter C++ za pripravo mrež. Nove overitve so v Pythonu s standardno knjižnico in celimi števili. Zunanje geometrijske preverbe Senc vključujejo tudi C++.

## Ista petrazsežna celica

V različnih hiperravninah skozi skupno 5-ravnino lahko točkam pripišemo koordinate v istem petrazsežnem vektorskem prostoru. Za ostale vzporedne 5-ravnine izberemo izhodišča s translacijami. Zato je pomen »preslikaj z negacijo in premikom« v vseh teh koordinatah isti. Privzeti neodvisni linearni spremembi koordinat na isti celici bi izgubili nekaj informacije.

V posebni smeri M so sloji velikosti 45,45,22. Ker M=−M, sta prvi dve 45-kapi po translaciji nasprotni. V navadni smeri so velikosti 40,36,36. Osrednja 40 je središčno simetrična. Po afini preslikavi vse to še vedno velja s premaknjenim središčem.

[Odboj](odboj.py) na modelih preveri naslednja štiri dejstva.

1. Za poljubna Q, Q′ velikosti 45 iz vsaj 37 skupnih točk sledi Q=Q′. Res je vsaka zastopana neničelna razlika Q zastopana devetkrat, z disjunktnimi pari, ker je Q kapa. Do osem izbrisov ohrani prav vse razlike. Obe kapi imata torej istih 22 manjkajočih neničelnih razlik S. Po afini normalizaciji Q=P program pregleda vseh 22 translacijskih razredov slik P pod linearnimi preslikavami, ki ohranjajo S, po postopku iz [MEJA](MEJA.md). Pri vsakem predstavniku prešteje vse preseke po translaciji. Največji različen presek pri istem S je 18.
2. Velja |Q ∩ (v−Q)|≤10. To so ravno večkratnosti vsot Q+Q. Preveri se na P. Če je W središčno simetrična 40-kapa in l=|W∩Q|, imata W∩Q in njena slika z odbojem v središču W skupaj vsaj 2l−40 skupnih točk. Zato l≤25.
3. Za katerikoli stranski 36-sloj W navadne smeri M velja |W∩Q|≤33. V vsakem od 616 slojev program za vsako zunanjo točko v isti 5-ravnini zbere njene sekante skozi W. Brez izbrisa nobena ni prosta. Po izbrisu ene ali dveh točk je prostih največ 5 oziroma 10. Upoštevamo enojne sekante skozi izbrisano točko, ob dveh izbrisih njun skupni prispevek štejemo enkrat in prištejemo še točke, pri katerih izbrisa zadeneta dve različni sekanti. Več kot dveh sekant tako ne moremo pokriti. Če bi bilo d=36−|W∩Q|≤2, bi potrebovali 9+d zunanjih točk, kar je vedno preveč.
4. Združitev prvih treh preverjanj daje mejo 33 za presek kateregakoli navadnega sloja s 45-kapo. Za osrednjega ohranimo močnejšo 25.

## Filtri na mreži 3 × 3

Naj bosta vrstice x,y,z iz [NUJNI102](NUJNI102.md) in v obravnavani veji prvi sloj A vsebovan v M. Vrstica x ima že izbrano lego središča. Vsaka premica (xᵢ,yⱼ,zₖ), i+j+k=0 po modulu 3, je profil druge šestdimenzionalne kape B. Naj bo n vsota in (r,s,u) padajoča ureditev te premice.

B je zagotovo bližnja pri n≥103 ter pri n=102, če profil ni v D. Pri n≥104 je v 112-kapi M′, sicer je največ e=1 točka zunaj nje. Za n≥104 torej vzamemo e=0. Pri teh n je vrsta smeri M′ prepoznavna že iz u. V posebni je u≤23, v navadni ostane najmanj 36−11=25. Osrednji mali sloj posebne smeri je enoličen.

* **central.** Če je x poseben, njegova velika celica xᵢ leži v 45-kapi. Kadar je premica v M′ navadna, mora zato veljati xᵢ≤36+e, saj noben navadni sloj nima s 45-kapo več skupnih točk. Če je x navaden in xᵢ osrednja celica, v posebni M′ pa velika, mora biti xᵢ≤25+e.
* **side.** Prvo mejo 36+e zamenjamo s 33+e. V drugem testu poleg osrednje celice preverimo še stranski, zanju z mejo 33+e.
* **mirror.** Uporabimo side. Pri velikem xᵢ iz posebne smeri ter veliki isti celici v posebni M′ mora za xᵢ≥37+e veljati, da je 45-kapa v tej celici v obeh primerih enaka. Druga velika celica te premice mora zato v celoti razen največ ene točke ležati v premaknjeni nasprotni 45-kapi. Če bi oba velika nivoja x zahtevala to za isto celico yⱼ ali zₖ, bi se v njej srečali premaknjeni Q in −Q. Ker ima taka celica vsaj 24 točk, bi jih delili vsaj 22, dovoljenih pa je le 10.
* **axis2.** Uporabimo mirror še pri n=101, kadar je po STO_ENA izključena oddaljenost. Tudi tu je navadni minimum vsaj 36−12=24, torej meja 23 loči vrsti. Poleg tega pri n≥99 in r+s≥88 zahtevamo vsebovanost v M′ z e=0. Zakaj to velja tudi pri večjih n, vidimo z odvzemom izključno iz tretjega sloja do 99. Po [par99](par99.py) morata biti 45-starša zrcalna, zato je celotni tretji sloj v prevedenem 22-sloju po [DVOJICA](DVOJICA.md). Pri tej uporabi je u≤22 in vrsta posebna, saj sta r,s≥43.

Vse navedene primerjave veljajo posebej za vsak dvig središča. Če ostane eden, ga zadržimo. Če ne ostane nobeden, je mreža nemogoča. V [meja.py](meja.py) je samo za ta primer izrecno vključljiva možnost prune_empty, privzeto je izklopljena.

## Vseh 10.968 histogramov pri 106

Smer M naj ima polno osrednjo velikost c in stranski r,r. Za šest izbrisov z velikostmi i,j,k po nivojih, i+j+k=6, je oznaka

    ([c=22], c−i, r−min(j,k), r−max(j,k)).

[Legasest](legasest.py) nadaljuje [lego](lega.py) za en izbris. Dobimo 1.719.639 izborov pod zaporednimi stabilizatorji posameznih točk, iz njih natanko **10.968 histogramov na 32 oznakah**. Izbori imajo lahko ponovitve do simetrije. Popolnost velja, ker najmanjši urejeni predstavnik množice v orbiti grupe iz [BLIZU](BLIZU.md) vsebuje najmanjšo točko in je v vsakem koraku leksikografsko najmanjši tudi pod vsemi delovanji, ki fiksirajo že izbrane točke. Preslikave in tranzitivnost potrebnega dela grupe preveri lega.actions. Pri vrednotenju oznak se po skupni linearni spremembi koordinat normale zgolj premešajo, osrednji nivo ostane osrednji, stranska sta zamenljiva.

Za hitrost v en bajt na normalo spravimo 64[c=22]+7i+j. Pri seštevanju šestih prispevkov ni prenosa. Iz oznake nato naredimo eno enico v številu z devetimi biti na števec. Ker je 364<512, se ob seštevanju ne pomeša noben par števcev. Na vsakih 100.000 izborov program primerja še z neposrednim izračunom. Za dokaz preveri na vseh histogramih nenegativnost vsote f z večkratnostmi, kot pri 107 in 108 v NUJNI102.

## Od 266 točk do treh smeri

Pri 266 je izmed 444 možnih profilov 104 kritičnih po merilu iz [PREHOD](PREHOD.md) s podporno premico skozi najbolj uravnotežen profil. Naj bo t=(a,b,c) prvi prisotni kritični profil po padajočem leksikografskem vrstnem redu. Pri b≥103 odpade vsak profil, tudi nekritični. Po P103 in [PRESEK](PRESEK.md) vzamemo podkapi 112-kap in uporabimo [RAZMIK](RAZMIK.md) z d=224−a−b+[a=103]+[b=103]. Vsakokrat je meja lukenj manjša od c. To preveri prehod.init.

V ostalih 49 kritičnih profilih pri a≥104 velja hill. Pri a=103 upoštevamo hill in near z eno zunanjo točko. Pri a=102 najprej izključimo poljuben bližnji prvi sloj, torej isti dve veji. Če sta dva sloja velikosti 102 in je vsaj eden bližnji, ga smemo postaviti na prvo mesto. Pri (101,101,64) ni dodatnih pogojev. Dobimo 55 preverjenih vej. Kot v [NUJNI102](NUJNI102.md) v prečnih smereh prepovemo vse že izključene večje kritične profile. Ko obravnavamo profil s prvim 102, ga smemo uporabiti kot prepoved kasneje samo pod predpostavko, da gledamo **prvi** prisotni kritični profil. Pred samostojnim pregledom nekritičnih smeri te prepovedi odstranimo.

Za drugi sloj veljajo naslednji pogoji, ki jih [overitelj](prva266.py) preveri pri vsaki uporabi.

* any je brez pogoja. Pri p2 bi r+s≥88 vsililo vsebovanost v 112-kapi po par99 in lokalni lemi A iz DVOJICA. Pri p3a bi že r+s≥87 za 102-kapo vsililo vsebovanost. Overitelj posebej preveri, da tega ne dopuščajo niti D niti profili 853 predstavnikov z eno zunanjo točko. Vsebovanost drugega sloja nato izključimo z mejo lukenj pri 224−a−b+[prvi tip near] izbrisih.
* Pri narrow uporabimo enako mejo z enim izbrisom več. Pri b=102 je tedaj drugi sloj oddaljen, zato pripadajo vsi njegovi profili D.

Prečni profil vsake premice z vsoto vsaj 103 zadošča pravilu iz NUJNI102. Ko je zadnja zastavica v certifikatu resnična, pri vsoti 102 uporabimo še unijo D, hill in podprofilov vseh 853 predstavnikov near. To velja za vsako 102-kapo, ne glede na vrsto obravnavane glavne smeri.

Uteži v [prva266.json](prva266.json) imajo vrstni red iz NUJNI102, zdaj z 20 namesto 18 dodatnimi neenačbami pri afinih kombinacijah. Velikost 266 ni deljiva s tri, zato ima tudi celotna kapa težišče. Zadnji par koordinat iz [ZID](ZID.md) šteje nivoje skozi to točko v vseh treh prečnih smereh. Za vsak dvig središča so vsi preostali izrazi enaki kot v NUJNI102. Certifikat v vrstici navede t, prvi tip, pogoj drugega sloja, vrsto cene, število dvigov pred geometrijskim filtrom, uteži, cene posameznih oznak, geometrijski filter, število dvigov po filtru ter zastavico za prečne 102.

| Profil | Geometrijski filter | Sprejetih dvigov | Največja cena |
|---|---|---:|---:|
| (108,98,60) | central | 947.772 | −6.921.493 |
| (107,99,60) | axis2 | 984.961 | −4.776.708 |
| (107,98,61) | side | 1.067.235 | −5.319.870 |
| (106,102,58) | central | 1.145.512 | −8.849.292 |
| (106,101,59) | mirror | 1.247.981 | −7.298.596 |
| (106,99,61) | central | 1.434.780 | −5.424.164 |
| (105,101,60) | central | 1.649.386 | −3.389.037 |
| (105,100,61) | central | 1.715.782 | −7.781.134 |
| (105,99,62) | central | 1.798.121 | −8.349.505 |

Ostale veje ne potrebujejo dodatnega geometrijskega filtra. V [celotnem izpisu](rezultati/prva266.txt) je 68.473.450 dvigov pred filtrom in 68.002.160 po njem. Najvišja cena je −133.475. Ker mora biti vsota po vseh dovoljenih smereh dejanske kape nenegativna, ostajajo kot prvi prisotni kritični samo T,U,V in v njih le oddaljene 102-kape.

## Tudi nekritični profili

Po postopku [VRH102](VRH102.md) zdaj smemo izločiti vse kritične profile s prvim slojem nad 102. Če še obstaja tak nekritični profil, vzemimo največjega. [Vrh266](vrh266.py) z [utežmi](vrh266.json) pregleda 208 vej, brez novega geometrijskega filtra. Pri 103 sta spet mogoča oba tipa bližnjih kap. [Izpis](rezultati/vrh266.txt) daje 135.489.786 matrik in 152.222.444 dvigov, najvišja cena je −168.674. Večjega reza torej ni. T,U,V so največji trije profili s prvim slojem do 102 in vsi so kritični. To dokazuje uvodno trditev.

## Ponovitev

Iz te mape, po preverjanju navedenih vhodov

    python -I -S -B -X utf8 odboj.py
    python -I -S -B -X utf8 legasest.py
    python -I -S -B -X utf8 prva266.py 4
    python -I -S -B -X utf8 vrh266.py 3

[Prvi izpis](rezultati/odboj.txt) preveri geometrijske konstante. Drugi ukaz je samostojna kontrola, ponovi se tudi znotraj tretjega. Števili 4 in 3 sta števili procesov. Za končno mejo je treba preveriti še [DVOJNISPOJ](DVOJNISPOJ.md).
