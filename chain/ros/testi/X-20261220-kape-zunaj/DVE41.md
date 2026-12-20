# Dva sloja z vsaj 41 točkami pri oddaljeni 102-kapi

Dopolnilo po predregistraciji. Vhod so [STO_DVE](STO_DVE.md), [STO_ENA](STO_ENA.md) in isti klasifikacijski podatki kot tam. Oddaljena kapa ima z vsako 112-kapo največ 83 skupnih točk.

**V vsakem padajočem profilu (a,b,c) je b ≤ 40. Vseh hiperravnin z vsaj 41 točkami je skupaj največ tri.** Za ta rezultat niso potrebni sedemdimenzionalni izračuni.

## 1. Smeri merijo druga drugo

Vzemimo nevzporedna sloja s po vsaj 41 točkami. Če ima kateri vsaj 42 točk, se po razdelku 5 iz STO_ENA sekata v največ devetih. Pri 41 proti 41 [oba41.py](oba41.py) preveri vse skupne celice velikosti vsaj deset. Tako velika celica afino razpenja celotno skupno 4-ravnino. Uporabimo modeliranje iz [REZULTATI](REZULTATI.md), vključno s klasifikacijo za 41, in različico [presek.cpp](presek.cpp) za 102 brez dodatnih mej na mrežah. Z nastavitvijo 16 pregledamo vse preseke od 16 do 20, s 15 točno 15, z 10 pa od 10 do 14. V zadnjem primeru zadošča klasificirati samo celice 41-kap. Delitev na bloke ne spremeni zajetih leg.

| Arhiv | Bloki | Pari leg | Po prvih mejah | Vozlišča | S pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|
| [16](rezultati/oba41_16.txt) | 2.128 | 159.943.558 | 159.919.912 | 8.834.403.837 | 78.756.188 | 0 |
| [15](rezultati/oba41_15.txt) | 250 | 220.158.210 | 220.157.024 | 224.400.610 | 98.607 | 0 |
| [10](rezultati/oba41_10.txt) | 1.012 | 77.632.382 | 77.454.687 | 77.550.444 | 618 | 0 |

Že prva vrstica da kvečjemu 17 slojev z vsaj 41 točkami. Sicer izberimo 18 takih slojev in v vsakem 41 točk. Če je vᵢ število izbir točke i, je vsota vᵢ enaka 738. Zato je vsota binom(vᵢ,2) vsaj 78·21+24·28=2310, saj jo minimizirajo čim bolj enake vrednosti. Toda vsak par prispeva največ 15, tudi če sta sloja vzporedna, in 153·15=2295.

Vse tri vrstice skupaj izključijo že štiri sloje. Njihova unija bi imela vsaj 4·41−6·9=110 točk. Če obstaja profil t=(41,41,20), mora vsak prečni sloj imeti največ 40 točk. Sicer bi v prvih dveh vrsticah srečal po največ devet in v tretji največ dvajset, skupaj kvečjemu 38.

## 2. Prečni sloji do 40 izključijo t

To je samostojna lokalna lema. Pri t in vseh prečnih slojih do 40 ne more obstajati niti ena taka 102-kapa. Dokaz ne uporabi oddaljenosti.

[par41.py](par41.py) uporabi mreže in cene iz razdelka 2 STO_DVE. Dovolimo vse prečne profile do 40. Vsaka prva in druga vrstica mora imeti enega od 44 histogramov iz [pregleda 41](../X-20261219-kape-pogledi/DOKAZ.md). Indeksi se začnejo z 0. Zapis [potrdila](rezultati/par41.json) vsebuje seznama dovoljenih indeksov I,J za prvi vrstici, način, število mrež in celoštevilske uteži za E, L ter funkciji na podporah histogramov v I in J. Vrednost funkcije seštejemo s frekvencami vsakega dovoljenega histograma posebej. Vsote morajo biti nenegativne, cena na vsaki posamezni mreži pa strogo negativna.

Način 2 pokrije obe možnosti za vektorski odklon vsote tretjega sloja od izhodišča, ki ga določita težišči prvih dveh. Način 0 pomeni ničelni vektor, zato morajo biti vsi odčitki d nič. Način 1 pomeni neničelni vektor, od 121 normal ga natanko 81 vidi neničelno. To je dodatna enakost v E. Oznaka d je projekcija istega vektorja, ker premiki treh izhodišč tvorijo afino funkcijo številke sloja.

Na 15.961 osnovnih mrežah 33 potrdil opravi 273.655 celoštevilskih preizkusov. Po zamenjavi prvih dveh vrstic ostanejo samo pari (2,2), (2,13), (2,15) in (13,15), vsi v načinu 0.

**Krajša pot za naslednji razdelek.** [TOCKE41](TOCKE41.md) nadomesti celotni §3 z ukazom `python -I -S -B -X utf8 tocke41.py`, vključno s preverbo §2.

## 3. Vse relativne lege štirih parov

[lega41.py](lega41.py) iz vsakega od 278 predstavnikov na novo izračuna njegov histogram. Pri indeksih 2, 13 in 15 ostane po en predstavnik. Označimo ju v izbranem paru z A in B. Za tretji sloj potrebujemo vsaj 20 mest zunaj A+g(B). Premik ene ali druge množice tega števila ne spremeni. Zadošča g ∈ GL(5,3).

V B izberemo smer s profilom (18,18,5), nivoje 0,1,2 smemo tako preurediti, ker je vsaka permutacija teh treh nivojev afina. Koordinatni projekciji na štiri preostale koordinate dodamo izbrani funkcional. Tako smo dobili skupne koordinate Y₀,Y₁,Y₂ za vse tri celice. Za sliki prvih dveh baznih vektorjev izberemo predstavnike do linearnih simetrij A. Vsako uporabljeno preslikavo neposredno preverimo na A in potrdimo pokritje vseh 242·240 neodvisnih parov. Popolnosti grupe ne potrebujemo.

[Jedro](lega41.cpp) za tretji in četrti bazni vektor preizkusi 234 oziroma 216 slik zunaj dotedanjega razpona. Naj bo L nastala injekcija iz F₃⁴. Za vsak i označimo s Sᵢ komplement A+L(Yᵢ). Pred koncem odnehamo le, če ima kateri od komplementov že pri delnem vnosu celice manj kot 20 točk. Za peti vektor v pregledamo vseh 162 možnosti zunaj razpona. Potrebujemo vsaj 20 točk p ∈ S₀ s p−v ∈ S₁ in p+v ∈ S₂. Kadar niti ob uspehu vseh preostalih p prag ni dosegljiv, lahko končamo.

| A,B | Preverjene simetrije A | Začetni pari | Štirje vektorji pred filtri | Peti vektor po filtrih | Z vsaj 20 mesti |
|---|---:|---:|---:|---:|---:|
| 2,2 | 8 | 8.910 | 450.347.040 | 1.072.069.020 | 0 |
| 13,2 | 16 | 5.862 | 296.288.928 | 703.703.700 | 0 |
| 15,2 | 24 | 3.284 | 165.986.496 | 736.434.828 | 0 |
| 13,15 | 16 | 5.862 | 296.288.928 | 705.377.646 | 0 |

S tem odpade t. Večji profil z b≥41 je že izključen v STO_DVE.

## Ponovitev

Iz te mape, kot v REZULTATI. Zadnji ukaz vsebuje tudi celotno preverbo par41.py.

    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    cl /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 lega41.cpp
    python -I -S -B -X utf8 oba41.py presek.exe 16 4
    python -I -S -B -X utf8 oba41.py presek.exe 15 3
    python -I -S -B -X utf8 oba41.py presek.exe 10 3
    python -I -S -B -X utf8 lega41.py lega41.exe 2

Ločen preizkus `oba41.py presek.exe 5 2` pokriva [3.492.018.856 parov](rezultati/oba41_5.txt) s preseki 5 do 9 polnega razpetja, vse brez odprtih primerov. Zgornji dokaz tega ne uporablja.

## 4. Ostane lahko samo en velik sloj

**Močnejša posledica.** V oddaljeni 102-kapi je vsega skupaj največ ena hiperravnina z vsaj 41 točkami. V oddaljeni 101-kapi se poljubna sloja z vsaj 42 in vsaj 41 točkami ne moreta pojaviti v različnih smereh.

Za vzporedna sloja pri 102 je dovolj že razdelek 3. Za nevzporedna ostane po razdelku 1 in [STO_ENA, razdelek 5](STO_ENA.md) samo presek z manj kot desetimi točkami. Uporabimo ponovno predstavnike in vse nivoje iz istih virov. Mešani par z enim slojem velikosti vsaj 42 in drugim velikosti točno 41 v celoti preverimo pri 101. Za par 41 proti 41 zahtevamo 102. Različni smeri pomenita, da je vsaka skupna celica v obeh modelih res celoten presek z neko 4-ravnino.

* **Polno razpetje.** Potrebujemo vsaj pet točk. Proti drugi 41 uporabimo način 5 iz prejšnjega razdelka. Pri mešanih parih [ostali.py](ostali.py) dopolni celice iz modelov za 41 s pojavitvami iz večjih slojev, kot v mesani.py. Zadošča šest skupnih tipov. Po sprotnem izboru vrstnega reda osi preizkusimo [438.307.625 parov](rezultati/kratki.txt) v 82 blokih. Do iskanja pride 391.368 primerov in prav toliko je vozlišč. Ni odprtih.
* **Razpetje tri.** Pregled vseh pojavitev, kjer zaprtje pri operaciji −x−y ne da 81 točk, pusti poleg enojcev v 41-kapah samo 30 celic s petimi ali šestimi točkami. V večjih modelih ostane le sedem šestic iz Δ. Vse razpenjajo 3-ravnino. Uporabimo [flat_affine](ena42.py) kot v razdelku 5 STO_DVE za vsak par iste velikosti. Na desni odstranimo le dobesedno podvojene pare slik. [45 blokov](rezultati/ravni.txt) vsebuje 179.658 parov, vsi odpadejo pred razvejitvijo.
* **Ena skupna točka.** Ta primer nastopi samo pri dveh 41-kapah in obe morata imeti ob enojcu še dve 20-kapi. Po klasifikaciji 20-kap in postopku orbit iz [face.py](../X-20261219-kape-kompas/astra/face.py) lahko eno fiksiramo. Za drugo pregledamo vseh 8.424 linearnih slik do premika. V 8.226 primerih dobimo celotno vsoto in v 198 manjka samo ena točka. Premika ne spremenita števila lukenj. Zato je v vsaki od štirih praznih celic prostora največ za eno točko. Potrebovali bi še 102−41−41+1 = 21 točk.

Vhod za razpetje ena ali dve oziroma prazen presek se med modeli ne pojavi. Celotna ponovitev vseh treh sklopov se ujema.

    python -I -S -B -X utf8 oba41.py presek.exe 5 2
    python -I -S -B -X utf8 ostali.py presek.exe 2
