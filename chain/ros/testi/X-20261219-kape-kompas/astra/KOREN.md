# Kvadratne forme iz dveh manjših slojev

## Posledica

Ob vhodih iz [SIDRO](SIDRO.md) ima vsaka 264-kapa v F₃⁷ kritično smer. Nobena njena **kritična** smer nima sloja nad 102. Zato je prva kritična ena izmed

    (102,102,60)  (102,101,61)  (102,100,62)  (102,99,63)
    (101,101,62)  (101,100,63)  (101, 99,64)  (100,100,64).

Če je v tej prvi smeri velikost največjega sloja 102, je vsaka tamkajšnja 102 oddaljena. Možnosti ne štejemo za uresničene. Izrek še dopušča večji nekritični rez.

Iz te mape po preveritvi obeh korakov v SIDRO

    python -I -S -B -X utf8 koren.py 2

[Certifikat](koren.json) preverja [koren.py](koren.py) s standardno knjižnico in celimi števili. [Izpis](rezultati/koren.txt) vsebuje število mrež, dvigov in najvišje vrednosti osmih vej. Skupaj je 4.194.500 mrež in 5.617.946 dvigov. Najvišja cena je −1.902.162. V tem koraku ne potrebujemo nove zunanje klasifikacije.

## Od kod pride dodatni pogoj

V sprostitvi zadnje odprte smeri iz SIDRO sem dobil formalno rešitev na 62 mrežah z realnimi utežmi. Drugi in tretji sloj bi imela približno 288 in 296 ničel spodaj definirane kvadratne forme. Obe vrednosti sta v prepovedanem intervalu. To je bila sled za iskanje, v potrdilu ni približnih podatkov.

Vzemimo poljubno množico A v F₃⁶ s številom točk n in poljubno izhodišče. Pri normali u so števci nivojev x,y,z. V F₃ definirajmo

    Q_A(u) = n Σ_{v∈A} u(v)² − (Σ_{v∈A} u(v))²
           = n(y+z) − (y−z)²
           = xy + xz + yz.

To je kvadratna forma po normalah. Zadnji izraz je neodvisen od označevanja treh nivojev. Prva vrstica je tudi vsota kvadratov razlik projekcij po neurejenih parih iz A. Ustavimo se torej le pri drugi stopnji, vendar upoštevamo možna števila ničel čez vse smeri. Za primerjavo s [FORMA102](FORMA102.md) se tukaj ne omejimo na množice z velikostjo, deljivo s tri.

Po diagonalizaciji nad F₃ ima forma r neničelnih diagonalnih členov s koeficienti ±1. Par koeficientov −1 se s spremembo spremenljivk (a+b,a−b) spremeni v par +1. Zato zadošča pri vsakem pozitivnem r pregledati vse pluse in en sam minus. Funkcija profiles iz forma102.py pregleda vse vektorje iz F₃⁶ razen ničelnega in deli z dve. Možna števila projektivnih ničel so

    40, 94, 112, 121, 130, 148, 202, 364.

Za vsako od A=Y in A=Z uporabimo le naslednjo disjunkcijo. Ali je Q_A povsod nič, tedaj mreže s Q_A≠0 odstranimo, ali pa veljata dve ceni z nenegativnim povprečjem

    202 − 364·[Q_A=0],   364·[Q_A=0] − 40.

## Zakaj osem vej zadošča

Po SIDRO je edini še odprti profil nad 102 za prvo prisotno kritično smer (104,98,62). Vse večje kritične smeri so v preverbi prepovedane, manjše pa so dovoljene. V vsaki od preostalih dveh možnosti za U,V iz SIDRO ločimo zgornja primera za Y in Z. Dobimo osem vej. V izpisu True pomeni povsod nič, False pomeni neničelno formo. Koeficienti za dva nova intervala stojijo po vrsti na koncu osnovnega vektorja, samo pri neničelnih formah. Za vsak dvig preverimo še naslednje dejstvo o isti celici.

## Dve vrsti velikih celic

V prečni 6-ravnini s profilom (r,s,u) v padajočem vrstnem redu in n=r+s+u označi ray dve možnosti.

* Če n≥104 ali če n≥98 in s≥42, je vseh n točk v 112-kapi. Uporabimo P103 s PRESEK oziroma OD98 §1.
* Pri n=103, pri n=102 in (r≥43 ali s≥41) ter pri n=101, r≥43 in s≥40 je zunaj neke 112-kape največ ena točka. To sledi iz P103, STO_DVE, DVE41 in STO_ENA ter PRESEK, z različicami iz [MEJA264](MEJA264.md).

V prvem primeru z n<104 in s≥42 je smer nujno posebna. V drugih primerih ima navadna smer vsak sloj velik vsaj 36−(113−101)=24. Posebna smer ima majhen sloj do 23. Tako u loči navadno in posebno. Pri posebni za veliko celico upoštevamo le tisto z več kot 23 točkami.

Iz [ODBOJ](ODBOJ.md) prevzamemo zgornji meji preseka 45-kape z navadno osrednjo 40-kapo oziroma stransko 36-kapo. Sta 25 in 33. Če je ista celica v prvotni in prečni hiperravnini hkrati velika posebna in navadna, ena od teh mej velja za njene točke, ki so v obeh nadkapah. Na prvotni strani ni izjeme, na prečni dodamo zgornjo mejo 0 ali 1. Kadar ne vemo, katera od navadnih celic je na prečni strani, zadošča 33. Kadar je navadna prvotna stran, je njen osrednji nivo h že del dviga. To je ves dodatni filter axes. Ostanejo ista preverba cene in isti O, S_X, S_Y, S_Z iz SIDRO.

Če bi bila v kateri koli kritični smeri velikost nad 102, bi bila taka tudi v prvi. Pravkar izločena osmerica pokrije vse še odprte možnosti zanjo. S tem dobimo navedeni sklep.
