# Alternativa brez dveh stikov PP velikosti 17

Vhodne predpostavke so iste kot v [SKUPAJ102](SKUPAJ102.md), dodatno naj bo vsota točk S neničelna. Sledi, da se pojavi vsaj ena od [76 mrež](brez17.json). Pri PP **ni treba preveriti** (17,15,14,16) niti (17,15,15,16). Pri QQ velikosti 17 še vedno zadošča (17,17,17,11). Dodatna cena na strani geometrije sta dva stika pri 16. Tu uporabimo vseh pet iz prvotnega seznama. Rezultata s 64 in 76 sta alternativi, ne zaporedna koraka.

Motiv je opažanje Senc v #267, da lahko omenjena stika pri 17 zares nastopita ob enem zunanjem dodatku. Za oddaljene kape je alternativo s 76 mogoče uporabiti ob [VSOTA102](https://github.com/Freeky7819/vmes-lab/blob/20dfee20e4ae0b8edb410bb516b2e73cb524bece/ros/testi/X-20261220-kape-zunaj/VSOTA102.md), ki izključi S=0 z ločenim pregledom 44 mrež PP. Iz samega seznama 76 ne sledi, da je vsaka 102-kapa bližnja.

## Ukaz

    python -I -S -B -X utf8 brez17.py

[Overitelj](brez17.py) preveri obstoj P ali Q po osnovni ceni stik40.json, na novo našteje mreže okoli obeh smeri in izračuna vsak pogled z istima funkcijama kot skupaj102.py. Seznama 64 ne potrebuje.

## Kaj doda jedro S

Na prostoru vseh normal, ki se na S izničijo, je F(u)=Σₓ u(x)² kvadratna forma. Ne spremeni se s premikom, ker je Σₓu(x)=0 in 102≡0 po modulu tri. Projektivno je v tem prostoru 121 normal in porazdelitev vrednosti 0,1,2 ima eno od enajstih oblik po [KOREN](KOREN.md). Za normali u in −u je vrednost ista.

Normala je v tem prostoru natanko tedaj, ko so vsi trije števci a,b,c enaki po modulu 3. Tedaj je F=b+c=−a po modulu 3. P spada v prostor in ima vrednost 2. Q ne spada vanj. Vsak šop ima v prostoru eno ali vse štiri smeri. Šop skozi Q ima eno.

Označimo s p,q števili smeri P,Q v šopu, z m število vseh njegovih smeri v tem prostoru, z bⱼ število takih smeri z vrednostjo j, s hⱼ pa njihovo skupno število v vsem prostoru. Dodamo pet enačb na šop

    2p (121 [m=4] − 40),
    p (121 b₀ − h₀),  p (121 b₁ − h₁),
    q (121 b₀ − h₀),  q (121 b₁ − h₁).

Prva ima vsoto nič, ker je med 121 šopi skozi vsako P natanko 40 takih, ki so v celoti v prostoru. Faktor 2 je le izbira merila. Pri drugih štirih je pomembno, da niti P niti Q ne spadata v razreda 0 in 1. Skozi vsako označeno smer se vsaka druga smer pojavi natanko enkrat. Če najprej seštejemo skozi eno P ali Q in nato po vseh označenih smereh, to da prav zgornje enačbe.

V vsakem od enajstih primerov je vrstni red 224 koordinat naslednji. Za sedmimi osnovnimi enačbami P pride prva nova, nato sedem osnovnih enačb Q, nato štiri nove. Od indeksa 19 dalje so vse preostale koordinate P in Q v istem vrstnem redu kot v SKUPAJ102 in imajo nenegativne uteži. Vse cene imajo skupni seznam stikov. Če jih ni, bi imela tudi cena za dejansko porazdelitev po vseh šopih strogo negativno vsoto, ki bi morala biti nenegativna.

[Izpis](rezultati/brez17.txt) na 80.334 mrežah, od tega 80.087 zunaj izbora, pri enajstih primerih daje 880.957 strogo negativnih cen. Najvišja je −989.484. Seznam in cene so bili izbrani s pomočjo numeričnega linearnega programiranja. Overitev uporablja samo cela števila.
