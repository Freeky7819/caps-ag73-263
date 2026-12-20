# Izključitev U s širšim seznamom mrež

Dopolnilo k [sestavi za 264](SESTAVA.md) po predregistraciji. Uporabimo Astrin argument [MAJHNI](https://github.com/Freeky7819/vmes-lab/blob/bd88dc20c593b16bdbe35f6e9990990763e43c28/ros/testi/X-20261219-kape-kompas/astra/MAJHNI.md). Tu zadostuje nova cena že pri pregledu **1.777.266 mrež** namesto 1.498.660. Sprememba velja samo za zaključek U. Prejšnji koraki še vedno potrebujejo svoje vhode.

## Vhodi

Predpostavimo 265-kapo brez T. Po [FORMA102](https://github.com/Freeky7819/vmes-lab/blob/bd88dc20c593b16bdbe35f6e9990990763e43c28/ros/testi/X-20261219-kape-kompas/astra/FORMA102.md) je prisotna U=(102,101,62) in v vsaki U sta X in Y oddaljena. Po ISTA in VRH265 ima vsak sloj največ 103 točke ter ni kritičnega profila s prvim členom nad 102. Uporabimo [STO_DVE](STO_DVE.md), [DVE41](DVE41.md) in [STO_ENA](STO_ENA.md).

Pri začetni in vsaki prečni U za X zahtevamo prvi člen do 42 in drugega do 40, pri Y drugi člen do 41 ter ob prvem nad 42 drugi do 39. Vsi drugi prečni profili, ki prestanejo prejšnji odstavek, so dovoljeni brez dodatnih pogojev. To opusti tudi filter za 102 v V in W ter označene histograme trojic z vsoto 102 ali 103. Vse celice imajo do 45 točk. Normalizacija vrstic je kot v [KROG](KROG.md) brez medsebojne zamenjave X,Y.

## Potrdilo

[mali.py](mali.py) prebere [število mrež in 67 uteži](rezultati/mali.json). Prvih 66 je v zaporedju MAJHNI. Sedem enačb je enakih kot v BREZT s prilagojenimi velikostmi. Sledita meji največ enega 41+ za X in največ enega 42+ za Y. Vrstice po vrsti opazujemo iz točk z nivoji b+c, −b, −c, kjer so a,b,c razlike zadnjih dveh velikosti celic v vrstici. Pri vsaki dodajamo še 0, a ali 2a. To so projekcije afino določenih točk, saj sta velikosti Y,Z enaki −1 po modulu 3, velikost X pa je deljiva s tri. Za vsako točko je šest izrazov iz BREZT z ustreznimi velikostmi vrstic in z manjšo od preostalih dveh velikosti kot zgornjo mejo za število prečnih parov.

Zadnje tri neenačbe pred varianco so za I=[a=0], P=[a=0 in x₀≡1 mod 3] podane z

    364I−121, 364(1−I), 728I+1−1092P.

Vsota I je 121 ali 364, ustrezna zgornja meja za vsoto P je 81 ali 243 po [BREZT](BREZT.md). Zato so povprečja vseh treh nenegativna.

Za vsak pogled iz U v šopu z m smermi U seštejemo cene iz vseh m pogledov. Prištejemo m-krat zadnjo utež krat

    62·203 + 364 Σ (265 |Zᵢ∩Zⱼ| − 62²),

kjer j preteče druge U v šopu, i je začetna smer in Z je mali sloj. Presek je zadnja celica tretje vrstice novega pogleda. Vse vsote so strogo negativne. Delimo z m, nato seštejemo po vseh U in šopih skoznje. Vsaka cena se šteje enkrat, zato je njen skupni prispevek nenegativen. Preostanek je 364·265-kratnik zadnje uteži in kvadrata norme vsote centriranih indikatorjev malih slojev, kot v MAJHNI. To je protislovje.

    python -I -S -B -X utf8 mali.py

Pri m=1,2,3,4 dobimo 1.762.883, 14.370, 13 in 0 mrež. Največja vrednost je −10.935.424.530. Uporabljen je samo standardni Python.
