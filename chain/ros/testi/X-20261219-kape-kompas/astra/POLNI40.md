# Dveh dopolnitev do 45 ne more biti

Naj bo X 102-kapa v F₃⁶. Vsaka hiperravnina naj ima največ 42 točk in med vsemi hiperravninami naj ima največ ena vsaj 41 točk. Če je v neki smeri P=(40,40,22), je **največ ena od dveh 40-kap podmnožica kakšne 45-kape** v svoji hiperravnini. Dopolnitvi bi smeli biti neodvisni.

To je izrek o posamezni smeri. Uporablja nizkodimenzionalne vhode iz [STIK40](STIK40.md) ter geometrijo 45-kape iz [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md). Ne predpostavi izida geometrijskega pregleda stikov pri 16 niti izreka o neničelni vsoti. Če želimo izrek uporabiti za vsako oddaljeno 102, prenesemo obe hipotezi po [KRAJSA264](KRAJSA264.md).

## Ukaz

    python -I -S -B -X utf8 polni40.py

[Overitelj](polni40.py) prebere [dve ceni](polni40.json). Pri ničelni vsoti S točk X je [izpis](rezultati/polni40.txt) za 4.984 mrež dal največ −9.927.197. Pri S≠0 je za 15.324 mrež največ −2.944.248. Uporablja le standardno knjižnico in lokalno kodo iz SKUPAJ102, iz katere vzame funkcijo observe za posamezen pogled. Seznam 64 mrež ni vhod tega koraka.

## Dokaz

Vzemimo obe domnevni dopolnitvi. Vsaka 45-kapa ima po [MEJA](MEJA.md) 55 smeri s profilom (18,18,9), v drugih 66 je (15,15,15). Po odstranitvi petih točk je mali nivo prve vrste še vedno edini z največ devetimi točkami. Velika nivoja imata vsaj 13 in vsi nivoji druge vrste vsaj 10. Vsaka izbrisana točka je v enajstih malih nivojih. Za vsako od prvih dveh vrstic u mreže zato veljata povprečni enačbi

    121·[min u≤9] − 55,
    121·max(0,9−min u) − 55.

V obeh primerih je povprečje nič. Dopuščamo vse trojice, v katerih je maksimum do 15 ali hkrati maksimum do 18 in minimum do 9.

Za katerokoli drugo vrstico w velikosti n ima člen

    n² + 54n − 121·[min u≤9]·v(w)

nenegativno povprečje. Tu je v(w)=Σᵢwᵢ²−Σᵢ<ⱼwᵢwⱼ. Uporabimo enačbo iz [DOPOLNITEV](DOPOLNITEV.md) za vseh 55 posebnih smeri *dopolnitve* u. Vsota energij v(w) po njih je n²+54n zmanjšano za 27-kratnik števila parov s predpisano razliko. Nabor smeri pri brisanju petih točk ostane razpoznaven, zato je uporaba veljavna tudi tu. Vsaka vrstica uporablja svojo dopolnitev.

V osnovnem pogledu iz [SKUPAJ102](SKUPAJ102.md) so tri vrstice A,B,C. Dodamo še informacijo o vektorju S vseh točk. Ker je 102 večkratnik tri, je S neodvisen od izhodišča. Ker so vse tri velikosti enake 1 po modulu tri, je S vzporeden slojem P. Prečni odčitek d je vsota razlik zadnjih dveh členov vseh treh vrstic. Če je S=0, moramo v vseh 121 šopih imeti d=0. Če je S≠0, imamo d=0 natanko pri 40 prečnih normalah, torej je 121[d=0]−40 enačba s povprečjem nič. Primerov ni varno združiti zgolj z eno povprečno neenačbo. V numeričnem preizkusu ta oslabitev ni dala protislovja.

### Vrstni red 115 koordinat

| Indeks od nič | Vsebina |
|---|---|
| 0–1, 2–3 | Dva momenta A, nato obe enačbi malih nivojev A |
| 4–8 | Dva momenta B, dva momenta C in mešani člen |
| 9, 10–11 | Enačba 121[d=0]−40 in obe enostavni enačbi za B |
| 12–29 | Devet parov afinih odčitkov po SKUPAJ102 |
| 30–31 | Energiji B,C na posebnih smereh A |
| 32–85 | Po šest ocen za tri točke v vsaki od A,B,C |
| 86–111 | Kvadratne forme po SKUPAJ102 |
| 112 | 1−121·število hiperravnin 41+ v šopu |
| 113–114 | Energiji A,C na posebnih smereh B |

Prvih dvanajst uteži je lahko poljubnega predznaka, pri S=0 mora biti deveta po indeksu ničelna. Preostale uteži so nenegativne. Po šopih skozi eno izbrano P mora biti povprečje cene nenegativno. Na vsaki dopustni mreži pa je cena za ustrezno vejo strogo negativna.

Povod za ta poskus je bila ugotovitev Senc ob stiku (16,15,15,16), da geometrijska dopolnitev mreže sama po sebi še ne pomeni obstoja oddaljene kape. Tukaj smo preverili še vrsto dopolnitve obeh vzporednih 40-slojev. Obstoj ene same take dopolnitve s tema cenama ostaja odprt.
