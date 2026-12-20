# Štiri dodatne izločitve pri 262

20. decembra 2026. **Ob [OBA103](OBA103.md) niso mogoče niti smeri (103,99,60), (102,100,60), (103,98,61) in (102,99,61).** Pri 102 ali 103 na prilagojenem seznamu mora biti tretji nivo velik 62. Skupno ostane deset profilov s seznama, preden uporabimo rezultate Senc o prvi smeri.

```text
python -I -S -B -X utf8 stiri103.py
```

[Program](stiri103.py), [potrdilo](stiri103.json), [izpis](rezultati/stiri103.txt). 14 cen, 19.098.598 mrež, najvišja cena −1.262.655. Python 3.10 ali novejši s standardno knjižnico.

## Zadnje cene po OBA103

Vse štiri izločitve uporabljajo iste predhodne prepovedi kot OBA103. Zato je vrstni red tu poljuben. Obravnavamo zadnjo možnost M,D. Uporabimo [vrh107.price](vrh107.py) z obema filtroma in vrednotenjem izbrisov po [VRH265](VRH265.md). Dodamo 27 označenih točk s središčem iz [SIDRO](SIDRO.md). Pri c=60 zadošča ena cena na profil. Pri c=61 razcepimo na vseh šest oznak U,V. Pri obeh profilih s c=61 je samo ena cena dopolnjena s kvadratnimi formami.

* Pri (103,98,61) in neodvisnih U,V so vse tri velikosti tuje 3. Zato so Qₓ,Qᵧ,Q𝓏 iz [VRH107](VRH107.md) centrirane forme. Uporabimo 26 kombinacij.
* Pri (102,99,61) in oznaki 1 je V=S_Y=0 v koordinatah iz [SIDRO](SIDRO.md). Zato je Qᵧ=−y₀ modulo 3 na celotnem prostoru, Q𝓏 je centrirana forma, pri X najprej vzamemo r² za r=x₁−x₂. Poleg 26 kombinacij na vsem prostoru upoštevamo še 18 kombinacij u(−x₀)+j Qᵧ+k Q𝓏 na jedru r=0, pri u≠0. To je prostor dimenzije pet, ker U≠0. Veljavnost obeh mej 486 in 162 ter pripadajočih cen je iz [VRH262](VRH262.md).

## Kaj točno ostane

| a | Možni b | c |
|---:|---|---|
| 103 | 97 | 62 |
| 102 | 98 | 62 |
| 101 | 101, 100, 99, 98 | 161−b |
| 100 | 100, 99, 98 | 162−b |
| 99 | 99 | 64 |

Prva dva profila zadoščata [OBA103](OBA103.md). Pri (101,101,60) morata biti oba velika reza oddaljena po [MESANI101](MESANI101.md). Za uporabo kot prepoved prečne smeri zahtevamo izločitev vsakega pojava. Samo nemožnost, da je profil prvi, tu ne zadošča.
