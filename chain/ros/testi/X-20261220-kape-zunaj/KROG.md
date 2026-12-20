# Ko so opazovalci vse smeri T

Raziskovalno nadaljevanje po predregistraciji. V hipotetični 265-kapi v F₃⁷ štejemo smeri s profili T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64). Njihovo skupno število označimo z N. Smer je projektivni razred neničelnega funkcionala.

**Če je vsaj ena T**, da [krog.py](krog.py) ob spodnjih predpostavkah naslednje tri implikacije. To še ne izključuje 265-kape.

| Največji dovoljeni sloj | Preverjenih mrež | Najmanjša razlika v potrdilu | N vsaj |
|---|---:|---:|---:|
| 104 | 736.210 | 840.540.316 | 64 |
| 103 | 669.262 | 153.713.690 | 72 |
| 102 | 562.560 | 163.895.830 | 75 |

## Predpostavke

1. Ni profila z drugim slojem nad 102 in ni kritičnega profila iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md) s prvim slojem nad 102. Glej tudi Astrin [ISTA](https://github.com/Freeky7819/vmes-lab/blob/cd8d7367a146a3597ab16e29052671f71ccd5b3f/ros/testi/X-20261219-kape-kompas/astra/ISTA.md).
2. V vseh štirih profilih je vsak sloj velikosti 102 oddaljen. Uporabimo [STO_DVE](STO_DVE.md) in [DVE41](DVE41.md), vključno z razdelkom 4. Vsak tak sloj ima v vseh prerezih skupaj največ eno hiperravnino z vsaj 41 točkami in nobene z več kot 42. Tu je pomembna predpostavka o **vseh** pojavitvah, tudi za smeri, ki po vrstnem redu sledijo prvi kritični.
3. Pri 103 je v vsakem prerezu dovoljena unija hill in one iz [meja.py](../X-20261219-kape-kompas/astra/meja.py), pri 104 pa hill. To sta običajna vhoda P103 s PRESEK in vsebovanje pri 104. Zgornja meja za največji sloj v tabeli je posebna predpostavka vsake vrstice.

## Šop

V dvojni projektivni geometriji vsaka premica skozi smer T določa en šop štirih smeri. T oblikuje vrstice mreže G, njene tri plasti zapišemo kot A,B,C v skupnih šestih koordinatah. Presek z nivoji 0,1,2 poljubnega prečnega funkcionala u da tri trojice x,y,z z vsotami 102,102,61. Preostali trije pogledi imajo vrstice

    (xᵢ, yᵢ₊ᵣ, zᵢ₋ᵣ)   za i ∈ F₃ pri r = 0,1,2.

To so tri vzporednice v vsakem od treh razredov premic v mreži. Če je nov pogled T, tudi sam določa ceno na tem šopu. Število vseh pogledov T v šopu je m. Število vseh pogledov iz četverice zmanjšano za ena je b, enako za vsak izbor T v njem.

Za x vzamemo padajočo ureditev. Vse permutacije treh nivojev so afine. Z zamenjavo A in B lahko zahtevamo, da je padajoča ureditev y leksikografsko največ x. V prvi in drugi vrstici lahko neodvisno izberemo ciklični premik, saj se premika razširita do afine funkcije številke vrstice. To da do dve možnosti za y, za z pa pustimo vse ureditve. Vsaka prečna premica z vsoto nad 102 je pregledana z rob. Za vsako smer ponovno preverimo veljavnost njenega profila in pri četverici tudi njenega sloja 102.

## Cena

Kot v MEJA naj bosta v,h kvadratni in kubični izraz iz vh. Po vseh 364 normalah v F₃⁶ imata povprečje nič izraza

    364v − n(729−n)/2,     364h − n(729−n²).

Vzamemo vsoto prvih dveh vrstic ter posebej tretjo. Peta enačba ima levo stran 364 Σ xᵢyⱼz₋ᵢ₋ⱼ − 121·102²·61. Povprečje je nič, ker ničelna vsota točk iz treh vrstic ni dovoljena, vsak neničelni vektor pa ima 121 pravokotnih normal. Prva neenačba ima levo stran 2−364([max x≥41]+[max y≥41]). Povprečje je nenegativno po DVE41.

Preostalih sedem neenačb opazuje C. V njem izberemo za opazovalca vektor vsota(C)+i·vsota(A)+j·vsota(B). Njegov nivo je g=c+ia+jb, pri čemer so a,b,c tukaj razlike zadnjih dveh velikosti celic pripadajoče vrstice po modulu 3. Izbira je afino smiselna zaradi velikosti vrstic po modulu 3. Za s=z_g veljajo

    H(g) = 364s − 121·61
    R(g) = 1092 binom(s,2) − 120 binom(61,2) − 60 H(g)
    J(g) = 364 Σ xᵢ y₋ᵢ₋g − 121·102².

Njihova povprečja so 243-kratniki indikatorja zasedenosti, števila notranjih sekant ter števila parov iz A,B, ki z opazovalcem tvorijo premico. Za R uporabimo 40 normal za dve neodvisni razliki in 121 za eno, pri čemer odštejemo pare s krajiščem v opazovalcu. Od tod nenegativna povprečja H, D=30(243−H)−R in F=102(243−H)−J. Pri zasedenem opazovalcu ni sekant. Sicer vsaka notranja sekanta porabi dve različni točki in vsak prečni par eno iz vsake vrstice, brez ponavljanja.

Uporabimo D₀₀,F₀₀,D₁₀,H₁₁,H₂₀,H₂₁,H₂₂, vsakič prišteto še vrednost z zamenjanima indeksoma, tudi za enaka indeksa. Tako so cene neodvisne od vrstnega reda A,B. Skupni predznak u in afini premiki nivojev rezultata ne spremenijo, saj se g preoblikuje kot nivo tretje vrstice, pogoji za vsoto nič pa se ohranijo.

## Seštevanje

Celoštevilske uteži v CENE imajo po petih enačbah samo nenegativne vrednosti. Za vsako mrežo in vsak primeren vrh overitelj preveri strogo pozitivnost

    m·10⁹·(364b−t) − vsota cen vseh m pogledov T,

kjer je t po vrsti 62,70,73. Izberemo vsak dejanski šop skozi vsaj eno T natanko enkrat. Njihove cene se po vsakem opazovalcu T seštejejo v nenegativno število. Vsak opazovalec ima 364 šopov in vsako drugo smer iz četverice vidi natanko enkrat. Po seštevanju sledi 364·(število T)·(N−1−t)>0. Celost N da tabelo.

    python -I -S -B -X utf8 krog.py
