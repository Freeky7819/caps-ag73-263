# Pri 265 odpade T = (102,102,61)

Raziskovalno nadaljevanje po predregistraciji. Uporabimo predpostavke iz [KROG](KROG.md) pri vrhu **103**. V [#268, b188b6b5](https://github.com/Freeky7819/vmes-lab/blob/b188b6b5b03abf668fa75147a45bdf60c1b88696/ros/testi/X-20261219-kape-kompas/astra/VRH265.md) sta zdaj na voljo tudi [MNOZICA](https://github.com/Freeky7819/vmes-lab/blob/b188b6b5b03abf668fa75147a45bdf60c1b88696/ros/testi/X-20261219-kape-kompas/astra/MNOZICA.md) za vse pojavitve četverice in VRH265 za največji sloj. Od KROG potrebujemo opis mrež in cen. Spodnjih mej števila smeri ne potrebujemo. Ob istih klasifikacijskih in računskih vhodih **v 265-kapi ni nobene smeri T**.

## Kaj o vsaki smeri vesta sloja

Sloje imenujmo X,Y,Z, njihove vrstice v mreži pa x,y,z. Vsoti vektorjev S_X in S_Y sta neodvisni od izbire izhodišča, saj je 102 večkratnik 3. Odčitek a=u·S_X je x₁−x₂ po modulu 3. Na prostoru A=S_X⊥ imajo vse tri velikosti isti ostanek. Zato tam kvadratna forma

    Q_X(u) = Σ_{t∈X} (u·t)² = −x₀ mod 3

ni odvisna od premika nivojev. Analogno dobimo b, B in Q_Y. Prostor A ima razsežnost d=5 ali 6 glede na to, ali je S_X neničeln ali ničeln.

Naj P in R štejeta projektivne smeri v A z vrednostjo 2 oziroma 1. Pri m=3^(d−1) velja

    2P+R ≤ 2m. Velja bodisi P ≤ 2m/3 bodisi P=m in R=0.

V drugem primeru je Q_X na A negativni kvadrat neničelne linearne forme. Res, v lihi karakteristiki je forma diagonalizabilna, vključno z degeneriranimi primeri. Funkcija forme preveri vse diagonale dolžine 5 in 6. Pri dodani koordinati s koeficientom c se številu vektorjev z vrednostjo j prišteje dvakratnik prejšnjega števila z vrednostjo j−c. Za vrednosti 1 in 2 delimo z dve. Enakost P=m zahteva natanko en koeficient 2 in sicer same ničle.

Potrebujemo še v iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md). Za poljubno hiperravnino L v prostoru šestih koordinat normal velja

    0 ≤ Σ_{u∈P(L)} v(x(u)) − 7191 ≤ 243·51.

V kvocientu po enorazsežni smeri, ki jo L izniči, so vlakna velikosti do dve, ker X ne vsebuje premice. Naj bo d₂ število dvojnih vlaken. Vsota kvadratov večkratnosti je 102+2d₂. Po ortogonalnosti karakterjev na kvocientu je dvakrat iskana vsota v enaka 243(102+2d₂)−102², ker ima vsak par nasprotnih neničelnih karakterjev kvadrat modula v. To uporabimo za A pri S_X≠0 in za jedro linearne forme pri S_X=0 ter P=243. V slednjem primeru je jedro ravno množica Q_X=0.

## Stroge cene

[Overitelj](brezt.py) uporabi [potrdilo](rezultati/brezt.json) s celimi utežmi. Za vsako vejo potrdilo vsebuje število preizkusov in uteži najprej za enačbe e ter nato za neenačbe l. Uteži za l morajo biti nenegativne. Po 364 normalah je povprečje vsake enačbe nič in vsake neenačbe nenegativno. Vsaka posamezna dopustna mreža ima strogo negativno ceno. To izključi vejo.

Osnovnih sedem enačb je iz KROG, pri čemer sta momenta X,Y ločena. Neenačbi za največ eno 41+ sta prav tako ločeni. Za opazovalca v Z z odčitkom g=c+ia+jb vzamemo za vsak i,j zaporedoma H, 243−H, R, 30(243−H)−R, J in 102(243−H)−J iz KROG. Za dodatne pogoje črke p,q,u,w v programu pomenijo 364-kratnike indikatorjev za vrednosti 2,1 na A in nato 2,1 na B. Izven ustreznega prostora je indikator nič. Pri vsaki mreži vzamemo oba vrstna reda prvih dveh slojev, tudi ob simetriji.

### Obe vsoti neničelni

Na A in B je po 121 smeri. Pri neodvisnih vsotah (i) je skupnih 40 smeri, v 81 je a=b≠0. Pri enakih (e) je povsod a=b in pri nasprotnih (n) povsod a=−b. Dodamo zgornji meji za vsoti v. Če obe formi dosežeta P=81, izključimo odčitke 1 in dodamo skupno mejo 162 (pripona a). Sicer je skupni P največ 135, dodamo še seštevek obeh mej za 2P+R (pripona b).

Teh šest vej odpade brez filtra weak. Zato lahko v nadaljnjih vejah za **vsako prečno T** zahtevamo, da ima vsaj eden od njenih slojev 102 ničelno vsoto. Nujno je torej vsaj en odčitek 0 na takih dveh vrsticah. Vse dosedanje veje veljajo za vsako smer T, vrstnega reda med njimi ni.

### Obe vsoti nič

Če imata obe formi največji P, dodamo obe enakosti 243 in obe meji za jedri, veja za. Sicer je skupni P največ 405 in uporabimo še skupno mejo za 2P+R, veja zb.

### Samo prva vsota nič

Pri prvi formi je m=243 in pri drugi 81. Ne glede na vejo ima B 121 smeri in veljata obe meji za vsoto v po B. Za vsako formo vzamemo možnost a za največji P ali d za P≤2m/3 skupaj z mejo za 2P+R. V možnosti a izključimo vrednost 1 in zahtevamo P=m. Pri prvi formi imamo takrat tudi meji za jedro.

Če sta obe formi negativna kvadrata, ju poglejmo na istem prostoru B. Druga linearna forma je tam neničelna. Prva je lahko ničelna, neodvisna od druge ali sorazmerna z njo. Zato je za število odčitkov Q_X=2 v B in število hkratnih odčitkov Q_X=Q_Y=2 v B možen samo par

    (0,0), (81,54) ali (81,81).

V neodvisnem primeru imamo 2·2·27 vektorjev pred deljenjem z dve. Zadnje tri cene uporabijo ravno ti dve enačbi.

## Ponovitev

    python -I -S -B -X utf8 brezt.py

[Vseh 14 vej](rezultati/brezt.txt) ima skupaj 6.452.882 preizkusov in največjo vrednost −590.624.510. To je število ovrednotenj, saj se ista mreža lahko preveri v več vejah. Za sklep o 264 je treba izključiti še preostale možnosti v 265-kapi.
