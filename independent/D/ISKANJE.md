# Kako sem iskal potrdila

Vse dokaze je mogoče preveriti samo z datotekami v mapah `D1` in `D2` ter glavnim zagonskim programom. Iskanje je občutljivo na numeriko in na različice knjižnic. V dokazih se uporabljajo le končni celi koeficienti. Vse matrike in potrdila sem sestavil za to nalogo.

## Okolje za iskanje

V mapi `iskanje` sem uporabljal Python 3.12.10, NumPy 2.2.6, SciPy 1.16.3 in Clarabel 0.11.1. Spodnji ukazi so za PowerShell. Vsak sklop predpostavlja delovno mapo `iskanje`. Skripta `build.bat` je za lokalno namestitev MSVC. Za prevajanje posameznega programa na Linuxu zadošča npr. `c++ -std=c++17 -O2 linije2.cpp -o linije2.exe`. Iskalni programi v klicih ohranijo pripono `.exe`. Različico za Linux navajam za prenosljivost, zagnana je bila različica za Windows.

## D1

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
.\build.bat linije2.cpp
.\linije2.exe 1
.\linije2.exe 0
python -u gram.py 1 1
python -u norm.py 5 1 4 9 10 3 2 0 6 7 8
python izvoz.py
```

`linije2.cpp` izkoristi dodatne simetrije za manjši seznam pri iskanju. Končno preverjanje uporablja večji seznam iz `D1/linije.cpp`. V primeru ničelne vsote točk sem uteži iskal z linearnim programom. Pri poskusnih porazdelitvah mrež sem iz negativnih lastnih vrednosti matrike mešanih produktov dobival nove potrebne neenakosti za vsote kvadratov. V drugih primerih sem uporabil semidefinitni program in postopoma dodajal mreže, ki kršijo iskano neenakost. `rankmat.py` gradi njegove linearne člene, `norm.py` doda dve pozitivno semidefinitni matriki. Njuna razcepa na vsote zunanjih produktov data koordinate \(X,Y\). Zaokroževanje je v `izvoz.py`. Če optimizator pri ponovitvi vrne nekoliko drugačne uteži, je treba tudi te preveriti s celoštevilskim programom.

`izvoz.py` bere lastne vmesne datoteke pickle iz zgornjih ukazov. Te je treba ustvariti v lokalni delovni mapi. Glavni preverjevalnik ne bere datotek pickle.

Izpisi uspešnih korakov so `linije21.log`, `linije20.log`, `g11.log`, `norm.log` in `izvoz.log`. Prvotni izpisi preverjanja so tudi v `linije1.log`, `linije0.log` in `preveri.log`. Za končno meritev je merodajen `preverjanje.log` v glavni mapi.

## D2

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python hill3.py
.\build.bat m7.cpp
python -u preizkus7.py
python najdi_vsote.py
```

`hill.py` izdela ciklično zaporedje neničelnih vektorjev s premikom koordinat in povratno zvezo. V `hill3.py` sem iskal unijo osmih orbit dolžine 14. Celoten najdeni seznam je v `hill3.log` in v `D2/preveri_hill.py`. Slednji neposredno preverja vse uporabljene lastnosti seznama.

`m7.cpp` našteje mreže, `preizkus7.py` pa z linearnim programiranjem poišče koeficiente za sedem primerov iz razdelka 3.4. Izpis je v `preizkus7.log`. Za 762 sistemov iz razdelka 4.5 `najdi_vsote.py` uporablja definicijo sistemov iz `preveri_vsote.py`. Najprej izračuna realne multiplikatorje in jih zaokroži. Pri popravku zaradi zaokroževanja uporablja prvo enačbo, v kateri so vsi koeficienti 1. Tako popravljeni dokaz takoj preveri s celimi števili. Izpisa sta `najdi_vsote.log` in `preveri_vsote.log`.

Iskanje za D2 lahko porabi več gigabajtov pomnilnika. Preverjanje že najdenih potrdil ima precej manjše zahteve.

## Raziskovalni poskusi in omejitve dnevnikov

V `iskanje` sem pustil tudi vmesne programe in v `izpisi` njihove shranjene delovne izpise. Njihovi posamezni rezultati niso dodatne predpostavke dokaza.

* `a.py`, `b.py`, `par.py`, `lokal.py`, `lil.py` in `rank.py` so raziskovanje profilov, mrež in lokalnih sprostitev. Pomožne datoteke `cache39`, `cache40` se po potrebi ustvarijo ob zagonu.
* `gram.py`, `red.py`, `pair.py`, `many.py`, `ipm.py`, `cross.py`, `cone.py` in `rankcone.py` vsebujejo tudi poskuse z drugimi izbirami spremenljivk. Nekatere dolge ali ponavljajoče se poskuse sem prekinil. Dnevniki `g01.log`, `many01.log` in `rcone.log` so zato delni. `change*.py` so pomožne skripte za izdelavo vmesnih različic. Njihov zagon pri ponovitvi ni potreben.
* `enum.cpp`, `dlp.py`, `lokal7.cpp`, `d2x.py`, `mali.py`, `d2far.py` in `t*.py` so poskusi v dimenziji 7. Nekatere vmesne različice obravnavajo le del tipov, imajo poenostavljene oznake za posebne smeri ali neuspešno združujejo pogoje za enake velikosti. Oznaka `OK` iz teh iskalnih programov sama po sebi nima dokazne vrednosti. Končni preverjevalnik samostojno pregleda vse potrebne mreže, vključno z vsemi dvoumnimi oznakami.
* `hh*.py` in `parhh*.py` so predhodni preizkusi za par skoraj polnih Hillovih kap. `hill.py` in `hill2.py` sta bila tudi neuspešna poskusa z drugačnimi orbitami. Za najdeni model se požene `hill3.py`.
* `preverjanje.log` vsebuje ves standardni izhod zaključnega zagona z vsemi odločilnimi vrednostmi. Vmesne binarne delovne matrike, prevedeni programi in pomnilniške slike optimizatorjev se ustvarijo iz kode. Niso potrebni za preverjanje. Zgodnji preizkusi in ukazi za pregled okolja niso bili vsi beleženi v datoteke.

