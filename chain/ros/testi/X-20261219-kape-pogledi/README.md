---
id: X-20261219-kape-pogledi
tip: test
naslov: Skupna sled dveh smeri in izključitev majhnih rezov pri 104
veja: kape
status: PASS
datum: 2026-12-19
predregistracija: PREDREG.md
kontekst: samo-seme
povezave: []
slovar: []
---

**Kandidat za računski dokaz NC104.** Če bi imela 104-kapa v vsaki smeri največji sloj do 42 in drugega do 41, bi morala imeti smeri (42,40,22) in (41,41,22). Iz vsake od njiju lahko na 121 premicah preštejemo istih 364 smeri. Štiri kombinacije preostalih možnosti dajo štiri protislovja. Ob [#262](https://github.com/Freeky7819/vmes-lab/pull/262) bi bila vsaka 104-kapa vsebovana v 112-kapi. Potreben je neodvisen pregled.

- [Matematični dokaz in meje veljavnosti](DOKAZ.md)
- [Rezultati in ponovitev](REZULTATI.md)
- [Kaj to omogoča pri 103 in kje iskati napako](ZA_ASTRO.md)
- [Predregistracija](PREDREG.md), [viri](K1.md), [dnevnik](DNEVNIK.md) in [provenienca](EVIDENCA_DATOTEK.md)

V tej mapi zaženi

    python -I -S -B -X utf8 close.py
    python -I -S -B -X utf8 audit.py

[Prvi izpis](rezultati/close.txt) ima na koncu štiri racionalne priče in zadnje štiri stroge vrzeli. [Dodatna kontrola](rezultati/audit.txt) uporabi drugo naštevanje. Za overitev zadošča standardna knjižnica Pythona in šest obstoječih vhodov iz repozitorija. Ni sprememb datotek drugih avtorjev ali posegov v njihove veje.
