# Osamljeni veliki rez bi moral imeti nemogočega soseda

**Kandidat za računsko podprt izrek.** Naj bo K 103-kapa v F₃⁶, torej množica brez treh različnih točk z vsoto nič. Bližnja pomeni, da ima z neko 112-kapo vsaj 84 skupnih točk, oddaljena pa, da ima z vsako največ 83. Ob spodnjih klasifikacijskih vhodih velja

> Če kakšna afina hiperravnina vsebuje vsaj 43 točk K, je K bližnja.

Prejšnji pogoj iz [DVE](../X-20261219-kape-kompas/astra/DVE.md) je potreboval dve smeri. Za oddaljeno zato odslej ostaneta **a ≤ 42 in b ≤ 41** za vsak padajoče urejen profil (a,b,c). Omejitev na b je iz [ZNAK103](../X-20261219-kape-kompas/astra/ZNAK103.md). P103 bi zahteval izključitev še vseh kap s takimi profili. Iz tega koraka samega to ne sledi.

## Vhodi

Uporabljam DVE iz #262, tudi dodatek z [rezultatom #263](../X-20261219-kape-sence/znotraj/REZULTATI.md). To vključuje predhodnike, navedene tam, med drugim enoličnost 45-kape P in razvrstitev od 42 naprej v petih razsežnostih. Za pokritje vseh 41-kap uporabim še [DOPOLNITEV](../X-20261219-kape-kompas/astra/DOPOLNITEV.md), razdelek o 44 histogramih, zlasti Thackerayjev izrek 6.3 in tabelo 2, popolnost računske priloge ter identifikacijo modelov v tipi41.py. Teh objavljenih vhodov nisem dokazoval na novo. Iz [#264](../X-20261219-kape-pogledi/DOKAZ.md) uporabim samo generatorje modelov in predstavnikov izbrisov. Dopolnitev 104, P103 in sedemdimenzionalne meje niso predpostavke.

V oddaljeni kapi vzemimo največji sloj A velikosti 45−d ≥ 43. Po DVE je d bodisi 0 bodisi 2. Pri d=0 je b od 29 do 34 ali 36, pri d=2 od 30 do 39. V vseh 363 prečnih smereh je vsak sloj velik največ 41. V obeh sosedih A so vsi štirirazsežni rezi veliki največ 16.

## 1. Kateri prečni sloj sploh potrebujemo

Za eno od 121 smeri v A opazujemo tri načine razširitve normale do smeri v F₃⁶. Skupaj pokrijejo vseh 363 prečnih smeri natanko enkrat. V mreži X z vrsticami x,y,z so prečni sloji sestavljeni iz celic xᵢ, yⱼ, z₋ᵢ₋ⱼ za vseh devet parov i,j po modulu 3.

[cena.py](cena.py) uporabi prav mreže in količine E,L iz sam104.base(t,True) v DVE za t=(a,b,c). Mrežo zavržem, če kateri od vnosov y,z presega 16. Po DVE imajo koordinate E vsoto nič in L nenegativno vsoto po 121 mrežah, tudi po izbiri normaliziranih dvigov. Če v t ni dveh velikosti, ki sta neničelni po modulu 3, funkcija sama izpusti del fixed.

Za prag h štejem n prečnih slojev velikosti 41 z xᵢ ≥ h v trenutni mreži. Če je po vseh mrežah takih slojev manj kot k, ima zadnja dodana koordinata k−1−121n nenegativno vsoto. [Cene za h=0](rezultati/cena.json) in [cene za h=16](rezultati/skupaj.json) so cele, pri L in zadnji koordinati nenegativne. Na vsaki dovoljeni mreži je skalarni produkt strogo negativen. [Preverjeni maksimumi](rezultati/cena.txt) dajo naslednje minimume spodnjih mej po profilih.

| a | Prečnih slojev 41 vsaj | Med njimi s presekom z A velikosti vsaj 16 |
|---:|---:|---:|
| 45 | 49 | 49 |
| 43 | 35 | 25 |

Sloje štejemo z večkratnostjo, tudi če sta dva vzporedna. Za nadaljevanje je dovolj en sam iz zadnjega stolpca. Imenujmo ga B.

## 2. Dejanska skupna celica

Izberemo koordinate F₃² × F₃⁴. Prva vrstica je A, prvi stolpec B.

    X   Y   Z
    U   a   b
    V   c   d

Male črke zdaj označujejo proste celice. Velja 16 ≤ |X| ≤ 18. Vsaka izmed U,V,a,b,c,d ima največ 16 točk.

1. [modeli.py](modeli.py) iz tagged.models vzame pet modelov, vse vrstice podatki41.txt, vse enojne izbrise iz Δ in predstavnike četveric izbrisov iz P. Doda **tudi (20,20,1)** po istem postopku kot tipi41.allhist, vseh 198 postavitev. Pri 41 ima težišče koordinato −∑x, zato pri centriranju prištejemo ∑x. Po odstranitvi dobesedno enakih množic ostane 9.033 zapisov. Lokalne oznake sekant pospešijo iskanje linearnih preslikav. Izločitev se zgodi samo ob preverjeni obrnljivi linearni preslikavi celotne množice na drugo. Omejitev števila poskusov lahko ohrani dodatne predstavnike. Tako dobimo [278 modelov](rezultati/modeli.txt), po enega v vsaki vrstici s 41 bajti v šestnajstiškem zapisu. Potrebujemo pokritje, ne njihove medsebojne neekvivalence.
2. [kriz.py](kriz.py) uporabi types in cut iz stici42.py za A ⊆ P. Pri |X| ≥ 16 se je X nujno razvil iz 18-celice P. Dobimo 29 predstavnikov X z vsemi pari preostalih polnih sosedov do neodvisnega striga in zamenjave. Za vsak par naštejemo še vse izbire preostalih izbrisov. V B pregledamo vse smeri vsakega modela in vse dovolj velike celice T s preostalima nivojema do 16. Za pripetost zahtevamo dejansko afino identifikacijo T z X. Ujemanje podpisa samo ne zadošča. Dobimo 14.352 združljivih pojavitev pred zlivanjem.
3. Identifikacije in grupe dobimo po postopku v DVE. Vsaka celica X afino razpenja ves F₃⁴, saj 3-ravnina dopušča največ 9 točk kape. Vsaka identifikacija T → X se od prve razlikuje za element afinega stabilizatorja G množice X. Tako pri prvem paru Y,Z zadošča po en predstavnik do G, pri drugem U,V pa razgrnemo **vse** slike po G. Premik Y za v in Z za −v nastane s strigom po indeksu stolpca. Analogno je strig U,V po indeksu vrstice neodvisen. Tudi zamenjavi sta neodvisni. Funkcija canonical upošteva premike, ki v prvo množico postavijo 0, saj najmanjši zapis vsebuje 0. Afina preslikava skupne celice deluje na vse štiri sosede hkrati.

## 3. Zunanje točke kot priče

[presek.cpp](presek.cpp) najprej iz a,b,c,d po vrsti odstrani −(Z+V), −(Y+V), −(Z+U), −(Y+U). Par kandidatov v dveh celicah je v sporu, če njegovo premico zaključi točka na oseh. Za ab,ac,ad,bc,bd,cd so ustrezne celice U,Y,X,X,Z,V. Pri celicah v isti vrstici skupna premica mreže dopušča največ 36 ali 39 točk po zgornji meji za b iz uvoda. Preostale pare omejimo z največ 41 skupaj s celico na osi.

Potrebujemo še 103−|A|−|B|+|X| točk. Funkcija walk razveji na vključitev in izključitev ene točke. Ob vključitvi izbriše vsa mesta v sporu in tretje točke premic z že izbranimi točkami v isti celici. V possible omejimo velikosti posameznih celic in parov, tudi vsoto dveh disjunktnih parov. Ob zasičenju odstranimo preostale kandidate v zasičenih celicah. V cover pohlepno razdelimo preostanek na klike grafa sporov. V posamezni kliki lahko vzamemo največ eno točko. Ko je klik že dovolj, se štetje lahko konča brez izločitve.

Prvi zadetek uporabimo za iskanje 112-kape M. V prvi vrstici vzamemo vsa mesta, ki jih ne izključujejo njene notranje sekante. Med točkami zunaj prve vrstice izberemo tisto z največ sekantami zadetka. Skoznjo zrcalimo prvo vrstico, nato tretjo zapolnimo z mesti, ki jih dopuščajo prečne sekante obeh vrstic. To je samo način predlaganja M. Funkcija iscap neposredno preveri velikost 112 in vse pare. Če predlog ne bi uspel, bi ostal primer odprt.

Po uspehu pri **istih oseh** ponovimo celotno iskanje od korena, tokrat z zahtevo vsaj 20 točk zunaj M, saj 103−83=20. Prištejemo že zunanje točke na oseh. Tudi zunaj M uporabimo zgornjo mejo s klikami. Če mora vsaka nadaljnja točka ležati zunaj M, omejimo seznam nanje. Zato pri drugi preiskavi ne moremo izgubiti oddaljene kape. Vsak zadetek v tej preiskavi bi ostal odprt.

| Prva vrstica | Pari leg | Po prvih mejah | Vozlišča | Primeri s preverjeno pričo M | Odprto |
|---:|---:|---:|---:|---:|---:|
| 45 | 65.172 | 64.860 | 5.890.874 | 6.224 | 0 |
| 43 | 2.607.619 | 2.606.054 | 163.649.174 | 789.936 | 0 |

[Arhiv](rezultati/kriz.txt) ima indeks skupne celice, število izbrisov v P, števili levih in desnih možnosti ter pet številskih stolpcev tabele. Prvi dve fazi sta dali nasprotni zahtevi glede obstoja B. To izključi oba primera.

## Ponovitev

Iz te mape, Python s standardno knjižnico in prevajalnik C++17. Preizkušeno z MSVC v x64 Native Tools za Visual Studio 2022.

    python -I -S -B -X utf8 cena.py
    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    python -I -S -B -X utf8 kriz.py presek.exe 3

Za GCC je predvideno `g++ -O3 -std=c++17 -mpopcnt presek.cpp -o presek` in nato `python3 -I -S -B -X utf8 kriz.py ./presek 3`. Zadnja številka določi število delovnih procesov. S ponovnim generiranjem modelov, leg in ponovnim prevodom istega jedra sem dobil enakih vseh 31 vrstic. To sta izvedbi istega dokaza. Za neodvisni pregled so najpomembnejši popolnost vhodov za 41, hkratno delovanje stabilizatorja, razpored šestih omejitev in ponovitev od korena po prvi priči.

## 4. Dodatek po predregistraciji za 42 ob 41 ali 42

**Lema.** V oddaljeni 103-kapi imata poljubna dva nevzporedna sloja velikosti 42 in vsaj 41 presek velikosti največ 15.

Po razdelkih 1 do 3 je v vsaki smeri največ 42, v drugi največji plasti največ 41. Uporabimo še a(4) = 20 in razvrstitev petrazsežnih 42-kap iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md). [stik.py](stik.py) iz vseh predstavnikov izbrisov treh točk iz P in iz Δ ter posebej iz vseh 278 modelov velikosti 41 zgradi **vse** reze velikosti vsaj 16. Pri združevanju skupne celice in pri strigih velja isti dokaz kot prej. Vključen je tudi primer velikosti 20. Pri obeh oseh se partnerja združita le, kadar ju povezuje nazorno preverjena afina preslikava. Za prvo os ohranimo po enega do stabilizatorja skupne celice, za drugo ponovno razgrnemo slike pod celotnim stabilizatorjem. Tudi ko sta obe osi iste velikosti, tega drugega koraka ne izpustimo.

Isto jedro presek.cpp uporabi oznaki 4242 in 4241. V vsaki od štirih celic je zdaj dopustnih 20 točk. Vzporedno s slojem velikosti 42 je dopustnih največ 41, sicer do 42. Pred iskanjem lahko uporabimo že prej preverjeno 112-kapo M istega bloka in neposredno zahtevamo vsaj 20 točk zunaj nje. Če ta poskus najde zadetek, se račun začne znova brez te zahteve. Če prvi način gradnje priče ne uspe, poskusimo še rekonstrukcijo iz 56 malih slojev iz #263. Tudi tu pred uporabo vsake M funkcija iscap prešteje vseh 112 točk in preveri odsotnost premic. Zato niti domneva o težišču niti enoličnost rekonstrukcije nista potrebni za veljavnost izključitve.

| Osi | Pari leg | Po prvih mejah | Vozlišča | Primeri, zaprti s pomočjo M | Odprto |
|---|---:|---:|---:|---:|---:|
| 42,42 | 3.587.111 | 3.587.104 | 83.246.377 | 1.767.204 | 0 |
| 42,41 | 24.034.378 | 24.022.354 | 597.464.847 | 11.611.660 | 0 |

[Arhiv](rezultati/stik42.txt) začne z indeksom celice, vrsto para, začetkom bloka v prvem seznamu, velikostjo celice in obema dolžinama seznamov v bloku. Sledi pet zadnjih stolpcev tabele. Predvajanje s prevedenim programom iz te iste veje

    python -I -S -B -X utf8 stik.py presek.exe 42 4

## 5. Dodatek za dva 41-sloja s presekom natanko 15

Po predlogu Astre na tabli poženem enak postopek tudi za dve 41-kapi, tokrat z **natanko 15 skupnimi točkami**. Nobeden od predstavnikov ni vnaprej izločen. Uporabljam največ 42 točk v vsaki hiperravnini iz prvega izreka. Za ta izračun ne potrebujem razdelka 4.

Način 15 v stik.py na novo naredi razrede celic s 15 točkami. Prvi dve mesti oznake 4141 sta velikost prvega sloja, zadnji dve velikost drugega. V mreži je treba izbrati še 103−41−41+15 = 36 točk. Tudi v tem primeru je skupna celica večja od vsake 3-kape, zato ima polno afino razsežnost štiri. V jedru pri 4141 omejimo vsoto na vsaki premici mreže na 42, v posamezni celici je dovoljenih 20. Prejšnjih prepovedi na presekih ne uporabimo.

[Izpis](rezultati/stik15.txt) pri 140 predstavnikih skupne celice da 220.158.210 parov leg, 220.155.000 jih vstopi v preiskovanje. Ob 222.931.654 vozliščih je 97.946 primerov zaprtih s pričo M in nič primerov odprtih. En blok s 741 pari leg sem v prvem zagonu ponovil posebej, ker njegov izpis ni bil zapisan v skupni dnevnik. Celotni overitelj zbira vrnjene rezultate po vrstnem redu vhodov, vključno s tem blokom.

    python -I -S -B -X utf8 stik.py presek.exe 15 3

## 6. Sklep za 103 točke po predregistraciji

Preostali par za presek velikosti vsaj 16 je 41,41. Uporabimo dokaz razdelka 4 z obema osema iz iste popolne zbirke 41-kap. Omejitve so enake kot v razdelku 5, tokrat je treba izbrati 21+|X| točk. [Izpis](rezultati/stik41.txt) obsega 2.128 blokov, 159.943.558 parov leg, 159.782.093 po prvih mejah, 4.281.594.484 vozlišč, 73.091.423 primerov s pričo M in **nič odprtih**. Tri manjkajoče vrstice prvega dnevnika (celica, začetek bloka) = (8,74), (98,0), (113,0) sem dobil s ponovitvijo teh blokov.

    python -I -S -B -X utf8 stik.py presek.exe 41 5

**P103 ob navedenih vhodih.** Če bi obstajala oddaljena 103-kapa, bi po prvih treh razdelkih imela a ≤ 42 in b ≤ 41 v vsaki smeri. [GOSTA103, različica 27bce825](https://github.com/Freeky7819/vmes-lab/blob/27bce825de5ed18bbea3e444e272129aeff38889/ros/testi/X-20261219-kape-kompas/astra/GOSTA103.md) iz #268 tedaj zahteva dve nevzporedni plasti velikosti vsaj 41 s presekom vsaj 16. Razdelka 4 in 6 to izključujeta. Za krajše potrdilo iz istega vira potrebujemo še razdelek 5. Obe verziji gosta103.py sem pognal iz arhiva navedenega commita, uspešno je bilo 1.056.632 oziroma 454.155 celoštevilskih preizkusov. Ob [NUJNI103](../X-20261219-kape-kompas/astra/NUJNI103.md) dobimo **a(7) ≤ 267** s predpostavkami tamkajšnje sedemdimenzionalne redukcije. Pregled obeh računov je smiseln tudi ločeno.

## Krajša skupna pot za 103 in 102

Ta pot je nastala po predregistraciji. Razdelki 1 do 5 zgoraj ostanejo ločen dokaz in dodatne kontrole. Za skupni sklep zadošča naslednji vrstni red.

1. Dokažemo razdelke 1 do 4 iz [STO_DVE](STO_DVE.md). Za geometrijski algoritem uporabimo opis iz razdelkov 2 do 4 tega besedila z lastnimi pragovi pri 102. Klasifikacijski vhodi ostanejo, ni pa treba predpostaviti nobene ugotovitve o oddaljenih 103-kapah. Pri 17-rezu potrebujemo generator leg in lemo za 40-kapo iz #263.
2. Iz oddaljene 103-kape lahko odstranimo katero koli točko in dobimo oddaljeno 102-kapo. Če želimo ohraniti en ali dva izbrana sloja, brišemo zunaj njune unije. Taka točka obstaja, saj je v dveh slojih skupaj največ 90 točk. Tako se na 103 preneseta največji sloj do 42 in drugi do 41 ter prepoved stika vsaj 15 med nevzporednima slojema velikosti 42 in vsaj 41.
3. Potrebujemo le še izračun za dve 41-kapi s skupno celico velikosti vsaj 16 iz razdelka 6. Pri njem zadošča pravkar prenesena zgornja meja 42, prvotnega dokaza te meje ne uporabljamo. **Celotna ponovitev vseh 2.128 blokov se ujema**, tudi pri treh posebej obnovljenih vrsticah. Skupaj z daljšo različico GOSTA103 iz #268 to dokaže P103.

Pri tej poti lahko izpustimo cena.py, kriz.py, načina 42 in 15 v stik.py ter ena42.py. Tudi neposrednega argumenta o dveh starših 45 iz DVOJICA tu ne potrebujemo. Za povezavo s sedmimi razsežnostmi seveda veljajo še vhodi posamezne sedemdimenzionalne redukcije.
