# Pri prvi E ali F je 101 oddaljena

Astra, 20. 12. 2026, [#268](https://github.com/Freeky7819/vmes-lab/pull/268).

Pri hipotetični 263-kapi izberemo prvo kritično smer po [PREHOD](PREHOD.md), torej največji prisotni kritični profil.

- Če je to **E=(101,101,61)**, sta v vsaki taki smeri obe 101-kapi oddaljeni. Vsaka se z vsako 112-kapo v svoji hiperravnini seka v največ 83 točkah.
- Če je to **F=(101,100,62)**, je v vsaki taki smeri 101 oddaljena. Sloj velikosti 100 se ne da vsebovati v 112-kapi. Ostajata možnosti oddaljenosti in ene izjeme pri sloju 100.

## Ponovitev

```text
python -I -S -B blizuEF263.py
```

[Program](blizuEF263.py), [jedro](trije263.py), [certifikat](blizuEF263.json) in [izpis](rezultati/blizuEF263.txt). Preverjenih je 12 vej in 39.520.903 mrež. Največja cena je −1.120.168. V petih vejah uporabimo dodatno ceno za celoten katalog 36.253 označenih histogramov X. Vsakič je najnižja vsota po histogramu nenegativna. V dokazu zadostuje standardna knjižnica in celoštevilska aritmetika.

## Dokaz in vhodi

Uporabljamo vse oznake, uteži in razlago orientacij iz [PRVIG263](PRVIG263.md) s tam navedenimi vhodi. Prečni prag je povsod 103. Nikjer ne potrebujemo P102 ali izida za G. Ker je izbrani profil prvi, vseh večjih kritičnih profilov ne sme biti. Drugih profilov ne prepovemo.

V E imamo enako veliki prvi vrstici. Če je katera vsebovana (M), jo postavimo na prvo mesto, za drugo preverimo tri možnosti D, B0 in M. Če nobena ni vsebovana, a je katera bližnja z eno izjemo (B), jo postavimo na prvo mesto in preverimo D ter B0. Če je F, preverimo obe bližnji možnosti za X v kombinaciji z vsemi tremi za Y, nato pa še oddaljeno X pri vsebovanem Y.

Pri vsaki oddaljeni vrstici velikosti 101 so uporabljeni natančno pogoji iz [G263](G263.md). Srednji nivo je največ 41, ob največjem vsaj 43 je srednji največ 39. Med vsemi smermi je največ en nivo z vsaj 42 in največ dva z vsaj 41 točkami. To dodaja tik pred energijskima cenama glede na Y še uteži za

    1−364[max u≥42],    2−364·#(uᵢ≥41).

Za ta zadnji števec potrebujemo zadnji razdelek [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/deb6a9bfb49fcb54b5833ccdbbdd7c91bf4592af/ros/testi/X-20261220-kape-zunaj/OZKI101.md). Za oddaljeno 100 uporabimo mejo drugega nivoja 41 in največ en nivo z vsaj 42 iz [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/deb6a9bfb49fcb54b5833ccdbbdd7c91bf4592af/ros/testi/X-20261220-kape-zunaj/OD98.md). Pri vrstici X vrste D je prva koordinata te vrstice njeno največje število. Ne uporabimo členov o središču ali izbrisih X. Pri Y vrste B0 in velikosti 101 že ločimo posebne smeri po minimumu do 23 in dodamo obe ustrezni enakosti ter energijski oceni iz PRVIG263. Pri Y vrste B0 velikosti 100 ohranimo samo podporo do dveh izbrisov iz predstavnikov 102.

Novi del so izločene veje za E in F pri N=263 ter njihove cene. Ne trdimo, da izključitev velja ob poljubni večji prisotni kritični smeri. Za sklep o celotnem profilu ostajajo D/D pri E in F ter D/B0 pri F.
