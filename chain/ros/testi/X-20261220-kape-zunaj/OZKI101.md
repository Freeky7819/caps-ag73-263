# Veliki prerezi oddaljene 101-kape

Raziskovalno nadaljevanje po predregistraciji. Uporabimo klasifikacijske vhode iz [REZULTATI](REZULTATI.md), vključno s seznamom za 41, in definicijo oddaljenosti iz [STO_ENA](STO_ENA.md). Oddaljena kapa ima z vsako 112-kapo največ 83 skupnih točk.

**V oddaljeni 101-kapi se poljubni nevzporedni hiperravnini s po vsaj 41 točkami kape srečata v največ devetih točkah kape. Skupaj so največ tri take hiperravnine.**

Če je ena velikosti vsaj 42, zadošča razdelek 5 iz STO_ENA. Za 41 proti 41 uporabimo isti argument kot v [DVE41](DVE41.md), zdaj z obveznim ciljem 101 v [presek.cpp](presek.cpp). Celica z vsaj desetimi točkami razpenja vso skupno 4-ravnino. Uporabimo [ozki101.py](ozki101.py) z [oba41.py](oba41.py) in [stik102.py](stik102.py). Vsaka vrstica arhiva vsebuje indeks celice, oznako para, velikost celice, začetni indeks bloka, dolžini seznamov in pet števcev iz tabele.

| Velikost skupne celice | Bloki | Pari leg | Po prvih mejah | Vozlišča | S pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|
| [16 do 20](rezultati/ozki101_16.txt) | 2.128 | 92.242.840 | 92.234.857 | 8.498.345.939 | 45.551.510 | 0 |
| [15](rezultati/ozki101_15.txt) | 250 | 220.158.210 | 220.157.614 | 225.176.224 | 98.607 | 0 |
| [10 do 14](rezultati/ozki101_10.txt) | 1.012 | 77.632.382 | 77.456.028 | 77.610.792 | 618 | 0 |

Štiri take hiperravnine bi po vključitvah in izključitvah za velikost unije zahtevale vsaj 4·41−6·9=110 točk. Vzporedni različni hiperravnini sta disjunktni. To dokaže drugi sklep. Že ta različica zadošča za [E264](E264.md).

## Menjava osi pri enakih velikostih

V prvi vrstici prihranimo del računanja. V skupni 4-ravnini s celico x označimo z G grupo afinih avtomorfizmov x. Vsaka možna dvojica preostalih celic enega sloja je element seznama R, kot v DVE41. Seznam L vsebuje po enega predstavnika vsake orbite R za G. Preverimo, da orbite paroma nimajo skupnega elementa in da njihova unija pokrije R.

Pri pregledu bloka, ki se na levi začne pri indeksu j v L, lahko na desni izpustimo vse orbite z indeksom manjšim od j. Za poljubni legi namreč najprej zamenjamo osi tako, da je na levi manjši indeks orbite. Nato na obeh straneh hkrati uporabimo isti element G, ki levo lego prevede v predstavnika. Desna ostane v svoji orbiti. Menjava osi samo permutira preostale štiri celice v dopolnitvi. Velikost kape in oddaljenost se ohranita. Za nekatere bloke in prvih 1.200 levih predstavnikov pri celici 8 je ostal celoten desni seznam, ker so bili pregledi že opravljeni.

## Ponovitev

Iz te mape s prevajalnikom C++17 in standardnim Pythonom, na primer v x64 Native Tools za Visual Studio 2022

    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 presek.cpp
    python -I -S -B -X utf8 ozki101.py presek.exe 16 3
    python -I -S -B -X utf8 ozki101.py presek.exe 15 3
    python -I -S -B -X utf8 ozki101.py presek.exe 10 3

Z možnostjo `--glave` na mestu imena programa se ponovno tvorijo samo seznami in preverjajo glave blokov. Popolna ponovitev zahteva izvršljivo datoteko.

## Vsi nevzporedni pari odpadejo

**Močnejša posledica.** V oddaljeni 101-kapi se vse hiperravnine z vsaj 41 točkami pojavijo v največ eni smeri. Skupaj sta največ dve. Za 42 proti 41 in več uporabimo [DVE41, razdelek 4](DVE41.md). Za 41 proti 41 ostane po prvem delu te datoteke le presek velikosti do devet. Ponovimo argument iz istega razdelka DVE41 s ciljem 101.

| Vrsta skupne celice | Bloki | Pari leg | Po prvih mejah | Vozlišča | S pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|
| [Polno razpetje, 5 do 9](rezultati/ozki101_5.txt) | 216 | 3.492.018.856 | 6.542.049 | 6.542.049 | 0 | 0 |
| [Razpetje tri](rezultati/ozki101_r.txt) | 30 | 170.100 | 0 | 0 | 0 | 0 |

Pri enojcu ostane po pregledu vseh 8.424 slik do premika prostora za največ štiri dodatne točke, potrebovali bi jih 101−41−41+1=20. Praznega preseka ali razpetja ena ali dve ni med pojavitvami. Vzporedni trojček je prevelik. To še dopušča npr. profil (41,41,19).

    python -I -S -B -X utf8 ozki101.py presek.exe 5 2
    python -I -S -B -X utf8 ozki101.py presek.exe r 2
