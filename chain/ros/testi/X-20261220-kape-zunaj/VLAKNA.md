# Največ 37 dvojnih vlaken

Nadaljevanje po predregistraciji. Uporabljamo zgornjo mejo 45 v petih razsežnostih in isto klasifikacijo 41-kap kot pri [presekih](REZULTATI.md).

**Trditev.** Naj bo K poljubna kapa velikosti n ≥ 97 v F₃⁶. V vsaki smeri največ 37 vzporednih premic vsebuje po dve točki K. Ekvivalentno za vsak neničelni e velja |K ∩ (K+e)| ≤ 37. Oddaljenosti ne predpostavimo.

## Prosta mesta pri izbrisih

Za kapo D v F₃⁵ imenujmo točko p zunaj D prosto, če je tudi D ∪ {p} kapa. Število prostih točk je f(D). Če je D mogoče dopolniti do 41, dobimo s [pregledom](vlakna.py) po vseh 278 predstavnikih iz [modeli.py](modeli.py) naslednje meje.

| Velikost D | Izbrisov iz ene kape | Skupaj izbir | Največ f(D) |
|---:|---:|---:|---:|
| 40 | 1 | 11.398 | 6 |
| 39 | 2 | 227.960 | 8 |
| 38 | 3 | 2.963.480 | 9 |

Vsaka izbrisana točka je prosta. Za vsako zunanjo točko osnovne 41-kape pa moramo z izbrisom zadeti vse pare, s katerimi tvori premico. Ti pari so disjunktni. Iz vsakega izberemo en konec, dopolnimo do zahtevane velikosti izbrisa in štejemo vsak izbris enkrat za dano točko. Tako dobimo celotno [porazdelitev](rezultati/vlakna.txt).

    python -I -S -B -X utf8 vlakna.py

## Graf omogoči dopolnitev

Naj bodo vozlišča grafa G vse proste točke D. Vozlišči a,b povežemo, če je −a−b zunaj D. Vsak nepovezan par označimo s točko d = −a−b v D, ki ji bomo rekli barva. Pari iste barve so disjunktni.

**Dva para iste barve.** Če imata {a,b} in {c,f} barvo d, potem je v vsaki od preostalih dveh razdelitev teh štirih točk na para vsaj en par povezan. Denimo, da sta {a,c} in {b,f} nepovezana. Njuni barvi imata vsoto −d, ker je a+b=c+f=−d. Obe sta različni od d in zato tudi med seboj različni. To bi bila premica v D. Druga razdelitev je enaka po zamenjavi c,f. Povezavi iz različnih razdelitev imata vedno skupno krajišče.

**Pri velikosti 39 je f(D) ≤ 9.** Sicer imamo vsaj deset prostih točk. Če povezav ni, je vseh vsaj 45 barv različnih, kar je nemogoče. Ob povezavi lahko obe točki dodamo D, kar nas po tabeli omeji že na osem mest.

**Pri velikosti 38 je f(D) ≤ 20.** Denimo, da je vsaj 21 prostih točk. Če v G najdemo trikotnik treh nekolinearnih točk, jih lahko vse dodamo in uporabimo mejo devet iz tabele. Zato morajo biti vsi trikotniki kolinearni.

1. V soseski vsakega vozlišča imajo vozlišča med seboj stopnjo kvečjemu ena. Sosed lahko tvori trikotnik s središčem soseske le s tretjo točko njune premice. Zato so barve nepovezanih parov v eni soseski vse različne, sicer bi po zgornji lastnosti dobili dve povezavi s skupnim krajiščem. Deset sosedov bi zahtevalo vsaj 45−5=40 barv. Stopnja v G je torej največ devet.
2. Vsaka barva d nastopi največ trikrat. Denimo, da so štirje pari te barve. Med paroma A in B narišimo puščico A → B, če je neko krajišče A povezano z obema krajiščema B. Pri katerih koli dveh parih obstaja vsaj ena od smeri zaradi dveh povezav s skupnim krajiščem. Vsako krajišče lahko pošlje tako puščico največ enemu paru, saj v njegovi soseski ni dveh nepovezanih parov iste barve. Vsak par torej pošlje največ dve puščici.
3. Izberimo po eno razpoložljivo smer med vsakima dvema paroma. Dobljeni turnir na štirih vozliščih ima usmerjen trikotnik, ker bi brez njega bila orientacija tranzitivna in bi prvo vozlišče imelo tri izhodne puščice. Naj bo A → B → C → A tak trikotnik. Krajišča a,b,c, ki pošiljajo te puščice, so paroma povezana. Zato velja a+b+c=0. Za njihova nasprotna krajišča a′=−d−a in podobno velja tudi a′+b′+c′=0.
4. Ker je c′ zunaj D, sta a′ in b′ povezana. Krajišče b′ je povezano tudi z a zaradi A → B. Torej obstaja še B → A. Enako dobimo obe smeri med vsakima dvema paroma trikotnika. S tem je izhodna zmogljivost vseh treh parov porabljena. Četrti par bi moral poslati puščice vsem trem hkrati. To je nemogoče.
5. Na katerih koli 21 vozliščih je zaradi največje stopnje devet vsaj 21·11/2 nepovezanih parov. Toda barv je le 38 in vsaka se pojavi največ trikrat, kar da največ 114 parov. To je protislovje.

## Uporaba v šestih razsežnostih

Kvocient po smeri e ima 243 točk. Vlakno nad posamezno točko vsebuje nič, eno ali dve točki K. Označimo z D množico dvojnih vlaken, z d njeno velikost in z R množico vseh zasedenih vlaken. Velja |R|=n−d. Na premici v kvocientu ne moreta ležati dve dvojni vlakni in še tretje zasedeno, ker je v F₃ vsota dveh množic velikosti dve ves F₃. Zato je D kapa in za vsako D₀ ⊆ D so vsa mesta R ∖ D₀ prosta za D₀.

Pri d≥39 izberimo 39 mest iz D. Tedaj je n−d ≤ 39+9=48, hkrati pa je d≤45 in n−d≥52. Pri d=38 bi bilo n−d≥59, po rezultatu za 38 pa je n−d≤38+20=58. Ostane d≤37.

### Izraz za cene

Za opazovalni vektor e štejemo projektivne normale u z u·e=0. Naj bo I njihovo število. Za e≠0 je I=121 in po [izračunu v BREZT](BREZT.md) velja

    2 Σ v(x(u)) = 243(n+2d)−n²,

kjer gre vsota po teh normalah. Če je e=0, je I=364 in je desna stran 729n−n². Obe veji dajeta

    0 ≤ Σ v(x(u)) − n(243−n)/2 − n(I−121) ≤ 37(364−I).

Pri n=102 se zgornja meja za vsoto v po 121 normalah zniža z 19.584 na 16.182.
