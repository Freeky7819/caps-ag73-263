# Sedemindvajset točk, določenih z geometrijo 104-kape

## Rezultat pri N=264

Predpostavimo vhode iz [MEJA264](MEJA264.md), zlasti P103, PRESEK, geometrijo Senc do vključno OD98 in DVE41 ter klasifikacijske vhode za oznake iz [ISTA](ISTA.md). Številčne meje iz MEJA264 tu ne uporabljamo. Če obstaja 264-kapa K v sedmih razsežnostih, velja za leksikografsko največjo prisotno **kritično** smer z urejenimi velikostmi (a,b,c) naslednje.

* Če je a≥103, ostane samo **(104,98,62)**. Prvi sloj X je v neki 112-kapi M s središčem O. Drugi sloj Y se ne da vsebovati v nobeni 112-kapi. V vsaki njegovi smeri je po velikosti drugi sloj velik največ 41. Za vektorja U,V, definirana spodaj, ostaneta le neodvisnost ali U+V=0 ob U≠0. V obeh primerih je vsota vseh točk K neničelna.
* Če je a=102, je mogoče samo b od 99 do 102. Vsak sloj velikosti 102 v tej smeri je **oddaljen**, torej se z vsako 112-kapo v svoji hiperravnini seka v največ 83 točkah.
* Možnosti za a<102 sta a=101 in b od 99 do 101 ali a=b=100. O njih ta izrek ne trdi več od kritičnosti.

Navedeno omejuje prvo kritično smer. Največji hiperravninski rez je lahko v nekritični smeri. Za primer nad 102 še ni dokaza o obstoju. Preverbi iz te mape uporabljata standardno knjižnico in cela števila.

    python -I -S -B -X utf8 prva264.py 3
    python -I -S -B -X utf8 sidro.py 3

[Prvi certifikat](prva264.json) ima 59 vej s 76.368.847 označenimi mrežami pred filtrom in 71.577.289 po njem. Najvišja cena je −352.385. [Drugi certifikat](sidro.json) ima 23 vej in 38.294.740 označenih mrež po filtrih z maksimumom −16.866. [Prvi izpis](rezultati/prva264.txt) in [drugi izpis](rezultati/sidro.txt) pri vsaki veji pokažeta tudi število mrež brez večkratnosti izbir središča. Vsaka cena ima ob resnični konfiguraciji nenegativno povprečje po 364 smereh, preverba pa za vse posamezne možnosti pokaže negativno vrednost.

## Kaj je starega

Kritične smeri določata natančni vsoti kvadratnega in kubičnega momenta po [PREHOD](PREHOD.md) in funkcija critical v [meja.py](meja.py). Pri 264 dobimo 469 profilov, 119 kritičnih. Vseh 55 z b≥103 odpade po [RAZMIK](RAZMIK.md) in P103. Pri 103 je dovoljena največ ena izjema glede na M. Pri 104 in več ni izjem. Formula za število dovoljenih lukenj se preveri v init v prehod.py tudi za b=103, čeprav njegova zgodovinska vrstica izpisa posebej šteje le b≥104. Preostale obravnavamo po padajočem vrstnem redu. Pri preverjanju vsake kandidature za prvo kritično torej smemo prepovedati vse večje kritične, tudi če jih pozneje pustimo odprte kot samostojne kandidature.

[prva264.py](prva264.py) kliče enake cene, izbire središča, usmerjenost 45-kap in prečne pogoje kot ISTA z [ODBOJ](ODBOJ.md) ter [VRH265](VRH265.md). Pri 264 sta zadnja koeficienta skupnega težišča v podaljšani ceni vedno nič. Če so vsi trije sloji deljivi s tri, ni niti devetih afinih težišč in uporabimo krajšo ceno. Koeficienti z oznako sub ponovno štejejo vse šestčlanske podmnožice izbrisov. Tako po prvem delu za bližnje X z a≥102 ostane deset profilov z X⊆M. Pri a=102 dopustimo še oddaljeno X brez izključevanja. Pri b=a lahko za X izberemo katerega koli od obeh največjih slojev.

[sidro.py](sidro.py) uporablja isto osnovno ceno core in izbiro lege središča. Šestčlanske podmnožice izbrisov upošteva tudi pri devetih izbrisih. Posebna smer M ima velikosti 22,45,45, osrednji nivo naj bo h. Navadna smer ima velikosti 40,36,36, h je na 40. Uporabljamo iste geometrijske filtre echo kot v ISTA.

V vejah z razcepom Y sta M in B vsebovanost oziroma natanko ena izjema, D je oddaljenost. Pri b=98 razcep namenoma pomeni samo vsebovanost ali njeno negacijo, D tu dopušča vse nevsebovane s po velikosti drugim slojem do 41 po OD98 §1. Pri drugih b uporabimo PRESEK in iste pogoje kot v FORMA102 z OD98 §5, torej v D med vsemi smermi največ en sloj 42+, pri 102 tudi največ en sloj 41+. Izjeme v B dobimo z dodajanjem manjkajočih točk M do velikosti 102 oziroma v drugo smer z odvzemanjem. Podrobnost o možnosti dopolnitve do 102 je v nadaljevanju. Za vsak primer M ali B, ki ga ni v seznamu, parts preveri izločitev s številom lukenj za 224−a−b ali en več izbrisov. Oznaka all ne uporabi omejitev na Y.

Pri bližnji kapi z eno izjemo izven M mora biti na vsaki od desetih sekant izbrisano vsaj eno krajišče. Izberemo po eno in vsa preostala izbrisana krajišča smemo vrniti. Drugega zunanjega dodatka ni, znotraj M premic ni, zato dobimo 103-kapo. Z enim izbrisom notranje točke po potrebi dobimo vmesno 102-kapo, ki še vsebuje izhodiščno bližnjo kapo. Središče kot izjema bi zahtevalo vsaj 56 izbrisov, kar odpade. Zato je uporaba oneY pri b≥99 utemeljena.

## Novost, dodamo središče kot opazovalca

Pišimo S_X,S_Y,S_Z za vektorske vsote točk v slojih. Vsak sloj leži v svoji hiperravnini z oznako 0,1,2. O je afino središče nadkape M prvih a točk. Za g,l,f v F₃ opazujmo točko

    p = g S_X + l S_Y + f S_Z + (1−ag−bl−cf) O.

Koeficienti pri posameznih točkah imajo vsoto 1, torej je lega neodvisna od izbire izhodišča. Velja tudi ob 3 | a,b,c. V vsaki od 364 projektivnih smeri znotraj prvotne hiperravnine dobimo mrežo s tremi vrsticami x,y,z in stolpci 0,1,2. Če so r=x₁−x₂, s=y₁−y₂, d=z₁−z₂, ima p vrstico q in stolpec k

    q = bl−cf,    k = gr+ls+fd+(1−ag−bl−cf)h    v F₃.

Tudi po permutacijah v grids sta to pravilni koordinati. Skupni predznak druge koordinate in neodvisna premika na prvih dveh vrsticah sta natanko spremembe druge koordinate z neničelnim naklonom in dodatkom afine funkcije prve koordinate. Zato lahko prvo vrstico uredimo padajoče, pri drugi obdržimo obe ciklični možnosti in pri tretji vse permutacije, kot doslej.

Naj ima vrstica q velikost n in števce A, naslednji vrstici ciklično velikosti m,t in števce B,C. V nadaljevanju je povprečje vedno po 364 smereh. Iz MAJHNI uporabimo isto štetje, tokrat tudi kadar p ni navadno težišče katere koli od treh vrstic. Za p v afini hiperravnini prve od teh vrstic naj bodo

    H = 364 A_k − 121 n
    T = 1092 binom(A_k,2) − 120 binom(n,2) − (n−1) H
    J = 364 Σ_i B_i C_{−k−i} − 121 mt.

Njihova povprečja so 243-krat indikator pripadnosti p kapi, število njenih sekant v tej vrstici skozi p in število urejenih parov iz naslednjih vrstic z vsoto −p. Za H in J zadošča, da je vsaka neničelna razlika pravokotna na 121 normal. Pri T imata neodvisni razliki 40 skupnih normal, odvisni pa 121. Odštejemo n−1 parov s krajiščem p, kadar p pripada vrstici. Iz odsotnosti premic in disjunktnosti parov dobimo nenegativna povprečja za

    H, 243−H, T, floor(n/2)(243−H)−T, J, min(m,t)(243−H)−J.

Pri q=0 vemo več. Za σ indikator posebne smeri in δ=[k=h] naj bodo

    Z = 364 δ − 121
    I = 27(20 − 364 σ δ) + 4 Z
    F = 2430 + 46 Z − 10 I.

Tu je Z oznaka cene, ločena od imena tretjega sloja. Povprečji Z in I sta 243-krat indikatorja p=O in p∈M. Res mora za v≠0 število posebnih normal, pravokotnih na v, biti 11 ali 20 glede na O+v∈M ali ne. To dobimo že iz velikosti 40 in 22 nivoja središča. Če je število takih posebnih normal t, je skupna incidenca nivojev p z M enaka

    36·364 + 4·121 + 9·56 − 27t = 121·112 + 243 [p∈M].

Pri v=0 so vse 56 posebne pravokotne nanj in člen 4Z poskrbi za ničelno povprečje I. Središče ni v M. Skozi središče gre 56 sekant, skozi drugo zunanjo točko 10, skozi točko M nobena, glej [BLIZU](BLIZU.md). Zato je povprečje F ravno 243-krat število sekant M skozi p. Z D=112−a so dodatne cene z nenegativnim povprečjem

    Z, 243−Z, I−H, 243−I−Z, F−T, T+243D−F, T+D(243−I)−F.

En izbris lahko pokvari največ eno od sekant skozi dano zunanjo točko. Znotraj M sta obe števili sekant nič. Tudi pri praznih seznamih uteži je osnovna cena veljavna. Funkcija marks združi prispevke istih koordinat. Pri mešanih parih zadnji števec naslednje vrstice zamenja z velikostjo vrstice minus prva dva števca. Vsi izračuni ostanejo v celih številih.

## Šest možnosti za dve razliki

V vejah z a=104 in b=98 ali 99 uporabimo vektorski razliki znotraj prve hiperravnine

    U = S_X − aO,    V = c S_Y + b S_Z − 2bc O.

Ocene normale na njiju so r−ah in cs+bd−2bch. Vektorji U,V,U+V,U−V so urejeni po indeksih 0,1,2,3. Ničelni se vidijo kot nič v vsaki smeri, za neničelnega zahtevamo natanko 121 ničel, med njimi vsaj 11 in največ 20 posebnih. Če sta U,V odvisna in nista oba ničelna, je med štirimi natanko en ničelni vektor. Jemu pripada oznaka veje. Oznaka −1 zahteva, da sta oba nič. Oznaka 4 pomeni neodvisnost. Tedaj je skupnih ničel 40, od tega največ osem posebnih in vsaj dve. Res, če k izmed štirih vektorjev po prištetju O leži v M, vsota štirih posebnih števcev znaša 80−9k. Vsaka od 56 posebnih normal prispeva enkrat ali štirikrat, zato je skupnih posebnih ničel 8−3k. Program uporabi šibkejšo spodnjo mejo ena.

V veji (104,98,62) D sta ostali oznaki 2 in 4. Za te tri velikosti je vsota vseh točk K enaka U−V. Zato je v obeh primerih neničelna. V veji M so odpadle vse možnosti, in sicer že brez razcepa po jedrih. Pri razcepu po več pogojih šteje le prvi prisotni kritični profil.

## Izvor in meje trditve

Podlaga je navedena v [MEJA264](MEJA264.md) s tam podanimi različicami. Iz #267 Senc potrebujemo geometrijske rezultate, ne cen za njihov zaključek BREZT. Dodatne orientacijske omejitve v funkciji axes tukaj niso uporabljene, v vseh zapisih sidro.json je zastavica izklopljena. Novost sta izbor vseh 27 točk s središčem in povezava sekant ter ocen normal na dveh razlikah z dvigi X. Iskanje je uporabilo NumPy, SciPy/HiGHS in C++ za mreže. Niti odprti veji niti neuspešen poskus z močnejšim filtrom nista dokaz, da ustrezna kapa obstaja.

## Opravek po primerjavi dveh izračunov

Pri ponovni uporabi cen za dve 101 sem odkril, da je overitelj v različicah b447df2e in 4d049f29 v vejah z bližnjim Y v nespecialnih smereh izpustil pozitivno konstanto. Za vsak stranski sloj velikosti n in energije v mora biti v **vsaki** smeri prispevek 2n²+54n−364σv, kjer σ označuje posebno smer Y. Izklopi se samo drugi člen. Iskalnik je obravnaval konstanto pravilno. Popravljena funkcija axis pri vseh 23 vejah z nespremenjenim sidro.json dobi največ −16.866. Spremenjena sta posamična maksimuma v (104,99,61) M na −9.317.225 in v (102,102,60) B na −5.221.628. Za reprodukcijo uporabite popravljeno različico. [KOREN](KOREN.md) uporablja samo vejo D, [MEJA264](MEJA264.md) pa nima odvisnosti od SIDRO.
