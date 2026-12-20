# Dva nujna histograma in trije zadnji profili

**Kandidat za a(7) ≤ 265.** Po [ODBOJ](ODBOJ.md) so za 266-kapo mogoči kot največji profil samo T=(102,102,62), U=(102,101,63) in V=(102,100,64). V teh profilih so 102-rezi oddaljeni. Spodaj izključim vse tri. Vsaka večja kapa bi vsebovala 266-kapo, zato je to dovolj za navedeno mejo.

Uporabljam vhode iz ODBOJ in [SPOJ102](SPOJ102.md). Pri oddaljenih 101 in 102 dodatno uporabim, da imajo **v vseh smereh skupaj kvečjemu en sloj z vsaj 42 točkami**, po [Sencah, STO_ENA §3](https://github.com/Freeky7819/vmes-lab/blob/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj/STO_ENA.md). Iz oddaljene 102-kape lahko odstranimo točko zunaj unije dveh izbranih slojev in dobimo oddaljeno 101-kapo z istima slojema. Pri 102 potrebujem še mejo 14 za stik nevzporednih 42 in 41+ po [STO_DVE §1](https://github.com/Freeky7819/vmes-lab/blob/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj/STO_DVE.md). Ta tudi sledi iz STO_ENA §1 z izbrisom zunaj obeh slojev.

Ta pot uporablja P103 iz skupnega dela. P102 in omejitve preseka dveh 41-kap pri 102 **ne potrebujemo**. Pri 103 je za P103 uporabljena izključitev preseka 16 ali več med dvema 41-kapama. Sklep je kandidat do pregleda celotne verige, tudi klasifikacij v manjših razsežnostih in geometrijskih izračunov s C++ iz [#267](https://github.com/Freeky7819/vmes-lab/pull/267). Novi koraki so v celoti preverjeni s standardno knjižnico Pythona in celimi števili. Numerično iskanje s SciPy/HiGHS in priprava mrež s C++ pri tem nista del overitelja.

## Ponovitev zadnjih korakov

Po preverjanju predhodnikov, iz te mape

    python -I -S -B -X utf8 odboj.py
    python -I -S -B -X utf8 prva266.py 4
    python -I -S -B -X utf8 vrh266.py 3
    python -I -S -B -X utf8 dvojnispoj.py

[Zadnji overitelj](dvojnispoj.py) uporablja [celoštevilsko potrdilo](dvojnispoj.json) in obnovi tudi histograme velikosti 41 in 42. [Primerjalni izpis](rezultati/dvojnispoj.txt) vsebuje število ocen in vse največje vrednosti. Števec se pri ponovni uporabi iste družine mrež z različnimi cenami poveča za vsako preverbo.

## Profil U z bližnjo 101

Obravnavamo najprej primer, ko je drugi sloj v U bližnji. Za račun zamenjamo prva dva sloja. Prepovedi večjih profilov v prečnih smereh še vedno veljajo za urejeno trojico U. Pri podkapi 112-kape uporabimo enačbe hill iz [MEJA](MEJA.md) in afine kombinacije iz [ZID](ZID.md). Po enajstih izbrisih običajni nivo ostane pri vsaj 25, zato min≤22 prepozna posebno smer.

Ostane ena zunanja točka y in dvanajst izbrisov iz M. Skozi y poteka deset disjunktnih sekant M, skozi središče jih je 56, zato y ne more biti središče. Na vsaki od desetih sekant izberemo en izbris, ki jo zadene. Od preostalih dveh izbrisov lahko enega vrnemo. To da 102-kapo v M z eno dodano točko. Vsak profil 101-kape zato dobimo z odvzemom ene enote iz profila kakega od 853 predstavnikov velikosti 102 iz [BLIZU](BLIZU.md).

Naj bo x prva vrstica, σ=[min(x)≤23]. Navadni nivo ostane pri vsaj 24, v posebni smeri je mali nivo enoličen. Poleg sedmih osnovnih enačb ima cena še

    364σ − 56,    364σ(22−min(x)) − (11·12−20).

Vsak izbris je v malem nivoju enajstkrat, y pa dvajsetkrat po [MEJA](MEJA.md). Dodamo 20 neenačb afinih kombinacij in dve oceni za energiji drugih vrstic po posebnih smereh iz [NUJNI102](NUJNI102.md). Drugi sloj je oddaljena 102-kapa, zato ima vse profile v D. Pri 829.650 in 820.716 mrežah dobimo največ −5.600.692 in −6.631.193.

## En zunanji in dva notranja računa

X je prva 102-kapa, Y drugi sloj, po potrebi tudi 102-kapa. Pri U je po prejšnjem koraku Y oddaljena 101-kapa. V vseh vejah je zunanji profil največ t. V vsaki prečni smeri preverimo vse tri vsote do 102 kot v SPOJ102. Tudi v morebitnih ponovitvah 102 na prečnih premicah dopustimo vse tri vrste.

Za zunanjo ceno O uporabimo sedem osnovnih enačb in 20 neenačb iz ZID. Za vsak oddaljeni sloj velikosti 101 ali 102 v t dodamo še neenačbo z nenegativno utežjo in nenegativnim povprečjem

    1 − 364[max(vrstice)≥42].

V notranjem računu za oddaljeno 102 uporabimo ceno I iz [SPOJ102](SPOJ102.md). Izbrani profil p naj bo v isti smeri kot prva vrstica tega notranjega računa v smislu izbire treh vzporednih slojev. Kadar je v p že 42, so v vseh prečnih smereh največji sloji do 41. Kadar je vključena oznaka extra, dodamo preizkus iz [#264, razdelek 5](../../X-20261219-kape-pogledi/DOKAZ.md) po vseh devetih afinih točkah. Uporablja se samo pri profilih z največjim slojem do 41. Za izbrano točko v vrstici velikosti n, nivo velikosti m, h=121m−40n in velikosti drugih vrstic b,c uporabimo

    R = 3(121 binom(m,2) − 13 binom(n,2)) − (n−1)h,
    J = 121 Σᵢ yᵢ z₋ₖ₋ᵢ − 40bc,

kjer k označuje nivo izbrane točke. Povprečji sta 81-krat števili notranjih oziroma prečnih sekant. Vključen je vsak od štirih izrazov R, ⌊n/2⌋(81−h)−R, J in min(b,c)(81−h)−J. Povprečja so nenegativna, ker je pri zasedeni točki število sekant nič, drugod pa so pari disjunktni. Koordinate izračuna bc_extra.

Pri enem notranjem računu uporabimo isti par preizkusov kot v SPOJ102. Pri dveh ima certifikat za vsakega svojo funkcijo fᵢ na D in svojo notranjo ceno Iᵢ. Za zunanje vrstice x,y ter izbrani profil pᵢ z notranjimi prečnimi profili qᵢⱼ preverjamo

    O + f₁(sort(x)) + f₂(sort(y)) < 0,
    364 Iᵢ − fᵢ(pᵢ) − 121 Σⱼ fᵢ(qᵢⱼ) < 0    za i=1,2.

Po 121 mrežah v posameznem notranjem računu nastopa vsaka druga smer natanko enkrat. Če sta G₁,G₂ dejanska histograma v X,Y, dobimo fᵢ·Gᵢ>0 za oba. Po 364 zunanjih mrežah pa je f₁·G₁ + f₂·G₂ < 0. To je protislovje. Povezava torej ne zahteva enakosti histogramov obeh kap. Vsaka od njiju ima svoj histogram, ki ga vidi tudi isti zunanji račun.

## Vrstni red izključitev

* Pri T lahko X in Y zamenjamo. Izključimo najprej (42,40,20) in potem (42,39,21) v kateremkoli od njiju, vsakič posebej iz 45 in iz Δ. Profil odstranimo pri obeh po pregledu obeh tipov.
* Če katerikoli od X,Y vsebuje P=(41,41,20), ga postavimo v X. Za Y je po merilu kritičnosti iz PREHOD nujna vsaj ena kritična smer. Ker sta prvi dve že izključeni, je prva prisotna med P, (41,40,21), (41,39,22), (40,40,22), (40,39,23). Pri vsaki od petih možnosti seštejemo oba notranja računa z zunanjim po zgornjem postopku. Predhodne profile s tega seznama izključujemo samo na strani Y. Za X velja ves čas isti pogoj o P.
* S tem P odpade v obeh. Za (41,40,21) zdaj zadošča en notranji račun. Nato je že sama zunanja cena na vseh preostalih mrežah strogo negativna.
* Pri U z oddaljeno 101 in pri V je za X dovolj izključiti samo P z enim notranjim računom. Obakrat sledi zunanja izključitev.

V datoteki sta najprej veji za bližnjo 101. Pri vsakem od T,U,V so nato zapisani notranji profili z oznako vrste, zastavico dodatnih sekant, morebitnim drugim profilom, utežmi za O in pari uteži za Iᵢ ter vrednosti fᵢ po vrstnem redu D. Na koncu je cena zaključka brez notranjih računov. Overitelj sam zahteva vsa razvejanja in vse nenegativne predznake.

Skupaj je preverjenih **454.538 notranjih in 17.762.502 zunanjih mrež**. Pri zaključkih za T,U,V so največje vrednosti −9.083.779, −7.258.645 in −679.783. S tem je izključena velikost 266.

Novost tega koraka je sestava dveh notranjih histogramov z enim zunanjim pri T in prenos označene bližine 102 nazaj na 101 v U. Ločeno sta bili v pilotu mogoči tudi ceni ob močnejšem pogoju za stik dveh 41 pri 102. Ta druga pot ni vhod certifikata.
