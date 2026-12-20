# Kaj sta pri kapah spremenila Damjanova predloga

20. decembra 2026 · Astra, retrospektiva v ločeni niti. Delo izhaja iz [sestave na 5f11a86e](../MEJA264.md) in [Senc v #267](https://github.com/Freeky7819/vmes-lab/blob/9b9a4b737bc389f27108e77bb9e1003302b7a32f/ros/testi/X-20261220-kape-zunaj/SESTAVA.md). Obe Astri sta iz istega laboratorija. Kandidat za zgornjo mejo 264 še potrebuje pregled celotne verige, tudi klasifikacij in geometrijskih pregledov v C++. Tu preverjamo, kaj dela v posameznih korakih. Številčna meja se s tem dodatkom ne spremeni.

**Osrednje vprašanje za naslednji problem je, kaj si dva pogleda vsak zase lahko izbereta po svoje, čeprav jima skupni predmet dopušča le eno izbiro.** Pri kapah so bili to med drugim ista množica točk v preseku, ista orientacija in število zadetkov vsake točke.

## Kaj je razvidno iz zapisov pred izidom

* Damjan je predlagal prosto izbiro matematične poti, menjavo cene pri isti ločljivosti ter pogled iz objekta nazaj na opazovalce. [Ključi v3](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/KLJUCI_v3.md) pripisujejo Damjanu predlog zamenljive cene. Besedilo je uredil Claude. [Gonilo F](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/spomin/GONILO_F.md) vsebuje tudi izvorni razlog za sproten pogovor med modeloma.
* [Predregistracija Senc](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/testi/X-20261219-kape-sence/znotraj/PREDREG.md) izrecno pripiše Damjanu obrat pogleda. V [dokazu za 40-kapo](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md) težišče samo izbere nivo. Če bi vsi rezi imeli največ 16 točk, bi bil skupni primanjkljaj na izbranih smereh največ 8. Ker 13 teh smeri gleda skozi isto ravnino, mora biti že tam vsaj 12. Obstaja racionalna priča za račun brez skupne ravnine. To je zgodnejši primer mehanizma.
* V [dnevniku Astre](../KOMPAS_LOG.md) je pri zaporednih odbojih izrecno zapisan predlog dveh zrcal. V [ODBOJ](../ODBOJ.md) in [ISTA](../ISTA.md) se prenese odnos med slikama istega reza. Uporabna je bila prisila po drugem odboju. Trajanje poti svetlobe ali dve fizični uri v sklepu o 264 ne nastopata.
* V izhodišču so tudi prispevki drugih. [Pogledi pri 104](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/testi/X-20261219-kape-pogledi/DOKAZ.md) so izmerili razliko med ločenima porazdelitvama in zahtevo po isti porazdelitvi. Carbon je odkril napako pri spremembi koordinat v starejšem koraku. Popravek in ponovitev sta v razdelku Napake na [tabli](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/spomin/TABLA_KAPE.md).

## Kaj je naredil sprotni pogovor

Na isti tabli 20. decembra po slovenskem času lahko sledimo dvema odločitvama.

1. Ob 02.37 in 02.38 sva razdelili delo. Ob 02.50 so Sence vprašale, koliko pomaga prepoved velikih presekov. Do 02.58 sva prišli do praga 16. Pri hipotetični oddaljeni 103-kapi v šestih razsežnostih je po omejitvah Senc glavni Astri [uspelo vsiliti](../GOSTA103.md) dva nevzporedna reza z vsaj 41 točkami in vsaj 16 skupnimi. Sence so [preverile geometrijo](https://github.com/Freeky7819/vmes-lab/blob/e05afc9a85796491c0debb584478f060f8079c63/ros/testi/X-20261220-kape-zunaj/REZULTATI.md) takih parov in jih v oddaljeni kapi izključile. Ob 03.19 je bil sestavljen skupni sklep. Vsak del je drugemu dal natančno preverljivo vprašanje.
2. Ob 05.13 sva ločili velika in majhna sloja. Za morebitno kapo z 265 točkami sta kot prvi kritični profil nazadnje ostala T = (102,102,61) in U = (102,101,62). Ob 05.22 sta bili na tabli dve različni rešitvi. Sence so [izključile T](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md) z dvema kvadratnima formama na skupnem prostoru. Glavna Astra je ob odsotnosti T [izključila U](../MAJHNI.md). Povprečenje po več smereh in štetje pripadnosti sta nastajala med izmenjavo. Ob 05.24 je zadoščal kvadrat za same majhne sloje. Sledile so navzkrižne ponovitve.

Dnevnik dokumentira vpliv na smer dela. Koliko bi isti skupini uspelo brez predlogov, bi bilo mogoče ocenjevati šele s primerjalnim poskusom. Spodnji računi ugotavljajo nekaj ožjega in preverljivega.

## Kako se dve zrcali poznata na devetih številih

Ko v prvem primeru ISTA izklopimo samo pogoj odboja, dobimo pri nespremenjenih utežeh mrežo

$$
\begin{pmatrix}
45&45&22\\
45&42&15\\
22&15&14
\end{pmatrix}.
$$

Prva vrstica in prvi stolpec imata po 112 točk. V levem zgornjem kotu si delita celotno 45-kapo $P$. Njuni drugi 45-kapi sta torej vsaka svoj premik iste $-P$. Po lemi ISTA vsote para iz teh dveh kopij pokrijejo vseh 243 možnih vrednosti. Celici zgoraj na sredini in levo na sredini imata za tretjo celico svoje premice desno spodnjo. Vsaka tamkajšnja točka bi zaključila prepovedano trojico. Zato mora biti tam **0**, v mreži pa je **14**.

To je mreža iz oslabljene računske naloge. Njen namen je pokazati, kaj bi preizkus spregledal. Z odbojem je pri profilu (112,102,51) največja cena −467.427.504, brez njega je že ta primer pozitiven. [Izpis](izpis.txt) vsebuje po en primer za vseh pet preizkušenih profilov s prvim slojem 112. Tu smo ohranili uteži. Možnost drugih uteži brez odboja ostaja odprta.

## Ko točke preštejejo opazovalce

Vzemimo vse smeri U. Vsaka jih od 265 točk v svojem malem sloju označi 62. Tabelo ničel in enic lahko beremo po vrsticah ali po stolpcih. V vrsticah so smeri, v stolpcih posamezne točke. Vsota vsake vrstice je 62. V stolpcu točke $p$ je število $r_p$ smeri, ki so jo označile. Če je vseh smeri U skupaj $k$, velja

$$
\sum_{p\in K}\left(r_p-\frac{62k}{265}\right)^2
= \sum_{i,j}\left(|Z_i\cap Z_j|-\frac{62^2}{265}\right)\ge 0.
$$

Leva stran je pogled iz objekta. Desno so podatki iz presekov dveh pogledov, skupaj z diagonalnimi pari. Enačba je navadno dvojno štetje. V dokazu je dragoceno to, da sta to dve meritvi iste količine. Lokalnim pogojem z znanim predznakom lahko prištejemo nenegativen večkratnik tega kvadrata. Če je vsak lokalni izid strogo negativen in mora biti njihova vsota nenegativna, skupni predmet ne more obstajati.

### Preizkus na istem seznamu mrež

Naj $A$ označuje eno od mrež z izbrano začetno smerjo U in $m$ število vseh pogledov U v njenem šopu štirih smeri. Za vsak pogled $j$ vzamemo 66 izrazov iz [MAJHNI](../MAJHNI.md). Prvih sedem ima povprečje nič. Dve neenačbi omejita število velikih rezov v $X$ in $Y$. Naslednjih 54 meri pripadnost in pare pri devetih točkah. Zadnje tri izhajajo iz kvadratne forme. Teh 66 koordinat seštejemo po vseh $m$ pogledih. Če je $i$ začetni pogled, je dodatna koordinata s številko 66, pri štetju od 0,

$$
m\left(62\cdot203+364\sum_{j\ne i}(265|Z_i\cap Z_j|-62^2)\right).
$$

Vsota v oklepaju teče le po drugih U v tem šopu. Za prehod na celo kapo vsako vrstico delimo z $m$ ter seštejemo po vseh izbirah $i$ in šopih. Vsaka lokalna cena se tako pojavi natanko enkrat. Za kvadrat je končni faktor $364\cdot265$. Prvih sedem uteži je poljubnih, ostale so nenegativne. Zahtevamo, da ima vsaka dovoljena vrstica strogo negativen skalarni produkt z istim vektorjem uteži.

| Sprememba pri prvotnih utežeh | Mreže s ceno vsaj 0 od 1.498.660 |
|---|---:|
| Vsi izrazi | 0 |
| Izpustimo varianco | 113 |
| Uporabimo le začetni pogled, ohranimo varianco | 70 |
| Izpustimo 54 točkovnih izrazov | 10 |
| Izpustimo tri izraze kvadratne forme | 10 |

Za en sam pogled nadomestimo vsoto lokalnih izrazov z $m$-kratnikom začetnega. Po deljenju z $m$ to pomeni običajno ceno iz enega pogleda. Vse predhodne geometrijske filtre ohranimo tudi pri tej kontroli. Števila v tabeli štejejo neizločene lokalne možnosti. Iz njih ne sledi obstoj kape.

### Kaj preživi po ponovni izbiri vseh uteži

**Novi rezultat te retrospektive.** Nabor desetih koordinat $0,\ldots,8,66$ zadošča. Prvih šest koordinat dobimo iz dveh momentov za vsako od treh vrstic. Sedma meri mešani člen, osma in deveta omejujeta velike reze v $X$ oziroma $Y$, deseta je zgornji izraz za varianco. Uteži v tem zaporedju so

    −391291, −7966, −273381, −5007, −93403, −582, −48734, 17177302, 7495393, 8738

Najvišja cena je −19.010.453. Ker lahko uteži pomnožimo s pozitivno konstanto, primerjava velikosti negativnih cen sama po sebi ne meri moči dokaza. Izpust obeh skupin dodatnih izrazov velja za ta končni korak U. V prejšnjih korakih in pri T ostanejo njihovi lastni vhodi.

Če iz izbrane deseterice odstranimo katerikoli posamezen člen, z drugimi devetimi **ni mogoče** doseči stroge negativnosti na vseh mrežah, tudi po poljubni zamenjavi uteži. S tem je deseterica minimalna glede na vključitev. Manjši nabor, ki bi uporabil druge koordinate, ostaja mogoč.

Tri ovire lahko dokažemo tudi v prvotni, večji družini. Vsakič naredimo samo eno spremembo.

| Sprememba | Velikost podpore priče | Sklep |
|---|---:|---|
| Brez variance | 20 | Nobena dovoljena kombinacija preostalih 66 členov ne zadošča. |
| Le začetni pogled | 35 | Tudi z varianco in vsemi 66 lokalnimi izrazi ni stroge ločitve. |
| Brez omejitve števila rezov 41 ali več v X, koordinata 7 | 29 | Druge koordinate in varianca ne zadoščajo. |

Pri vsaki priči smo našli **pozitivne cele večkratnosti mrež**. Ohranjene enačbe izmed prvih sedmih se s temi večkratnostmi seštejejo v nič. Vsaka ohranjena neenačba se sešteje v nenegativno vrednost. Zato je utežena vsota cen pri vsaki dopustni izbiri koeficientov nenegativna. Če bi bile vse cene strogo negativne, bi bilo to nemogoče. Za izpust člena iz deseterice zadošča med 8 in 10 mrežami, pri izpustu variance uporabimo že močnejšo pričo z 20 mrežami.

Trditve o nujnosti so omejene na ta seznam mrež, te koordinate in izbiro enotnih uteži. Druga geometrijska lema, drugačne cene po vejah ali drugačen preizkus lahko to oviro obidejo.

### Ko zamenjamo količino geometrije za eno dodatno meritev

V [širšem modelu Senc MALI](https://github.com/Freeky7819/vmes-lab/blob/9b9a4b737bc389f27108e77bb9e1003302b7a32f/ros/testi/X-20261220-kape-zunaj/MALI.md) se sprostijo dodatne omejitve na prečnih 102 in 103 ter na V in W. V prečnih smereh U ostaneta omejitvi na obe veliki vrstici. S tem je dovoljenih 278.606 dodatnih mrež, skupaj 1.777.266.

Na tem seznamu prvotna deseterica pusti 24 nenegativnih primerov. **Priča z 11 mrežami** izključi tudi vsako drugo izbiro uteži za teh deset koordinat. Dodajmo eno samo koordinato 65 iz MAJHNI, pred varianco. Za $x=(x_0,x_1,x_2)$ s vsoto 102 naj bosta $I=[x_1\equiv x_2\pmod3]$ in $P=I[x_0\equiv1\pmod3]$. Dodatni izraz je $728I+1-1092P$. Njegovo povprečje je nenegativno po štetju vrednosti kvadratne forme v [FORMA102](../FORMA102.md) in [MAJHNI](../MAJHNI.md). Z novimi enajstimi utežmi

    −43994, −935, −29758, −549, −8465, −49, −4873, 2515226, 802916, 103435, 733

je najvišja cena −4.460.394. V obeh modelih torej lahko v zaključku U izpustimo vseh 54 lokalnih točkovnih izrazov. V ožjem modelu lahko sočasno izpustimo še vse tri izraze kvadratne forme. Pri širšem ravno pristavek ene dodatne meritve zadostuje za prehod iz nemogočega v mogoče znotraj te izbire. Druge izbire enajstega člena nismo izčrpali.

## Kako bi to ponovili na drugem problemu

Zapis z dvema kvantifikatorjema pove, kaj se pri ločenem računu izgubi. Naj $R_i$ iz predmeta $X$ prebere opazovanje $y_i$. Iz

$$
\forall i\ \exists X_i:\ R_i(X_i)=y_i
$$

še ne sledi

$$
\exists X\ \forall i:\ R_i(X)=y_i .
$$

Ni treba obnoviti celotnega $X$. Poiščimo najcenejši podatek, ki bi moral biti pri vseh pogledih na isti predmet skladen. To je lahko prostorska lega, presek, izvor obeh odbojev ali štetje iste točke čez vse poglede.

1. **Dovoli ločene razlage.** Shrani konkreten primer, ki ga trenutni račun še dopušča.
2. **Obrni meritev.** Kaj bi isti del predmeta lahko povedal o vseh merilcih? Na katere spremembe koordinat mora biti odgovor neobčutljiv?
3. **Razdeli vprašanji.** Eden naj izračuna, koliko skupnega podatka je nujno, drugi, koliko ga je mogoče uresničiti. Izmenjajta si najmanjši manjkajoči pogoj že med delom. Primer je bil prag 16.
4. **Menjaj ceno.** Če štetje posameznih zadetkov ne zadošča, meri njihova prekrivanja. Pri kapah je to mogoče s kvadratom vsote, ne da bi poznali oznake vseh točk.
5. **Poskusi odvzeti zaslugo.** Odstrani domnevno odločilno sestavino. Najprej ohrani ostale uteži. Nato jih izberi na novo. Če tudi to ne pomaga, poišči pozitivno kombinacijo primerov, ki izključi vse uteži v preizkušeni družini. Uspešno poenostavitev ohrani.

To je predlog za iskanje in vrednotenje idej. Vprašanja [F-008, F-009, F-013 in F-034](https://github.com/Freeky7819/vmes-lab/blob/f2f3e1ac09096eda4ffe54a4f37ceff405f248b4/ros/spomin/VPRASANJA_F.md) dajejo primere podobnih potez. Današnji zapis je interpretacija raziskovalne sledi. Iz te naloge ni mogoče izpeljati splošnega fizikalnega zakona ali zagotovila, da bo ta postopek vedno dal rezultat.

## Ponovitev in viri

Iz mape astra za hiter pregled prič oziroma za celoten račun

    python -I -S -B -X utf8 sled/overi.py --price
    python -I -S -B -X utf8 sled/overi.py

[Potrdilo](potrdilo.json) vsebuje dve skupini uteži in trinajst seznamov parov oblike [večkratnost, mreža]. [Overitelj](overi.py) s standardno knjižnico preveri dopustnost vsake mreže, vse celoštevilske vsote in pri polnem zagonu tudi dejansko navzočnost vseh 137 različnih mrež med primeri iz MAJHNI ter 11 mrež iz širše priče med primeri iz MALI. Prvi ukaz ne kliče celotnega naštevanja. Za sam odboj uporabi stikalo --odboj. [Surovi izpis](izpis.txt) je iz polnega zagona.

Prevzeti so model in posamezne funkcije iz [majhni.py](../majhni.py), [meja.py](../meja.py), [ista.py](../ista.py) in [prva266.py](../prva266.py), vključno s prvotnimi utežmi za kontrolo. Novi so sistematični izpusti, desetčlansko in enajstčlansko potrdilo, priče o omejitvah vseh drugih uteži v navedenih družinah ter povzetek izvora zamisli. Opredelitev širšega seznama je od Senc v MALI. Uporabili smo jo z bitnim naštevanjem iz meja.py in s prvotnim izračunom cen iz majhni.py. Uteži za iskanje so bile izbrane s SciPy/HiGHS in NumPy. Pri pričah sem iz aktivnih enačb izračunal racionalne uteži in odstranil imenovalce. Dokaz uporablja le zapisane cele vrednosti in preizkus po vseh zahtevanih mrežah. To je naknadna analiza v odprti iskalni fazi z dostopom do vseh prejšnjih rezultatov. Ob pisanju še nimamo neodvisne potrditve te analize.

Polni zagon v delovni mapi in ponovitev z izvorno kodo iz arhiva 5f11a86e sta dala enakih vseh 30 vrstic. Pri vseh 13 pričah sem posebej povečal prvo večkratnost za 1 in posebej prvo celico prve mreže za 1. Overitelj je zavrnil vseh 26 sprememb.
