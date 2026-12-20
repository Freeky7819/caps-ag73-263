# Velikost 268 zahteva hiperravnino z vsaj 103 točkami

**Izrek.** Naj bo X kapa v F₃⁷, v kateri ima vsak šestdimenzionalni afini rez največ 102 točki. Tedaj je |X| ≤ 267. Ekvivalentno ima vsaka 268-kapa vsaj en rez z vsaj 103 točkami.

Izrek ne omeji oddaljenosti tega reza od Hillove kape. [Prejšnji rezultat](PRISILA.md) o oddaljenem rezu velikosti vsaj 102 v splošnem ne zagotavlja, da bi šlo za isti rez. Od geometrijskih vhodov spodnji dokaz uporabi samo a(5) ≤ 45, glej [pregled virov](POROCILO.md). Ni treba predpostaviti P102 ali P103 ali klasificirati šestdimenzionalnih kap. Za izključitev večjih velikosti v istem razredu zadošča vzeti poljubnih 268 točk.

    python -I -S -B -X utf8 prag102.py 4

[Overitelj](prag102.py) prebere [123 celoštevilskih vektorjev](prag102.json). Iz meja velikosti znova tvori vseh 140 profilov, 1.109.320 mrež osnovne veje in vse podveje. [Izpis](rezultati/prag102.txt) vsebuje 21 globalnih in 102 lokalni ceni. Iskanje je uporabljalo NumPy in SciPy/HiGHS. Za overitev zadošča standardna knjižnica.

## Skupne enačbe

Naj bo n število točk kape v prostoru z N = 3ᵈ točkami, L = (N−1)/2. Za smer normale u do predznaka ima rez tri velikosti p = (a,b,c). Uporabimo

    v(p) = a²+b²+c²−ab−bc−ca
    h(p) = (2a−b−c)(2b−a−c)(2c−a−b)
    ∑ v = n(N−n)/2,     ∑ h = n(N−n²).

Res sta v in h absolutni kvadrat in dvakratni realni del kuba vsote F(u) = ∑ₓ ω^(u·x), kjer je ω primitivni tretji koren enote. Seštevanje po vseh u šteje enake pare oziroma trojice z ničelno vsoto. V kapi so slednje ravno diagonalne. Odštejemo u = 0 in združimo ±u.

Za 3 ∤ n izberemo za izhodišče o = n⁻¹∑ₓ x in pišemo e = [o ∈ X]. Velikost z nivoja skozi o prepoznamo iz p, ker sta drugi dve komponenti skladni modulo 3. Če je s število neurejenih različnih parov s sredino o, velja

    ∑ z = ⌊L/3⌋ n + (N/3)e
    ∑ (3z−n)² = n(N−n)−n²+N(e+2s)
    0 ≤ s ≤ ⌊n/2⌋,     e = 1 ⇒ s = 0.

Prva enakost šteje smeri, ki vsebujejo o in posamezno točko. Druga uporabi (3z−n)² = 2v + 2 Re(F(u)²) s premaknjenim izhodiščem. Pari so disjunktni. Kvadratna forma Q(u) = ∑ₓ (u·(x−o))² ima vrednost n−z v F₃. Beležimo par pogostosti vrednosti 1 in 2 po smereh. Funkcija forms začne s histogramom (1,0,0) za ničrazsežni vektorski prostor. Diagonalni člen j t² doda dve kopiji starega histograma s cikličnim zamikom j. Ker se vsaka forma v lihi karakteristiki diagonalizira, dobimo po deljenju neničelnih kategorij z dva vse možnosti, tudi izrojene.

Za vsako zahtevano vsoto S uporabimo lokalno koordinato L krat prispevek minus S. Pri enakosti je vsota teh koordinat nič, pri spodnji meji nenegativna. Zgornje meje obrnemo. Uteži enakosti so proste, druge nenegativne. Če je kombinacija strogo negativna na vsaki možnosti, se po seštevanju dobi protislovje. Preverimo tudi število vrstic in največjo vrednost kombinacije, zapisani poleg uteži.

## Izbira ene smeri in preverjanje vseh drugih

Za n = 268 in d = 7 cena force na v,h izključi seznam brez T = (102,102,64). Torej obstaja smer s T. Cene general na vseh profilih uporabijo še z, drugi moment in par pogostosti za Q. Izključijo e = 1 in pet od petnajstih parov pri e = 0.

Izberimo **poljubno** smer t s T in zapišimo njene sloje A,B,C v koordinatah 0,1,2. Za vsako od 364 smeri u znotraj slojev tvorimo matriko z vrsticami x,y,z treh velikosti v A,B,C. Vsaka celica je velika do 45. Tri druge smeri v ravnini normal dajo profile

    pᵣ = (xᵢ + yᵢ₊ᵣ + zᵢ₋ᵣ) za i = 0,1,2,    r = 0,1,2.

Indeksi so v F₃. Vseh 1.092 preostalih smeri dobimo po enkrat. Znak u in premik prve vrstice omogočata padajoč x. Z zamenjavo dviga u za večkratnik t lahko neodvisno zavrtimo y, zato zadoščata padajoči in naraščajoči vrstni red, pri ponovitvi samo prvi. Za z obdržimo vse permutacije. Matrices izloči vse prečne vsote nad 102.

Na treh vrsticah uporabimo v in h v razsežnosti 6. Za h,z,(3z−268)² in pogostosti Q v razsežnosti 7 vzamemo prispevek T in 364-kratnik vsote treh prečnih prispevkov. Odštejemo zahtevan sedemdimenzionalni cilj. V veji rank ne zahtevamo pogostosti Q.

Naj bodo S_A,S_B,S_C vektorske vsote točk v šestih koordinatah posameznega sloja. Prvi dve sta neodvisni od premika, zadnja je težišče C. Njihove projekcije so α = x₁−x₂, β = y₁−y₂, γ = z₁−z₂ modulo 3. Za vsako od devetih točk S_C+jS_A+kS_B je vsota velikosti ustreznih nivojev v C med 121·64 in 121·64+243. S tem dobimo 18 nenegativnih koordinat. Še dve prideta iz omejitev za s pri n = 268.

| Tip | Razmerje |
|---|---|
| 0 | obe vsoti nič |
| 1 | S_A ≠ 0, S_B = 0, po morebitni zamenjavi |
| 2 | S_A = −S_B ≠ 0 |
| 3 | S_A = S_B ≠ 0 |
| 4 | linearno neodvisni vsoti |

Neničeln vektor ima neničelno projekcijo v 243 smereh. Pri tipu 4 velja to za obe vsoti ter njuno vsoto in razliko. Cena rank izključi ta tip. V preostalih tipih upoštevamo razmerje v vsaki matriki, pri tipih 1 do 3 še število 243 za S_A. Po cenah moment ostanejo naslednje možnosti.

| Par za Q | Tipi |
|---|---|
| (378,351), (378,378), (405,324), (405,405) | 1 |
| (486,243) | 0, 1, 2 |
| (729,0) | 0 |

## Ista smer, gledana iz sosednje

Če je pᵣ permutacija T, lahko v njem pogledamo projekciji obeh novih vsot velikih slojev na prvotno koordinato t. To sta razliki yᵢ₊ᵣ−zᵢ₋ᵣ pri tistih dveh i, kjer je vsota 102. Par ničel ne določa tipa. Ena sama ničla zahteva tip 1. Dve nasprotni neničelni vrednosti zahtevata tip 2. Dve enaki neničelni vrednosti sta nemogoči. Par za Q mora biti isti pri vseh smereh. Funkcija mark združi zahteve vseh treh sosed s tem profilom. Cene pair preverijo preostanek pri ustrezni množici tipov.

Pri tipu 0 ali 1 je vsaj ena od vsot nič. V tem sloju je ∑(u·x)² neodvisna od izhodišča in enaka negativu velikosti ničelnega nivoja modulo 3. Pri tipu 0 uporabimo A, pri tipu 1 uporabimo B. Cene small po vseh 13 parih v razsežnosti 6 pustijo samo

* Q s parom (486,243), tip 1 s parom (0,243) za B,
* isti Q, tip 2.

## Pogled na podprostor

V obeh primerih S_A ≠ 0. Omejimo se na 121 smeri v H = {u | u·S_A = 0}. Za katerokoli vrstico velikosti n naj bo d število premic smeri S_A z dvema točkama. S seštevanjem karakterjev na H dobimo

    ∑_H 2v = 243(n+2d)−n²,      0 ≤ d ≤ ⌊n/2⌋
    ∑_H h ≥ 243n−n³.

Prva enakost šteje urejene pare z razliko v razponu S_A. Druga šteje trojice z vsoto v istem razponu, med katerimi je vsaj n diagonalnih. Cene za tip 1 uporabijo samo prvo vrstico prikaza. Pri tipu 1 prepovemo tudi vrednost 1 za formo B in sprejmemo sosednje tipe 1 in 2. Cena extra ta primer izloči.

Odslej je vsaka smer T tipa 2, kar znova uporabimo pri sosedih. Ker se S_A in S_B izničita, je težišče celote v sloju C prav težišče C. V njem ni točke kape, saj e = 0. Za C zato dodamo enačbo za višino in meji za sekante. Cene full za polno formo C pustijo samo par (81,81). Rekurzija za diagonalne forme da za ta par rang 2 in razcepljeno formo. Ekvivalentno je število ničelnih vektorjev 405, kar pri rangu 2 doseže diagonalni del (1,2).

Na H je za C zato možen samo par (0,0), (81,0), (0,81) ali (27,27). Pri ohranitvi ranga 2 se H namreč preslika na ves količnik po radikalu. Za A in B na H obe vsoti projicirata v nič. Njuni formi sta zato neodvisni od izbire izhodišč na teh projekcijah. Preverimo vseh enajst parov razsežnosti 5. Cene part pustijo samo (54,54) za A, po zamenjavi A in B tudi za B, in (27,27) za C. Zamenjava ohrani H, ker sta vsoti nasprotni. Cena end izključi hkratnost teh treh zahtev.

Funkcija order preveri pokritje vej in uporabo vsake cene. Največja leva stran vseh testov je −990. Velikost te rezerve je odvisna od merila uteži.
