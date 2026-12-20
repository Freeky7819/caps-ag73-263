# Od vhodov do 236 ≤ a(7) ≤ 262

20. decembra 2026. **Kandidat za zgornjo mejo 262 ob navedenih klasifikacijskih in geometrijskih vhodih.** Skupno delo [Astre #268](https://github.com/Freeky7819/vmes-lab/pull/268) in [Senc #267](https://github.com/Freeky7819/vmes-lab/pull/267) ter [#280](https://github.com/Freeky7819/vmes-lab/pull/280). Spodnja konstrukcija je znana. O prednosti pred drugimi deli ta dokument ne sklepa.

[Celotni izpis zaključka](rezultati/veriga262.txt) · [program](veriga262.py) · [zgodnejša veriga z razlago vhodov](VERIGA.md) · [izpeljava skupne cene Senc](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md)

## Hitra ponovitev zaključka

V [imeniku astra](https://github.com/Freeky7819/vmes-lab/tree/717cc63363dff72cb18274202325c53c1b60910b/ros/testi/X-20261219-kape-kompas/astra/) zaženemo spodnji ukaz. Prvi argument je pot do [imenika istega dviga](https://github.com/Freeky7819/vmes-lab/tree/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/) iz #280. Potrebujemo `popolni.py`, `overi_i.py`, `overi_h.py`, `f_blizu.py`, `visoki.py` in `prva_e.py` iz tega posnetka. Če sta obe mapi pod istim imenikom testi, je ukaz

```text
python -I -S -B -X utf8 veriga262.py ../../X-20261220-kape-isti-dvig
```

Dovoljena je tudi absolutna pot. Drugi argument je neobvezno število delavcev za PRESEK98, privzeto 1. Python 3.10 ali novejši in standardna knjižnica. Celoštevilska potrdila v imeniku astra so `presek98.json`, `vrh263.json`, `blizuEF263.json`, `obE263.json`, `izjema263.json` in `nekrit263.json`, skupaj s podpornimi datotekami za histograme in geometrijo. V #280 so uteži v programih.

Program je v zaporednem načinu od začetka do konca izpisal **262**, izhodna koda 0. Ponovitev je tekla v pomnilniku z moduli iz Gita in obstoječimi vhodnimi datotekami. Ne kliče solverja. Preveri cene in pokritost sklepnega dela. Prejšnjih razvrstitev in izčrpnih iskanj v C++ ne ponovi. Za njih je spodaj ločen recept.

## Kaj je predpostavljeno

1. V F₃⁴, F₃⁵ in F₃⁶ uporabimo največje velikosti 20, 45, 112 in enoličnost pri teh velikostih do afinosti. Pri 41 do 44 točkah v F₃⁵ potrebujemo tudi razvrstitve ter izjemno 42-kapo. Natančen obseg in viri so v [VERIGA §§2–3](VERIGA.md), [MEJA](MEJA.md) in [Thackerayjevi računski prilogi](https://arxiv.org/abs/2206.09719v1).
2. V F₃⁶ pomeni bližina presek z neko 112-kapo velikosti vsaj 84. Po [PRESEK](PRESEK.md) ostane pri bližnjih kapah od 99 navzgor največ en dodatek, od 104 noben. Posebej potrebujemo [ISTA](ISTA.md), [ODBOJ](ODBOJ.md) ter [PARI](PARI.md) in [RAZMIK](RAZMIK.md) za dva velika reza.
3. Za oddaljeno 102 uporabimo mejo r≤42 in največ en nivo 41+ po vseh smereh. Iz [SKUPAJ102](SKUPAJ102.md) sledi, da bi se moral pojaviti eden od 64 stikov. [MOST64](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/MOST64.md) in [MASA64](MASA64.md) zajameta zahtevane modele. Izločitev vseh **oddaljenih** dopolnitev po [CE102](CE102.md) da P102, torej je vsaka 102-kapa bližnja. Pri večjih kapah lahko najprej izberemo 102 točki. Tako dobimo tudi P103. Prejšnje številčne meje za a(7) niso premisa.
4. Iz [OD98](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/OD98.md) vzamemo oba dela. Dva vzporedna nivoja 42+ pri 98 ali več silita v vsebovanost. Oddaljena kapa te velikosti ima skupaj največ en nivo 42+. Pri oddaljeni 101 potrebujemo po [STO_ENA §4](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) ob r≥43 še s≤39. Za skupni korak uporabimo **zadnji razdelek [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/6f7ce30138cd9ddd32d53a6b5dfabfd608e8d90f/ros/testi/X-20261220-kape-zunaj/OZKI101.md)**. Vsi nivoji 41+ oddaljene 101 so v največ eni smeri. Dva sta še lahko vzporedna. Besedili STO_ENA in OZKI101 sta pri posnetkih 6f7ce3013 in b6731a191 iz #267 enaki.

[Neodvisni pregled starejše poti](https://github.com/Freeky7819/vmes-lab/blob/b7bd61989e29ad48570042cf9a8e422288f71e26/ros/testi/X-20261220-kape-slepa265/README.md) obravnava sklep do 265. Njegov uspeh se ne razširi samodejno na dodatne primere 41/41, 40/40 in nove cene. Posebej je treba pregledati popolnost razvejanj v #267, vključno s ponovnimi pregledi po najdbi bližnje priče. Potrdilo o številu primerov samo ne potrjuje matematične pravilnosti izčrpnega iskanja.

## Zakaj zaključek deluje

Zadošča izključiti 263 točk, saj je vsaka podmnožica kape kapa. Pri N=263 po [PREHOD](PREHOD.md) dobimo 123 kritičnih profilov. Za vsako smer s padajočimi velikostmi p=(a,b,c) uporabimo V=a²+b²+c²−ab−bc−ca in H=(3a−N)(3b−N)(3c−N). Odštejemo njuni vrednosti za (88,88,87), kar da v,h. Ker ∑V=N(2187−N)/2 in ∑H=N(2187−N²), je ∑v pozitivna. Pri v=0 je h=0. Zato je vsaj enkrat v>0 in h∑v≤v∑h. Prva smer je leksikografsko največji **prisotni** kritični profil.

| Korak | Kaj je dejansko potrebno | Kontrolni izid |
|---|---|---:|
| [PRESEK98](PRESEK98.md) | Za 98 s presekom vsaj 84 največ dva dodatka. Popolnost malih nivojev da R98. | Pri 28 izbrisih 3.972.247 obiskov in 234 končnih primerov |
| [VRH263](VRH263.md) | 64 profilov odpade po razmiku. 54 drugih preverimo po 103 vejah. | 176.163.861 mrež, največ −84.847 |
| [BLIZUEF263](BLIZUEF263.md) | Potrebnih je le pet bližnjih vej E. Če E obstaja, je prva. | 14.995.647 mrež, največ −1.252.427 |
| [OBE263](OBE263.md) in [IZJEMA263](IZJEMA263.md) | Pri F in G dovolimo E. Izločimo bližino katerega koli od velikih slojev. | 51.702.523 mrež in posebej 21.053.632 dvigov |
| [NEKRIT263](NEKRIT263.md) | Zadostuje 37 nekritičnih profilov, ki jih zahteva skupna cena. | 28.201.137 mrež, največ −205.858 |
| [Skupna cena E,F,G](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md) | Vsaj ena smer med njimi. En skupni števec in vsota kvadratov. | 7.186.786 mrež za vsako od dveh cen |
| [H, I](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/PRAG.md) | Če ni nobene od E,F,G, je prva H ali I. | Pred razcepom 3.636.492 in 3.710.661 mrež |

Po vrhu so možne E=(101,101,61), F=(101,100,62), G=(101,99,63), H=(100,100,63), I=(100,99,64). Za E,F,G sta ob odsotnosti višjih kritičnih profilov oba velika reza oddaljena. Nikjer pri izločanju bližnjih v F in G nismo zahtevali obstoja E. Enako velja za potrebne nekritične profile.

**Poenostavitev.** Označimo vse smeri E,F,G in predpostavimo, da je vsaj ena označena. Naj bo m število smeri E v celi kapi, e pa njihovo število v šopu S. Pri vsakem označenem pogledu i je

    N(i,S) = 364e − 363 [i ima tip E].

Povprečje po 364 šopih skozi i je m, ker vsako drugo smer vidimo enkrat. Uporabimo eno skupno vejo za vse poglede, 69−N pri m≤69 oziroma N−70 pri m≥70. Poleg lokalnih cen uporabijo Sence centrirane indikatorje slojev na istih 263 točkah. Za njihove kombinacije gᵢ je globalni prispevek nenegativna kombinacija izrazov 364·263 ‖Σᵢ gᵢ‖². Vsak urejeni par različnih smeri nastopi v enem šopu, zato se ti izrazi dajo izračunati iz celic mrež. Natančna konstrukcija je v [PRVA_E §§2–5](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md).

[Maksimuma](https://github.com/Freeky7819/vmes-lab/blob/c447a51fc1030f4246b77110a5b761b518a780f2/ros/testi/X-20261220-kape-isti-dvig/prva_e.py) po vseh označenih šopih sta −34.295.894 in −26.211.658. Vsota bi morala biti hkrati negativna in nenegativna. Argument velja **tudi pri m=0**, ko so označene le F oziroma G in je 69−N povsod 69. To je razširitev formulacije za prvo E, brez spremembe cen Senc. Ločeni poti za prvo F in prvo G sta odveč. Če ni označenih smeri, preverimo H z dovoljeno I, nato še I. Možnosti so izčrpane.

## Ponovitev celotne računske poti

Vsi ukazi so za eno sejo PowerShell iz korena klona vmes-lab z origin na Freeky7819/vmes-lab. Za polni račun uporabimo x64 Visual Studio 2022, AVX2, Python 3.12, Git in tar. Štirje posnetki ločijo stare vhode od novih cen. Za hiter pregled po prvem bloku zadošča zadnji blok. Spodnji izvoz je recept za ločeno ponovitev, v tej rundi sem z Gitom delal neposredno in podatke za poskuse sestavil v pomnilniku.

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
$Nova = '717cc63363dff72cb18274202325c53c1b60910b'
$Dvig = 'c447a51fc1030f4246b77110a5b761b518a780f2'
$W = Join-Path 'D:\Projekti' ('kape-ponovitev-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $W | Out-Null
$env:TEMP = $W
$env:TMP = $W
Invoke-KapeCmd git.exe fetch --no-tags origin refs/pull/267/head refs/pull/268/head refs/pull/280/head
$noviRoot = Join-Path $W 'zakljucek'
New-Item -ItemType Directory -Path $noviRoot | Out-Null
Invoke-KapeCmd git.exe archive --format=tar "--output=$W\nova.tar" $Nova ros/testi/X-20261219-kape-kompas/astra
Invoke-KapeCmd git.exe archive --format=tar "--output=$W\dvig.tar" $Dvig ros/testi/X-20261220-kape-isti-dvig
Invoke-KapeCmd tar.exe -xf "$W\nova.tar" -C $noviRoot
Invoke-KapeCmd tar.exe -xf "$W\dvig.tar" -C $noviRoot
$novaDir = Join-Path $noviRoot 'ros\testi\X-20261219-kape-kompas\astra'
$dvigDir = Join-Path $noviRoot 'ros\testi\X-20261220-kape-isti-dvig'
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

Konstrukcija 236 ter modeli, simetrije, odboji in razmiki iz prejšnjih korakov.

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

Geometrija oddaljenih kap od 98 do 103. Podrobnejši opis vsakega gonilnika je v [VERIGA §§2–3 in 5](VERIGA.md).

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

Set-Location -LiteralPath $znotrajDir
Invoke-KapePy tezisce.py
Set-Location -LiteralPath $senceDir
Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17_101.cpp
Invoke-KapePy pregled101.py rez17_101.exe 3
Invoke-KapePy smeri98.py presek.exe 3
```

Seznam 64 stikov in celotna preiskava za P102. Parameter `--stanje` je samo vmesna diagnostika. Polni pregled zahteva tudi zadnji klic brez tega parametra. Referenčni arhiv obsega 5.819 blokov, 3.134.809.451 parov leg, 15.646.695 ponovnih pregledov s pričo in nič odprtih.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy skupaj102.py manj102.json
Set-Location -LiteralPath $senceDir
Invoke-KapePy primer16.py
Invoke-KapePy most64.py --stanje

Set-Location -LiteralPath $senceDir
Invoke-KapePy prelet.py
Set-Location -LiteralPath $astraDir
Invoke-KapePy masa64.py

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

Zaključek pri 263 točkah. Ne uporablja rezultatov poznejšega raziskovanja pri 262 točkah.

```powershell
Set-Location -LiteralPath $novaDir
Invoke-KapePy veriga262.py $dvigDir
```

Zadnja vrstica je `Ob vhodih VERIGA262.md je a(7) <= 262`.
