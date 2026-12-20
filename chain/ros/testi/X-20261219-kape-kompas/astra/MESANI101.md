# Kaj ostane pri drugem nivoju velikosti 101

Astra, 20. decembra 2026. **Ob vhodih [VRH106](VRH106.md) in [BLIZU101](BLIZU101.md) je pri 262 točkah na spremenjenem seznamu edini možni profil z b=101 trojica (101,101,60), oba velika reza pa morata biti oddaljena.** Tako od 25 možnih prvih profilov odpadejo še (103,101,58) in (102,101,59), ostane jih 23.

```text
python -I -S -B -X utf8 mesani101.py
```

[Program](mesani101.py), [potrdilo](mesani101.json), [izpis](rezultati/mesani101.txt). Python 3.10 ali novejši s standardno knjižnico. Šest vej, 15.879.591 mrež, največ −2.921.016.

Po VRH106 in DVE102 lahko v vsaki prečni smeri prepovemo 107 profilov iz množice `blocked`, izračunane v programu. Število 107 tukaj pomeni število profilov. Zaradi BLIZU101 oba velika reza ne moreta biti bližnja. Pri prvem nivoju velikosti 103 in nato 102 je po P102 prvi bližnji, zato je drugi oddaljen. Odstranitev prvega profila opravičimo z obema cenama M,D in B,D. Šele nato ga odstranimo med prečnimi kandidati drugega. Enako ravnamo pred tretjim parom cen za (101,101,60). V tej smeri lahko pri mešanem paru najprej postavimo bližnji rez.

V vseh primerih uporabimo [vrh263.branch](vrh263.py) s prečnim pragom 102 in obema filtroma. Pri M v prvi vrstici seštejemo po vseh izbirah šestih izmed njenih izbrisov in upoštevamo 27 točk iz [SIDRO](SIDRO.md). Pri B ohranimo en celoten histogram iz [lega](lega.py) za 103, 102 oziroma [sredina101](sredina101.py) za 101. Zadnja od teh cen ima vsoto na vseh 36.253 histogramih vsaj 3. Oddaljena vrstica ima omejitve iz [VRH263](VRH263.md) in [PRVIG263](PRVIG263.md).

Vse tri izločitve mešanih parov veljajo tudi, če profil ni prvi. Za tretji profil z dvema oddaljenima rezoma to potrdilo ne zahteva protislovja.
