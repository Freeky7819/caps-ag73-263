# Evidenca

Neodvisno okno OpenAI Codex. Vhod je samo uporabnikova naloga v `semena/naloga.md`, brez prilog. V repozitoriju sem prebral upravna navodila AGENTS.md. Obstoječih raziskovalnih besedil, kode ali virov o problemu nisem pregledoval. Med delom nisem uporabil iskanja po spletu ali podagentov. Mapa je lokalna in ni bila poslana na oddaljeni strežnik.

## Pot do ponovitve

- `README.md` vsebuje argument in rezultat. `STREZNIK.md` vsebuje zagon preostanka in oznake izhodov.
- `ponovi.py` požene glavne račune v sveži podmapi. `prevedi.cmd` prevaja C++ pod Windows.
- `profili.py`, `profili5.py`, `geom.hpp`, `stiri.cpp`, `pet.cpp`, `petb.cpp`, `wide.hpp`, `visoki.cpp`, `vzorci.cpp` gradijo ali preverjajo začetne tabele.
- `dokaz.py`, `dokaz102.py`, `rezultati/dual.json`, `rezultati/dual102.json` dajejo celoštevilsko preverbo ločitvenih neenačb. `kontrola.py` preverja vse shranjene predstavnike ter števce, brez ponovnega iskanja.
- `jedra.cpp` ustvari `rezultati/jedra16.txt`. Datoteka je zaradi velikosti izpuščena iz Gitovega pregleda, vključena je v oba arhiva.
- `bit.hpp`, `iskanje.hpp`, `spoji.cpp`, `blizu.cpp`, `oddaljena.cpp` vsebujejo iskanje za pare velikosti vsaj 41. `streznik.hpp`, `server.cpp`, `nadaljuj.py` so za preostanek.
- Mapa `rezultati/` vsebuje surove izpise in tabele. Mapa `izracun/` vsebuje posamezne izračunane dele. Kopija ostanka 0 iz `rezultati/rezina0000.*` v `izracun/` se pri štetju upošteva samo enkrat.
- Preostali programi so razvojni poskusi in merilniki. Izpisi z besedami pilot, test, B, ok, pass in status so vmesni in jih ni mogoče šteti za samostojen dokaz. Prvi poskus `precno.py` je poskušal odpreti neobstoječ s39.txt. Končna različica ustavi zanko pri 40, `precno2.py` pa pri 39 dovoli vse številčne profile. Poskus ni del končnega dokaza.
- Vse programe je napisal isti raziskovalec. To je računalniško podprt dokaz s preverjanjem vhodov in celoštevilskimi potrdili. Formalizacije v dokazovalniku in druge neodvisne implementacije celotnega iskanja ni.
- Vsebina `build/` in `__pycache__/` so lokalni izdelki prevajanja. V arhivih so izvori, podatki in dnevniki, brez izvršljivih datotek. Dolgi izpisi PowerShella so lahko v UTF-16LE. `SEZNAM.txt` vsebuje poti in velikosti.
