# Vrzeli med možnimi preseki

Za A kapo v F₃⁶ z vsaj 99 točkami in M poljubno 112-kapo velja močnejši sklep od osnovne različice iz BLIZU.md.

**Če je |A ∩ M| ≥ 84, je |A ∖ M| ≤ 1.** Pri velikosti A vsaj 104 velja A ⊆ M. Posebej se 99-kapa s katerokoli M seka v največ 83 ali v vsaj 98 točkah. Tudi pri tem pragu velja razvrstitev iz BLIZU.md. O optimalnosti spodnjega praga ne sklepam.

Overitelj presek.py uporablja isti model in iste simetrije kot blizu.py. Certifikat so predstavniki desetk iz BLIZU.md, ki jih overitelj ponovno tvori, ter spodnja tabela pragov, ki jo sam izračuna. Končni pregled ne potrebuje iskalnih predlogov.

## Zmanjšanje na eno desetko

Naj bo d=112−|A ∩ M| in 19 ≤ d ≤ 28. Manjše vrednosti pokrije BLIZU.md. Obdržimo vse notranje točke in natanko k=d−13 zunanjih. To je možno, saj je |A| ≥ 99. Iskali bomo že samo teh 99 točk. Ker je d manjši od 56, središča ne more biti med dodatki.

Na vsaki od desetih sekant skozi zunanji dodatek y izberemo eno izbrisano krajišče. Tako kot v BLIZU.md naj bo Tᵧ dobljena desetka. Za 10k=ds+t, 0 ≤ t < d, je vsota velikosti presekov po neurejenih parih izbranih desetk vsaj

    B = d·binom(s,2) + st.

Zato obstaja x, za katerega je vsota |Tₓ ∩ Tᵧ| po vseh y ≠ x vsaj ⌈2B/k⌉. Za (x,Tₓ) zadošča preveriti 18 predstavnikov iz klasifikacije pri 103 v BLIZU.md. Ne predpostavljamo, da A leži v tej 103-kapi. Uporabimo samo delovanje grupe na enem dodatku in desetki.

Za vsako preostalo možno zunanjo točko y zapišemo w(y) kot število njenih sekant, ki jih Tₓ zadene, zmanjšano za tri. Ker vsaka sekanta prispeva največ eno izbrano krajišče, velja

    ∑_{y ≠ x iz izbora} w(y) ≥ ⌈2B/k⌉ − 3(k−1) = h.

| d | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| k | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| h | 7 | 8 | 8 | 8 | 7 | 7 | 6 | 4 | 4 | 2 |

Izbira osnove tri daje malo pozitivnih kandidatov. Funkcija solve našteje vse podmnožice pozitivnih kandidatov v določenem vrstnem redu. Če vsota vseh preostalih uteži ne bi zadoščala, se ustavi. V nasprotnem primeru nadaljuje tudi po dosegu praga. Za vsako možnost, ki doseže prag, imamo že izbrane dodatke C, vključno z x. Če je dosežena vsota uteži h+r, med preostalimi sme biti največ r točk z negativno utežjo. Potrebnih je vsaj k−|C|−r točk z ničelno utežjo. Te rekurzivno izbira funkcija zeros. Če bi katerakoli veja to število dosegla ali bi bil prag že od začetka nepozitiven za število potrebnih ničel, bi overitelj javil napako. Nobena ga ne doseže.

## Preizkus vsakega predloga

Prisiljeni izbrisi D vsebujejo Tₓ. Kadar dodamo y, za vsak prej izbrani z izračunamo −y−z. Če je to že izbran dodatek, nastane premica. Če je točka v M, jo moramo vključiti v D. Preostale obveznosti so robovi na točkah M, po ena sekanta za vsak par še neizbrisanih krajišč skozi katerikoli dodatek. Pokriti jih je treba z največ d−|D| dodatnimi izbrisi. Uporabljamo dve vrsti testa.

1. Požrešno izbrane disjunktne sekante dajo spodnjo mejo za potrebno število izbrisov. Preveliko prirejanje zadošča za izločitev.
2. Od četrtega dodatka uporabljamo še točno odločanje o pokritju grafa. Če je list, lahko namesto njega izberemo njegovega soseda. Pri sami množici disjunktnih robov je potrebna po ena točka. Sicer pri oglišču u poskusimo izbrati vse njegove sosede ali izbrati u. To pokrije vse možnosti, ker je pri neizbranem u treba pokriti vse njegove robove.

Pogoj je monoton pri dodajanju zunanjih točk. Kandidat, ki že v sedanji množici C ne more nastopiti, tudi pozneje ne more. Pri izbiranju točk z ničelno utežjo zato po vsakem koraku obdržimo le še posamično mogoče iz preostalega seznama.

Izpis v rezultati/presek.txt navaja po d števila obiskov v prvem in drugem delu razvejanja. Celoštevilski ključ je |C| v solve, predpona m označuje |C| v zeros. Vrstni red kandidatov vpliva na število obiskov. Za zaključek je odločilna odsotnost veje, ki doseže zahtevano število ničel.

## Posledice

Pri |A| ≥ 104 ena točka zunaj M potrebuje vsaj deset izbrisov in bi pustila največ 103 točke skupaj. Zato so vse v M. Različni 112-kapi imata največ 83 skupnih točk. Pri vseh 99- do 103-kapah z velikim presekom je M enolična, saj bi dve taki kapi vsebovali vsaj 97 skupnih točk.

Pri velikostih od 99 do 103 je razširitev na katerokoli kapo velikosti vsaj 104 torej mogoča le v primeru vsebovanosti v M. Kapa z eno zunanjo točko se lahko razširi do ene izmed 18 kap velikosti 103. Na vsaki sekanti obdržimo en izbris in vse druge izbrisane točke vrnemo.

## Štetje vseh razredov

Po dokazu o enoličnosti M lahko uporabimo Burnsideovo lemo na njeni grupi H iz BLIZU.md. Število orbit je povprečje števila fiksnih objektov po grupi. To sledi iz dvojnega štetja parov objekta in njegove simetrije, saj velikost orbite krat velikost stabilizatorja da red grupe.

Za vsebovane kape velikosti n štejemo izbire 112−n notranjih točk za izbris. Za vsak element grupe H tvorimo produkt faktorjev 1+zˡ po njegovih ciklih dolžine l na 112 točkah. Fiksna izbira je unija ciklov. Koeficient pri stopnji 112−n je torej število fiksnih izbir. Na 80.640 elementih je le 16 različnih tipov ciklov.

Za eno zunanjo točko y uporabimo stabilizator y za vsakega od obeh predstavnikov 1 in 13. Na 92 točkah zunaj sekant ostane isti faktor. Pri permutaciji desetih sekant vzamemo cikel dolžine l. Če izbrišemo oba konca ene sekante, moramo izbrisati oba na vseh l sekantah. Če izbrišemo le en konec, dobimo dve izbiri, kadar se po enem obhodu vrnemo na isti konec, sicer nobene. Ko odmislimo po en obvezen izbris na sekanto, je faktor torej 2+zˡ ali zˡ. Potrebujemo koeficient pri stopnji 103−n. Identiteta da produkt (2+z)¹⁰(1+z)⁹².

| n | Vsebovane v M | Z enim dodatkom | Oba primera |
|---:|---:|---:|---:|
| 112 | 1 | 0 | 1 |
| 111 | 1 | 0 | 1 |
| 110 | 3 | 0 | 3 |
| 109 | 12 | 0 | 12 |
| 108 | 132 | 0 | 132 |
| 107 | 1.882 | 0 | 1.882 |
| 106 | 30.818 | 0 | 30.818 |
| 105 | 453.818 | 0 | 453.818 |
| 104 | 5.916.660 | 0 | 5.916.660 |
| 103 | 68.208.957 | 18 | 68.208.975 |
| 102 | 702.085.647 | 853 | 702.086.500 |
| 101 | 6.508.580.484 | 37.227 | 6.508.617.711 |
| 100 | 54.776.088.825 | 1.159.911 | 54.777.248.736 |
| 99 | 421.340.386.666 | 27.180.997 | 421.367.567.663 |

Overitelj burnside.py primerja koeficiente po povprečenju s [stevila.txt](stevila.txt), kjer sta zunanji orbiti navedeni ločeno. Števili 18 in 853 imata še kontrolo s popolnim seznamom predstavnikov iz BLIZU.md. Od 106 do 112 so zaradi dopolnitve iz MEJA.md v tabeli vsi afini razredi te velikosti. Od 99 do 105 gre za vse s presekom vsaj 84 z neko M. Tu ni privzeta P99.
