# Kape s 104, 103 in 102 točkami v afinem prostoru nad F₃

**F1 — DOKAZANO.** Vsaka 104-kapa je vsebovana v 112-kapi.

**F2 — DOKAZANO.** Za vsako 103-kapo X obstaja 112-kapa M z |X ∩ M| ≥ 102.

**F3 — NEODLOČENO.** Za 102-kape z dvema nevzporednima prerezoma velikosti vsaj 41, ki imata vsaj 16 skupnih točk, dobim |X ∩ M| ≥ 100 za neki M. Preostanek sem zreduciral na dve končni družini in ju preveril delno. Odprtih je 6.350.787.657 položajev parov v spodnjem številčenju. Protiprimera nimam.

Datum lokalnega računa je 20. 12. 2026. Argument je računalniško podprt. Vse izpeljave in kodo sem pripravil za to nalogo. Iz vhodnih dovoljenj uporabljam a(4) = 20, a(5) = 45 in vsebovanost vsake kape v šesti dimenziji z vsaj 105 točkami v neki 112-kapi. To so premise iz [naloge](semena/naloga.md). Drugih rezultatov iz literature nisem uporabil. Tudi seznam petdimenzionalnih kap je bil sestavljen v tem računu. V repozitoriju sem prebral upravna navodila za slepo delo. Obstoječih raziskovalnih gradiv o problemu nisem pregledoval.

## 1. DOKAZANO — tri momentne identitete

Označimo s q število točk prostora in z n velikost kape. Za trojico prerezov (a,b,c) ene smeri pišem

```text
e = a²+b²+c²−ab−ac−bc
z = (3a−n)(3b−n)(n−3c)/2
Σ e = n(q−n)/2
Σ z = n(n²−q)/2 .
```

Obe funkciji sta simetrični. Za dokaz vzemimo kompleksni tretji koren enote ω, različen od 1, in F(u) = Σ_{x∈X} ω^{u·x}. Za u iz ene smeri velja F(u) = a+bω+cω² pri ustrezni oznaki ravni. Razvoj da |F|² = e in −Re(F³) = z. Vsota ω^{u·x} po vseh u je q za x = 0 in nič sicer, saj se pri neničelni koordinati pojavi faktor 1+ω+ω². Zato je vsota |F|² enaka qn. Vsota F³ je prav tako qn, saj za x+y+w = 0 v kapi nujno velja x = y = w. Odštejemo člena pri ničelni normali in združimo u z −u. To dokazuje obe identiteti. Število smeri je (q−1)/2.

Če je n tuj 3, izberimo t = (Σ x)/n v vektorskem prostoru nad F₃. Velikost prereza skozi t v vsaki smeri označimo s h. Ostala dva prereza sta skladna po modulu 3, saj je vsota projekcij x−t enaka 0. Takšni dve števili sta v trojici enolično določeni, ker n ni deljiv s 3. V šestih dimenzijah velja

```text
Σ(3h−n) = −n + 729 [t∈X] .
```

Vsaka točka razen t leži v 121 od 364 hiperravnin skozi t, ker njena razlika s t izniči 5-dimenzionalen prostor normal. Sama točka t leži v vseh.

## 2. DOKAZANO z izčrpnim računom — seznama prerezov

### Razsežnost 4

Točko (x₀,…,x_{m−1}) hranim kot celo število Σ xᵢ 3ⁱ z xᵢ v {0,1,2}. V kodi je `th[x][y]` tretja točka −x−y. Razred predstavim z enim seznamom točk.

Vsaka 4-dimenzionalna kapa z vsaj 15 točkami afino napenja prostor. V 3-dimenzionalnem prostoru ima vsaka od 13 smeri premic največ k/2 parov k-kape, saj se pari iste smeri ne morejo dotikati. Torej k(k−1)/2 ≤ 13k/2 in k ≤ 14. Zato lahko začnem s standardnim afinim ogrodjem 0,e₁,…,e₄ in zaporedoma dodajam vse dovoljene točke. Vsako iskano kapo lahko tako dobim po afini preslikavi ogrodja.

Program [stiri.cpp](stiri.cpp) po vsakem koraku odstrani afino ekvivalentne primere. [geom.hpp](geom.hpp) kot nujna pogoja za ujemanje para točk uporablja število parov enake smeri in število parov z enako tretjo točko. Pri vsaki točki uporabi še urejen seznam teh podatkov, zapisan kot celoštevilsko zgoščeno vrednost. Trk vrednosti lahko povzroči dodatno delo. Za izločitev je vedno potrebna dejanska obrnljiva afina preslikava, ki prenese vse točke na ciljno množico. Postopek `isos` izbira slike afino neodvisnega ogrodja med vsemi ustreznimi kandidati. Slika ogrodja določa preslikavo. V načinu za grupo poišče vse slike.

| Velikost | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| Razredi | 1.756 | 748 | 143 | 20 | 1 | 1 |

Surova [tabela točk](rezultati/stiri.txt) in [dnevnik](rezultati/stiri.log).

### Razsežnost 5

Za n = 40 in q = 243 mora neka smer z e > 0 doseči z/e ≥ (1600−243)/(243−40). To sledi iz vsote z in e, ker e = 0 pomeni tudi z = 0. Preizkus celih a ≥ b ≥ c ≥ 0, a ≤ 20, a+b+c = 40 da naslednje možnosti. Primeri v posamezni vrstici so podani z intervalom za b, c je določen.

| a | b |
|---:|---:|
| 16 | 16 |
| 17 | 16–17 |
| 18 | 15–18 |
| 19 | 15–19 |
| 20 | 15–20 |

Glej [izpis](rezultati/profili5.txt), razdelek 40. Vzporedni prerezi A,B,C so kape. Njihova združitev je kapa natanko tedaj, ko tretja točka nobenega para iz dveh različnih prerezov ni v tretjem prerezu. Koordinate v dveh plasteh lahko premaknemo neodvisno, ker preslikava (x,s) ↦ (Lx+u+sv,s) dovoljuje poljubna premika pri dveh različnih s.

Za a = 19,20 program [visoki.cpp](visoki.cpp) fiksira A in prebere vse razrede B. Linearni del za B gre skozi predstavnike po delovanju linearnih delov stabilizatorja A z leve. Slike standardnih baznih vektorjev izbiramo po vrsti, vsakič najmanjšega predstavnika orbite stabilizatorja že izbranih slik, zunaj njihovega razpona. Od 80·78·72·54 = 24.261.120 baz ostane 168.480 oziroma 8.424. Nato iz vseh dovoljenih mest za C izberemo vse c-kape. Glej [izpis](rezultati/visoki.log).

Za a = 16,17,18 najprej izbiramo C. Z delovanjem linearnih delov stabilizatorja A na vse urejene razlike točk C vzamemo najmanjšo možno oznako δ. Po premiku ima C točki 0,δ in nobena njegova urejena razlika ne more pod tem delovanjem postati manjša od δ. Program preizkusi vse take možnosti in za vsako ustrezno velikost izbere vse b-kape B iz komplementa −A−C. V [pet.cpp](pet.cpp) se B gradi po točkah. V [petb.cpp](petb.cpp) se iz dovoljenih točk odstrani ravno toliko točk, da ostane b točk brez premic. Če je treba izbrisati še k točk, mora biti točka na več kot k preostalih premicah izbrisana, saj so pari drugih točk na teh premicah disjunktni. Sicer razvejimo po prvem izbrisu na še nepokriti premici. Disjunktne premice dajo tudi neposredno spodnjo mejo za potrebno število izbrisov. Za več kot 64 premic se uporabi osnovno izbiranje. Vrstni red nalog je obrnjeni seznam predstavnikov z vsaj 16 točkami. [Prvi izpis](rezultati/pet_40_2_165.log) pokrije indekse 2–164, [drugi](rezultati/pet_40_165_913.log) indekse 165–912, prva dva indeksa pa že pokriva izračun za 20 in 19.

[vzorci.cpp](vzorci.cpp) združi sezname in za vsako kapo preizkusi vse dovoljene razširitve za eno točko, dokler novih razredov ni več. Vsaka večja kapa vsebuje 40-kapo, zato je to popolno. Spekter v tem poročilu pomeni večmnožico 121 profilov.

| Število točk | 40 | 41 | 42 | 43 | 44 | 45 |
|---|---:|---:|---:|---:|---:|---:|
| Afini razredi | 6.326 | 258 | 30 | 4 | 1 | 1 |
| Različni spektri | 4.467 | 44 | 4 | 1 | 1 | 1 |
| Razredi brez možne dodatne točke | 4.146 | 20 | 1 | 0 | 0 | 1 |

Glej [katalog](rezultati/katalog.txt), [izpis](rezultati/vzorci.log) in [kontrolo](rezultati/kontrola.log). V datotekah s40.txt do s45.txt je en profil zapisan kot 100a+b.

## 3. DOKAZANO — za 104 in 103 točke zadoščata dva prereza velikosti vsaj 41 s skupnim prerezom velikosti vsaj 16

V tem razdelku pomeni velik prerez vsaj 41 točk. Predpostavimo, da nobena dva nevzporedna velika prereza nimata 16 skupnih točk. Naslednji račun da protislovje za obe velikosti. Uporablja [dokaz.py](dokaz.py), [koeficiente](rezultati/dual.json) in [celoštevilsko preverbo](rezultati/preveri.log).

### Meja za vsoto pozitivnih prispevkov

V smeri izračunamo celo število g. Koeficienti so izbrani za štetje, njihovo veljavnost zagotavljajo identitete iz 1. razdelka in končni preizkus neenačb.

```text
n = 104    g = z − 15e + 9(3h−n) + 32
n = 103    g = 16z − 255e + 144(3h−n) − 17
```

Skupna vsota G je za n = 104 enaka 47.736 + 6.561 [t∈X], za n = 103 pa −100.845 + 104.976 [t∈X]. Pri obeh je vsaka smer z g > 0 velika v vsaj eni plasti, kar program preveri za vse številčne profile. Naj bo P vsota pozitivnih g.

Izberimo poljubno podmnožico pozitivnih smeri in v vsaki vse velike plasti. Naj bo m njihovo število, s vsota velikosti in w število urejenih parov različnih izbranih plasti iste smeri. Če rₓ šteje izbrane plasti skozi x, velja za s = nj+r, 0 ≤ r < n

```text
nj(j−1) + 2jr ≤ Σ_{x∈X} rₓ(rₓ−1) ≤ 15(m(m−1)−w).
```

Leva meja sledi, ker je pri fiksni vsoti minimum dosežen, ko se celi rₓ razlikujejo največ za 1. Premik enote z večjega na manjšega pri razliki vsaj 2 vsoto zmanjša. Desna meja prešteje urejene pare skozi skupne točke. Vzporedni pari nimajo skupnih točk.

Postopek `dp` združi profile z enakim številom k velikih plasti in isto vsoto njihovih velikosti l. Uporabi največji g v posamezni skupini, po potrebi le med g do danega praga. Za vsako skupino doda nič ali več kopij prispevka (k,l,k(k−1)) k (m,s,w). Za dano stanje obdrži največjo vsoto prispevkov g. Prekinitev pri prvi kršitvi neenačbe je varna, ker bi več kopij vsebovalo nedovoljeno podmnožico. Neenačba velja tudi za vsak začetni del poljubno urejene dejanske izbire. Ni potrebno, da ima vsaka pot v tabeli geometrijsko realizacijo.

Za n = 104 dobimo P ≤ 26.433, čeprav mora biti P ≥ G ≥ 47.736. S tem je trditev razdelka za 104 dokazana.

### Pri 103 točkah obstaja pozitivna smer

Če t∈X, je G > 0. Če t∉X, upoštevajmo kvadratno formo Q(u) = Σ_{x∈X}(u·(x−t))² v F₃. Njena vrednost je n−h modulo 3. Velja Q(−u) = Q(u). Vsaka taka forma se diagonalizira. Če ni ničelna, ima vektor z neničelno vrednostjo, saj sicer polarizacija da ničelno bilinearno formo. S projekcijo vzdolž tega vektorja na pravokotni komplement odcepimo en kvadrat in ponovimo. Deljenje z 2 je v tem polju dovoljeno.

Za štetje vrednosti forme začnemo s številčnostmi (1,0,0). Dodajanje spremenljivke z diagonalnim koeficientom d∈{0,1,2} spremeni število pri i v staro število pri i plus dvakrat staro pri i−d. Po šestih korakih odstranimo ničelni vektor in razpolovimo. Dobimo 13 možnih trojic F = (F₀,F₁,F₂) za smeri.

Če bi bili vsi g ≤ 0, za vsako trojico vzamemo celi števili u,v iz potrdila ter L = 10⁷. Za vsako ostankovno vrednost j izračunamo maksimum

```text
wⱼ = max (L g − u e − v (3h−n))
```

po vseh profilih z g ≤ 0 in n−h ≡ j. Nujno bi bilo L G ≤ u Σe − vn + Σ Fⱼ wⱼ. Funkcija `qcert` preizkusi vseh 13 trojic. Za vsako je leva stran strogo večja, najmanjša razlika je 49.992.201 v navedenem merilu. To zagotovi pozitivno smer.

### Lokalno štetje za najmočnejšo pozitivno smer

Izberimo smer z največjim g = g₀ in njene tri plasti A,B,C velikosti a ≥ b ≥ c. Ostane 25 številčnih profilov. Ob omejitvi g ≤ g₀ dobimo iz iste tabele zgornjo mejo U za P−g₀. Celoten izpis jo označi s `P-rest`.

Pišimo prostor kot F₃⁵ × F₃. Vsaka od 121 smeri v prvem faktorju razdeli A,B,C na trojice velikosti X,Y,Z. V preostalih 363 smereh dobimo po tri profile, ki jih pred urejanjem zapišemo kot

```text
H[j,i] = X[i] + Y[i+j] + Z[i−j]       (i,j modulo 3).
```

To so vse normale z dano neničelno omejitvijo na prvi faktor, saj lahko dodamo poljuben večkratnik zadnje koordinate. Vrednosti i lahko permutiramo afino, kar v F₃ da vseh šest permutacij. Zato X uredimo. Ciklični premik Y se odpravi s preštevilčenjem j in nasprotnim premikom Z. Pri Y zadoščata oba vrstna reda do cikličnega premika, Z pa teče skozi vse urejene trojice. Vsaka celica ima največ 20 točk.

Za X in za Y pri b ≥ 40 vzamemo profile, ki se pojavljajo v ustreznem katalogu. Pri b < 40 zadoščajo vse številčne možnosti. Vsak H[j,i] je največ 45 in vsak g(H[j]) največ g₀. Če je H[j,i] ≥ 41, mora biti X[i] ≤ 15, in pri b ≥ 41 tudi Y[i+j] ≤ 15. To sledi iz predpostavke na začetku razdelka.

Za dovoljen primer naj bo K vektor šestih števil

```text
K = (e(Y), z(Y), e(Z), z(Z), Σⱼ e(H[j]), Σⱼ g(H[j]))
p = Σⱼ max(0,g(H[j])) .
```

Za vsoto K po 121 smereh dobimo v prvih petih komponentah točne vrednosti iz 1. razdelka. Pri prvih štirih uporabimo q = 243 in velikosti b ter c, pri peti pa Σe za q = 729 zmanjšamo za e(a,b,c). Zadnja komponenta je vsaj −100.845−g₀. Označimo dobljeni vektor s T.

Za vsak od 25 primerov potrdilo poda vektor celih števil λ z λ₆ ≥ 0. Za vsako možno X izračunamo

```text
m(X) = min (10⁷ p − λ·K)
```

po vseh dovoljenih Y,Z. Spekter z manjkajočim X je nemogoč. Sicer za števila nastopov s(X) v vsakem spektru A velja

```text
10⁷ U ≥ 10⁷(P−g₀) ≥ λ·T + Σ_X s(X)m(X).
```

V vseh preostalih spektrih je zadnja količina strogo večja od prve. To so pozitivne razlike v vrsticah `pair` v [izpisu](rezultati/preveri.log). Začetna predpostavka je tako izključena tudi za 103 točke.

Koeficiente sem iskal z linearnim programom. Preizkus shranjenih koeficientov ne rešuje linearnega programa. Oblikuje vse potrebne vrstice, vrednosti v majhnih tabelah računa s celimi števili, skalarne produkte in razlike pa s Pythonovimi celimi števili. Popolnost tukaj pomeni vse številčno dovoljene možnosti po opisanih nujnih pogojih. Če dovolimo tudi neuresničljive možnosti, se dosegljivi minimum lahko le zniža.

## 4. DOKAZANO z izčrpnim računom — lepljenje dveh nevzporednih prerezov

Med pari dveh velikih prerezov s skupnim prerezom D velikosti d ≥ 16 izberemo par z največjo vsoto velikosti. Zapišimo velikosti kot a ≤ b. Po afini zamenjavi koordinat je prostor F₃⁴ × F₃². Prvi prerez je na prvi osi in drugi na drugi osi. Na izhodišču je D, na preostalih dveh mestih prve osi sta P₁,P₂, na drugi pa Q₁,Q₂.

### Popolnost položajev

[jedra.cpp](jedra.cpp) vzame vsako petdimenzionalno kapo iz kataloga in vseh 121 smeri. Za vsako od treh ravni z d ≥ 16 preslika prerez na predstavnika D iz razsežnosti 4. Koordinato z neničelnim koeficientom v normali lahko znotraj vsake ravni izpusti, ker jo preostale koordinate in raven enolično določajo. Isto afino preslikavo štirih koordinat uporabi na drugih dveh ravneh. Vse druge izbire ujemanja dajejo avtomorfizmi D.

Pri enem paru zunanjih množic odstranimo prosto izbiro zamika (P₁+v,P₂−v) in njune zamenjave. Za zamik vedno lahko dosežemo 0 v večji množici. Preizkusimo vse take zamike in pri izenačenju oba vrstna reda. Vsi zamiki na obeh oseh se neodvisno realizirajo z (x,s,t) ↦ (x+sv+tw,s,t). Vsako os lahko tudi neodvisno pomnožimo z −1.

Pod grupo D se ohrani po en predstavnik orbite in seznam vseh njenih različnih normaliziranih slik. Za par orbit vzamemo eno sliko prve in vse slike druge, saj lahko obe hkrati preslikamo z istim avtomorfizmom D. Osi lahko zamenjamo, zato je dovolj trikotnik parov orbit z diagonalo. Datoteka [jedra16.txt](rezultati/jedra16.txt) ima vrstice D z indeksom in točkami ter vrstice A z velikostjo orbite. Za vsako sliko sledi dolžina prve zunanje množice in zaporedje točk obeh množic.

| d | 16 | 17 | 18 | 19 | 20 | Skupaj |
|---|---:|---:|---:|---:|---:|---:|
| Položaji pri a,b ≥ 41 | 3.595.855 | 31.589.132 | 72.853.652 | 156 | 3.750 | 108.042.545 |

Številke so velikosti preiskanih seznamov. Med njimi so lahko medsebojno ekvivalentni položaji. [kontrola.py](kontrola.py) jih ponovno sešteje iz velikosti orbit.

### Štiri preostale celice in omejitve

V celici (s,t) z obema koordinatama neničelnima izločimo vsa mesta −p−q s p∈P_{−s} in q∈Q_{−t}. Preostala kandidata v različnih celicah povežemo, če je njuna tretja točka že na oseh. Če sta v isti vrstici, je treba preveriti ustrezni P, v istem stolpcu ustrezni Q, pri nasprotnih celicah D. Izbrane točke ne smejo vsebovati obeh krajišč nobene take povezave. Znotraj celice zahtevamo kapo. S tem zajamemo vse pogoje. Tri projekcije iz štirih zunanjih celic z vsoto 0 morajo biti enake, ker ima vsaka koordinata na izbiro samo 1 in 2.

V štirih celicah je potrebnih R = n−a−b+d točk. Vsaka ima največ 20 točk. Vsaka nasprotna dvojica celic skupaj z D leži v še eni hiperravnini skozi D. Ta ima največ a točk, saj bi večja skupaj z drugo osjo izboljšala izbrani par. Podobno ima vrstica skozi P velikosti vsaj 16 največ b točk skupaj s P, stolpec skozi Q velikosti vsaj 16 pa največ a skupaj s Q. Če je ustrezna celica na osi manjša, uporabimo 45.

[iskanje.hpp](iskanje.hpp) od teh mej odšteje že prisotne točke na oseh. Za vsak razrez štirih celic v dva para mora biti vsota obeh zgornjih mej vsaj R. Za posamezno celico i vzamemo tri meje za pare, ki je ne vsebujejo. Vsaka druga celica nastopi dvakrat, zato je za i potrebnih vsaj R minus polovica vsote teh treh mej, zaokroženo navzgor.

V nadaljevanju je vsako rezanje drevesa zgornja meja ali potreben pogoj.

- Disjunktni prepovedani pari zahtevajo po en izpust. Disjunktne premice v celici prav tako.
- Funkcija `cover` razdeli del kandidatov na disjunktne klike velikosti od 2 do 4 v grafu prepovedanih parov. Iz vsake vzamemo največ eno točko. Pri preostalih posamičnih kandidatih po celicah uporabimo mejo 20 in disjunktne premice. Že izbrane točke prištejemo posebej.
- Če zgornja meja zadostuje, izberemo krajišče prepovedanega para in preiščemo obe možnosti, vključitev in izpust. Pri vključitvi izbrišemo vse sosede in mesta, ki bi skupaj z izbrano točko in že sprejeto točko iste celice tvorila premico.
- Ko ni več prepovedanih parov, podobno razvejimo ob še mogoči notranji premici. Premica z dvema že sprejetima točkama je bila izločena ob vključitvi druge. Če ni več ovir, je celotna preostala množica skupaj s sprejetimi točkami in osema kapa W. To se še neposredno preveri z `iscap`. Velja X ⊆ W za vse rešitve tega lista. W je lahko večja od ciljne kape in lahko presega katero od izbirnih omejitev za X.

### Končna preverjanja

**F1 — DOKAZANO.** [spoji.cpp](spoji.cpp) pri |W| ≥ 105 uporabi dano premiso. Pri |W| = 104 preveri vsako točko prostora zunaj W, dokler ne najde možnosti razširitve. Če take točke ne bi bilo, bi se W zapisala v [spoj104.txt](rezultati/spoj104.txt). Datoteka je prazna. [Celoten zagon](rezultati/spoj104.log) je imel 1.864.115.972 vozlišč in 16.216.370 končnih listov, ki so dosegli prag. Ker je 104-kapa, vsebovana v W, vsebovana tudi v utemeljeni 112-kapi, to zapre F1.

**F2 — DOKAZANO.** Pri |W| ≥ 104 izberemo poljubno 104-podkapo, ki vsebuje X, in uporabimo F1. Pri |W| = 103 je W = X. Najprej preverimo neposredno razširljivost. Če te ni, [blizu.cpp](blizu.cpp) za vsako zunanje mesto z izračuna število parov točk X s tretjo točko z. Če je tak par en sam, postane z dovoljeno po izbrisu enega njegovega krajišča. Za isto izbrisano točko poiščemo dve takšni različni mesti in še preverimo, da njuna tretja točka ni v preostalih 102 točkah. S tem dobimo 104-kapo s 102 točkama iz X. Po F1 je v 112-kapi.

Iskanje dveh mest je zadosten preizkus. Če ga program ne potrdi, izpiše list za dodatno obravnavo. [Izhod](rezultati/spoj103.txt) je prazen, [dnevnik](rezultati/spoj103.log) vsebuje 2.822.663.994 vozlišč in 37.890.108 listov. Meja 102 je zato dokazana za vse 103-kape. Za oddaljenost bi bilo treba imeti največ 83 skupnih točk.

**F3, omejeni primer — DOKAZANO.** [oddaljena.cpp](oddaljena.cpp) preišče iste pare za cilj 102. Če se 102-kapa razširi do 103, ima po močnejši F2 vsaj 101 skupno točko z neko 112-kapo. Če lahko po izbrisu ene točke dodamo dve, nastane 103-kapa s 101 točko iz X. Od teh je vsaj 100 v isti 112-kapi. [Dnevnik](rezultati/spoj102_41.log) vsebuje 4.222.155.376 vozlišč in 76.789.176 listov. [Izhod za nadaljnjo obravnavo](rezultati/spoj102_41.txt) je prazen. Tukaj je bila predpostavka o paru prerezov velikosti vsaj 41 bistvena.

V treh dnevnikih ima vrstica `total` zaporedoma število položajev na vhodu, število po prvi diagonalni meji, po mejah velikosti, po notranjih premicah, po prirejanju na nasprotnih celicah, po korenskem prekritju s klikami, število doseženih končnih listov in število vseh klicev rekurzije. Listi se lahko prekrivajo.

## 5. DOKAZANO — zmanjšanje preostanka za 102 točki

V tem razdelku uporabljam [dokaz102.py](dokaz102.py) in [celoštevilska potrdila](rezultati/dual102.json). [Preverjanje](rezultati/preveri102.log) je končalo vseh 74 primerov. Naj bo a največja velikost posameznega prereza kape X. Za vzporedna prereza označimo velikosti z b ≥ c.

**Če je a ≥ 41**, obstaja prerez te največje velikosti, ki se s kakšnim drugim prerezom velikosti vsaj 40 seka v vsaj 16 točkah. Za protislovje privzemimo nasprotno za vse prereze velikosti a. Pri vsakem profilu (a,b,c) tvorimo iste trojice prečnih smeri H kot v 3. razdelku. Zahtevamo H[j,i] ≤ a in prepovemo H[j,i] ≥ 40 ob X[i] ≥ 16. Ko je b = a, dodamo enako prepoved ob Y[i+j] ≥ 16. To je način `general`.

Za a od 41 do 45 in vsak b od ⌈(102−a)/2⌉ do a dobimo protislovje z dvema izjemama, kjer je potreben še en korak. Pri a = 41 ostane samo (41,38,23), pri a = 42 samo (42,39,21). Če je takšen profil sploh mogoč, morajo vse smeri, ki dosežejo isti globalni maksimum a, imeti prav ta profil, saj so ostale že izključene. V načinu `last` torej za vsako vrstico H z maksimumom a zahtevamo tudi minimum c. To izključi oba primera. Vrstici `last` v izpisu se logično uporabita po vrsticah `general` za isti a.

Če bi imel drugi prerez tudi vsaj 41 točk, bi veljal že rešeni primer iz 4. razdelka. Preostane urejen par, v katerem je prva plast velikosti 40 in druga velikosti a ≥ 41. Vsi nadaljnji prerezi skozi D imajo velikost največ 40, saj sicer dobimo dva velika prereza s presekom vsaj 16. Ista meja velja za druge prereze, ki v vsaj 16 točkah sekajo izbrani prerez velikosti a. Drugod je zgornja meja a.

**Če je a ≤ 40**, iz momentov dobimo Σ(z−15e) = 13.770 > 0. Preizkus celih trojic pri največ 40 pokaže, da sta edina pozitivna profila (40,40,22) in (40,39,23). Če prvega ni, fiksiramo drugega ter prepovemo dve vrednosti 40 v isti vrstici H. Način `none` da protislovje. Tako obstaja smer (40,40,22).

Izberemo njeni 40-kapi A in B. Obstaja prečna hiperravnina s 40 točkami, ki seka ti dve plasti v vsaj 17 in 16 točkah v nekem vrstnem redu. Da to dokažemo, v H prepovemo celico z vrednostjo 40, če sta X[i] in Y[i+j] obe vsaj 16 in je njuna vsota vsaj 33. Uporabimo oba popolna seznama spektrov 40-kap.

Ker je 102 deljivo s 3, je v vsaki smeri trojica ostankov velikosti po modulu 3 bodisi konstantna bodisi so vsi trije ostanki različni. Pri v = Σ_{x∈X} x je projekcija u·v razlika druge in tretje velikosti. Če je v = 0, imajo vsi profili enake ostanke znotraj trojice. Če je v ≠ 0, je smeri z različnimi ostanki 364−121 = 243. Izhodiščna smer (40,40,22) ima enake ostanke. To da načina `zero` in `nonzero`. Pri obeh je protislovje.

### Kako preveriti ločitvene neenačbe za F3

Za vsak dovoljeni primer X,Y,Z izračunamo

```text
K = (e(Y), z(Y), e(Z), z(Z), Σⱼ e(H[j]), Σⱼ z(H[j]), δ).
```

Zadnje število δ v zadnjih dveh načinih šteje prečne smeri z različnimi ostanki, drugod je 0. Vsota K po 121 smereh je predpisani vektor T. Prve štiri vrednosti dajo momenti za B,C, naslednji sta 31.977−e(a,b,c) in 493.425−z(a,b,c). Zadnja je 243 le v načinu `nonzero`, sicer 0.

Potrdilo poda vektor w za K in funkcijo f na profilih X, v zadnjih dveh načinih še funkcijo l na profilih Y. Kjer l ni uporabljena, je enaka 0. Za dejansko rešitev mora veljati

```text
w·T + min_S Σ_X S(X) f(X) + min_T' Σ_Y T'(Y) l(Y)
    ≤ 121 max_{dovoljeni X,Y,Z} (w·K + f(X) + l(Y)).
```

Minimuma tečeta po dejanskih spektrih ustrezne velikosti. Neenačba nastane s seštevanjem 121 lokalnih zgornjih mej in neodvisnim zmanjšanjem levih dveh vsot. V vseh 74 primerih je leva stran strogo večja. Skripta preveri to neposredno s celimi števili. Pri načinu `none` je dodatno upoštevan le spekter A. Postopek ne sklepa iz numeričnega sporočila o neizvedljivosti.

### Dve družini za strežnik

Pri maksimumu 40 na prvo os postavimo prečno 40-kapo H. Na drugo os postavimo tisto izmed A,B, kjer je presek večji, in ta presek je D. Ostali dve plasti na prvi osi imata velikosti y in 40−d−y, kjer je 16 ≤ y ≤ d. Ker se štiri hiperravnine skozi en 4-prostor izven njega razdelijo brez prekrivanja, je vsota njihovih velikosti 102+3d. Pri največji velikosti 40 to izključi d = 20. Torej 17 ≤ d ≤ 19.

Med preostalimi vrsticami je ena vzporedna 40-kapa in ena 22-kapa, kar določi potrebni vsoti zunanjih celic. V [streznik.hpp](streznik.hpp) sta ti vsoti r in v. Če sta zunanja para (x,r−x) in (y,v−y), potem meje za stolpca omejijo x+y, diagonalne meje pa x−y. Označimo intervala z [L,U] in [D,T]. Program poleg neposrednega preizkusa mej uporabi 2x∈[L+D,U+T] in 2y∈[L−T,U−D]. To sledi s seštevanjem in odštevanjem oblik. Za zagotavljanje popolnosti je v tem delu potrebna samo nujnost teh pogojev.

[server.cpp](server.cpp) pri fiksnem predstavniku označene prve osi obravnava vse normalizirane slike druge osi. [Neodvisni seštevek](rezultati/kontrola.log) je dal naslednje obsege.

| Skupina | d = 16 | d = 17 | d = 18 | d = 19 | d = 20 | Skupaj |
|---|---:|---:|---:|---:|---:|---:|
| 40 in največji prerez ≥ 41 | 62.149.146 | 371.791.838 | 664.311.271 | 167.178 | 584.304 | 1.099.003.737 |
| Največji prerez 40 | 0 | 992.735.252 | 4.258.227.451 | 76.127.000 | 0 | 5.327.089.703 |

**F3 — NEODLOČENO.** Skupaj je 6.426.093.440 položajev. Preverjeni so ostanki 0,1,2,3 modulo 1024 in ostanek 5 modulo 128. Ti deli so disjunktni. Skupaj so pokrili 25.101.928 + 50.203.855 = 75.305.783 položajev oziroma približno 1,172 %. V njih ni bilo nerešenega lista. [Prvi izpis](rezultati/nadaljuj4.log) in [drugi izpis](rezultati/meritev128.log) sta shranjena skupaj s podrobnimi dnevniki v [izracun](izracun/). Razvojnih pilotov pri seštevku nisem upošteval.

Za dokončen pozitiven izid F3 je treba preveriti še 6.350.787.657 položajev brez nerešenega lista ali vsakega takega rešiti posebej. Če se izpiše posamezna 102-kapa, bo treba zanjo še dokazati bližino ali oddaljenost. Sam neuspeli poskus zamenjave točke ne pomeni oddaljenosti.

## 6. Ponovitev, viri in časi

Vsi izvorni programi, vhodno besedilo in surovi izpisi so v tej mapi. [Evidenca](EVIDENCA_DATOTEK.md) loči dokazne programe od razvojnih poskusov. V [seznamu](SEZNAM.txt) so poti in velikosti. Za prenos je v isti mapi arhiv `F123-vse.zip`. Strežniški arhiv `F3-streznik.zip` vsebuje samo nadaljevanje, vhod in navodila. Izračuna na tujem strežniku nisem zagnal.

Uporabil sem AMD Ryzen 7 5700X, Windows, MSVC 14.43 prek VS Build Tools 2022, Python 3.12.10, NumPy 2.2.6 in SciPy 1.16.3. Za preverjanje priloženih koeficientov in tabel v glavni mapi zadoščajo ukazi

```sh
python dokaz.py
python dokaz102.py
python kontrola.py
```

Za celo ponovno sestavo v sveži podmapi je pripravljen `python ponovi.py`. Glavne korake sem izvedel posamično, vključno s preverjanjem potrdil v ločenem zagonu. Skripte za celotno ponovitev v enem kosu nisem dodatno poganjal. Če bi želeli koeficiente generirati na novo, uporabite `python dokaz.py make` in `python dokaz102.py make` v ločeni kopiji. Uspeh ponovnega iskanja koeficientov ni pogoj za preverbo obstoječih potrdil. Pri prevajanju naj ostanejo vključeni vsi `assert`.

Za preostanek po razpakiranju manjšega arhiva na Linuxu z g++ in OpenMP uporabite

```sh
python3 nadaljuj.py --niti 64 --deli 16
python3 nadaljuj.py --preveri --deli 16
```

Podrobnosti so v [STREZNIK.md](STREZNIK.md). Ta zagon zaradi enostavnega štetja znova pregleda tudi že preverjenih 1,172 %. Vhod je zavarovan s kontrolo enakosti datoteke. Linuxovih ukazov nisem meril. Na osmih lokalnih nitih je 1/128 celote trajala 51,5594 s. Linearna ocena za celoten strežniški del pri enaki hitrosti je 6.600 s oziroma 1 h 50 min. Idealno deljenje na 64 enako hitrih niti bi pomenilo okrog 14 minut. Za načrtovanje bi predvidel 20–60 minut na 64 hitrih nitih in najprej izmeril en del. To je ocena, odvisna od procesorja, sočasnih opravil in porazdelitve težjih primerov. Izhode pošlji kot celotno mapo `izracun/`.

Skupni pripravljalni izračuni so trajali 2,46 s za razsežnost 4, 9,17 s, 191,55 s in 430,06 s za tri dele razsežnosti 5 ter 56,03 s za poravnavo presekov. Nekateri zagoni so se časovno prekrivali. Čas združevanja kataloga ni bil merjen ločeno. Ponovno preverjanje potrdil F1 in F2 skupaj je trajalo 4,38 s, potrdil F3 pa 12,58 s. Neodvisno branje in kontrola shranjenih objektov sta trajala 3,47 s. Spodnji časi zajemajo samo glavno iskanje po parih. Pri F3 prištevam pet disjunktnih delnih meritev.

| Trditev | Izid | Kako preverjeno | Čas računanja |
|---|---|---|---:|
| F1 | **DOKAZANO** | Momentne identitete, incidenca, vsi pari in preverba razširitve | 290,47 s |
| F2 | **DOKAZANO** | Celoštevilska potrdila, vsi pari in preverba razširitve ali zamenjave | 427,36 s |
| F3 | **NEODLOČENO** | Zaključen primer dveh prerezov ≥ 41 s presekom ≥ 16, pregledanih še 75.305.783 položajev | 750,94 s |

## 7. Stanje datotek

V repozitoriju sem uporabil svojo novo lokalno mapo `ros/testi/X-20261220-neodvisno-f123/`. Obstoječih raziskovalnih datotek nisem spreminjal. Commita, potiska in PR nisem naredil. Celoten seznam prilagam v [SEZNAM.txt](SEZNAM.txt). Lokalni izpis iz mape naloge je

```text
git status --short -- .
?? ./
```
