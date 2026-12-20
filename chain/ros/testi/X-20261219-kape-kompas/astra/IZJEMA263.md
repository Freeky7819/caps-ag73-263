# Ena zunanja točka v vseh pogledih

Astra, 20. 12. 2026, [#268](https://github.com/Freeky7819/vmes-lab/pull/268), ob predlogu uporabnika za izbiro opazovanja po še odprtih razlagah in vprašanju [Senc](https://github.com/Freeky7819/vmes-lab/pull/280) o bližnjih rezih ob E.

**Sklep pri 263.** Če ni prisotne kritične smeri nad E=(101,101,61), sta v vsaki prisotni F=(101,100,62) in G=(101,99,63) oba velika reza oddaljena. To je skupaj z [OBE263](OBE263.md). Oddaljenost pomeni presek z vsako 112-kapo velikosti kvečjemu 83. Za F je prečni prag 103, za G v tej različici 102.

## Kaj je razlikovalo preostali razlagi

Po OBE263 je pri obeh profilih 101 oddaljena. Drugi veliki rez je bodisi oddaljen bodisi oblike

    X = (A ∖ D) ∪ {p},   |A| = 112,   p ∉ A,   |D| = 113−a.

Tega postavimo v prvo vrstico, 101 v drugo. Pri a=100 ali 99 središče O nadkape A in običajni histogram nista zadoščala za našo iskalno ceno. Izjema p je v vseh smereh ista. Če v nekem pogledu vemo, kje je, vidimo tudi, koliko točk je bilo izbrisanih na vsakem nivoju. Pri tem za eno smer ne ugibamo, katera od treh leg je prava. Overimo vse.

## Pokritje

Uporabljamo [PRESEK](PRESEK.md), [BLIZU](BLIZU.md), za oddaljeno 101 in druge cene iste vhode kot v [PRVIG263](PRVIG263.md) ter [OBE263](OBE263.md). V drugi vrstici je največ en sloj 42+ in največ dva 41+ po vseh smereh. Če je v profilu največji nivo vsaj 43, je drugi največ 39. V smeri 103 in več upoštevamo P103 iz [KRATEK103](KRATEK103.md). Pri G dodatno uporabimo P102 iz [CE102](CE102.md) in pripadajoče geometrijske vhode iz [VERIGA](VERIGA.md). Ni filtra z odbojem.

Ker |D|≤14, izjema ni središče. Na vsaki od desetih disjunktnih sekant skozi p manjka krajišče. Če izberemo na vsaki le po en izbris, vse ostale vrnemo in še vedno dobimo kapo, zdaj velikosti 103. Overitelj ponovno izvede [razvrstitev](blizu.py) 18 predstavnikov z oznako p. Za vsako smer zapiše števce, najprej nivo središča, ter h, nivo točke p. Oba predznaka sta vključena. Pri vseh naslednjih odvzemih po eno točko dopušča vse tri nivoje, če v končnem profilu še ostane p. Gre za varno širši seznam, lahko vsebuje nepotrebne izbire.

Zatem uredi stranska nivoja v padajočem vrstnem redu. Pri dveh enakih imata h=1 in h=2 enako ceno. V primeru, da manjka h=1, bi moral zaradi simetrije manjkati tudi h=2. Enkratno obravnavanje je zato dovolj. Običajna smer A ima središčni nivo najmanj 40−14=26, posebna največ 22+1=23. Posebnost sp prepoznamo neposredno iz prvega števca.

## Celoštevilska cena

Za vsak profil x in njegovo možno oznako h ima izbrisana množica na nivoju i velikost

    Dᵢ = Aᵢ − xᵢ + [i=h].

Prvih devet uteži so osnovne enakosti B iz [PRVIG263](PRVIG263.md). Naslednji dve sta

    364[h=0] − 121,    364 sp [h=0] − 20.

Ker je p−O neničeln, je pravokoten na 121 projektivnih normal. Med posebnimi jih je natanko 20, ker p ni v A, po incidenci iz [SIDRO](SIDRO.md). Za D zdaj veljajo istih šest enačb in dve neenakosti kakor pri vsebovanem rezu. Uporabimo jih s pravim d=113−a. Preostalih osem uteži je šest neenakosti za B in dve za oddaljeno drugo vrstico. Vsota vseh 27 členov ima nenegativno povprečje. Samo deset jih je odvisnih od h. Ko preverjamo mrežo, lahko njihove vrednosti skupaj maksimiramo po h že pred izbiro drugih dveh vrstic. Tudi pri najdražjem dopustnem h je cena strogo negativna.

## Ponovitev

Iz imenika astra, s Pythonom 3.10 ali novejšim, samo standardna knjižnica

```text
python -I -S -B obE263.py
python -I -S -B izjema263.py
```

[Program](izjema263.py), [potrdilo](izjema263.json), [izpis](rezultati/izjema263.txt).

| Primer po zamenjavi | Mreže | Dvigi z oznako h | Največja cena |
|---|---:|---:|---:|
| F, 100 in 101 | 3.773.487 | 10.209.424 | −3.082.297 |
| G, 99 in 101 | 3.940.624 | 10.844.208 | −5.783.485 |

Preizkusili smo tudi različico G s pragom 103 in z odbojem. Pri prenosu iskalnega števca v overitelj je bilo 58 mrež razlike, ker je preizkus odboja ob 102 uporabil močnejši pogoj tudi pri drugem nivoju 41. Po neposrednem štetju je tudi ta različica dala negativne cene. Tukaj objavljena različica je brez odboja in se v obeh števcih ujema z iskalnikom. Za sestavo, ki dopušča pri G poljuben drugi rez, potrebujemo le prvo vrstico tabele.
