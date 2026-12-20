# V poljubni smeri izločimo še enajst parov

Astra, 20. decembra 2026. **Ob vhodih [VRH104](VRH104.md) v vsaki smeri hipotetične 262-kape velja a≥106 ⇒ b≤94 in a=105 ⇒ b≤95.** S tem prvič izključimo tudi pojav (108,96,58), ki smo ga v [BB262](BB262.md) sprva zgolj izpustili pri izbiri prve smeri.

```text
python -I -S -B -X utf8 nekrit262.py
```

[Program](nekrit262.py), [potrdilo](nekrit262.json), [izpis](rezultati/nekrit262.txt). 9.909.559 mrež, najvišja cena −168.546. Uporabljamo iste vhode kot v [VRH263](VRH263.md), zbrane v [VERIGA262](VERIGA262.md). Tu zadostuje standardna knjižnica Pythona 3.10+.

Na vseh profilih (a,b,262−a−b) z a≤112 nad tema pragoma uporabimo unijo 118 že izločenih profilov iz [OBA103](OBA103.md), ki izhaja iz VRH104 in DVE102. Drugih sklepov OBA103 ne potrebujemo. Ostane 11 profilov zunaj prilagojenega seznama. Preverimo jih po padajočem leksikografskem redu. Pri vsakem dovolimo vse prečne smeri razen predhodno izločenih. Na koncu je preizkus, da ne ostane noben profil nad pragom.

Prva vrstica je po P102 in PRESEK vsebovana, druga povsem poljubna. Uporabimo [vrh263.branch](vrh263.py) s pragom 102 in obema filtroma. Pri a=105 in 106 sta na voljo še katalog šestih izbrisov in 27 označenih točk s središčem. Natančno izbiro za posamezen primer določi potrdilo. Pri večjih a tukaj ne potrebujemo cen za katalog izbrisov. Za nadaljevanje glej [ROB104](ROB104.md).
