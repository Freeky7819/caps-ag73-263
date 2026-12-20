# P103 z dvema celoštevilskima cenama

**Izrek.** Naj za vsako 101-kapo v F₃⁶, ki ima s katerokoli 112-kapo največ 83 skupnih točk, veljata naslednja pogoja.

1. Skupaj ima največ eno afino hiperravnino z vsaj 42 točkami.
2. Dve nevzporedni hiperravnini s po vsaj 41 točkami imata skupnih največ devet točk kape.

Potem taka oddaljena kapa s 103 ali več točkami ne obstaja. To je P103 v obliki, potrebni za [MEJA264](MEJA264.md). Pri 103 je zato presek z neko 112-kapo vsaj 84. Po [PRESEK](PRESEK.md) je zunaj nje največ ena točka, pri 104 ali več nobena.

## Vhoda

Prvi pogoj je v [STO_ENA §3](https://github.com/Freeky7819/vmes-lab/blob/08983be9bda34c1dfe7e567bf7d0a72d993626ba/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) oziroma v močnejšem [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/08983be9bda34c1dfe7e567bf7d0a72d993626ba/ros/testi/X-20261220-kape-zunaj/OD98.md). Za drugega zadošča [OZKI101, prvi del](https://github.com/Freeky7819/vmes-lab/blob/08983be9bda34c1dfe7e567bf7d0a72d993626ba/ros/testi/X-20261220-kape-zunaj/OZKI101.md) vključno s STO_ENA §5, vse delo Senc v #267. Uporabljamo še klasični meji 20 v štirih in 45 v petih razsežnostih.

**Neodvisnost od računa pri 102.** Ta sklep ne uporablja omejitve r≤42 pri 102, ločenega iskanja parov 41/41 pri 102 ali 103, 17-reza, P102, P101 ali razvrstitve 41-kap v samem koraku od obeh pogojev do P103. Razvrstitve in C++ ostajajo v geometrijskih vhodih pri 101. Dokaz je nov prehod od teh dveh pogojev do P103. Osnovni momenti in odčitki točk so uporabljeni že v [DOPOLNITEV](DOPOLNITEV.md).

## Prenos na 103

Iz oddaljene kape vzamemo 103 točke. Vsaka njena podmnožica je še vedno oddaljena. Ko obravnavamo dve hiperravnini, lahko brišemo dve točki zunaj njune unije, saj skupaj nosita največ 90 točk. Tako se na 103 preneseta oba pogoja, tudi če sta hiperravnini vzporedni pri prvem. Vzporedni različni hiperravnini sta disjunktni. Če bi obstajale štiri hiperravnine z vsaj 41 točkami, bi jih skupaj pokrile najmanj 4·41−6·9=110. Zato so lahko največ tri.

## Dve nezdružljivi meritvi

Za kapo z n točkami v prostoru s q točkami in L=(q−1)/2 smermi vzemimo v vsaki smeri profil x=(a,b,c). Označimo

    v=a²+b²+c²−ab−bc−ca,    h=(3a−n)(3b−n)(3c−n).

Povprečji Lv−n(q−n)/2 in Lh−n(q−n²) sta nič. To sledi iz štetja točk, parov in nekolinearnih trojic po hiperravninah. Vsak podprostor razlik ranga r izniči (q/3ʳ−1)/2 projektivnih normal.

**Prva cena.** Za n=103 in q=729 dodamo k tema enačbama izraza 3−364·#(celice 41+) in 1−364·#(celice 42+). Imata nenegativno povprečje. Na vseh 92 profilih, ki imajo drugi člen do 41 in največjega do 45, prva vrstica certifikata zahteva več kot 24,673 smeri T=(40,40,23). Izberemo eno.

**Druga cena.** Vsaka od 121 smeri v prvem sloju določi mrežo s tremi vrsticami p,q,r, ki ima vsote vrstic T in vsak člen do 20. Tri druge smeri istega šopa imajo celice velikosti

    pᵢ+qᵢ₊ⱼ+rᵢ₋ⱼ     za i∈F₃, pri fiksnem j∈F₃.

Tako po vseh 121 mrežah vsako od preostalih 363 smeri vidimo natanko enkrat. Prvo vrstico lahko uredimo s spremembo predznaka normale in premikom. Neodvisni premik druge vrstice po spremembi prečne koordinate za večkratnik prve odpravi njene ciklične zasuke. Tretjo pregledamo v vseh vrstnih redih. Izločimo mreže z vsoto čez 45 ali s preseženim katerim od dveh števil za 41+ in 42+.

Uporabimo šest enačb po vrsticah. Sedma enačba ima obliko

    363 Σᵢⱼ pᵢqⱼr₋ᵢ₋ⱼ − 120·40·40·23.

Vsaka trojica točk iz različnih vrstic ima neničelno vsoto v petih skupnih koordinatah, zato je v vsoti zajeta pri natanko 40 od 121 normal.

Za odčitke H vzemimo koeficiente g,l,f iz F₃, za katere je 40g+40l+23f=1 v F₃. Točka, dobljena kot kombinacija vektorskih vsot vrstic s temi koeficienti, leži na nivoju s=40l−23f. Njen prečni odčitek je d=g(p₁−p₂)+l(q₁−q₂)+f(r₁−r₂). Če v vrstici s celica d vsebuje u točk, ima H=121u−40Tₛ povprečje 81-kratnika indikatorja pripadnosti te točke kapi. Tako imata H in 81−H nenegativno povprečje. Dodamo še 1−121·#(prečne celice 42+).

Druga vrstica certifikata na vseh 128.856 mrežah zahteva več kot 3,880 hiperravnin s 41 ali več točkami. To je vsaj štiri, prej smo dokazali največ tri.

## Ponovitev

    python -I -S -B -X utf8 kratek103.py

[Overitelj](kratek103.py) je samostojen, brez lokalnih uvozov, solverja ali decimalnih izračunov. [Certifikat](kratek103.json) sestavljata vrstici [k,d,w]. Za vektor cen a in ciljno količino b vsakič preverimo

    1000·⟨a,w⟩ + d·(k−1000b) < 0.

Ker d>0 in je povprečje ⟨a,w⟩ nenegativno, je povprečje b strogo večje od k/1000. Za prvo ceno je b=364·[profil T], za drugo 121-kratnik števila prečnih celic s 41+. [Izpis](rezultati/kratek103.txt) navaja maksimuma −9.290.000 in −4.817.000. Številka 102 na koncu je meja za **oddaljene** kape v F₃⁶ ob obeh vhodih.
