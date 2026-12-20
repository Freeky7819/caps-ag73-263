# Kolikokrat se žarek po dveh odbojih vrne v kapo

Izberimo različni središči p,q in obrnimo točko z Rₚ(x)=−p−x, nato z Rq. Rezultat je x+v za v=p−q. Po treh takih premikih smo spet na začetku. Naj bo K kapa in

    d(v) = #{x ∈ K, x+v ∈ K}.

Vsaka premica v smeri v prispeva natanko en povratek, če sta na njej dve točki K, sicer nič. Središči smeta biti poljubni. Zlasti lahko za opazovalca vzamemo točki K.

**Izida.** V F₃⁶ je pri vsaj 102 točkah d(v) ≤ 37 za vsak v ≠ 0. V F₃⁷ veljajo naslednji pragovi.

| Velikost kape vsaj | 229 | 234 | 240 | 242 | 245 | 249 | 254 | 260 | 263 | 266 | 268 | 270 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dvojno zasedenih premic največ | 102 | 101 | 100 | 99 | 98 | 97 | 96 | 95 | 94 | 93 | 92 | 91 |

[Šest razsežnosti](vrnitev.py) uporablja [vrnitev.json](vrnitev.json), [sedemnajst.py](sedemnajst.py) in družine iz [DOPOLNITEV](DOPOLNITEV.md). [Sedem razsežnosti](vrnitev7.py) uporablja [vrnitev7.json](vrnitev7.json), rezultat prvega izračuna in dopolnitev od 105. Vhodi o 41-kapah so isti kot v dokazu za 270. Projektivnega izreka iz FAZA.md tu ne potrebujemo.

## Dve vrsti mest na projekciji

V kvocientu po smeri v označimo z D množico dvojno zasedenih mest, z U enojna. Naj bo d=|D|. Že dve različni dvojni vlakni na skupni premici projekcije izključita vsako točko tretjega vlakna. V F₃ vsota dveh dvočlenskih podmnožic pokrije vse tri vrednosti. Zato je D kapa in vsako mesto U se da posamično dodati v D.

Za kapo D v prostoru s Q točkami naj bo W množica vseh mest zunaj D, ki jih lahko posamično dodamo. Na poljubni podmnožici w mest iz W povežemo različna x,y, če −x−y ∈ D. Če ni nadkape velikosti d+2, je graf popoln. V popolnem grafu imajo vsi pari različne oznake −x−y. Če x+y=z+t za dve različni dvojici, so to štiri različne točke, oznake parov xy, xz, yt pa so tri različne točke D z vsoto nič. Torej velja binom(w,2) ≤ d. Funkcija clique vrne največji tak w.

Če ni nadkape velikosti d+3, ima vsak vrh vsaj k=w−1−clique(d+1) sosedov. Po dodatku vrha se namreč vsi njegovi nesosedi še vedno lahko posamezno dodajo, nadkape z dvema dodatnima točkama pa ni.

## Spektralni pogoj iz gostote

Operator odboja je (Rf)(x)=∑_{a∈D} f(−a−x). Na konstantah deluje s faktorjem d. Na paru nasprotnih neničelnih karakterjev zamenja karakterja in ju pomnoži s konjugiranima Fourierjevima koeficientoma D. Njegova kvadrirana norma na tem paru je

    v(a,b,c)=a²+b²+c²−ab−bc−ca,

kjer (a,b,c) šteje D na treh nivojih normale. Če je v grafu minimalna stopnja vsaj k, je skalarni produkt indikatorja izbranih w mest z njegovo sliko pod R vsaj wk. Konstantni del da dw²/Q. Kvadrirana norma preostanka je w−w²/Q. Zato mora v vsaj eni smeri veljati

    (Q−w) √v ≥ Qk−dw.

Funkcija large_profiles pred kvadriranjem preveri predznak. V tem koraku se faza izgubi. V zadnjem razdelku jo izkoristimo drugače.

## Vhodi v štirih razsežnostih

Za velikosti od 14 do 17 preštejemo prosta mesta vseh podkap vseh predstavnikov 17-kap iz [LICE17](LICE17.md). Če nadkape 17 ni, pri 16 velja omejitev s kliko, pri 14 in 15 pa zgornji spektralni pogoj z Q=81, največjim nivojem 9 in k=w−1−clique(d+1). Pri 14 odsotnost 17 ustreza odsotnosti d+3, pri 15 pa izključi že d+2. Preverimo vsa večja w. Pri 18 uporabimo [LICE](LICE.md) in do 20 dodajamo vse možne točke. Vsako 19- ali 20-kapo dosežemo iz katere koli njene 18-podkape po primerni afini preslikavi.

| Velikost | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prostih mest največ | 18 | 16 | 12 | 5 | 2 | 1 | 0 |

Za velikosti 18,19,20 največja večkratnost neničelne urejene razlike po istem pregledu znaša 9,6,6.

## Vhodi v petih razsežnostih

Če je D velikosti od 38 do 45 vsebovana v kapi velikosti vsaj 41, dobimo po vrsti zgornje meje za število prostih mest

    18, 8, 6, 4, 3, 2, 1, 0.

Vir družin je [Thackerayjev izrek 6.3 s prilogo](DOPOLNITEV.md). Za podmnožice 45-kape in Δ uporabimo večjo starševsko kapo X in e=|X|−d. Vsaka zunanja točka, ki postane prosta, zahteva izbris po enega krajišča vsake sekante X skozi njo. Preverimo vsako možno prvo tako točko in vsak izbor teh krajišč. Za vsako drugo zunanjo točko je število še nepresekanih sekant spodnja meja potrebnih dodatnih izbrisov. Preštejemo vse, ki ustrezajo preostalemu proračunu, vključno s prvo, in prištejemo e.

Pri drugih 41-kapah iz istega vira pregledamo vse dane koordinate, vključno z vsemi legami tipa (20,20,1). Za e=0 preštejemo prosta mesta. En sam izbris odpre le točke z eno sekanto. Pri dveh preštejemo še točke z dvema sekantama po vseh štirih izbirah krajišč. Dvakratno plačilo za isto enojno sekanto je dovoljeno, saj iščemo zgornjo mejo. Pri treh izbrisih vsaki zunanji točki z m=1,2,3 sekantami pripišemo po 6/m enot vsakemu njihovemu krajišču. Vsaka sprostitev potrebuje šest enot. Vzamemo največjo vsoto treh cen, delimo s šest in zaokrožimo navzdol. Izbrisane točke vedno prištejemo posebej.

Brez nadkape velikosti 41 je pri d=40 prostih mest nič in pri 39 največ devet po omejitvi s kliko.

## Kritični primer d=38

Če ni nadkape 41 in bi bilo vsaj 26 prostih mest, izberimo poljubnih 26. Najmanjša stopnja je vsaj 16, ker je clique(39)=9. Pri Q=243 da spektralni pogoj samo [12 profilov](vrnitev.json). Naj bo (a,b,c) eden izmed njih, urejen padajoče. V prvem in drugem sloju je največ x in y izbranih mest po tabeli za štiri razsežnosti. V zadnjem jih je torej vsaj z=26−x−y.

Vsak izbrani vrh v zadnjem sloju ima znotraj njega največ c sosedov, v prvem največ x. V drugem jih potrebuje vsaj h=16−c−x. Če je h>y, smo končali. V nasprotnem primeru imata dva vrhova zadnjega sloja največ Δ skupnih sosedov v drugem sloju. Vsak skupni sosed določa drugo predstavitev iste neničelne razlike v prvem sloju, kjer je meja za večkratnost Δ izračunana zgoraj.

Pri i dejanskih vrhovih zadnjega sloja ohranimo pri vsakem natanko h povezav v drugi sloj. Vsota stopenj na drugi strani je ih, vsota njihovih kvadratov pa najmanj (ih)²/y. Po štetju urejenih parov skupnih sosedov zato nujno

    h(ih−y) ≤ Δ(i−1)y.

Za vsak preostali profil in vsak i od z do 26 preverba najde strogo nasprotno neenakost. Tako je prostih mest največ 25. Ker je 2·38+25=101 in so tudi pri vseh večjih d vrednosti 2d+|W| pod 102, dobimo [mejo 37](rezultati/vrnitev.txt).

## Pet enačb po drugem odboju v F₃⁷

Zdaj je D v F₃⁶. Če d ≥ 104 in je v prvotni kapi več kot 224 točk, obstaja enojno mesto. Njegov dodatek da kapo velikosti vsaj 105, vsebovano v 112-kapi M. Ker je bilo iz M izbrisanih največ osem točk, po desetih disjunktnih sekantah noben drug dodatek ne more ležati zunaj M. To bi dalo skupno največ 224 točk.

Pri d med 92 in 103 vzemimo w izbranih **dejanskih enojnih** mest U, kolikor jih predpisuje certifikat. Vseh drugih enojnih mest za ta korak ne potrebujemo. Za vsako od 364 smeri v kvocientu štejemo dvojna mesta (a,b,c) in v istem vrstnem redu enojna (x,y,z). Dovoljene permutacije obeh trojic so skupne. Omejitve so naslednje.

* a ≤ 45 in x ne presega pravkar dokazane meje za prosta mesta pri danem a, če je a ≥ 38. Enako za druga sloja.
* Če a>20, velja 2a+x ≤ 104. Sicer bi ustrezni šestdimenzionalni rez po dopolnitvi 105 ležal v 112-kapi. V tej je vsaka neničelna urejena razlika zastopana največ 20-krat, kar preverimo na modelu. To velja tudi po vrnitvi drugih enojnih mest, zato smemo izbrati le w mest.

Prvi dve enačbi sta običajna momenta v in h za D iz [MEJA](MEJA.md). Tretja je ∑v(x,y,z)=w(729−w)/2, kjer U ni nujno kapa. Preostali dve ohranita medsebojno lego in fazo.

    ∑ [3(ax+by+cz) − dw] = −dw
    ∑ [3((a²+2bc)x+(b²+2ac)y+(c²+2ab)z) − d²w] = −d²w.

Prva vsota uporabi disjunktnost D in U. Vsak par različnih točk ima enako projekcijo v 121 smereh, torej je skupni faktor 3·121−364=−1. Druga uporabi odsotnost rešitev p+q+r=0 za p,q v D in r v U. Vsaka urejena trojica ima projekcijo vsote nič v 121 smereh. Velja isti faktor.

Vsako od petih enačb zapišemo po smereh kot 364-kratnik lokalnega prispevka minus predpisana skupna vsota. Po vseh smereh je vsota vsake koordinate nič. Za vsak d iz [certifikata](vrnitev7.json) dajo uteži na vseh dovoljenih dvojicah trojic strogo negativno vrednost. Zadnja, šesta utež v zapisu je neuporabljen ničelni koeficient iz iskalnega postopka. Preverimo, da je nič. Tako mora veljati |K| < 2d+w v vsaki veji. [Izpis](rezultati/vrnitev7.txt) združi veje po padajočem d.

Ta argument ne potrebuje alternativ o številu oddaljenih rezov in ne uporablja P102 ali P103. Daje omejitve za vsako smer morebitne velike kape. Še vedno ne izključi velikosti 270.
