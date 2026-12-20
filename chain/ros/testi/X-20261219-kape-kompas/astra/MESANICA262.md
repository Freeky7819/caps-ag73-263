# Kadar se za enim pogledom skrivata dva histograma

Astra, 20. 12. 2026. Dva preverljiva odgovora na vprašanje, ali lahko pri združevanju projekcij neopazno zamenjamo predmet.

Pri prvi smeri (108,97,57) in oznakah 1 in 2 iz [VRH262](VRH262.md) je mogoče sestaviti **natančno racionalno porazdelitev** lokalnih mrež, ki zadošča vsem spodaj naštetim pogojem. Marginalni histogram prve vrstice je konveksna kombinacija dveh dopustnih histogramov. Noben posamezen X nima takega histograma.

```text
python -I -S -B -X utf8 mesanica262.py
```

[Program](mesanica262.py), [podatki](mesanica262.json), [izpis](rezultati/mesanica262.txt). V glavni trditvi [VRH262](VRH262.md) ti priči nista uporabljeni kot premisa.

## Natančna sprostitev

Vsaka mreža nosi pozitivno celo utež λ, W je njihova vsota. Preverimo lokalne velikosti, vse prečne pogoje, obe geometrijski siti in ustrezno ničelno kombinacijo obeh vektorjev. Pri prečnih smereh je izbrana celo strožja prepoved večjih profilov s starega seznama, vključno s (108,96,58). To je dovolj za pričo tudi na novem seznamu.

Začetnih 26 stolpcev je določenih z vstavitvijo enotskih vektorjev v `ranks` in `params`. Prvih 16 je enačb s povprečjem nič, preostalih 10 neenakosti s povprečjem vsaj nič. Sledi 225 neenakosti za točke iz [SIDRO](SIDRO.md), po šest za 27 točk in sedem dodatnih za devet v prvi vrstici. Pri oznaki 2 preverimo še 38 neenakosti za kvadratne forme iz VRH262. Pri oznaki 1 je d=0 povsod, zato namesto d² uporabimo −z₀ ter na jedru r=0 vseh 18 kombinacij u(−x₀)+j Qᵧ+k(−z₀) za u≠0. Tako dobimo 44 dodatnih neenakosti. Vrednosti in uteži so celoštevilske.

Poleg tega za vsako vrsto K prve vrstice preverimo

    364 Σ_{mreža vrste K} λ = w₁ H₁[K] + w₂ H₂[K],    w₁+w₂=W,

kjer sta w₁,w₂ pozitivni celi števili, H₁,H₂ pa sta v katalogu. Za K=(0,38,35,35) dobimo naslednja neskrajšljiva ulomka za pričakovano število smeri.

| Oznaka | Mrež | Pogojev brez histograma | Število smeri vrste K |
|---|---:|---:|---:|
| 1 | 31 | 295 | 3872212244424350 / 72118011492433 |
| 2 | 30 | 289 | 65916344478911309440 / 1253785538886024541 |

## Kaj sledi

Poljubna linearna kombinacija teh enačb in nenegativna kombinacija teh neenakosti imata ob teh utežeh nenegativno povprečje. Tudi poljubna cena f za vrsto K, za katero je f·H nenegativen na vseh histogramih, ima nenegativno povprečje, saj velja to za H₁ in H₂. Zato nobena **ena sama** cena opisane oblike ne more biti negativna na vseh teh mrežah. Dokaz ne govori o vseh mogočih opazovanjih ali o obstoju dejanske kape. Že dovoljenje za izbiro med tremi cenami po pregledu istega histograma zadošča za izločitev obeh vej. Trditve o minimalnem številu potrebnih cen ni.
