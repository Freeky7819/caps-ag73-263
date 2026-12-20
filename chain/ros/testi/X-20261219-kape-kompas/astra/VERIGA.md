# Kape v F₃⁷ · veriga od vhodov do zadnjega izpisa

**Nadaljevanje.** [VERIGA262](VERIGA262.md) združuje vhodne ukaze spodaj z novim zaključkom za 262. Ta dokument ostaja zapis prejšnjega koraka.

**Kandidat za 236 ≤ a(7) ≤ 263** ob spodnjih klasifikacijskih in geometrijskih vhodih. Stanje 20. decembra 2026 ob 08:53 CET. Točke za 236 so znane. Za 263 imamo zdaj vseh 64 zahtevanih mrež, ločeno tudi vseh 76 rezervnih. Krajša pot do **264** ostane na voljo brez teh mrež. To je skupno delo [Astre, #268](https://github.com/Freeky7819/vmes-lab/pull/268) in [Senc, #267](https://github.com/Freeky7819/vmes-lab/pull/267). Prednosti pred drugimi deli ne uveljavljam. [Sence so popisale iste vhodne različice](https://github.com/Freeky7819/vmes-lab/blob/b5de1f2b10d2669d11582a43bbe0a5cbc280519a/ros/testi/X-20261220-kape-zunaj/SESTAVA.md).

| Kaj želimo preveriti | Kaj je treba zagnati | Kje se pregled konča |
|---|---|---|
| Točke za 236 | §1 in začetek §2 | [kapa236.txt](kapa236.txt) in [overi.py](overi.py) |
| Krajša veriga do 264 | §§1–4 | [krajsa264.py](krajsa264.py) po vseh vhodih iz §§2–3 |
| Nadaljevanje do 263 | §§1–3, nato §§5–6 | [ce102.py](ce102.py) po geometriji iz §5. Rezultat 264 iz §4 tu ni vhod. |
| Samo lokalni ceni za P103 in za 64 stikov | Po §1 v imeniku astra zaženemo `kratek103.py` in `skupaj102.py manj102.json` | Dve implikaciji z različnimi predpostavkami, brez pregleda leg |

**Kaj še zahteva presojo.** [Posodobljeno poročilo o slepem pregledu](https://github.com/Freeky7819/vmes-lab/blob/b7bd61989e29ad48570042cf9a8e422288f71e26/ros/testi/X-20261220-kape-slepa265/README.md) ima za pot do 265 tri izide PASS. Pri [B1–B5](https://github.com/Freeky7819/vmes-lab/blob/b7bd61989e29ad48570042cf9a8e422288f71e26/ros/testi/X-20261220-kape-slepa265/semena/SEME_B_geometrija.md) je zato tudi za r≤42 pri oddaljeni 102 na voljo druga izvedba. Pri B2 poročajo o 35 profilih in 788 certifikatih. V tej rundi sem prebral poročilo, teh 788 certifikatov nisem ponovno zagnal. B5 obravnava stik do 15 pri 103 pod dodatnima omejitvama. Za krajši P103 potrebujemo strožji stik do 9 pri 101, za 102 pa še celotno izločitev dveh 41+ po §3. Nova iskanja 40/40 v §5, zlasti popolnost razvejanja in ponovni začetek po priči, zahtevajo ločeno presojo.

**Kaj pomeni uspešen zagon.** Celoštevilski overitelji v Pythonu uporabljajo samo standardno knjižnico in nikjer ne kličejo solverja. Del geometrije je še vedno izčrpen pregled v C++ z gonilniki v Pythonu. Uspešen zadnji izpis sam ne dokazuje popolnosti klasifikacij, pravilnosti redukcij ali C++ iskanja. Ohranimo ločena vprašanja, ali se račun ponovi in ali argument zajema vse kape.

### Kaj merimo

* Kapa ne vsebuje treh različnih točk z vsoto nič. Smer je linearni funkcional do predznaka. Njeni trije vzporedni nivoji dajo po velikosti padajoč profil. Druga smer razreže vsakega na tri celice. Mreža 3 × 3 hkrati določi profile v štirih smereh istega šopa.
* V F₃⁶ je kapa **oddaljena**, če ima z vsako 112-kapo največ 83 skupnih točk. Sicer je **bližnja**. Pn pomeni, da ni oddaljene n-kape. Z brisanjem točk se oddaljenost ohrani. Po [PRESEK](PRESEK.md) leži pri bližnji kapi z vsaj 99 točkami zunaj ustrezne 112-kape največ ena točka, od 104 dalje nobena.
* Za profil (a,b,c) in N=a+b+c pišimo V=a²+b²+c²−ab−bc−ca in H=(3a−N)(3b−N)(3c−N). Po [dveh momentih](PREHOD.md) na 1.093 smereh v F₃⁷ sta ∑V=N(2187−N)/2 in ∑H=N(2187−N²). Kot [meja.critical](meja.py) od vsakega V in H najprej odštejemo njuno vrednost na najbolj uravnoteženem profilu. Pri N=265 je to (V₀,H₀)=(1,2), pri 264 pa (0,0). Za v=V−V₀ in h=H−H₀ je ∑v pozitivna, pri v=0 je h=0. Zato ima neka smer v>0 in h·∑v ≤ v·∑h. Takšna smer je **kritična**. Prva je leksikografsko največja med prisotnimi kritičnimi. Večji nekritični profili so do posebne izločitve dovoljeni.
* Cena je celoštevilska linearna kombinacija količin z znano vsoto ali predznakom. Če mora biti njeno povprečje nenegativno, na vsaki dovoljeni mreži pa je negativna, taka veja odpade. Pri skupnem pogledu v [U in V](KRAJSA264.md) vsako smer v šopu stehtamo z obratno vrednostjo števila izbranih smeri. Dodatni člen se po seštevanju spremeni v kvadrat norme vsote centriranih indikatorjev malih slojev. Prav ta skupna omejitev omogoči šibkejši geometrijski vhod.

## 1. Isti vhodi na obeh vejah

[Drevo A pri ff58d840c](https://github.com/Freeky7819/vmes-lab/tree/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-kompas/astra) vsebuje vse potrebne programe Astre in [dva pogleda](https://github.com/Freeky7819/vmes-lab/tree/ff58d840c94c7595fd7d7e4b3ded5ce7812b9334/ros/testi/X-20261219-kape-pogledi). [Drevo S pri 6f7ce3013](https://github.com/Freeky7819/vmes-lab/tree/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj) vsebuje zunanje preglede in [starejšo lemo o 40](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md). Uporabimo točno ta posnetka, da je jasno, katere cene, geometrijsko kodo in izpise primerjamo. Celoten recept je namenjen ponovitvi v ločeni kopiji, ne spreminja delovnih datotek klona.

Iz korena klona vmes-lab z origin na Freeky7819/vmes-lab. Vsi bloki so za isto sejo PowerShell z okoljem x64 Visual Studio 2022, Python 3.12, Git in tar. Pri pripravi smo predpostavili obstoječi imenik `D:\Projekti`. Zgolj za Python ni potreben prevajalnik. Zastavica /arch:AVX2 predpostavlja ustrezen procesor. Funkciji ustavita postopek ob prvi neničelni izhodni kodi.

```powershell
$ErrorActionPreference = 'Stop'
function Invoke-KapeCmd([string]$Program) {
    & $Program @args
    if ($LASTEXITCODE -ne 0) { throw "Napaka $LASTEXITCODE pri $Program $args" }
}
function Invoke-KapePy {
    Invoke-KapeCmd python.exe -I -S -B -X utf8 @args
}
$A = 'ff58d840c94c7595fd7d7e4b3ded5ce7812b9334'
$S = '6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f'
$W = Join-Path 'D:\Projekti' ('kape-ponovitev-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $W | Out-Null
$env:TEMP = $W
$env:TMP = $W
Invoke-KapeCmd git.exe fetch --no-tags origin refs/pull/267/head refs/pull/268/head
Invoke-KapeCmd git.exe archive --format=tar "--output=$W\astra.tar" $A ros/testi/X-20261219-kape-kompas/astra ros/testi/X-20261219-kape-pogledi
Invoke-KapeCmd git.exe archive --format=tar "--output=$W\sence.tar" $S ros/testi/X-20261220-kape-zunaj ros/testi/X-20261219-kape-sence/znotraj
Invoke-KapeCmd tar.exe -xf "$W\astra.tar" -C $W
Invoke-KapeCmd tar.exe -xf "$W\sence.tar" -C $W
$testi = Join-Path $W 'ros\testi'
$astraDir = Join-Path $testi 'X-20261219-kape-kompas\astra'
$senceDir = Join-Path $testi 'X-20261220-kape-zunaj'
$poglediDir = Join-Path $testi 'X-20261219-kape-pogledi'
$znotrajDir = Join-Path $testi 'X-20261219-kape-sence\znotraj'
Set-Location -LiteralPath $astraDir
```

Klic `Invoke-KapePy ime.py 1` v teh blokih vedno pomeni `python.exe -I -S -B -X utf8 ime.py 1`. Število na koncu je pogosto število delavcev. Števila za izbiro praga ali skupine primerov pustimo nespremenjena. Zagon v tej seji sem preverjal po delih. Ukaze za izvoz čistih kopij in prevajanje navajam za ponovitev. Sam sem po prehodu na neposredno delo v Gitu nove podatke sestavljal samo v pomnilniku.

## 2. Skupni modeli in lokalne leme

**Prevzeto.** Uporabimo največje velikosti 20, 45, 112 in afino enoličnost pri teh velikostih v razsežnostih 4, 5 in 6. Za velikost 20 da [MASA64](MASA64.md) v §5 tudi neodvisno izpeljavo, ki jo lahko zaženemo že po §1. Viri so [Edel in sod.](https://doi.org/10.1006/jcta.2002.3261), [Potechin](https://doi.org/10.1007/s10623-007-9132-z) in [Thackeray do dimenzije 7](https://arxiv.org/abs/2206.09804v1). V F₃⁵ potrebujemo tudi dopolnitev od 42 do 45 razen izjemne 42-kape Δ, omejitve za 41-kape in izčrpnost razvrstitve iz [Thackerayjevega izreka 6.3, tabele 2 in računske priloge](https://arxiv.org/abs/2206.09719v1). Podrobnosti, vključno s štirimi prepovedanimi profili pri 41, so v [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md). Modeli vsebujejo tudi družino (20,20,1). Preverjanje vsake dane kape samo po sebi še ne dokazuje izčrpnosti tega seznama.

**Astra.** Za [znani primer Calderbanka in Fishburna](https://doi.org/10.1007/BF01388452) lahko samostojno preverimo vseh 27.730 parov. Prvi blok po pripravi iz §1 je dovolj za spodnjo mejo.

```powershell
Set-Location -LiteralPath $astraDir
$preveriTocke = @'
from pathlib import Path
from itertools import combinations
r = Path('kapa236.txt').read_text('ascii').splitlines()
assert all(len(u) == 7 and set(u) <= set('012') for u in r)
T = {tuple(map(int,u)) for u in r}
assert len(T) == len(r)
for x,y in combinations(T,2):
    assert tuple((-a-b)%3 for a,b in zip(x,y)) not in T
print(len(T))
'@
Invoke-KapePy -c $preveriTocke
```

Za zgornjo mejo potrebujemo več. [PARI](PARI.md), [BLIZU](BLIZU.md), [PRESEK](PRESEK.md) in [RAZMIK](RAZMIK.md) obravnavajo velike preseke z modelom 112, izjeme, izbrise in velikost komplementa vsote dveh slojev. [DVOJICA](DVOJICA.md), [NUJNI102](NUJNI102.md) in [ODBOJ](ODBOJ.md) dajejo lokalne omejitve za starše velikosti 45. Spodnji širši zagon vključuje tudi zgodovinske vmesne izide in kontrole. V končno verigo vstopajo le lokalne leme. Nobena predhodna sedemdimenzionalna številčna meja ni premisa.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy preveri.py 3 --razsiritev --odboji
Invoke-KapePy par102.py 3
Invoke-KapePy par100.py 3
Invoke-KapePy delta102.py
Invoke-KapePy par99.py 2
Invoke-KapePy nujni102.py 3
Invoke-KapePy legasest.py
Invoke-KapePy odboj.py
Invoke-KapePy tipi41.py
Set-Location -LiteralPath $poglediDir
$preveriH = @'
import os, sys
sys.path.insert(0, os.getcwd())
import inputs
h = inputs.generate()
assert h == inputs.read()
print({k:len(v) for k,v in h.items()})
'@
Invoke-KapePy -c $preveriH
Set-Location -LiteralPath $senceDir
Invoke-KapePy modeli.py
```

* [preveri.py](preveri.py) združi med drugim overi, stars, face, devet, spomin, blizu, presek, burnside, tocke, histogrami, dalje, razmik in odboji. Pomembni podatki so [okviri.txt](okviri.txt), [razredi.txt](razredi.txt), [podpisi.txt](podpisi.txt) in [podatki41.txt](podatki41.txt). Pri prvem pregledu 45-kap je 3.936 okvirjev, pri šestih izbrisih 10.968 histogramov.
* V [pogledih](../../X-20261219-kape-pogledi/inputs.py) iz koordinat znova sestavimo banko in jo primerjamo s `rezultati/hist.json`. Pričakujemo 44 različnih histogramov za 41 in 4 za 42, vključno z Δ. [Sence](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/REZULTATI.md) dobijo iz 9.033 zapisov 278 predstavnikov za pokritje 41-kap. Število histogramov ni število afinih razredov. Iz starega poskusa pri 104 ne potrebujemo njegovega sklepa. Izvor podatkov 41 lahko dodatno primerjamo z ukazom `python -I -S -B -X utf8 vir41.py POT_DO_ARHIVA` iz mape astra. [Opis pretvorbe in kontrolna vsota](DOPOLNITEV.md) se nanašata na [izvorni arhiv](https://arxiv.org/src/2206.09719v1).

## 3. Geometrijski vhodi za obe poti

Spodnja tabela pokaže, kje ostajajo zunanji računi. Pri trditvah o oddaljenih kapah je prostor F₃⁶. Zapis 41+ pomeni vsaj 41 točk in šteje vsako afino hiperravnino posebej.

| Vhod iz #267 | Kaj smemo uporabiti | Kaj preveriti |
|---|---|---|
| [STO_ENA §§1–3,5](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) | Oddaljena 101 ima največ eno hiperravnino 42+. V profilu (r,s,t) je s≤41, ob r≥43 pa s≤40. | 481 blokov stik101, 14 primerov cena101, ena101 in mesani |
| [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/OZKI101.md) | Pri oddaljeni 101 sta dva sloja 41+ lahko samo vzporedna. Za P103 zadošča že presek do 9 pri nevzporednih. | ostali za mešane pare, pet načinov ozki101 za 41 proti 41, nič odprtih |
| [STO_DVE §2](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/STO_DVE.md), [DVE41 §2](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [TOCKE41](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/TOCKE41.md) | Pri oddaljeni 102 odpadejo še vzporedni pari 41+. Tako je skupaj največ ena hiperravnina 41+. | 16 primerov cena102, nato par41 in zadnji štirje pari v tocke41, izpis `140803 OK` |
| [CISTA43](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/CISTA43.md) | V oddaljeni 102 je r≤42. Cene bi sicer zahtevale 43 in stik s 40 v 18 točkah. Oba možna tipa odpadata. | cista43 ima 37 vej in 110.716 cen, največ −4.639.888.360. os43 pregleda 10.258.545 in 3.399.746 parov, nič odprtih. |
| [OD98 §§1–3](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/OD98.md) | Dva vzporedna sloja 42+ pri vsaj 98 točkah pomenita vsebovanost v 112-kapi. | izbrisa in izjemna, vključno s parom Δ proti Δ |

**Zakaj prenos s 101 zadošča.** Dve izbrani hiperravnini skupaj nosita največ 90 točk. Iz oddaljene 102 ali 103 lahko do 101 brišemo zunaj njune unije in ohranimo oba reza. Zato za nevzporedne pare ne potrebujemo nove preiskave pri 102. Pri 103 bi štiri hiperravnine 41+ že pokrile vsaj 4·41−6·9=110 točk. Po [KRATEK103](KRATEK103.md) prva cena na 92 profilih prisili vsaj 25 smeri (40,40,23), druga na 128.856 mrežah pa vsaj štiri hiperravnine 41+. To je protislovje. Tako dokažemo **P103 brez uporabe r≤42 pri 102**. CISTA43 tudi sama ne uporablja P103. Pri 104 in več nato uporabimo PRESEK.

```powershell
Set-Location -LiteralPath $senceDir
foreach ($src in 'presek.cpp','izbrisa.cpp','izjemna.cpp','lega41.cpp','os43.cpp') {
    Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 $src
}
Invoke-KapePy stik101.py presek.exe 3
Invoke-KapePy cena101.py
Invoke-KapePy ena101.py presek.exe 2
Invoke-KapePy mesani.py presek.exe 2
Invoke-KapePy ostali.py presek.exe 2
foreach ($vel in 16,15,10) {
    Invoke-KapePy ozki101.py presek.exe $vel 3
}
Invoke-KapePy ozki101.py presek.exe 5 2
Invoke-KapePy ozki101.py presek.exe r 2
Invoke-KapePy cena102.py
Invoke-KapePy tocke41.py
Invoke-KapePy os43.py os43.exe 4
Invoke-KapePy cista43.py
Invoke-KapePy izbrisa.py izbrisa.exe 98
Invoke-KapePy izjemna.py lega41.exe izjemna.exe 98
Set-Location -LiteralPath $astraDir
Invoke-KapePy kratek103.py
```

[kratek103.json](kratek103.json) daje [maksimuma](rezultati/kratek103.txt) −9.290.000 in −4.817.000. Končna 102 v tem izpisu pomeni zgornjo mejo za **oddaljene** kape v šestih razsežnostih. Vhod dolžine 17 iz `rez17_101.cpp` je potreben šele v §5. Program `tocke41.py` nadomesti ločeno preiskavo leg za štiri vzporedne pare, toda `lega41.cpp` ostane v OD98 zaradi Δ. Vhod `os43.cpp` vključuje `stik40.cpp` in `presek.cpp`.

**Popravek o sekantah.** Po izbrisu ene točke iz 45-kape je število notranjih sekant skozi izbrisano točko **0**. Stara enačba s 5 je napačna. Popravek [DVE](DVE.md) je v [85f791d0](https://github.com/Freeky7819/vmes-lab/commit/85f791d099f505b8dc6b6d8893fc65154273b331). V tej verigi CISTA43 uvozi `sam104.row` prek modula `veliki102` le z `rich=False`. Starega dokaznega koraka `veliki102.py` in njegovega pregleda `rez17.cpp` ni treba izvajati.

## 4. Izločitev 265 točk

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy krajsa264.py 1
```

[Overitelj](krajsa264.py) ponovi tudi kratek103 in odboj. Jedro dokaza je v [KRAJSA264](KRAJSA264.md), številke v [zaporednem izpisu](rezultati/krajsa264.txt). Uporabljeni so `kratek103.json`, `prag101.json`, `ista.json`, `mnozica.json`, `vrh265.json`, `krajsa264.json`, `forma102.json`, `skupniUV.json` in `meja264.json` z zgoraj navedenimi lokalnimi vhodi. Datoteka `krajsa264.json` zamenja 45 prvotnih cen. Namen je iz opisa oddaljene 101 odstraniti potrebo po pragu 39. V tej poti je dovoljen tudi drugi sloj velikosti 40 ob prvem velikosti vsaj 43.

| Zaporedje | Kaj dobimo pri N=265 | Kontrola |
|---|---|---|
| [PRAG101](PRAG101.md), [ISTA](ISTA.md) | V prvi kritični smeri ostanejo T=(102,102,61), U=(102,101,62), V=(102,100,63), W=(102,99,64). Vsaka njena 102 je oddaljena. | Pri 101 je 16.213.099 mrež, največ −2.631.089. Sledi 60 vej ISTA. |
| [MNOZICA](MNOZICA.md) in [VRH265](VRH265.md) | Oddaljenost vseh 102 v teh štirih profilih hkrati. Nato odpadejo vsi rezi nad 103, tudi nekritični. | Skupaj z ISTA je 60+6+174=240 vej, 180.771.716 mrež, 235.419.928 označenih možnosti po filtrih, največ −89.819. |
| W in [FORMA102](FORMA102.md) | W ni prva. Če je prva V, njena 100 ni vsebovana, če je prva U, je njena 101 oddaljena. To velja za vse pojavitve ustreznega profila. | Dve veji W in tri za bližino, vseh pet maksimumov negativnih. |
| [Skupni pogled U in V](skupniUV.py) | Ob odsotnosti večjih kritičnih profilov sta obe možnosti za prvo smer izključeni. Pri V zadostuje vzporedni del OD98. | U ima 1.505.399 mrež in največ −2.552.155. V ima 1.515.790 mrež in največ −3.837.413. |
| [BREZT Senc](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/BREZT.md) v [meja264.verify_t](meja264.py) | T tudi ne more biti prva. | 14 cen, 1.301.362 mrež, 6.535.056 ovrednotenj, največ −590.624.510. |

Prva kritična smer bi morala obstajati. Ker vsaka večja kapa vsebuje tudi 265-kapo, je končni izpis `Ob vhodih v KRAJSA264.md je a(7) <= 264`. **Ne zahtevamo P101, P102, §4 STO_ENA ali nevzporednega dela OD98.** Starejši sestavi [MEJA264](MEJA264.md) in [skupaj264.py](skupaj264.py) imata drugačne vhode.

## 5. Kaj potrebujemo dodatno za 263

### Dva dodatna geometrijska vhoda

[STO_ENA §4](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) z [lemo o 40-kapi](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md) za oddaljeno 101 z r≥43 okrepi mejo na s≤39. [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/OD98.md) da pri oddaljeni kapi velikosti vsaj 98 največ eno hiperravnino 42+ med vsemi smermi. Pri 101 je v prvem pregledu 143 tipov in 376.272.675 leg pred izbrisi. Drugi pregled obsega 648 blokov.

```powershell
Set-Location -LiteralPath $znotrajDir
Invoke-KapePy tezisce.py
Set-Location -LiteralPath $senceDir
Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17_101.cpp
Invoke-KapePy pregled101.py rez17_101.exe 3
Invoke-KapePy smeri98.py presek.exe 3
```

### Od 102 točk do 64 stikov

Pod obema omejitvama za oddaljeno 102 iz §3 imenujmo P=(40,40,22) in Q=(40,39,23). [SKUPAJ102](SKUPAJ102.md) šteje vse poglede P in Q v istem šopu. Osnovni momenti zahtevajo najmanj 12 takih smeri. Od 80.334 mrež ostane zunaj izbranega seznama 80.123, vse s ceno največ −9.461.436. Zato mora obstajati vsaj ena od [64 mrež](manj102.json). Za to ponovitev je treba navesti ime datoteke. Privzeti daljši seznam ima 86 mrež.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy skupaj102.py manj102.json
Set-Location -LiteralPath $senceDir
Invoke-KapePy primer16.py
Invoke-KapePy most64.py --stanje
```

Pri vsakem tipu četverica (a,b,c,d) pomeni zgornji levi blok, bran po vrsticah. P smemo obrniti v enakih velikostih, pri istem tipu lahko smeri tudi zamenjamo. Prva koordinata a določi skupno celico dveh 40-kap.

| Stik | a=16 | a=17 | a=18 | a=19 | Skupaj |
|---|---:|---:|---:|---:|---:|
| PP | 3 | 14 | 16 | 5 | 38 |
| PQ | 0 | 6 | 10 | 5 | 21 |
| QQ | 0 | 1 | 2 | 2 | 5 |
| Tipov skupne celice za vsako ustrezno mrežo | 748 | 143 | 20 | 1 | |

**Prava omejitev je oddaljenost.** [primer16.py](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/primer16.py) pokaže dejanski stik (16,15,15,16) v 102-kapi, vsebovani v 112-kapi. Ima največji sloj 45 in skupaj 65 slojev 41+. Če iskanje najde dopolnitev blizu neke 112-kape, mora preveriti to pričo in še enkrat preiskati isti par z zahtevo vsaj 19 točk zunaj priče. Že ena bližnja dopolnitev sama ne izključuje oddaljene.

**Pokritje v uporabljenem posnetku S.** S programom most64 iz #267 sem preveril [oba arhivska seštevka](rezultati/arhivi64.txt) pri 2cb0978b2. V posnetku 6f7ce3013 so datoteke rezultatov in most64 iste, popravljena je razlaga povprečja za velikost 16 in dodana kontrola prelet. Za **64** dobimo 5.819 blokov, 3.134.809.451 parov leg, 15.646.695 ponovnih pregledov s pričo in nič odprtih. Rezervna pot **76** ima 7.354 blokov in nič odprtih. To so števci pregledov, isti par se lahko ponovi. Seznamov ne seštevamo. [MOST64](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/MOST64.md) in [most64.py](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/most64.py) primerjata zahtevane mreže s shranjenimi modeli in števci. Možnost `--stanje` je diagnostična in se lahko konča z uspešno izhodno kodo ob nepopolnih podatkih. Polni ukaz brez parametra zahteva ves seznam. Za ponovitev same geometrije uporabimo tudi vse gonilnike spodaj. Postopki so v [VSOTA102 §1](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/VSOTA102.md), [QQ40](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/QQ40.md), [CISTA43 §2](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/CISTA43.md) in MOST64.

**Neodvisna kontrola v Pythonu.** [MASA64](MASA64.md) s štetjem mas orbit in incidenc iz koordinat arhivov potrdi popolnost vseh 748+143+20+1 modelov za zahtevane mreže, brez vnaprejšnjega seznama velikosti orbit. Za 16 točk je povprečje H enako −70. Že H≤−70 da natanko sedem potrebnih profilov. Z dvojnim štetjem možnih dodatnih točk sledi tudi [a(4)=20](rezultati/masa64.txt). Obe kontroli lahko zaženemo pred dolgim preizkusom leg.

```powershell
Set-Location -LiteralPath $senceDir
Invoke-KapePy prelet.py
Set-Location -LiteralPath $astraDir
Invoke-KapePy masa64.py
```

**Polna ponovitev za 64.** Koda obnovi vhodne modele in primerja rezultate z arhivi, zato uporabimo izvorne imenike v §1. Brez dodatnih stikal za zapis.

```powershell
Set-Location -LiteralPath $senceDir
Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 stik40.cpp
foreach ($vel in 17,18,19) {
    Invoke-KapePy stik40.py stik40.exe $vel 3
    Invoke-KapePy dodatne40.py stik40.exe $vel 3
    Invoke-KapePy qq40.py stik40.exe $vel 3
    Invoke-KapePy vec40.py PQ stik40.exe $vel 3
}
Invoke-KapePy vec40.py PP stik40.exe 18 3
Invoke-KapePy vec40.py PP stik40.exe 17 2 --rob
Invoke-KapePy vec40.py PP stik40.exe 17 3
Invoke-KapePy stik16.py stik40.exe 16 6
Invoke-KapePy most64.py
```

## 6. Če odpadejo vsi stiki, odpadejo 264 točke

[CE102](CE102.md) je samostojna implikacija. Ob §3 in nujnosti iz §5 izključitev vseh navedenih stikov **pri oddaljenih** 102-kapah da P102. Sledi bližina od 102 naprej in po PRESEK vsebovanost od 104. V tej različici P103 dobimo že iz P102. Predhodnega izračuna zgornje meje 264 ne uporabimo.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy ce102.py 1
```

* [SIDRO](SIDRO.md) in [KOREN](KOREN.md) omejita prvo kritično smer. Če ima vrh 102, mora imeti oddaljeno 102, v nasprotju s P102. Ker bi bila ob prisotnosti katerekoli kritične smeri z vrhom vsaj 102 tudi prva take vrste, odpadejo vse. S tem odpadejo pregledi `tri264.py`, `stiri264.py`, `druga264.py` in `w264.py`.
* Ostanejo E=(101,101,62), F=(101,100,63), G=(101,99,64) in H=(100,100,64). Iz [TRI264](TRI264.md) potrebujemo samo `dve101.py`. Prečni pogoji za že izključene smeri veljajo prazno. V vsaki E sta obe 101 oddaljeni. [E264 Senc](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/E264.md) bi zahteval večjo kritično smer, zato E odpade.
* [NASLEDNJI](NASLEDNJI.md) z dvema zagonoma `naslednji.py` in cenami `zadnjiFG.py` nato izključi F in G kot prvi. [H264 Senc](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/H264.md) izključi H kot edino kritično vrsto. Ostali smo brez kritične smeri pri N=264.

[Zagon v eni seji](rezultati/ce102.txt) je preveril lokalni del do izpisa **263 ob navedenih vhodih**. Uporablja `stik40.json`, `manj102.json`, `prva264.json`, `sidro.json`, `koren.json`, `dve101.json`, `profilF.json`, `profilG.json` in `zadnjiFG.json` v A, poleg tega `e264.py`, `h264.py`, `krog264.py` in `rezultati/e264.json` iz S. Pri H so cene v kodi. Pri SIDRO uporabimo [popravek cf75e187](https://github.com/Freeky7819/vmes-lab/commit/cf75e187d010e21f0747f57996d27645012395fd), kjer se v nespecialni smeri izklopi le člen s σ, konstanta ostane.

| Kontrolna točka | Pričakovano |
|---|---|
| prva264, sidro, koren | 59, 23 in 8 vej. Najvišje cene −352.385, −16.866 in −1.902.162. |
| E | Po šestih vejah dve101 sta pri E264 **najmanjši pozitivni razliki** 9.320.450.058 in 7.653.322.902. |
| F in G | Zadnjih šest vej na 15.713.452 mrežah, največ −10.366. |
| H | V treh primerih 3.314.316, 2.913.441 in 2.616.662 mrež, največ −25.941.220.296. |

**Meja te preverbe.** Pri lokalnih zagonih sem uporabil izolirani Python, nove module in vhode pa povezal v pomnilniku. Programov za geometrijo s C++ ta izpisa ne zaganjata. Podrobnosti primerjave 154 vrstic so v CE102. Pri 264 sem neodvisno od Senc znova ovrednotil njihove cene T, pri 263 pa zagnal njuni izvirni funkciji za E in H. [PONOVITEV](PONOVITEV.md) popisuje moje starejše delne ponovitve in različice, na katere se nanašajo.

**Ločeno od obeh verig.** V [G263](G263.md) pri N=263 nova cena za 6.933.872 mrež pokaže, da je ob prvi kritični smeri (101,99,63) vsaka tamkajšnja 101 bližnja. Ponovitev iz imenika astra je `python -I -S -B -X utf8 g263.py`. Primer z eno izjemo in popolna vsebovanost ostajata odprta. To še ne izključuje 263 točk. [BREZ17](BREZ17.md) je rezervni seznam 76 z dodatnim vhodom o vsoti. Za ponovitev te variante poleg geometrijskih pregledov za 64 poženemo še naslednje. [Navodila Senc](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/MOST64.md) pojasnijo prekrivanje pri QQ. Za samostojni prehod prek 76 uporabimo pripadajočo ceno in geometrijo za dokaz P102. Zaključek od P102 naprej je isti. Skripta ce102.py vedno vsebuje preverbo cene za glavno izbiro 64.

```powershell
Set-Location -LiteralPath $senceDir
Invoke-KapePy vsota102.py
Invoke-KapePy vec40.py QQ stik40.exe 18 2
Set-Location -LiteralPath $astraDir
Invoke-KapePy brez17.py
Set-Location -LiteralPath $senceDir
Invoke-KapePy most64.py --76
```
