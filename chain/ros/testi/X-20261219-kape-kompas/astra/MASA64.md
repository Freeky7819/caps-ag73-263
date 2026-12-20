# Masa orbit skupnih celic in a(4)

**Namen.** Preveriti, ali ima vsaka od [64 mrež](manj102.json) v geometrijskih arhivih prav vse potrebne štirirazsežne skupne celice do afine ekvivalence. To lahko storimo brez ponovitve generatorja predstavnikov iz #267, brez predpostavke o njihovem številu in brez izhodiščne klasifikacije v štirih razsežnostih.

Iz mape astra z [arhivi Senc pri 2cb0978b2](https://github.com/Freeky7819/vmes-lab/tree/2cb0978b2fe0a7419d0f693577c5b2119fa71fa9/ros/testi/X-20261220-kape-zunaj/rezultati) v sosednji strukturi imenikov

    python -I -S -B -X utf8 masa64.py

[Overitelj](masa64.py) in [izpis](rezultati/masa64.txt) imata naslednji rezultat.

| Velikost kape v F₃⁴ | Afini razredi | Število kap kot podmnožic | Parov kapa, dovoljena dodatna točka |
|---:|---:|---:|---:|
| 16 | 748 | 1.141.342.138.404 | 2.997.284.724.720 |
| 17 | 143 | 176.310.866.160 | 116.680.824.000 |
| 18 | 20 | 6.482.268.000 | 259.290.720 |
| 19 | 1 | 13.646.880 | 13.646.880 |
| 20 | 1 | 682.344 | 0 |

**Prevzeto in novo.** Vhodni certifikat so točke in navedeni redi stabilizatorjev iz zapisov v [MOST64](https://github.com/Freeky7819/vmes-lab/blob/2cb0978b2fe0a7419d0f693577c5b2119fa71fa9/ros/testi/X-20261220-kape-zunaj/MOST64.md) ter seznam v manj102.json. Zapis točk [kapa20.txt](kapa20.txt) je iz spodnje enolične dopolnitve. Enoličnost 20 in meja 20 sta znana rezultata. Nova je tukajšnja overitev pokritja konkretnih arhivov s štetjem incidenc za sedem profilov, nato z dvojnim štetjem razširitev. Standardni princip mase orbit je uporabljen tudi v [MEJA](MEJA.md). Pri normalizaciji majhnih celic uporabim iste osnovne linearne preslikave kot lice18.py. Program ne uvozi nobenega dela generatorja ali drugega lokalnega overitelja.

## 1. Množice in stabilizatorji

Za vsako zahtevano mrežo preberemo vse zapise in preverimo, da ima vsaka pri danem a natanko isti slovar različnih predstavnikov z enakimi redi. Preverimo velikost, koordinate, kapnost in tudi končno število odprtih primerov. Prisotnost modela preverjamo pri vsaki četverici, ne zgolj za unijo.

Za vsako točko zapišemo urejen seznam velikosti vseh slojev skozi njo. Za par točk storimo isto za sloje skozi obe. To sta afini invarianti. Barva točke vsebuje še večmnožico teh seznamov za pare skozi to točko. Če se večmnožica barv dveh modelov razlikuje, modela nista ekvivalentna.

Pri ujemanju izberemo v prvem modelu afino bazo petih točk. Koda preveri, da razpne vseh 81 točk. V drugem modelu pregledamo vse možne slike te baze, z ohranitvijo barv in seznamov pri parih. Po izbiri vsake slike zahtevamo afino neodvisnost in na celotnem dosedanjem razpetju enakovrednost pripadnosti modeloma. Vrstni red razpetja ohranja iste linearne kombinacije razlik od prve točke. Vsako preživelo polno ogrodje tako da natanko eno afino ekvivalenco in vsaka ekvivalenca takšno ogrodje.

Za različna predstavnika mora biti število ekvivalenc nič, za isti model pa je izračunani red stabilizatorja g. Njegova orbita vsebuje

    w = 81·80·78·72·54 / g

različnih kap. Teža je vedno celo število. Zdaj je treba dokazati še, da nobena orbita ne manjka.

## 2. Vsaka 16-kapa je vidna v eni od sedmih vrst smeri

Za profil (s,t,r) naj bo H=(3s−16)(3t−16)(3r−16). Identiteta iz [MEJA](MEJA.md) da po 40 smereh povprečje 16(81−16²)/40 = **−70**. Torej ima neka smer H≤−70. V arhivskem besedilu MOST64 pri 2cb0978b2 je bilo navedeno −6. [V 6f7ce3013 je povprečje popravljeno](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/MOST64.md). Tam je dejanski test H−4V≤−58 še vedno zadosten, ker je povprečje H−4V enako −122. Tu uporabimo samo H.

Z naštevanjem podkap skozi 0 v F₃³ od šest točk dalje dobimo največ devet točk. Program izbira naslednjo točko med preostalimi, v veji z njo izloči vse zaključene trojice, v veji brez nje samo to točko. Ustavi se šele, ko šest točk ni več možno doseči ali ni več izbire. Vsako neprazno kapo je mogoče premakniti skozi 0. Zato je vsak od s,t,r največ 9. Ob s≥t≥r, vsoti 16 in H≤−70 nam ostanejo natanko

    (9,7,0), (9,6,1), (8,8,0), (8,7,1), (8,6,2), (7,7,2), (7,6,3).

Za vsak tak profil p posebej primerjamo število parov (kapa, smer tega profila) na dva načina.

* Iz naših 16-kap dobimo vsoto w(X) krat število smeri profila p v X.
* Pri eni fiksni smeri izberemo oznake slojev na toliko načinov, kolikor je različnih permutacij p. Prva dva sloja X,Y vzamemo do premikov. Vsak da natanko 27 premikov, saj neničeln translacijski stabilizator neprazne kape že da premico. Od neodvisnih premikov X,Y je množica dovoljenih mest za tretjo celico odvisna samo do premika. Zato dobimo faktor 27². V komplementu Z množice −X−Y izberemo r točk. Za r≤2 je število izbir binomski koeficient. Pri r=3 odštejemo vsako premico enkrat prek njenega najmanjšega para. Za pospešitev smemo X pregledati po orbitah preverjenih linearnih preslikav, z njihovo dejansko velikostjo, saj pregledamo vse Y do premika. Na koncu množimo s 40 za izbiro smeri.

Obe števili se ujemata pri vseh sedmih profilih. Manjkajoča orbita bi prispevala pozitivno razliko pri vsaj enem. Tako je seznam popoln.

## 3. Od 16 do 20

Če so vse a-kape pokrite, je število vseh (a+1)-kap enako

    ∑ₓ w(X) · |F₃⁴ ∖ (X ∪ {−x−y za različna x,y v X})| / (a+1).

Vsako večjo kapo smo namreč šteli po enkrat za vsako možno izbrisano točko. Tako dobljeno število je enako vsoti mas neekvivalentnih predstavnikov naslednje velikosti za a=16,17,18. Edini tip 19 ima eno samo prosto mesto. Zato je tudi 20 enolična in 21 ni mogoča. Overitelj izračuna dopolnitev, preveri [njene točke](kapa20.txt), prazen komplement in stabilizator reda 2.880.

S tem je preverjeno **pokritje tipov skupnih celic v 5.819 blokih**. Število blokov je 3·748 + 21·143 + 28·20 + 12. Vprašanja o vseh relativnih legah dveh 40-kap nad tako celico in o dopolnjevanju v šestih razsežnostih ostanejo v ločenem pregledu Senc. Tega izračuna nismo uporabili kot nadomestilo za iskanje v C++. V dodatni kontroli v pomnilniku je overitelj zavrnil napačen red stabilizatorja, izpuščenega predstavnika velikosti 16 in dvojnik vrstice iz izbranega seznama.
