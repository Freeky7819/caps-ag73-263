# Kvadrat vsote majhnih slojev izključi U brez T

**Trditev ob vhodih [FORMA102](FORMA102.md).** V morebitni 265-kapi je nujno prisotna smer T=(102,102,61). To pomeni, da s [Sencami, BREZT](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md) dobimo kandidata **a(7)≤264**. Ta del ne uporablja izločitve T. Iz FORMA102 potrebujemo izključitev V kot prve kritične smeri ter izločitev obeh bližnjih možnosti za 101, kadar je U prva. Številčni spodnji meji za število smeri iz FORMA102 in KROG nista potrebni.

Predpostavimo, da T ni. Po [FORMA102](FORMA102.md) obstaja smer U=(102,101,62). V **vsaki** taki smeri sta prvi in drugi sloj oddaljena. Za vsak sloj X velikosti 102 zato veljata prvi člen do 42 in drugi do 40 v vsaki njegovi smeri, med vsemi 364 smermi pa je največ en sloj z vsaj 41 točkami. Za vsak Y velikosti 101 velja drugi člen do 41, ob prvem vsaj 43 celo do 39, med vsemi smermi je največ en sloj z vsaj 42 točkami. Uporabljamo iste geometrijske vhode kot FORMA102.

## Kaj spregleda posamezna projekcija

Več smeri U ne more po svoje izbirati, koliko istih točk je v njihovih malih slojih Z. Če vse 265 točk postavimo v vrsto in pod vsako pišemo število malih slojev, ki jo vsebujejo, ima ta vrsta nenegativno varianco. Lokalno si lahko zastavimo nalogo, koliko parov malih slojev se sploh lahko sreča. Ključ je pri tem vsako ravnino normal oceniti iz vseh njenih smeri U.

Formalno naj bo na 265 točkah kape za vsako smer i iz U funkcija

    fᵢ = 1_{Zᵢ} − 62/265.

Pišimo D = 265⟨fᵢ,fᵢ⟩ = 62(265−62) ter za i≠j

    dᵢⱼ = 265⟨fᵢ,fⱼ⟩ = 265 |Zᵢ∩Zⱼ| − 62².

Vsota D po vseh i in dᵢⱼ po vseh urejenih parih različnih i,j je 265‖Σ fᵢ‖² ≥ 0. Enak izraz dobimo z obema velikima slojema skupaj, saj je njun centrirani indikator −fᵢ.

## Cena ene smeri

V ravnini normal imamo štiri smeri, kar imenujemo šop. Ob pogledu iz i dobimo tri vrstice x,y,z s skupnimi vsotami 102,101,62. Začnemo s ceno Cᵢ iz sedmih enačb po [MEJA](MEJA.md). Po vrsti za vsako vrstico velikosti n uporabimo 364v−n(729−n)/2 in 364h−n(729−n²), kjer sta v,h iz vh. Sledi 364 Σ_{i+j+k=0} xᵢyⱼzₖ − 121·102·101·62. Za vsako smer U je po njenih 364 šopih povprečje vsakega od teh izrazov nič.

Za neenačbe vzamemo najprej 1−364[max(x)≥41] in 1−364[max(y)≥42]. Nato izberemo v šestih skupnih koordinatah tri točke opazovanja. Vsote koordinat poimenujmo Sₓ,Sᵧ,S_z. Izbrani opazovalci v vrsticah X,Y,Z so po vrsti

    Sᵧ+S_z,   −Sᵧ,   −S_z,

v vsaki vrstici še s prištetim kSₓ za k=0,1,−1. Velikosti vrstic po modulu tri so 0,2,2. Zato se te točke ob spremembi skupnega izhodišča in strigu po zaporedni številki vrstice premaknejo natanko kot pripadajoče vrstice. Za prečni funkcional u dobimo odčitek vsote S iz razlike zadnjih dveh členov vrstice. Naj bo g odčitek izbrane točke, p velikost njenega nivoja, n velikost vrstice in B,C drugi vrstici velikosti b,c. V tem vrstnem redu uporabimo šest izrazov

    H, 243−H, R, ⌊n/2⌋(243−H)−R, J, min(b,c)(243−H)−J,

    H = 364p−121n,
    R = 1092 binom(p,2)−120 binom(n,2)−(n−1)H,
    J = 364 Σⱼ Bⱼ C₋g₋ⱼ−121bc.

Razlaga sledi [KROG pri Sencah](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/KROG.md) in [DVOJNISPOJ](DVOJNISPOJ.md). Pri H točka sama prispeva v vseh 364 smereh, vsaka druga v 121. Pri R vidimo par na nivoju izbrane točke običajno v 40 smereh, na eni premici z njo pa v 121. Odštejemo pare, ki izbrano točko vsebujejo. Pri J ima vsota nič vseh 364 pravokotnih smeri in vsaka druga 121. Zato so povprečja H,R,J po vrsti 243-kratniki indikatorja pripadnosti, števila notranjih sekant in števila prečnih parov skozi izbrano točko. Pri zasedeni točki sekant in prečnih parov ni, sicer uporabljajo disjunktna krajišča. Vseh šest povprečij je nenegativnih.

Za zadnje tri izraze označimo I=[x₁≡x₂ mod 3] in P=I[x₀≡1 mod 3]. Uporabimo

    364I−121,    364(1−I),    728I+1−1092P.

Po [FORMA102](FORMA102.md) je ΣI enaka 121 ali 364, ΣP pa je število projektivnih smeri z vrednostjo kvadratne forme 2 na tem prostoru, največ 81 oziroma 243. Od tod 3 ΣP≤2 ΣI+1. To utemelji tudi zadnji predznak. Ista trditev je del BREZT.

## Seštevanje cen

Naj šop L vidi m smeri U. Za vsako njegovo izbrano smer i iz U overitelj preveri

    Σ_{j∈L∩U} Cⱼ(L) + 418 m (D + 364 Σ_{j∈L∩U, j≠i} dᵢⱼ) < 0.

Delimo z m in seštejemo po vseh parih i,L, kjer je i v L. Vsaka cena Cⱼ(L) se je pojavila m-krat s faktorjem 1/m, torej je njena skupna vsota nenegativna. Vsaka smer i leži v 364 šopih in vsak urejen par različnih smeri določa natanko en šop. Zato preostanek postane

    418·364·265 ‖Σᵢ fᵢ‖² ≥ 0.

Leva stran sešteje nenegativni količini, desna zahteva strogo negativnost. Protislovje izključi U brez T.

## Mreže in ponovitev

Iz izbrane smeri U vzamemo vse mreže kot v FORMA102, brez T. Preostale smeri gredo po trojicah (xᵢ,yᵢ₊ⱼ,zᵢ₋ⱼ) za fiksen j in vse i. Pri V ali W preverimo pogoj za 102, pri U pa pogoje za oba velika sloja. Ker so tri vsote pri U različne, je vrstni red novega pogleda enoličen. Stari nivoji vrstic so zdaj stolpci. Zadnja celica tretje vrstice je |Zᵢ∩Zⱼ|. Permutacije treh nivojev so afine, zato normalizacija pri grids ohrani cene tudi v vseh prečnih pogledih.

    python -I -S -B -X utf8 majhni.py

[Potrdilo](majhni.json) vsebuje število mrež, 66 uteži ter edino trojico (1,1,418), kjer prva dva člena označujeta vsoto obeh velikih slojev. [Overitelj](majhni.py) uporablja samo cela števila in standardno knjižnico. Za m od 1 do 4 [preveri](rezultati/majhni.txt) po 1.485.390, 13.257, 13 in 0 mrež, skupaj **1.498.660**, največja vrednost je **−4.680.741**.

Nova je sestava centriranih indikatorjev Z s povprečenjem po vseh U in omejitvami oddaljenega Y. Ideja štetja incidence ter seštevanje različnih pogledov na isti šop sta iz sodelovanja s Sencami. Za iskanje sem uporabil NumPy, HiGHS preko SciPy in C++ za pripravo mrež. Za geometrijske vhode še vedno veljajo omejitve iz FORMA102.
