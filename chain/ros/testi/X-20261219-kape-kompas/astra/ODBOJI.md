# Kaj vidimo po enem odboju in kaj po dveh

**Nadaljevanje.** [POVEZAVE](POVEZAVE.md) izkoristi tudi povezave med enojnimi točkami in pri 103 ter 104 izostri mejo za oddaljene na 43 sekant.

Tretji del iskanja, 19. decembra 2026. **Meja v tej mapi ostaja 236 ≤ a(7) ≤ 270.** Rezultat tega dela so trije strukturni izreki. Največ je dala zamenjava reference. Za določitev bližine 112-kapi lahko pri velikostih 102 in 103 v F₃⁶ uporabimo samo pare točk vhodne kape.

## Damjanovi dve vprašanji

Kaj lahko zamenjamo poleg cene merjenja in kaj pove čas med zrcaloma? Za opazovalca vzamemo točki p in q. Tretji odgovor daje kapa X sama. Pri vsakem koraku preverimo, ali je slika začetne točke znova v X. Začetne točke so vse točke X. Vmesna točka pri drugem poskusu lahko leži zunaj X.

| Korak | Slika x | Kaj štejemo |
|---|---|---|
| 1 | −p−x | Dvakrat število sekant skozi p in morebitno fiksno točko p |
| 2 | x+p−q | Premice z dvema točkama X v smeri p−q za različna p in q |
| 3 | −(2p−q)−x | Sekante skozi tretjo točko premice pq in morebitno fiksno točko |
| 6 | x | Vse začetne točke |

Ponavljanje istega poskusa ima mejo. V F₃ ima premik za neničeln vektor red tri. Za več podatkov lahko spreminjamo središči ali shranimo, **katere** točke so se vrnile. Pri prvem koraku s p v X dobimo vedno le p. Zato pri merjenju prvega koraka dopustimo vseh 729 središč v F₃⁶, tudi zunanja. Pri drugem lahko za p in q izberemo tudi točki same kape.

V repu so me do izbire meritev pripeljali [trije opazovalci](https://github.com/Freeky7819/vmes-lab/blob/7d7861b72764b370539fd88e7bb3b69ae72e3c21/ros/testi/X-20261217-trije-opazovalci/RAZLAGA_ZA_DAMJANA.md), [vrnitev iz objekta](https://github.com/Freeky7819/vmes-lab/blob/27993c67b16088825b9661e5bc4d27c112b3ec4b/ros/testi/X-20261216-opazovalec-objekt/VRNITEV.md) in vprašanje, kaj bi izmerila [druga ura](https://github.com/Freeky7819/vmes-lab/blob/f0c18cdd8a9560d987c8baf4e3ed77b595ee8eac/ros/testi/X-20261219-sled-in-zrcalo/URA.md). Pri [τ in zrcalu](https://github.com/Freeky7819/vmes-lab/blob/b6f3e85d037a8c926819188910db06818edfa028/ros/testi/X-20261216-tau-zrcalo/README.md) sem pogledal izhodišče o zrcalih. Te povezave so pobude za poskus. Dokazi spodaj ne potrebujejo izrekov iz teh vej.

## Prvi korak in Neonov predlog o fazi

Neon je v Damjanovi priponki predlagal odboj Rₚ, primerjavo faz in amplitud ter mrežo 3 × 3. Pri Fourierjevem koeficientu F v smeri z velikostmi slojev a,b,c sta |F|² in 2 Re(F³) že količini v in h iz [MEJA](MEJA.md). Po vseh smereh sta vsoti določeni z velikostjo kape. Tudi če obe preverimo za vsak znani primer, sami ne ločita dveh kap iste velikosti.

Uporaben podatek dobimo, če v **vseh smereh hkrati** za ničelni nivo vzamemo nivo skozi isto točko p. Pri vsaki smeri kvadriramo razliko velikosti drugih dveh nivojev. Najmanjša vsota teh kvadratov pri 103 točkah je bodisi do 2.673 bodisi vsaj 3.645. V prvem primeru ima kapa z neko 112-kapo vsaj 84 skupnih točk, v drugem z vsako največ 83. To prepoznamo že s štetjem, kolikokrat se pri parih x,y ponovi ista tretja točka −x−y.

Vseh 18 prej klasificiranih bližnjih 103-kap z enim zunanjim dodatkom ima največ 46 sekant skozi eno točko in ta maksimum doseže natanko enkrat. Pri 102 točkah doseže 761 razredov največ 45 in preostalih 92 največ 46. [Dokaz](FAZA.md) velja tudi zunaj seznama. Uporablja graf na enojnih smereh, projektivni izrek [Baráta, Edela, Hilla in Stormeja](https://combinatorialpress.com/jcmcc-articles/volume-049/on-complete-caps-in-the-projective-geometries-over-mathbbf_3-ii-new-improvements/) ter prej dokazane leme. Izvirnega računalniškega iskanja avtorjev nisem ponovil.

**Kaj še manjka za 268 po tej poti?** Po [P103](P103.md) bi 269 točk zahtevalo vsaj en oddaljen 104-rez ali vsaj 52 smeri z oddaljenim 103-rezom. V vsakem takem rezu bi moralo vseh 729 središč imeti po največ 44 sekant. Dovolj bi bilo pokazati, da pri 103 točkah neko središče vedno doseže 45, saj ima tudi oddaljena 104-kapa oddaljeno 103-podkapo. Dokaz tega koraka ostaja odprt.

## Drugi korak in skupna projekcija

Dvojno zasedene premice v eni smeri določijo kapo D v kvocientu. Vsako enojno zasedeno mesto se da posebej dodati v D. Pri štetju ohranimo oznaki obeh vrst mest. Ločeni histogrami bi izgubili, kateri nivoji se ujemajo. V [VRNITEV](VRNITEV.md) iz te povezave dobimo še dve enačbi in z njima meje v vsaki smeri.

* V F₃⁶ ima kapa z vsaj 102 točkama največ 37 dvojno zasedenih premic v vsaki smeri.
* V F₃⁷ je pri 237 točkah meja 101, pri 268 je 92 in pri 270 je 91. Celotna tabela vsebuje dvanajst pragov.
* Za iskanje 237-kape je uporabna še posledica [dopolnitve od 105](PARI.md). Vsak šestdimenzionalni rez ima vsaj 21 točk. Kapo velikosti 236 z rezom velikosti do 19 pa ta argument prepozna kot afino sliko znane konstrukcije.

## Carbon, mreža 3 × 3 in dejanska prosta mesta

[Carbon](https://github.com/Freeky7819/vmes-lab/blob/00746ade3b2a169099f3a554b218fd2d49a8a159/ros/testi/X-20261219-kape-kompas/carbon/POROCILO.md) pri treh rezih med drugim upošteva projekcije težišč. Ko imata A in B dobro določeni težišči, se v tretjem sloju pojavi ena sama točka −o_A−o_B. Točko je mogoče spremljati tudi z našimi prejšnjimi incidencami. Koristno pri njegovem predlogu je, da ista izbira glede težišč velja za vse smeri.

Primerjal sem [podatke](rezultati/primerjaj.txt) obeh izračunov. Ujemajo se vseh 44 histogramov 41-kap in vsi štirje histogrami 42-kap. Pri 42 je v Carbonovi tabeli osem stolpcev povsod ničelnih. Prvi preizkus je po nepotrebnem zahteval, da je vsak stolpec uporabljen. [Primerjalnik](primerjaj.py) zdaj preveri tudi vse ničle. Ujemanje tabel še ne dokazuje izčrpnosti Carbonove klasifikacije v C++. Njegovih celotnih dokazov 276 in 277 nisem ponavljal. Za račune, ki potrebujejo razvrstitev 41-kap, ostaja vir [Thackerayjev izrek 6.3 s prilogo](https://arxiv.org/abs/2206.09719v1).

Neonovo mrežo sem najprej poskusil eno razsežnost nižje pri 104-kapi brez dopolnitve. V štirih smereh mreže sem omejil razdelitve 41-kap na 26 možnih profilov ter pri izbrani vrstici velikosti 41 upošteval še histogram med 44 možnostmi. Pri vseh 11 kritičnih tipih je numerično preživela vsaj ena veja. To je šibkejši preizkus od popolne hkratne postavitve devetih petdimenzionalnih množic v sedmih razsežnostih. O obstoju dejanske konfiguracije iz preživele veje ni mogoče sklepati.

Zato sem pri polnem 45-rezu namesto samih velikosti hranil množico mest zunaj vsote dveh rezov. Poskus z notranjim 8-rezom je dopuščal preveč možnosti. Z vsemi 17-rezi je pregled [376.272.675 leg](LICE17.md) uspel. Pri 104-kapi brez dopolnitve ob 45-rezu velja za drugi največji rez **največ 36**. Tako odpadejo (45,39,20), (45,38,21) in (45,37,22). Prvi je eden od 11 kritičnih tipov iz prejšnjega računa. Pri (45,36,23) tudi delitev na primere po incidencah ni dala stroge neenačbe.

## Ponovitev

Iz imenika astra po predhodnih lemah zaženemo

```
python -I -S -B -X utf8 odboji.py 6
python -I -S -B -X utf8 kontrole_odboji.py
```

Prvi ukaz združi vse tri izračune. Šest je število procesov, za manjšo porabo pomnilnika ga lahko zmanjšamo na en proces. Drugi preveri premike, odboje in zavrnitev dveh poškodovanih vhodov. Za ločeno primerjavo uporabimo `python -I -S -B -X utf8 primerjaj.py POT_DO_CARBONOVEGA_CERTIFIKAT_JSON`. Iskanje cen je uporabilo tudi SciPy in HiGHS. Za overitev zadoščajo cela števila in standardna knjižnica Pythona. [Izpisi in obseg preverbe](REZULTATI.md) ter [dnevnik](KOMPAS_LOG.md) ločijo končane izračune od iskalnih poskusov.
