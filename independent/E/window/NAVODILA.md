# Navodila za ponovitev

## Preostanek E2 na strežniku

Razpakirajte arhiv. V njegovi korenski mapi na Linuxu x86-64 z AVX2, BMI, POPCNT, Python 3.10+ in g++ z OpenMP poženite za 64 delavcev

```bash
python3 run_server.py 64 2 | tee server2-run.log
```

Ukaz prevede sweep.cpp, uporabi priložene vhodne datoteke g40, extra40 in g45 ter razdeli razpone prvih treh baznih slik med delavce. Zagon vključuje že lokalno preverjeni prvi odsek. Za vsako skupino shrani .log in .open v server-results. Ob nadaljevanju iz iste mape ponovno uporabi dokončane skupine. Ob menjavi vhodov ali kode uporabite novo mapo. Za posamezno skupino ali meritev na enem jedru zadošča

```bash
g++ -O3 -march=native -std=c++17 -fopenmp sweep.cpp -o sweep
./sweep 0 1 preveri.open
```

Spodnja meja je vključena, zgornja izključena. Končni števec mora biti 660508992 baz in 3014563039488 preizkusov. Vrnite server2-run.log in mapo server-results, tudi če so vse datoteke .open prazne. Neprazna vrstica .open daje indeks preostalega razreda, dve odstranjeni točki prve kape, število možnih mest tretjega sloja in 40 točk druge kape. Za te vrstice je potrebno nadaljnje preverjanje kapnosti in oddaljenosti.

Meritev prvega odseka je 9,04 s skupaj, od tega 1,81 s za pripravo ob sočasni obremenitvi. Usmerjevalna ocena je približno 38 procesorskih ur za glavno zanko. Na strežniku s 64 fizičnimi jedri načrtujte približno 1–3 ure vključno s pripravo in odstopanji pri vzporednem delu. Ocena ni meritev polnega teka. Zagon programa sweep je bil preverjen z MSVC na Windows. Strežniški ovoj in prevod z g++ v tem okolju nista bila preizkušena.

## E3, samo sklepni korak

Za celotno drugo fazo iz priložene datoteke hard3

```bash
python3 run_server.py 32 3 | tee server3-run.log
```

Ročni ekvivalent je

```bash
g++ -O3 -march=native -std=c++17 -fopenmp server3.cpp -o server3
OMP_NUM_THREADS=32 ./server3 hard3 rezultat3 10000000000 1
```

Končni argument 1 pomeni vsako vrstico. Vzorčna zagona check3.log in check100.log s korakoma 1000 in 100 sta ločena od polnega izračuna. Prvi številki v neuspelem izpisu sta identifikator skupine in število vozlišč. Če je druga enaka meji plus ena, je bila dosežena omejitev. Vsak drug nerešen primer je treba dodatno preveriti.

## Ponovitev vseh glavnih izračunov na Windows

Račun je tekel z MSVC 14.16, /O2 /arch:AVX2 /openmp na Ryzen 7 5700X. build.bat vsebuje lokalno pot do vcvars64.bat. Če je namestitev drugje, prilagodite to vrstico. Spodaj je PowerShell. Uporabite ločeno delovno mapo s kopijami samo kode, build.bat in grids. Stare datoteke g40, g42, g43 in g45 se v generatorju dopolnjujejo, zato mora biti začetna mapa brez teh datotek.

```powershell
foreach ($p in 'four','five','partial','extra','arms','opt','cache','switch','grid','cross','clique','fast','server3','sweep') {
  .\build.bat "$p.cpp"
  if ($LASTEXITCODE) { throw $p }
}
.\four.exe | Tee-Object four.log
.\five.exe 45 18 18 | Tee-Object check45.log
.\five.exe 42 | Tee-Object out42.log
.\five.exe 43 | Tee-Object out43.log
.\partial.exe 40 | Tee-Object out40.log
.\extra.exe | Tee-Object extra.log
.\arms.exe | Tee-Object arms.log
.\opt.exe 1 1 100000 og | Tee-Object opt.log
.\cache.exe 2 4 100000 cg | Tee-Object cache.log
.\switch.exe 5 12 100000 sg | Tee-Object switch.log
.\cache.exe 13 30 100000 mid | Tee-Object mid.log
.\cache.exe 31 59 100000 last | Tee-Object last.log
.\grid.exe 60 64 5000 gqq | Tee-Object qq.log
python audit.py | Tee-Object audit.log
.\fast.exe 45 45 3 3 8 fp8 | Tee-Object fp8.log
.\fast.exe 42 45 0 3 11 fm11 | Tee-Object fm11.log
.\fast.exe 42 42 0 0 14 ff | Tee-Object ff.log
.\fast.exe 45 45 2 5 11 fp11 | Tee-Object fp11.log
python verify.py | Tee-Object verify.log
python refine.py | Tee-Object refine.log
.\cross.exe | Tee-Object cross.log
.\clique.exe | Tee-Object clique.log
$env:OMP_NUM_THREADS=12
.\server3.exe hard3 final3 10000000000 1 | Tee-Object final3.log
.\sweep.exe 0 1 sweepout | Tee-Object sweep.log
```

Program partial.cpp preskoči oba primera z manj kot dvema točkama v tretji plasti. Ta primera pokrije extra.cpp. Ni treba zaganjati splošnega five.exe za k=40. Pri novi generaciji se zaradi razporejanja niti lahko spremenijo vrstni red izpisov, posamezni predstavniki in zaporedje vej. Prva vrstica g42 mora biti popolna 42-kapa. Nastane v prvem, enonitnem delu iskanja za profil (20,16,6). Za primerljivost s priloženimi rezultati lahko neposredno uporabite priložene predstavnike.

## Kaj vsebuje arhiv

Vsebuje izvorno kodo, vhode, izhode in dnevnike. Poročilo navaja točno tiste izpise, na katerih temeljijo sklepi. Dodatne različice kode, diagnostični poskusi in prekinjeni izpisi so dodani zaradi sledljivosti. Prazna datoteka z izjemami sama po sebi ni dokaz dokončanja. Potreben je tudi zaključni števec. Pri opt.log in cache.log sem po zaključenih vrsticah iz poročila ustavil nadaljnji podvojeni račun. Pri vzporednem delu z drugimi različicami so bile naslednje mreže že pokrite. Izpis verify.log z oznako »needs refinement« se bere skupaj z refine.log. Vhodov g41 in poskusnega out41.log ne uporabljam za noben dokaz. Pri ponovitvi uporabite končne datoteke .cpp in .h, ne razvojnih skript, ki so jih med delom spreminjale.

Datoteka SHA256SUMS je seznam kontrolnih vsot vsebine, brez samega seznama. Preverjanje na Linuxu

```bash
sha256sum -c SHA256SUMS
```

