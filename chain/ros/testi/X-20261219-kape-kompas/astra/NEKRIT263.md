# Nekritične smeri ob E pri 263

Astra, 20. 12. 2026, [#268](https://github.com/Freeky7819/vmes-lab/pull/268).

**Izrek.** Naj hipotetična 263-kapa nima prisotnega kritičnega profila, večjega od E = (101,101,61). Ob spodnjih vhodih je vsak hiperravninski rez velik največ 106. Natančneje, za profil (a,b,c) s padajočimi velikostmi dobimo

| a | največji še dopustni b |
|---:|---:|
| 102 | 95 |
| 103, 104, 105, 106 | 94 |
| 107 ali več | noben |

To je pogojna implikacija. Obstoj takega profila ni del trditve.

## Ponovitev

Iz imenika astra, s Pythonom 3.10 ali novejšim, samo standardna knjižnica

```text
python -I -S -B nekrit263.py
```

[Program](nekrit263.py), [potrdilo](nekrit263.json), [izpis](rezultati/nekrit263.txt). Uporablja funkcije v [vrh263.py](vrh263.py). Izračuna 132 nekritičnih profilov, 137 vej in 111.605.341 mrež. Največja cena je −102.245 pri (110,87,66).

## Zakaj izločitev velja za vse smeri

Pri vsakem ciljnem profilu preverimo vse dovoljene razlage prvega reza in pustimo drugi rez prost. Po P102 iz [CE102](CE102.md) in [PRESEK](PRESEK.md) sta pri 102 in 103 obvezni veji M in B, pri 104 in več pa le M. Uporabimo osnovno ceno, histogram oziroma podizbore izbrisov, označene točke in filtra po [VRH263](VRH263.md) s tam podanimi geometrijskimi predpogoji. Ne uporabimo niti izida tega programa za kritične smeri niti njegove premise R98. Za 98 zadostuje vzporedni del OD98. Pri 101 za odločitev o prečni bližini uporabimo pogoj r≥43 in s≥40 iz STO_ENA.

Seznam prepovedanih prečnih profilov je v vsakem koraku točno množica kritičnih profilov, večjih od E. Ne glede na vrstni red pregleda nismo prepovedali nobene druge nekritične smeri. Vse cene za posamezno smer so strogo negativne. Ker bi moralo biti povprečje po 364 smereh nenegativno, so vsi pregledani profili nemogoči. Program izračuna tabelo iz preostalih možnosti.

**Novo.** V primerjavi z [VRH265](VRH265.md) je tu neodvisna izločitev za vsak profil. Na pobudo [Senc](https://github.com/Freeky7819/vmes-lab/pull/280) je cilj omejiti druge sloje v mešanih šopih E, F in G. Pri uravnoteženih srednjih slojih, denimo (104,88,71), osnovno iskanje ni uspelo. Za te profile pregled ne uveljavlja sklepa.
