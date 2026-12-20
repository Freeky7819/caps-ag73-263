# Ali pri menjavi pogleda zamenjamo tudi objekt?

Damjanovo vprašanje, 20. 12. 2026. Poskus v veji Astra [#268](https://github.com/Freeky7819/vmes-lab/pull/268) v pogovoru s [Sencami #280](https://github.com/Freeky7819/vmes-lab/pull/280). Izhodišče je bila 101-kapa iz [G263](G263.md) v primeru ene zunanje točke. Rezultati spodaj se začnejo pri konkretnih koordinatah in so neodvisni od odprtih vhodov za 7D.

**Da, lokalni preizkusi lahko zamenjajo pričo.** V istem tridimenzionalnem prostoru normal določimo 13 urejenih profilov. Vsak od 13 celih šopov ima resnično pričo, vsi šopi se na presekih ujemajo. Vse priče so linearne slike iste kape s fiksno okoliško 112-kapo in fiksno zunanjo točko. Skupni objekt bi moral imeti v nekem vlaknu 14/3 točke. Ta poskus še ne pove, ali se prav to dogaja v zadnjem odprtem primeru pri 263.

**Kdaj zamenjave ni več?** [SKUPNA101](SKUPNA101.md) daje zadostni pogoj za eno skupno kapo na vseh 364 smereh ter drugi protiprimer s celimi vlakni.

## 1. Priča za vsak šop in celoštevilska ovira

V tej mapi zaženi

```text
python -I -S -B sop13.py
```

[Samostojni overitelj](sop13.py) potrebuje samo [certifikat s točkami](isti_objekt.json). [Preverjeni izpis](rezultati/sop13.txt). Oznaka točke ali normale je šestmestno število v osnovi 3, z ničlami na levi, zapisano kot decimalni indeks 0…728.

Naj bo A konkretna 112-kapa, X prva izmed dveh 101-kap v datoteki in y=1 njena edina točka zunaj A. Za normalo d naj bo h(d) urejena trojica števil točk na nivojih 0,1,2. Vzemimo bazo normal (294,9,81). Za vsako od 13 projektivnih smeri v njeni linearni ovojnici vzamemo h iz X. **Samo pri prvi bazni normali** spremenimo (38,33,30) v (38,30,33). Pri nasprotni normali nivoja obrnemo skladno s predznakom. Običajni histogram in histogram z označeno sredino A sta nespremenjena, prav tako nivo točke y.

Šop vsebuje vse štiri projektivne smeri dvodimenzionalnega podprostora normal. Za devet šopov brez spremenjene smeri je priča X. Za druge štiri zadostujeta dve sliki X. Stolpci obeh linearnih preslikav so v običajnem vrstnem redu koordinat

```text
486  81  54  18   6   1
162   9 243   3  54   1
```

Program neposredno preveri bijektivnost na 729 točkah, fiksnost A kot množice in y kot točke ter vse štiri urejene profile v vsakem šopu. Za vsak šop preveri še vseh devet celic skupne projekcije. S tem je izključena razlaga, da so bili skladni samo neurejeni robovi.

Za poljuben z iz F₃³ in pravo skupno množico velikosti N je

```text
S(z) = vsota po 13 smereh r vrednosti h(r·B)[r·z] = 4N + 9 n(z).
```

B pomeni trojico izbranih normal. Točka, ki se projicira v z, prispeva 13. Druga točka prispeva štirikrat, saj je na neničelno razliko pravokotnih ravno (3²−1)/2 projektivnih smeri. Za z=(1,0,0) ima X pet točk, S=449. Po zamenjavi je S=446, od tod 9 n(z)=42. Niti večmnožica z nenegativnimi celimi utežmi ne more dati vseh teh profilov.

**Tri postavitve so nujne in zadostne.** Če bi zadoščali dve in bi bili obe nepopolni, izberimo po eno smer, na kateri posamezna odpove. Skozi obe smeri teče skupen šop, tudi če sta enaki. Zanj ne bi imeli priče. To je preprost argument za katerikoli tak sistem šopov.

**Kaj se prenese.** Vsaka prava projekcija mora zadoščati S(z) ≡ 4N (mod 9) za vsak z. Preverjanje vseh 3 × 3 tabel ločeno tega ne zagotavlja. Pri prenosu na [PRAG101](PRAG101.md) bi bilo treba ohraniti identiteto in orientacijo smeri. Sam histogram jih izgubi.

**Izvor.** Model A, oštevilčenje in predstavniki so iz [pairs.py](pairs.py), [geometry.py](geometry.py) in [blizu.py](blizu.py). Sence so predlagale preizkus celih šopov. Primerni bazi, izrecni preslikavi, ovira na istem vlaknu in dokaz minimalnosti števila prič so rezultat tega poskusa. Štetje incidenc je standardno. Ne trdimo prvenstva splošne formule.

## 2. Celoštevilsko povprečje dveh histogramov

Drugi poskus namenoma pozabi oznake smeri. Fiksiramo zgornji A in dovolimo vse kape X=(A∖D)∪{y} z 12 izbrisi in z eno točko y zunaj A. Pri y=0 bi morali zadeti vseh 56 nasprotnih parov. Za vsako drugo zunanjo točko je deset disjunktnih parov {a,b} v A z a+b=−y. Zadeti je treba vse. Po izbiri desetih obveznih izbrisov lahko enega od drugih dveh povrnemo. Zato za pokritje zadostuje [blizu.py](blizu.py) z enim dodatnim izbrisom iz vsakega predstavnika velikosti 102.

```text
python -I -S -B sredina101.py
```

[Overitelj](sredina101.py) znova izračuna [razredi.txt](razredi.txt), uporabi geometrijo iz prejšnjih korakov in [isti_objekt.json](isti_objekt.json). Ne potrebuje solverja. [Izpis](rezultati/sredina101.txt). Za neizvedljivost potrebujemo pokritje, pri katerem so ponovitve dovoljene. V vsaki od dveh orbit točk y preverimo število sekant in nato vse izbire krajišč. Dejanske preslikave pošljejo celoten A vase. Tudi če bi uporabili manjšo skupino, bi bilo pokritje zadostno. Iz 853 predstavnikov in po 101 dodatnega izbrisa dobimo 36.253 različnih histogramov.

- Navadna rubrika je padajoče urejena trojica velikosti. Označena rubrika hrani tip starševske smeri (22,45,45) ali (40,36,36), velikost skozi središče in drugi dve velikosti v padajočem vrstnem redu.
- Za navadne rubrike je 277 trojic profilov, kjer obstaja vsak par, celotne trojice pa nikjer. Primer so (39,36,26), (40,35,26) in (44,35,22). Njihove pare podpira 394, 881 in 719 različnih histogramov. Za označene je takih trojic 495.
- Strožji test vzame **natančne frekvence**, tudi ničle. Naj bosta p,q histograma obeh kap v JSON. V [razredi.txt](razredi.txt) sta to vrstici 157 in 166 med tistimi velikosti 102, šteto od nič, obakrat z dodatnim izbrisom 64. Njuna sredina t=(p+q)/2 je cela v vseh 59 navadnih in 71 označenih rubrikah. Vsaka izmed 357.760 izbir treh od teh 130 frekvenc je dobesedno dosežena s skupno pravo pričo za izbrano trojico.
- Pri štirih je drugače. Za spodnje štiri cilje je minimum vsote kvadratov razlik na celotni družini natanko 1. Pri izpuščanju po enega cilja preostale tri uresniči po 6, 9, 5 ali 9 različnih histogramov (v vrstnem redu trojic 123,124,134,234).

| Profil | Ciljna frekvenca |
|---|---:|
| (35,34,32) | 30 |
| (36,34,31) | 35 |
| (36,33,32) | 45 |
| (38,33,30) | 11 |

**Zakaj je to ovira za cene?** Vsaka afina neenačba, veljavna za vse prave histograme, velja tudi za t. To ostane res pri poljubno številnih takih neenačbah in zahtevi po celih frekvencah. Velja celo, če združimo obe vrsti histograma. Kvadratni izraz štirih frekvenc pa že zazna razliko. Minimalnost štirih se nanaša na preizkušanje predpisanih vrednosti posamičnih rubrik pri tej priči.

**En razcep Senc.** Naj bo x frekvenca (36,34,31) in z vsota frekvenc (38,35,28), (39,34,28), (40,31,30), (43,36,22), (43,41,17). Za vse naše modele velja

```text
x ≤ 34  ali  x + z ≥ 36.
```

Oba konca imata z=0, x pa 36 in 34. Sredina (35,0) krši obe veji. Overitelj tudi preveri, da iz dane vsote ni mogoče odstraniti enega samega člena. Predlog in izbira členov sta od [Senc #280](https://github.com/Freeky7819/vmes-lab/pull/280), tu je neodvisen pregled. Sence so neodvisno dobile tudi 277 trojic. Podatki iz [PRAG101](PRAG101.md) in njegov način pakiranja frekvenc so prevzeti. Izbira sredine, skupni test obeh vrst frekvenc in kvadratna priča so iz tega poskusa.

**Doseg.** Neposreden dokaz tukaj velja za družino z eno izjemo in njene afine slike. Sredina ima 26 smeri s slojem vsaj 42, ter 56 smeri z minimumom največ 23 in vsoto teh minimumov 1120. Za 101 točko v celoti v kopiji A bi vsota znašala 56·22−11·11=1111, ker vsaka odstranjena točka leži v enajstih malih slojih. Pri tem so ostali minimumi vsaj 36−11=25. Ob dodatnih vhodih o oddaljenih 101-kapah in [PRESEK](PRESEK.md), navedenih v [G263](G263.md), bi bil navadni t zato izključen tudi za poljubno 101-kapo. Širša izjava podeduje njihove predpostavke. Nobene izmed teh predpostavk ne uporabljamo za ožji izračun.

## 3. Ko fiksiramo še dva nosilca, zadoščata dve frekvenci

Oba konca p in q imata **isti A, isti y=1 in isti neurejeni par projektivnih smeri dodatnih izbrisov {41,45}** iz [SKUPNA101 §5](SKUPNA101.md). Zato tudi cena, ki jo po izbiri tega para še vedno računamo samo kot linearno funkcijo histograma, ne more ločiti njune sredine.

Prav ta izbira pa poceni nelinearni preizkus. Na premici skozi y v smeri 41 leži iz A samo 39. V smeri 45 sta krajišči 46 in 64. Izbrisati moramo vse tri. Na vsaki od preostalih devetih sekant je izbrisan točno en konec. Vse 2⁹=512 izbire delujejo, saj zadenejo vsako sekanto. Tako dobimo 140 različnih navadnih histogramov. Med njimi je nemogoče hkrati doseči

    f(34,34,33) = 23    in    f(38,32,31) = 21.

Vsak posamezen ciljni števec je dosegljiv, kar overitelj preveri za vse pozitivne frekvence. Ciljne ničle imata že obe izhodiščni kapi. Pri tem konkretnem povprečju torej cena izključitve v številu hkrati odčitanih natančnih frekvenc pade s štiri na dve, če prej fiksiramo A, y in nosilca. Izbira nosilcev pri neznanem X je sama dodatna informacija. To je meritev za eno konkretno pričo, brez trditve o vseh sredinah ali izključitvi G.
