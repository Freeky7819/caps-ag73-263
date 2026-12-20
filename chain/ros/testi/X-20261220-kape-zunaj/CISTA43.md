# Največ 42 v oddaljeni 102 brez pregleda rez17

**Izrek.** Naj bo K 102-kapa v F₃⁶, ki ima s katerokoli 112-kapo največ 83 skupnih točk. Nobena hiperravnina ne vsebuje 43 ali več točk K. Ta pot nadomesti [STO_DVE](STO_DVE.md) §§3–4 in ne potrebuje omejitve 16 za sosednja sloja. Za prenos iz 101 tudi [STO_ENA](STO_ENA.md) §4 ni potreben. Dokaz ne uporablja P103.

## 1. Kateri stik bi moral obstajati

Izberimo sloj X velikosti a ≥ 43. Sosednja vzporedna sloja imata velikosti b ≥ c. Po klasifikaciji je X 45-kapa P z največ dvema izbrisoma. Vsak **drug** sloj ima do 40 točk. Za vzporedna uporabimo STO_ENA §2, za prečne pa §§1, 3 in 5 ter mešane pare pri 101 iz [DVE41](DVE41.md) §4. Če bi obstajala dva prepovedana sloja, bi lahko izbrisali točko zunaj njune unije velikosti do 90 in ohranili oddaljenost ter oba sloja. Logična odvisnost je samo od preverjanj pri 101. Meja za 102 iz STO_DVE se tu ne privzame.

[Overitelj cen](cista43.py) pokaže, da velja a=43 in da se X s kakim prečnim slojem velikosti **40** seka v **18** točkah. Predpostavimo namreč, da tega stika pri 43 ni. Za vsak a od 43 do 45 in vsak b od ⌈(102−a)/2⌉ do 40 uporabimo vse mreže layouts iz dopolni.py. Vsote prečnih smeri so do 40, pri 43 izpustimo še navedeni stik. Drugih omejitev za b,c ali velikosti njunih celic ni razen običajne meje 20. Prva vrstica je urejena. Pri drugi lahko po strigu izberemo predstavnika do cikličnega premika, za tretjo so vključene vse permutacije.

Uporabimo sam104.row iz [DVE](../X-20261219-kape-kompas/astra/DVE.md) **vedno z rich=False**. S tem dobimo momenta vsake vrstice, mešani člen, dve enačbi posebnih smeri in dve energijski meji iz [DOPOLNITEV](../X-20261219-kape-kompas/astra/DOPOLNITEV.md), odčitke težišč in pri a<45 še prazno težišče prvega sloja. Pri 43 upoštevamo tudi, da imata izbrisa isti odčitek v 19 posebnih in 21 drugih smereh. To sledi iz geometry v prag43.py, ker razlika izbrisov ni v množici manjkajočih razlik P.

Pri 44 k neenačbam dodamo intervale za devet opazovalcev iz fixed. Enačba o petih sekantah skozi izbrisano točko iz starejše DVE je napačna in je tu izpuščena. Pri b=29 in 35 ločimo d=0 ter d≠0 v smislu vektorskega odklona preostalega težišča. Uporabimo enako razčlenitev in istih 26 neenačb pri d=0 kot v popravku [STO_DVE §4](STO_DVE.md), le drugi par profilov. Oznaka −1 pomeni vejo brez razcepa. V [potrdilu](rezultati/cista43.json) so za vsako vejo profil, oznaka in cele uteži za E ter L. V [37 vejah](rezultati/cista43.txt) je preverjenih 110.716 cen, največja je −4.639.888.360. Nenegativno povprečje je nemogoče.

## 2. Kako dobimo vse 40-kape ob dani skupni celici

Naj bo A določena kapa v F₃⁴ velikosti a₀. V 40-kapi jo postavimo na nivo 0. Preostala nivoja označimo s S in B, pri čemer ima S manjšo ali enako velikost n. Pri enakih velikostih lahko za S vnaprej izberemo enega od nivojev. Morata biti kapi in B se mora izogniti −(A+S). Vsak strig prišteje v S poljuben vektor in v B nasprotnega. V S zato fiksiramo točko 0.

[stik40.cpp](stik40.cpp) dodaja točke S naraščajoče, takoj izloča tretje točke premic ter sproti odšteva prepovedane točke iz nabora za B. Ko je n dosežen, na enak način izbere vseh 40−a₀−n točk B iz preostanka. Če je v preostanku že prej manj točk, kot jih potrebuje katera koli nadaljnja velikost, se ustavi.

Uporabimo grupo G afinih avtomorfizmov A po affine iz stici42.py. Pri g∈G in izbrani točki s∈S normaliziramo sliki z odštevanjem g(s) v S in prištevanjem g(s) v B. To je skupna afina preslikava in dovoljen strig. Funkcija first pri dolžinah 2 do 5 opusti predpono le, če kakšna taka slika predpone da strogo manjši urejeni seznam. To ohrani vsaj leksikografsko najmanjši S vsake orbite. Če bi se zmanjšala njegova predpona, bi prva mesta urejene slike celega S dala kvečjemu ta manjši seznam.

Na koncu norm izbere najmanjši par slik po strigih. V left ostane po en predstavnik do G in strigov. V right vrnemo vse slike tega predstavnika pod G, z normalizacijo samo po strigih. Za presek dveh slojev v F₃⁶ sta striga neodvisna, saj imata v koordinatah mreže obliko (r,s,v) ↦ (r,s,v+ru+sw). Grupa G je skupna, zato jo za drugo os vedno v celoti razgrnemo.

## 3. Dva mogoča tipa in nobena dopolnitev

[os43.py](os43.py) uporabi izbrise dveh točk iz P do preverjenih simetrij iz few ter vse smeri in nivoje. Po primerjavi z 20 predstavniki 18-kap, obnovljenimi z lice18.classes, nastopata samo tipa 3 in 4 s štetjem od nič. Pri prvi osi zadoščajo predstavniki 43-kap do skupne grupe G, strigov in zamenjave sosednjih nivojev. Drugemu sloju dovolimo vse lege 40-kape iz §2 za n od 2 do 11, saj je na obeh preostalih nivojih skupaj 22 točk in na vsakem do 20.

[os43.cpp](os43.cpp) izvede pregled s Search::test iz [presek.cpp](presek.cpp), s ciljem 102, mejo 20 v posamezni celici in 45 na premici mreže. Potrebnih je 37 dodatnih točk. Uporabljamo isto izčrpno iskanje in preverjanje vsake priče za bližino kot v [REZULTATI](REZULTATI.md). Po najdeni priči mora morebitna oddaljena rešitev imeti zunaj nje vsaj 19 točk.

| Tip | Prva os | Druga os | Pari | Vozlišča | S pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 55 | 186.519 | 10.258.545 | 619.406.809 | 4.996.265 | 0 |
| 4 | 14 | 242.839 | 3.399.746 | 196.741.302 | 1.264.320 | 0 |

[Arhiv](rezultati/os43.txt) navaja po vrsti tip, indeks prve osi, število drugih osi, število primerov po prvem filtru, vozlišča, primere s pričo in odprte primere. S tem odpade zahtevani stik iz §1.

## Ponovitev

Iz te mape, po vhodih za 101, v x64 Native Tools za Visual Studio 2022 s Pythonom 3.12.

    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 os43.cpp
    python -I -S -B -X utf8 os43.py os43.exe 4
    python -I -S -B -X utf8 cista43.py

Koda os43.cpp vključi stik40.cpp in presek.cpp. Izid o 33 ali 44 mrežah dveh 40-kap ni vhod za ta dokaz.
