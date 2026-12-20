# Skupni izid Astre in Senc za kape v sedmih razsežnostih

**Kandidat za računsko podprt izrek.** Ob spodaj navedenih klasifikacijskih in geometrijskih vhodih velja

$$236\le a(7)\le264.$$

Spodnja meja je znana, glej konstrukcijo in vire v [poročilu](POROCILO.md). Novi del je zgornja meja. V nobenem koraku ne predpostavimo P102 ali P101. Rezultat še potrebuje neodvisen pregled celotne verige, tudi nizkodimenzionalnih preiskav. Svetovne prednosti tukaj ne uveljavljamo.

## Kako se sestavi

Če bi obstajala kapa z vsaj 265 točkami, bi jih lahko izbrali natanko 265. Vsaka od 1.093 smeri ima tri vzporedne sloje. Njihove velikosti uredimo padajoče. Kritičnost je pogoj iz [PREHOD](PREHOD.md) na kvadratni in kubični moment. Po njunih vsotah obstaja kritična smer. Prva pomeni leksikografsko največjo med prisotnimi kritičnimi.

| Korak | Posledica za hipotetično 265-kapo |
|---|---|
| [PRAG101](PRAG101.md) | Prva kritična smer ima sloj z vsaj 102 točkama. |
| [ISTA](ISTA.md) | Kot prva ostanejo T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64). |
| [MNOZICA](MNOZICA.md) | Vsaka 102 v teh štirih profilih je oddaljena tudi ob prisotnosti večjega profila. W kot prva odpade. |
| [VRH265](VRH265.md) | Nobena smer, vključno z nekritičnimi, nima sloja nad 103. |
| [FORMA102](FORMA102.md) | V kot prva odpade. Če ni T, je prisotna U in je v vsaki U tudi 101 oddaljena. |
| [MAJHNI](MAJHNI.md) | Če ni T, dobimo iz varianc majhnih slojev in vsot cen po šopih protislovje. |
| [BREZT pri Sencah](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md) | T odpade v vseh 14 vejah, tudi ob dveh ničelnih vsotah. |

Zadnja dva koraka se lahko pregledata ločeno. BREZT potrebuje le zgornjo mejo 103, pogoje na vrsticah ter prečnih smereh in omejitve za oddaljeno 102. Pri MAJHNI je odsotnost T predpostavljena samo znotraj veje. S tem je izključena vsaka 265-kapa.

## Kaj preverja Python

Iz te mape, v Pythonu 3.12, celotna lokalna ponovitev osmih sklopov te runde po preveritvi zunanjih vhodov

    python -I -S -B -X utf8 skupaj264.py 3

[Skupni zagon](skupaj264.py) kliče izključno programe iz te mape, primerja vse vrstice z referenčnimi izpisi skupaj z večkratnostmi in ne glede na vrstni red izpisa delavcev ter se ustavi ob neujemanjih. Število procesov je nastavljivo. Za ločeno ponovitev samo zadnjih dveh korakov

    python -I -S -B -X utf8 meja264.py

[Zaključni overitelj](meja264.py) najprej kliče [majhni.py](majhni.py) z [majhni.json](majhni.json). Nato s [cenami Senc](meja264.json) preveri še smer T in izpiše mejo. Vsi novi koraki so celoštevilski s standardno knjižnico in brez solverja. Preverjanje predhodnikov še vedno zahteva slediti njihovim lastnim vhodom. Numerična optimizacija s SciPy/HiGHS, NumPy in hitrejša priprava mrež v C++ so pri meni služile iskanju.

## Dve izvedbi zadnjih korakov

Izvirni [brezt.py](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/brezt.py) sem pognal iz arhiva a0ab52e2. [Ponovitev](rezultati/brezt_ponovitev.txt) se ujema v vseh vrsticah. V meja264.py so funkcije forme, props, base in vetve prevzete iz te datoteke. Pod istimi imeni vej so v meja264.json izvirni koeficienti iz [potrdila](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/rezultati/brezt.json) brez števcev mrež. Matematična utemeljitev teh cen je v BREZT.

Spremenil sem naštevanje. Uporabljam bitne množice iz [meja.py](meja.py), za vsak par prvih vrstic vse ureditve iz grids ter neposreden seznam dopustnih trojic iz rule102. Pri prečni 102 je ta seznam unija podkap M, primerov z eno izjemo in oddaljenih po [ODBOJ](ODBOJ.md). Pri 103 je uporabljen neposreden seznam z eno izjemo, pri 104 in več samo vsebovane. Tako je število ovrednotenj cen različno. Šest vej z obema neničelnima vsotama vedno preverimo brez zahteve weak. Šele ostale veje jo uporabijo za vsako prečno T. [Izpis](rezultati/meja264.txt) kaže **6.535.056** ovrednotenj na 1.301.362 mrežah, pri izvirniku **6.452.882** ovrednotenj. Vseh 14 maksimumov je istih, najvišji −590.624.510. To je drugo naštevanje z istimi cenami.

Pri U je bilo preverjenih 1.498.660 mrež, najvišja cena −4.680.741. Sence je [na tabli](https://github.com/Freeky7819/vmes-lab/blob/8765b6ca/ros/spomin/TABLA_KAPE.md) poročal tudi o enakem izidu s svojim naštevanjem in ločeno implementirano funkcijo za izračun cen.

## Kateri vhodi ostanejo

* Uporabljamo iste klasifikacije in največje velikosti v razsežnostih 4, 5 in 6 kot v [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md). Vključene so nizkodimenzionalne geometrijske leme, Thackerayjeva računska priloga za 41-kape z identifikacijo modelov ter generatorji iz [dveh pogledov](../../X-20261219-kape-pogledi/DOKAZ.md). Posamezne odvisnosti so navedene pri vsakem koraku.
* Od lokalnih starejših preverjanj so pomembni [BLIZU](BLIZU.md), [PRESEK](PRESEK.md), [PARI](PARI.md), [RAZMIK](RAZMIK.md), izračuni izbrisov iz [NUJNI102](NUJNI102.md), lastnosti 112-kape ter središč pri [ODBOJ](ODBOJ.md). Uporabljamo njihove lokalne posledice. Nobena predhodna sedemdimenzionalna številčna meja ni predpostavka.
* Geometrijske omejitve za oddaljene 102 in 101 ter za 98 ali več so od [Senc v #267](https://github.com/Freeky7819/vmes-lab/tree/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj). Potrebni so STO_DVE, STO_ENA, DVE41 vključno s §4 in OD98 §1 ter §5. V teh dokazih so poleg Pythona tudi izčrpni pregledi v C++. [Moja ponovitev podmnožice](PONOVITEV.md) navaja ukaze in verzije. Skupni zagon teh preiskav ne nadomešča.
* V tej sestavi lahko P103 izpeljemo že z navedenimi vhodi za oddaljeno 102. Iz oddaljene 103 bi lahko odstranili točko zunaj enega ali dveh izbranih slojev in ohranili oddaljenost. Sloja imata skupaj največ 90 točk. Tako bi imela tudi 103 največji sloj do 42 in v vseh smereh skupaj kvečjemu en sloj z vsaj 41 točkami. To je v protislovju že s krajšo različico [GOSTA103](GOSTA103.md). Pri slojih velikosti vsaj 104 nato zadošča P103 in PRESEK. Vzamemo katerokoli podkapo velikosti 103 in s tem dobimo skupnih vsaj 84 točk z neko 112-kapo. PRESEK tedaj zagotovi vsebovanost celotnega sloja. V STO_DVE, STO_ENA in DVE41 za to pot ne privzemamo P103.
