# Izključitev velikosti 271

## Rezultat in odvisnosti

**236 ≤ a(7) ≤ 270.** Spodnja konstrukcija je znana. Za zgornjo mejo uporabim klasifikacijske izreke iz [MEJA](MEJA.md) in prilogo [F] iz [DOPOLNITEV](DOPOLNITEV.md). O novejših sedemdimenzionalnih mejah ne predpostavim ničesar. Rezultat pri 270 je vključen tudi v verigo projekta [R]. Tam sem našel starejši izračun v research_2026-11-21-exact/upper/REPORT.md v arhivu RC2. Ne trdim, da je to svetovni rekord.

Samostojna ukaza za nova zadnja koraka sta

    python -I -S -B -X utf8 dopolni.py
    python -I -S -B -X utf8 zid.py 5

Prvi zahteva predhodno izključitev rezov od 43 navzgor pri NC105, drugi še dopolnitev pri 105. Za skupni pregled vključno s predhodnimi deli zaženi `python -I -S -B -X utf8 preveri.py 7`. Številka določa število delovnih procesov. Razširitev za pogoje o oddaljenih rezih je ločena. Vse uteži se preverijo s celimi števili. Ne gre za formaliziran dokaz.

Glavna veriga je naslednja.

1. Geometrija overi.py, stars.py in face.py iz prvega poročila pokrije pare velikih rezov in omejitev drugega sloja do 41 za NC104 in NC105. Deset disjunktnih sekant skozi vsako zunanjo točko je pomembno za prenos na večje velikosti.
2. [LICE](LICE.md) v spomin.py dokaže tri lokalne implikacije H3. Tako je že stari izračun meja.py dovolj za mejo 271. Ta krajša pot ne potrebuje popolnega dodatnega seznama 41-kap. Njen uspeh ni logični pogoj za račun pri 270.
3. Po [PRESEK](PRESEK.md), LICE in prag43.py pri NC104 ni niti (45,40,19), pri NC105 pa je maksimum 42. Po dopolni.py in popolnem vhodu za 41-kape to zapre NC105. Vsaka večja šestdimenzionalna kapa se tudi dopolni, saj poljubnih 105 točk že prisili isto 112-kapo.
4. Nato uporabimo spodnji račun za 271. Vsaka večja kapa bi imela podkapo velikosti 271.

## Prvih 227 profilov

Datoteka [k270.json](k270.json) začne z urejenim seznamom 224 profilov z največjim rezom vsaj 105. Sledijo (104,104,63), (104,103,64), (104,102,65). Vsaka vrstica je preverjena ob odsotnosti natanko prej izključenih profilov. Pri enakih prvih dveh velikostih lahko zamenjamo njuni vlogi.

Pri velikosti vsaj 105 uporabimo tip hill iz MEJA.md. Pri 104 ločimo hill in nc. Pri nc je drugi sloj velik največ 41, ob prvem vsaj 43 največ 40, ob 45 pa največ 39. Manjše sloje za ta račun sprostimo na tip any. Za devet prečnih trojic uporabljamo unijo ustreznih možnosti. Tam je dovolj nekoliko šibkejši filter brez prepovedi (45,40,19). Zapis pair je izključitev po PARI.md pri dveh dopolnljivih rezih s skupaj največ deset izbrisi. Preostali osnovni in razširjeni vektorji so v MEJA.md.

V vrsticah z znakom + uporabimo še 20 koordinat. Prvih 18 dobi devet kombinacij λ s skalarno enačbo λ·t=1 v F₃. Enako kot pri dopolnitvi 106 v MEJA.md je vsota vnosov na projekciji pripadajoče točke v vrstici i med 121tᵢ in 121tᵢ+243. Zadnji dve koordinati ustrezata vsoti cen po treh prečnih profilih brez fiksne smeri. Interval je [364n−cen(t),364n−cen(t)+729]. To je že ena od koordinatnih dvojic del. Ponovitev je dovoljena. Vse uteži teh razlik so nenegativne.

## Enajst različnih prič pri (104,103,64)

Ko 104-rez ni dopolnljiv, vzamemo njegov prvi prisotni kritični profil p po pravilu iz MEJA.md. Pri 42 upoštevamo obe vrsti. Za vsako od enajstih možnosti [dvig.json](dvig.json) prinaša lastno trojico vektorjev. To so zunanje uteži, notranje uteži in funkcija f na vseh 82 dovoljenih profilih te 104-kape, v vrstnem redu funkcije support v zid.py.

* V notranjem pregledu odstranimo le profile, ki so izključeni za vse NC104 ali so pred p v vrstnem redu kritičnih profilov. Vsaka matrika mora spoštovati omejitev iz LICE.md v vseh štirih smereh. Uporabimo osnovni vektor, dodatna pogoja za full oziroma porazdelitev za delta, meje za težišča in pri full še posebni energiji. Pri 43 in 44 uporabimo še enakosti za izbrisane točke iz DOPOLNITEV.md.
* Če G vsebuje navedene koordinate, je vsota w·G po 121 smereh nenegativna. Na vsaki notranji matriki preverimo

      364 w·G + f(p) + 121 ∑ᵣ f(Pᵣ) < 0.

  Po seštetju dobimo, da je vsota f po vseh 364 profilih dejanske 104-kape negativna.
* Pri zunanji matriki s prvo vrstico x zahtevamo w'·G' − f(sort(x)) < 0. Po seštetju je prvi del nenegativen, odštejemo negativno vsoto in dobimo protislovje. Zunanje uteži se med enajstimi možnostmi smejo razlikovati, ker je prvi prisotni p izbran enkrat na celotni 104-kapi.

## Preostanek in kvadratna forma

Ostane 158 profilov. Ker n=271 ni večkratnik 3, je težišče g dobro definirano. Za normalo u je

    Q(u) = ∑_{x v kapi} (u·(x−g))² = n−cen(profil)   v F₃.

Vsaka kvadratna forma nad F₃ je po linearni zamenjavi koordinat diagonalna, tudi izrojena. V neničelnem primeru razcepimo smer z neničelno vrednostjo in njen pravokotni komplement. Funkcija forms v utezi.py začne z enim ničelnim vektorjem v dimenziji nič in za vsak nov diagonalni koeficient d prišteje dvakratno porazdelitev, premaknjeno za d. Tako dobimo 15 mogočih parov pogostosti vrednosti 1 in 2 po deljenju z dva zaradi ±u. Število incidenc s težiščem je 364n+729[g v kapi].

Za vsako od 30 možnosti zadnji del k270.json vsebuje šest celih uteži. Na vsakem dovoljenem profilu preverimo strogo negativnost linearne kombinacije

    (1, v, h, cen, [Q=1], [Q=2]).

Na predpisanih vsotah za celotno kapo je ista kombinacija strogo pozitivna. Nobena možnost ne ostane.

[Izpis](rezultati/zid.txt) za 249 vej vsebuje 116.659.083 zunanjih in 160.649 notranjih matrik. Največji levi strani sta −56 in −217.004.858. Velikost rezerve je odvisna od skaliranja in ni ocena za število točk.

## Iskanje cen

Za iskanje sem uporabil NumPy in SciPy/HiGHS. Začel sem na vzorcu vrstic, prištel najbolj kršene omejitve in vsakič preveril celi nabor. Pri dvigu sem ločil vzorca za notranji in zunanji del, povezala ju je ista funkcija f. Za zaokroževanje sem preizkusil več potenc deset. Neuspešna numerična ločitev ni trditev o izvedljivosti. Vrednost certifikata je v tem, da overitelj znova sestavi vse matematične omejitve brez teh paketov ali dostopa do spleta.
