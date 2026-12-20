# Kape nad F₃ in mreže dveh smeri

## Izid

**D1 — DOKAZANO.** Če bi obstajala kapa iz D1 brez vseh 64 mrež, bi vsaka projektivna premica v prostoru njenih normal dobila strogo pozitivno celoštevilsko vrednost. Po seštevanju po vseh premicah je vsota teh vrednosti največ nič. Potrdila v mapi `D1` in spodnji dokaz določajo izračun do posameznega celega števila.

**D2 — NEODLOČENO.** Ob H1–H4 sem dokazal dve potrebni omejitvi za morebitno 264-kapo. V vsaki smeri velja \(r+s\le218\). V vsaj eni smeri velja \(r+s\ge201\) skupaj s strogo momentno neenakostjo iz razdelka 3. Za tako smer ostane 105 številskih profilov. Nobenega od njih s tem ne razglasim za izvedljivega. Protislovja za vse te možnosti niti protiprimera v obliki seznama točk nimam.

Predpostavke o vrednostih \(a(4),a(5),a(6)\) in enoličnosti 112-kape so iz naloge. Pri D2 sem H1–H4 obravnaval pogojno. Za D1 jih ne potrebujem. Razvrstitve kap v dimenziji 5 in drugih klasifikacij iz literature nisem uporabil. Model 112-kape sem sestavil in preveril računsko. Zunanjih rešitev, besedil in kode za ta problem nisem iskal.

## 1. Skupni argumenti

### 1.1 Momenti presekov

Pišimo \(d_n=(3^n-1)/2\). Če ima kapa v dimenziji \(n\) velikost \(N\), so vsote potenc velikosti vseh afinih hiperravninskih presekov

\[
 A_1=d_nN,\qquad
 A_2=A_1+2d_{n-1}\binom N2,\qquad
 A_3=A_1+6d_{n-1}\binom N2+6d_{n-2}\binom N3 .
\]

Vsaka točka leži v \(d_n\) hiperravninah. Skozi dve različni točki gre \(d_{n-1}\) hiperravnin. Vsake tri različne točke kape so afino neodvisne in ležijo v \(d_{n-2}\) hiperravninah. Sledi formula z razcepom urejenih dvojic in trojic po številu različnih točk.

Pri vrsticah mrež uporabljam celoštevilsko različico momentov. Za profil \(p=(p_i)\) vsote \(N\) naj bo \(b_j(p)=\sum_i(3p_i-N)^j\). Vsota \(b_j\) po vseh smereh je

\[
 B_2(n,N)=9A_2-3NA_1,\qquad
 B_3(n,N)=27A_3-27NA_2+6N^2A_1.
\]

Kadar je \(N\) deljiv s 3, uporabljam tudi \(S_j(p)=\sum_i(p_i-N/3)^j\). Vsota po smereh je \(B_j/3^j\).

| \(n,N\) | smeri | \(\sum S_2\) | \(\sum S_3\) |
|---|---:|---:|---:|
| 6, 102 | 364 | 21 318 | −109 650 |
| 7, 264 | 1 093 | 169 224 | −1 980 264 |

### 1.2 Štiri smeri v eni mreži

Smer je projektivna točka v dualnem prostoru. Beseda »premica« v nadaljevanju pomeni projektivno premico v tem prostoru, če ni izrecno navedeno drugače. Dve različni smeri določata eno premico s štirimi smermi. V koordinatah mreže so to \(i,j,j+i,j-i\). Sloji vseh štirih smeri so tri vrstice, trije stolpci in trojice obeh vrst cikličnih diagonal.

Skozi smer \(u\) gre \(d_{n-1}\) premic. Njihovi preostali člani razdelijo vse druge smeri na trojice. To sledi tudi s prehodom na kvocient dualnega prostora po \(\langle u\rangle\). Na posameznem sloju \(u\) te premice ustrezajo natanko vsem smerem znotraj sloja. Na vsaki premici je zaporedje treh velikosti celic v tem sloju profil preseka znotraj sloja, do permutacije. Zato se za ta sloj po vseh premicah seštejejo njegovi lastni momenti v dimenziji \(n-1\).

Vsaka permutacija treh nivojev nad \(\mathbb F_3\) je afina. Ponovna izbira koordinat permutira tudi obe diagonalni smeri in njune nivoje. S tem je preurejanje vrstic in stolpcev pri spodnjih izčrpnih pregledih upravičeno.

## 2. D1 — DOKAZANO

### 2.1 Razcep na 12 primerov

Naj bo \(w=\sum_{x\in X}x\) v \(\mathbb F_3^6\). Ker je \(102\equiv0\pmod3\), je \(u\cdot w=0\) natanko tedaj, ko so vsi trije preseki v smeri \(u\) enaki modulo 3. Res, za prvotne nivoje \(0,1,2\) dobimo \(n_1-n_2=0\) v polju in nato še enakost z \(n_0\). To lastnost označimo z \(Z(p)=1\).

Če je \(w=0\), imajo vse smeri to lastnost. To je potrdilo 00. Sicer je takih smeri 121, saj so v petdimenzionalnem vektorskem prostoru \(w^\perp\). Na njem je skupni ostanek enak vrednosti kvadratne forme

\[
 Q_X(u)=-\sum_{x\in X}(u\cdot x)^2,
\]

ker je \(-n_1-n_2\equiv n_0\). Ta forma se ne nanaša na profil Q iz priloge.

Za popolnost razcepa zadostuje diagonalizacija. Neničelna kvadratna forma nad \(\mathbb F_3\) ima vektor z neničelno vrednostjo, sicer je po polarizaciji tudi pripadajoča simetrična bilinearna forma nič. Izločimo enodimenzionalni prostor tega vektorja in nadaljujemo na ortogonalnem komplementu. Diagonalni koeficienti so 0, 1, 2. Po permutaciji je dovolj preizkusiti vseh 21 možnosti za števila posameznih koeficientov. `preveri_vse.py` za vsako prešteje vrednosti na \(3^5\) vektorjih, odstrani ničelni vektor in deli z dve. Dobimo natanko 11 različnih trojic števil smeri \((N_0,N_1,N_2)\). Program preveri enakost dobljene množice z glavami potrdil 01–11.

### 2.2 Kaj sešteva potrdilo

Naj bo \(L\) ena premica. Pišimo \(p_u\) za profil smeri \(u\in L\), \(m_{ui}\) za velikost njenega sloja \(i\) in \(R_{ui}\) za trojico celic v njem. Naj bo \(M_{ui,vj}\) presek slojev dveh različnih smeri na tej premici.

Potrdilo sestavi število \(F(L)\) iz naslednjih členov. Za vsako od prvih šestih funkcij \(f\) naj bo \(T_f\) navedena skupna vrednost oziroma zgornja meja.

| \(f(p)\) po vrstnem redu v datotekah | \(T_f\) |
|---|---:|
| \(S_2(p)\) | 21 318 |
| \(S_3(p)+5S_2(p)\) | −3 060 |
| \([p_0>40]\) | največ 1 |
| \(Z(p)\) | 121 |
| \(Z(p)[p_0\equiv1\bmod3]\) | \(N_1\) |
| \(Z(p)[p_0\equiv2\bmod3]\) | \(N_2\) |

V primeru 00 imajo zadnje tri funkcije uteži nič. Tretja vrstica uporablja pogoj iz D1 o največ eni hiperravnini z vsaj 41 točkami.

**Globalni in lokalni členi.** Za vsako \(f\) prištejemo

\[
 \alpha_f\left(91\sum_{v\in L} f(p_v)-T_f\right)
 +\sum_{u\in L}\beta_{p_u,f}
 \left(f(p_u)+121\sum_{v\in L\setminus\{u\}}f(p_v)-T_f\right).
\]

Za tretjo funkcijo so vse te uteži nenegativne. Pri enakostih so lahko poljubne. Premic je \(364\cdot121/4=91\cdot121\). Vsaka smer nastopi 121-krat. Vsota prvega oklepaja je zato \(91\cdot121(\sum_u f(p_u)-T_f)\). Za fiksni \(u\) je vsota drugega oklepaja po premicah skozi \(u\) enaka \(121(\sum_v f(p_v)-T_f)\). Celotni prispevek je največ nič.

**Momenti slojev.** Za \(j=2,3\) prištejemo

\[
 \sum_{u\in L}\sum_{i=0}^2
 \gamma_{p_u,i,j}\left(121 b_j(R_{ui})-B_j(5,m_{ui})\right).
\]

Po razdelku 1.2 je skupna vsota nič. Uteži za nivoje iste velikosti v istem profilu so enake.

**Vsote kvadratov.** Potrdilo da za vsako velikost sloja v profilu vektor \(X_{p,i}\) in za profil vektor \(Y_p\), oba s celimi koordinatami. Za \(x\in X\) označimo njegov nivo v smeri \(u\) z \(i(u,x)\) in pišimo \(z_u(x)=X_{p_u,i(u,x)}\). Naj bo

\[
 C_{uv}=102\sum_{x\in X}z_u(x)\cdot z_v(x)
 -\left(\sum_{x\in X}z_u(x)\right)\cdot\left(\sum_{x\in X}z_v(x)\right)
 +Y_{p_u}\cdot Y_{p_v}.
\]

Prvi člen za \(u\ne v\) je \(102\sum_{i,j} M_{ui,vj}X_{p_u,i}\cdot X_{p_v,j}\). Za \(u=v\) uporabimo \(102\sum_i m_{ui}\|X_{p_u,i}\|^2\). Vsako vsoto posameznega \(z_u\) določa že profil. Torej vse te člene na \(L\) poznamo iz mreže.

Od dosedanjega števila **odštejemo**

\[
 \sum_{u\in L} C_{uu}+242\sum_{\{u,v\}\subset L} C_{uv}.
\]

Vsota odštetih količin po premicah je \(121\sum_{u,v}C_{uv}\), pri čemer sta \(u,v\) v zadnji vsoti urejena in sta lahko enaka. Če je \(z(x)=\sum_u z_u(x)\) in \(\bar z=\frac1{102}\sum_x z(x)\), je

\[
 \sum_{u,v}C_{uv}=102\sum_{x\in X}\|z(x)-\bar z\|^2+
 \left\|\sum_u Y_{p_u}\right\|^2\ge0.
\]

Skupaj s prvima dvema skupinama členov smo dokazali

\[
 \boxed{\sum_L F(L)\le0.}
\]

### 2.3 Kaj je izčrpno preverjeno

`D1/linije.cpp` našteje mreže pod predpostavko, da noben par smeri nima mreže iz priloge. Uporablja samo naslednje omejitve in izbire koordinat.

1. Za vrstice izberemo smer z leksikografsko največjim profilom \(p=(a,b,102-a-b)\) med štirimi. Velja \(34\le a\le42\), \(\lceil(102-a)/2\rceil\le b\le\min(a,40)\). Drugi trije profili so največ \(p\) in imajo prvi člen največ \(r=\min(a,40)\). Zato je vsak njihov sloj velik od \(102-2r\) do \(r\).
2. Celice so med 0 in 20 po \(a(4)=20\). Vrstice uredimo po velikostih, pri enakosti še po padajoče urejenih trojicah celic. Stolpce lahko nato permutiramo tako, da je prva vrstica padajoče urejena.
3. Po izbiri prvih dveh vrstic \(A,B\) za vsako celico tretje vrstice \(C_j\) preverimo vse tri omejitve \(102-2r\le C_j+A_{j+h}+B_{j+2h}\le r\), kjer indekse računamo modulo 3. Zanke preverijo še vsoto tretje vrstice. Pri potrdilu 00 zahtevamo \(Z=1\) za vse štiri smeri.
4. Od vseh šestih parov smeri preverimo vse pare PP, PQ, QQ. Pri PQ je P v vrsticah. Funkcija `isbad` preizkusi vse izbire ustreznih prvih dveh nivojev. Pri enakem tipu upošteva še transpozicijo. Če je največja četverica na danem seznamu, to mrežo izpustimo.

Ta pregled lahko isto geometrijsko možnost obravnava večkrat. Zajame vsako premico morebitnega protiprimera. Za posamezno potrdilo `D1/preveri.cpp` na vseh ohranjenih matrikah izračuna \(F(L)\) po zgornjih formulah, preveri potrebne predznake in enakosti uteži ter zahteva strogo pozitivnost. Pri računanju z velikimi koeficienti nadzira prelive.

Glava `certNN.txt` vsebuje zastavico za \(w=0\), tri števila ostankov, število profilov ter dimenziji vektorjev \(X,Y\). Sledi šest \(\alpha_f\). Za vsak profil sledijo profil in šest \(\beta_{p,f}\), nato za vsak njegov nivo par \(\gamma_{p,i,2},\gamma_{p,i,3}\) in vektor \(X_{p,i}\), na koncu še \(Y_p\). Prazna vrstica lahko pomeni vektor dimenzije nič.

| Potrdilo | Primer ali \((N_0,N_1,N_2)\) | Najmanjši \(F(L)\) |
|---|---|---:|
| 00 | \(w=0\) | 9 987 439 477 420 |
| 01 | 121, 0, 0 | 591 390 071 480 264 |
| 02 | 40, 81, 0 | 9 379 030 998 298 |
| 03 | 40, 0, 81 | 536 673 641 702 148 |
| 04 | 67, 27, 27 | 18 298 063 526 280 |
| 05 | 13, 54, 54 | 36 407 533 531 403 |
| 06 | 40, 54, 27 | 1 202 048 628 571 |
| 07 | 40, 27, 54 | 31 469 563 747 565 |
| 08 | 49, 36, 36 | 8 223 491 772 719 |
| 09 | 31, 45, 45 | 7 783 184 263 844 |
| 10 | 40, 45, 36 | 4 871 198 248 736 |
| 11 | 40, 36, 45 | 10 967 341 943 658 |

Za 00 smo preverili 179 378 zapisov mrež. Za vsak drug primer smo preverili vseh 1 572 966 zapisov splošnega seznama. Skupaj je bilo 17 482 004 vrednotenj. Za vsako dejansko premico hipotetičnega protiprimera bi bilo torej \(F(L)>0\). To nasprotuje dokazani nepozitivnosti vsote in dokaže D1. Dokaz ne zahteva obstoja kape s predpostavkami iz D1.


## 3. D2 — NEODLOČENO

**DOKAZANO ob H1–H4.** Če v \(\mathbb F_3^7\) obstaja 264-kapa, ima smer s profilom \((r,s,t)\), za katerega velja

\[
 \boxed{201\le r+s\le218,\qquad
 -169224\, S_3(p)>1980264\,S_2(p).} \tag{1}
\]

Zgornja meja \(r+s\le218\) velja celo za vse njene smeri. Dokaz spodnje meje uporablja H2–H4. Za zgornjo mejo uporabimo H1 in H2. Oddaljenost se tu vedno nanaša na šestdimenzionalni sloj, identificiran s \(\mathbb F_3^6\).

### 3.1 Zakaj sploh nastopi stroga neenakost

V tej dimenziji pišimo \(D(p)=S_3(p)+12S_2(p)\). Po razdelku 1.1 je \(\sum D=50424\). Desna neenakost v (1) je enakovredna \(169224D(p)<50424S_2(p)\).

Če stroge neenakosti ni v nobeni smeri, mora povsod veljati enakost, saj se razlike seštejejo v nič. Edini profil z enakostjo je \((88,88,88)\). To preveri `preveri_vse.py` neposredno za vse urejene trojice vsote 264 z največjim členom do 112. To bi dalo \(\sum S_2=0\), kar je protislovje.

Med urejenimi profili vsote 264 s \(r\le112\) sta edina s strogo neenakostjo in \(t\ge64\) profila

\[
 p=(100,100,64)\quad\text{in}\quad p=(101,99,64).
\]

Pri \(t\le63\) je profilov s strogo neenakostjo 117. Pregled obeh trditev je dvodimenzionalna zanka v `D2/preveri7.cpp`.

Predpostavimo zdaj, da stroge neenakosti ni pri nobenem \(t\le63\). Izberemo smer \(u\) z enim od obeh zgornjih profilov. Skozi \(u\) gre 364 premic. Za tri druge smeri na vsaki premici naj bo \(W(L)\) vsota njihovih treh vrednosti \(D\). Nujno je

\[
 \sum_{L\ni u} W(L)=50424-D(p).
\]

Pokazal bom, da mora biti leva stran večja.

### 3.2 Podatki o Hillovi kapi

V `D2/preveri_hill.py` je 112 točk \(H\) zapisanih s števili od 0 do 728. Šest števk v trojiškem zapisu z vodilnimi ničlami da koordinate, od najpomembnejše do najmanj pomembne. Program neposredno preveri velikost, \(0\notin H\), \(H=-H\) in lastnost kape. Po dovoljeni enoličnosti 112-kape lahko te izračune prenesemo na katerokoli njeno afino sliko, če izhodišče prestavimo v sliko ničle.

Pri nivojih v vrstnem redu \(0,1,2\) je 56 smeri s preseki \((22,45,45)\) in 308 s preseki \((40,36,36)\). Prvih 56 označimo s \(S_H\) in jih imenujemo posebne smeri. Za točko \(x\) naj bo \(k(x)\) število posebnih smeri z \(u\cdot x=0\). Naj bo še

\[
 g(x,y)=\sum_{u\in S_H}
 \left([u\cdot x=u\cdot y]+[u\cdot x=u\cdot y=0]\right).
\]

Izčrpno so preverjene naslednje vrednosti, kjer je \(F=\mathbb F_3^6\setminus(H\cup\{0\})\).

* Na \(H\) je \(k=11\), na \(F\) je \(k=20\).
* Na diagonali ima \(g\) vrednost 67 za \(H\) in 76 za \(F\). Za različni točki iz \(H\) je \(g=22\). Na \(H\times F\) so vrednosti 13, 22 in 25.
* Obe neničelni normali vseh smeri iz \(S_H\) skupaj tvorita 112-kapo. Vsaka dva različna ničelna sloja teh smeri sekata \(H\) v skupno štirih točkah.
* Vsak neničelni \(x\) ima v \(H+H\) eno urejeno predstavitev, če je v \(H\), in 20, če je v \(F\).

Zadnji dve alineji bosta potrebni v razdelku 4.

### 3.3 Možni vrsti velikih slojev

Za smer iz razdelka 3.1 imata večja sloja velikosti \(N\in\{99,100,101\}\). Na vsaki premici skozi \(u\) označimo tri celice takega sloja s \(a\ge b\ge c\). Vse celice mreže so velike največ 45 po \(a(5)=45\).

**Oznaka D za oddaljen sloj.** Po H4 velja \(b\le41\) in po 364 premicah je vsota \([a\ge42]\) največ 1. Pri \(N=101\) po H3 iz \(a\ge43\) sledi še \(b\le39\).

**Oznaka T za bližnji sloj.** Po H2 ga lahko po afini preslikavi zapišemo kot \(H\) z izbrisanimi točkami in največ eno dodano točko. Postavimo \(d=113-N\). Če zunanje točke ni, smo izbrisali \(d-1\) točk. Če je, smo izbrisali \(d\) točk. Zunanja točka ne more biti 0, saj bi morali odstraniti vsaj eno točko iz vsakega od 56 nasprotnih parov.

Za navadno smer mora veljati
\[
 c\ge36-d,\qquad (a-40)_++(b-36)_++(c-36)_+\le1,
\]
kjer je \(x_+=\max(x,0)\). Razlog je začetni profil \((40,36,36)\) in največ ena dodana točka. Za posebno smer velja
\[
 22-d\le c\le23,\qquad b\ge45-d.
\]
Ker je \(d\le14\), ostane najmanjši sloj pri posebni smeri izvirni ničelni sloj. Če sta obe oznaki smeri številčno možni, preverjevalnik dovoli obe.

Naj bo \(I\) indikator posebne smeri, ki se po 364 premicah sešteje v 56, in
\[
 U=I\left((45-a)^2+(45-b)^2+2(22-c)^2\right).
\]
Vsak bližnji sloj izpolnjuje
\[
 11N\le\sum Ic\le11N+9,\qquad
 45(d-1)+22(d-1)^2\le\sum U\le45d+22d^2+76-26d. \tag{2}
\]

Prva ocena sledi iz \(k=11,20\). Za drugo naj bo \(B\subset H\) množica izbrisanih točk. Brez dodatka je vsota kvadratov enaka \(\sum_{x,y\in B}g(x,y)=45|B|+22|B|^2\), saj vsak kvadrat šteje urejene pare iz istega sloja, ničelni sloj pa šteje dvakrat. Z dodatkom \(z\) se prišteje \(76-2\sum_{x\in B}g(x,z)\). Za \(|B|=d\) leži ta popravek med \(76-50d\) in \(76-26d\). Spodnja meja v (2) velja, ker je pri \(12\le d\le14\) razlika obeh možnih spodnjih mej \(99-6d>0\). Zgornja meja pokrije oba primera.

### 3.4 Sedem celoštevilskih potrdil za spodnjo mejo

Za vsak sloj velikosti \(N\) v mreži imamo enakosti za \(b_2,b_3\) z vsotama \(B_2(6,N),B_3(6,N)\). Za večja sloja dodamo omejitve iz razdelka 3.3. To da sedem kombinacij, saj pri enakih velikostih lahko zamenjamo prva dva sloja.

V datotekah `dual*.txt` so zaporedoma celoštevilske uteži za naslednje količine.

1. Konstanta 1 s skupno vsoto 364.
2. Po vrsti za vsak sloj njegova \(b_2,b_3\) in pri T še \(I\).
3. Za velika sloja po vrsti vse zgornje meje. Pri D je to \([a\ge42]\), pri T pa \(U,-U,Ic,-Ic\).

Pri dveh enako velikih slojih iste oznake so uteži za par zapisane samo enkrat in uporabljene za oba. Uteži za zgornje meje so nepozitivne. Naj bo \(V(L)\) tako dobljena linearna kombinacija, \(R\) pa ista kombinacija ustreznih vsot in zgornjih mej. Po predznakih je \(\sum V(L)\ge R\).

`preveri7.cpp` za vsak primer izračuna najmanjšo vrednost \(m\) izraza \(10^7 W(L)-V(L)\) po dovoljenih mrežah. Zadošča prva vrstica v padajočem vrstnem redu in največja celica druge vrstice na prvem mestu. Slednje dosežemo z \(j\mapsto j+hi\), ki ohrani prvo vrstico. Pri enakih velikostih in enaki oznaki lahko za prvo vrstico izberemo tisto z leksikografsko večjo urejeno trojico celic. Tretjo vrstico pregledamo v vseh vrstnih redih. Izračun profilov ostalih treh smeri izloči tiste s presekom nad 112 in tiste, ki jih izključuje začasna predpostavka iz razdelka 3.1.

Zato bi moralo veljati
\[
 10^7(50424-D(p))\ \ge\ R+364m.
\]
Zadnji stolpec v tabeli je **desna minus leva stran**. Vseh sedem pozitivnih razlik da protislovje.

| Prva sloja | Vrsti | Preverjeni zapisi | Razlika |
|---|---|---:|---:|
| 100, 100 | DD | 5 964 525 | 134 480 596 058 |
| 100, 100 | TD | 10 212 061 | 292 603 939 443 |
| 100, 100 | TT | 4 371 109 | 194 971 011 536 |
| 101, 99 | DD | 11 781 811 | 103 274 508 896 |
| 101, 99 | TD | 9 609 171 | 32 795 979 101 |
| 101, 99 | DT | 10 794 278 | 311 780 331 834 |
| 101, 99 | TT | 8 880 069 | 203 784 137 266 |

To dokazuje, da je vsaj v eni smeri hkrati \(t\le63\) in izpolnjena stroga neenakost. Skupaj je bilo preverjenih 61 613 024 zapisov z morebitnimi oznakami.

## 4. Delni rezultat za D2 — DOKAZANO ob H1 in H2, da je povsod \(r+s\le218\)

### 4.1 Dve skoraj polni Hillovi kapi

Predpostavimo \(r+s\ge219\). Ker je \(r\le112\), je \(s\ge107\). Po H1 in dedovanju oddaljenosti sta oba velika sloja bližnja. Po H2 sta zato vsak v celoti vsebovana v 112-kapi.

V skupnih koordinatah vzporednih slojev naj bosta polni kapi po centriranju \(H,K\). Lahko ju centriramo z neodvisnima premikoma, če tretji sloj premaknemo za nasprotno vsoto premikov. S tem ohranimo pogoj o vsoti treh točk iz različnih slojev. Naj bosta dejanska sloja \(H\setminus B\) in \(K\setminus E\), kjer
\[
 d=|B|+|E|=224-r-s,\qquad 0\le d\le5.
\]
Za \(C\) vzemimo negativ tretjega sloja. Potem
\[
 |C|=40+d,\qquad C\cap((H\setminus B)+(K\setminus E))=\varnothing. \tag{3}
\]

### 4.2 Natančno število predstavitev pred brisanjem

Naj bo \(J=S_H\cap S_K,\ h=|J|\). Za neničelni \(x\) označimo z \(a(x)=[x\in H]+[x\in K]\) in \(j(x)=|\{u\in J:u\cdot x=0\}|\). Količini sta enaki za \(x,-x\). Število \(R(x)\) urejenih zapisov \(x=y+z\), \(y\in H,z\in K\), je
\[
 R(0)=2h,\qquad R(x)=16+4a(x)+3j(x)-h\quad(x\ne0). \tag{4}
\]

Za izpeljavo vzamemo \(\omega=e^{2\pi i/3}\). Za smer z normalo \(u\) se vsota karakterjev \(\omega^{u\cdot x}\) in \(\omega^{-u\cdot x}\) v \(x\) glasi \(3[u\cdot x=0]-1\). Vsota karakterjev po vseh 729 normalah je \(729[x=0]\), saj se po vsaki koordinati geometrijska vrsta izniči, kadar je koordinata neničelna. S tem dobimo inverzijo za indikator množice in s seštevanjem po parih tudi za \(R\).

Iz profilov Hillove kape je Fourierjev koeficient pri ničli 112, sicer \(4-27[u\in S_H]\), kjer pri smeri mislimo katerokoli njeno neničelno normalo. Če je \(T_H(x)=\sum_{u\in S_H}(3[u\cdot x=0]-1)\), da inverzija
\[
 T_H(x)=4+108[x=0]-27[x\in H].
\]
Za \(K\) velja enako. Množenje Fourierjevih koeficientov in inverzija dasta
\[
 729 R(x)=112^2+16(729[x=0]-1)-108(T_H(x)+T_K(x))
             +729\sum_{u\in J}(3[u\cdot x=0]-1).
\]
To je (4). Ker je \(K=-K\), sledi še \(|H\cap K|=2h\).

### 4.3 Pogoji za porazdelitev po 364 parih \(\{x,-x\}\)

V nadaljevanju je enota štetja projektivna točka \(\{x,-x\}\). Vsaki pripišemo \(a,j\), ustrezni \(R=16+4a+3j-h\) in število \(u\in\{0,1,2\}\) njenih članov, ki pripadajo \(C\). Pri \(a=2\) za potrebe štetja vedno postavimo \(u=0\), pripadajoče točke \(C\) pa knjižimo posebej.

Ker je \(J\) podmnožica projektivne kape, so vsake tri njegove smeri linearno neodvisne. Za \(k=0,1,2,3\) zato velja
\[
 \sum\binom jk=d_{6-k}\binom hk.
\]
Po podatkih o ničelnih slojih v razdelku 3.2 dobimo tudi
\[
 \sum a=112,\quad \sum a j=22h,\quad
 \sum a\binom j2=4\binom h2,\quad \sum [a=2]=h.
\]

Pregled omeji \(0\le j\le\min(h,20)\). Pri \(a>0\) je \(j\le11\). Če \(a<2\), je \(20-j\le56-h\), saj je točka zunaj vsaj ene od polnih kap. Pri \(a=2\) ustrezno velja \(11-j\le56-h\). Vedno je \(R\ge0\), pri \(a=2\) pa \(R\ge1\) zaradi zapisa \(x=(-x)+(-x)\).

Naj bo \(e\) število izbrisov v \(H\cap K\), šteto z večkratnostjo po obeh kapah. Pri \(a=2\) mora vsaka točka \(x\in C\) prekiniti pravkar omenjeni zapis, torej takih točk ni več kot \(e\). Ničla je možna le pri \(2h\le d\). Iz (3) sledi
\[
 \sum u\ge40+d-e-[2h\le d].
\]
En izbris prekine pri danem \(x\) največ en zapis, zato pri \(u>0\) nujno velja \(R\le d\).

Če sta v \(C\) oba člana para, je treba prekiniti \(2R\) zapisov. En izbris lahko prekine po enega za vsak predznak. Izbris skupne točke \(y\) tega ne more, ker bi \(y,y+x,y-x\) ležali v drugi kapi. Zato pri \(u=2\) velja \(2R\le2d-e\). Vsak izbris zunaj preseka lahko prekine zapise za oba predznaka pri največ 10 projektivnih točkah. Res, v drugi kapi mora biti par \(y+x,y-x\) z vsoto \(-y\). Po razdelku 3.2 je urejenih zapisov te vsote 20. Neurejenih je 10 in vsak določa par \(\{x,-x\}\). Tako dobimo omejitev
\[
 \sum_{u=2}\max(0,2R-d)\le10(d-e).
\]

### 4.4 Omejitve za velike vrednosti \(j\)

Za projektivne točke z \(a=0\) so množice \(S_H\cap x^\perp\) velike 20. Dve različni se sekata v največ osmih smereh. Za vsak \(u\in S_H\) namreč med \(x,y,x+y,x-y\) anihilira bodisi enega bodisi vse štiri. Če je velikost preseka \(b\), je zato vsota štirih velikosti \(56+3b\le80\).

Vzemimo poljubnih \(n\) takih točk in preštejmo incidence z \(J\). Naj bo \(s\) vsota njihovih \(j\), \(m_v\) pa število teh točk, ki jih anihilira \(v\in J\). Cauchyjeva neenakost in štetje parov dasta
\[
 s^2\le h\sum_{v\in J}m_v^2\le h(s+8n(n-1)). \tag{5}
\]
Preverjevalnik uporabi naslednje posledice.

* Če imajo vse izbrane točke \(j\ge v\), \(v\ge10\) in \(v^2>8h\), dobimo \(n\le\lfloor h(v-8)/(v^2-8h)\rfloor\). Če je \(n>0\), delimo (5) s \(s\ge nv\) in dobimo \(nv\le s\le h+8h(n-1)/v\).
* Za vsak \(t=11,\ldots,19\) je \(\sum_{a=0}(j-t)_+\) največ maksimum po \(0\le n\le308\) količine
\[
 \min\left(20n,\left\lfloor\frac{h+\sqrt{h^2+32hn(n-1)}}2\right\rfloor\right)-nt .
\]
Za dokaz vzamemo vse točke z \(a=0,\ j>t\). Največ 308 jih je, saj jih že \(H\) izloči 56.
* Če je največji \(j\) pri \(a=0\) enak \(m\), takšna točka obstaja in največ ena točka z \(a=0\) ima \(j>h+8-m\). To sledi iz meje osem za presek z izbrano točko, ki doseže \(m\). Točk z \(a=0\) je vsaj \(364-112\).

### 4.5 Kako je preverjeno protislovje

`D2/preveri_vsote.py` za vsak dovoljeni tip \((a,j,R,u)\) uvede nenegativno spremenljivko za njegovo pogostost. Zgornje pogoje zapiše kot \(Ax=b,\ Gx\le c\). Za vsak pregledani sistem je v `vsote.json` celoštevilska kombinacija vrstic z nenegativnimi utežmi ob neenačbah. Na levi dobimo same nenegativne koeficiente, na desni strogo negativno število. Tako je izključena že realna nenegativna rešitev.

Program pokrije vseh \(d=0,\ldots,5\) in \(h=0,\ldots,56\). Kjer je mogoče, hkrati obravnava vse \(e\) z uporabo \(e=d\) v spodnji meji za \(\sum u\) in \(e=0\) v zgornjih mejah ob dvojnih prekinitvah. Sicer razcepi po vseh \(e=0,\ldots,d\) in po potrebi še po vseh \(m=0,\ldots,20\). Oznaka −1 v ključu pomeni, da ustreznega razcepa ni. Za šest vrednosti \(d\) smo preverili po 57, 57, 57, 57, 77 in 457 potrdil, skupaj 762. S tem je (3) izključena in dokaz zgornje meje končan.


## 5. Kaj ostane odprto

**D2 — NEODLOČENO.** Za morebitno 264-kapo smo dokazali obstoj vsaj ene smeri, kjer je \(46\le t\le63\) in velja stroga neenakost (1). V tabeli so vsi celoštevilski kandidati za tako smer. Za vsak navedeni \(t\) vzamemo vse cele \(r\) v označenem intervalu in \(s=264-r-t\).

| \(t\) | \(r\) | \(t\) | \(r\) | \(t\) | \(r\) |
|---:|---|---:|---|---:|---|
| 46 | 109–112 | 52 | 106–112 | 58 | 103–109 |
| 47 | 109–112 | 53 | 106–112 | 59 | 103–108 |
| 48 | 108–112 | 54 | 105–112 | 60 | 102–107 |
| 49 | 108–112 | 55 | 105–112 | 61 | 102–105 |
| 50 | 107–112 | 56 | 104–111 | 62 | 101–104 |
| 51 | 107–112 | 57 | 104–110 | 63 | 101–103 |

`preverjanje.log` vsebuje vseh 105 trojic po vrsticah. Gre za omejitev glede ene izbrane smeri. V drugih smereh so lahko tudi profili, ki v tabeli niso navedeni.

Za zaprtje D2 bi zadoščalo izključiti pojav kateregakoli od teh profilov pri 264-kapi ob H1–H4. Manjka zlasti argument o sočasni izvedljivosti projekcij različnih smeri. Pri \(p=(101,101,62)\) sem na primer preizkusil lokalno optimizacijo z obema velikima slojema oddaljenima in celo z dodatnim pogojem \(r'\le101\) za vse druge smeri. V poskusu `mali.py` z omejitvijo za preseke najmanjših slojev in brez predpisane vsote točk je bila dobljena numerična spodnja meja približno 6 984 za cilj 51 438. Ta račun ni dal protislovja. Njegove realne spremenljivke so uteži za mreže. Iz njih ni mogoče sklepati na obstoj kape. Podobno tudi poskus z več profili v `d2far.py` ni dal potrdila. Teh poskusov ne uporabljam v dokazih.

Razlog za odprt del je vrzel v argumentu. Vsa izčrpna preverjanja, na katerih temeljijo zgoraj navedeni dokazani rezultati, so se zaključila na lokalnem računalniku. Nimam pripravljenega izčrpnega algoritma za še odprti del, ki bi mu bilo mogoče zanesljivo oceniti čas na večjem strežniku.

## 6. Ponovitev in vsebina paketa

V mapi s tem poročilom zaženemo

```text
python -u preveri_vse.py
```

Potrebna sta Python 3.9 ali novejši in prevajalnik C++17. Na uporabljenem računalniku je skripta `build.bat` nastavila okolje Visual Studio 2022 Build Tools. Na drugem računalniku z Windows bo morda treba v njej prilagoditi pot do `vcvars64.bat`. Na Linuxu skripta uporabi `c++` oziroma vrednost spremenljivke `CXX`. Preizkusil sem različico za Windows. Za samo preverjanje ni treba namestiti dodatnih paketov za Python. Skripta prevede tri programe v začasni mapi. Zahteva uspešen izhod vsakega procesa. Zadnja vrstica `OK` potrjuje D1 in navedena delna rezultata za D2.

* `D1/` vsebuje seznam mrež, generator, preverjevalnik in 12 celoštevilskih potrdil.
* `D2/` vsebuje samostojni pregled 112-kape, sedem datotek z utežmi in preverjevalnik za spodnjo mejo ter `vsote.json` in preverjevalnik za zgornjo mejo.
* `preverjanje.log` je celoten surovi izpis zadnjega zagona dokaznih programov.
* `iskanje/` vsebuje tudi izvorno kodo iskanja uteži in raziskovalnih poskusov. V `izpisi/` so shranjeni njihovi izpisi. Datoteka `ISKANJE.md` opisuje poti do uporabljenih potrdil in omejitve vmesnih poskusov. Velike začasne tabele se ustvarijo iz kode.

## 7. Povzetek

Časi v zadnjem stolpcu so časi ponovnega preverjanja po prevajanju, merjeni na AMD Ryzen 7 5700X z Windows 11 in Pythonom 3.12.10. Prevajanje vseh treh programov je skupaj trajalo približno 10,05 s. Uspešni numerični zagoni za iskanje potrdil so trajali skupaj približno 297 s za D1 in 56 s za delna rezultata D2. Te ocene zajemajo čase, ki so jih izpisali uspešni računski postopki, brez neuspešnih poskusov, razvoja in pisanja poročila.

| Trditev | Izid | Kako preverjeno | Čas preverjanja |
|---|---|---|---:|
| D1 | **DOKAZANO** | Neenakost za vsoto po premicah, 12 celoštevilskih potrdil, 17 482 004 vrednotenj | 8,89 s |
| D2 | **NEODLOČENO** | Dokazana omejitev (1). Preverjenih 61 613 024 označenih mrež in 762 sistemov za pare Hillovih kap. Ostane 105 kandidatov za izbrano smer | 3,45 s |


