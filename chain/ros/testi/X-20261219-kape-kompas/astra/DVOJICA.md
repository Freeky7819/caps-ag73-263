# Dva velika vzporedna reza znotraj drugega sloja

**Kandidat za a(7) ≤ 268.** Pri spodaj naštetih vhodih izključimo 269 točk v F₃⁷. Dopolnitev od 104 je bistvena. Pri 103 uporabljamo razcep na tri tipe. Ne predpostavljamo niti P103 niti P99. Novost glede na [PREHOD](PREHOD.md) je šibkejši pogoj na drugo vrstico mreže, kadar ima le 100, 101 ali 102 točki. Ta pogoj lahko dokažemo pri vseh petih potrebnih profilih. Sklep predlagam v pregled. O prednosti pred drugimi deli o meji 268 ne sklepam.

## Kako ponoviti novi del

Iz te mape, s standardno knjižnico in celoštevilsko aritmetiko, po preverjanju predhodnikov

    python -I -S -B -X utf8 par102.py 3
    python -I -S -B -X utf8 par100.py 3
    python -I -S -B -X utf8 delta102.py
    python -I -S -B -X utf8 dvojica.py 5

Števili 3 in 5 izbereta število procesov. Za prvi dve preverbi je skupni vhod [okviri.txt](okviri.txt). Pregled mase iz prvega ukaza velja tudi za drugega. Tretji dela z modeloma iz [face](face.py). Zadnji ukaz uporabi [dvojica.json](dvojica.json) z vrstami vej, kontrolnimi števili in celimi utežmi. Obseg vej izpelje sam. Izpisi v rezultati so namenjeni primerjavi.

## Vhodi

* Vse leme v [PREHOD](PREHOD.md), posebej [#262](https://github.com/Freeky7819/vmes-lab/pull/262) in [#264](../../X-20261219-kape-pogledi/DOKAZ.md), vključno s tam navedenimi klasifikacijami. Potrebujemo dopolnitev od 104, omejitve za oddaljeno 103 in [DVE](DVE.md), po kateri ima taka 103-kapa kvečjemu eno smer s slojem vsaj 43. Pri 103 z eno zunanjo točko uporabimo tudi [BLIZU](BLIZU.md). Račun ne potrebuje izida 269 iz PREHOD.
* [MEJA](MEJA.md) za klasifikacije v F₃⁴ in F₃⁵, pregled vseh relativnih leg dveh 45-kap, običajne pogoje na mrežah ter dodatne koordinate za izbrise. [ZNAK103](ZNAK103.md) za postopek s prostimi vsotami. [ZID](ZID.md) za afine kombinacije in [RAZMIK](RAZMIK.md) za dve oslabljeni 112-kapi. Pri tem prevzamemo računske leme vsako z njenimi navedenimi vhodi.

## Dve lokalni lemi v F₃⁶

Naj ima kapa velikosti n v neki smeri urejen profil (r,s,u). Če so prva dva sloja podmnožici 45-kap P in Q, sta skupaj dobila e=90−r−s izbrisov. Za negativ tretjega potrebujemo vsaj u=n−90+e prostih vsot. Pri zrcalnem paru Q=v−P je za e≤6 vseh 22 prostih vsot v+S, kjer je S množica manjkajočih razlik P. Nova prosta vsota bi terjala najmanj devet izbrisov. V tem primeru je vsa kapa v 112-kapi s sloji P, v−P, −v+S, kakor v ZNAK103.

**Lema A.** Pri n=100,101,102 in r+s≥88 je kapa vsebovana v 112-kapi. Res je s≥43, torej imata oba sloja starša velikosti 45. Pri e≤2 [par100](par100.py) za vsak nezrcalni par potrdi največ 9+e prostih vsot. Potrebovali bi vsaj 10+e.

Po [preverbi](rezultati/par100.txt) med 1.905.024 pari odpade 1.904.968 že zato, ker ima manj kot deset vsot kvečjemu dve predstavitvi. Izločimo 22 zrcalnih, nato deset s podobnima testoma pri enem in dveh izbrisih. Pri 24 preostalih parih zapišemo za vsako vsoto njene predstavitve kot disjunktne robove med krajišči dveh disjunktno označenih kopij. Naj bo h število že prostih vsot in cᵢ število enojnih predstavitev skozi i. Pri enem izbrisu dobimo h+cᵢ. Za izbrisa i,j dobimo

    h + cᵢ + cⱼ + dᵢⱼ.

Od dᵢⱼ odštejemo ena, če je ij enojna predstavitev, in prištejemo po ena za vsako vsoto z dvema predstavitvama, pri kateri i in j zadeneta različna robova. Vsote s tremi ali več robovi ostanejo pokrite. Kadar dve največji vrednosti c in največji nenegativni popravek ne izključijo cilja, preverimo vse pare krajišč. Štetje s 243 bajti uporablja najvišji bit za preizkus praga. Predstavitev je največ 45 na vsoto, zato med bajti ni prenosa.

**Lema B.** Pri n=102 in s≥43 ali pri profilu (45,42,15) je kapa vsebovana v 112-kapi. V obeh primerih z dvema staršema 45 imamo e≤6 in potrebujemo 12+e prostih vsot. [Par102](par102.py) s postopkom iz ZNAK103 zniža cilj 13 na 12. Pri vsoti s k robovi že potrebujemo k izbrisov na njenih krajiščih. V vseh stolpcih odštejemo vse incidence s temi krajišči in dopustimo še 6−k izbrisov. Če s tem sploh ni 12+k dosegljivih vsot, prve ne moremo uporabiti. Ko ostane manj kot 16 možnih vsot, zadošča pregled pri k≤3. Preostalo razvejanje rezervira po eno krajišče na robu in v prid morebitni rešitvi odstrani incidence z obema. Funkcija greedy obenem omeji prispevek seznamov z med seboj disjunktnimi izbranimi robovi. Natančnejši argument je v ZNAK103 pod »Dva starša velikosti 45«. [Masni pregled in izpis](rezultati/par102.txt) zajameta 3.936 okvirjev, 22 zrcalnih parov, 1.904.722 zgodnjih izločitev in 280 razvejanj.

Pri 42 ostane še izjemni tip Δ. [Delta102](delta102.py) izbere njegov rez (20,16,6). V prvi vrstici je s tem izbrana ena od 121 normal modela P. Nivoje prve vrstice lahko preuredimo z afino spremembo prečne koordinate. S strigom postavimo 20 v drugi vrstici na nivo nič. Upoštevamo oba reda 16 in 6. Za nivo −i tretje vrstice uporabimo na vseh treh parih nivojev j in i−j prvih dveh vrstic mejo 45 in nujne profile petrazsežne kape iz fits5. Vzamemo najmanjšo od treh zgornjih mej. Obenem pri j=i štejemo, koliko točk od 81 manjka v vsoti ustreznega reza P in 20-kape. Njen premik na število ne vpliva, zato zadoščajo vse linearne slike standardne 20-kape kot v [face](face.py). Uporabimo manjšo od obeh omejitev. Po [555.984 pregledanih legah](rezultati/delta102.txt) in predhodnih izločitvah je zgornja meja 13, potrebovali bi 15.

## Prenos v F₃⁷

Za N=269 velja enak argument s ∑V in ∑H ter prvo kritično smerjo kot v PREHOD. Med 408 profili je 84 kritičnih. Vseh 45 s srednjim slojem b≥104 izključi ocena lukenj. Pri b=103 mora biti drugi oddaljen, po izmenjavi prvih dveh slojev v primeru enakosti. Preverbo izvede prehod.init. Ostane 39 možnosti za t=(a,b,c). Vrste hill, one, odd in any ter prečni pogoj od 104 naprej imajo pomen iz PREHOD. [Dvojica](dvojica.py) spremeni naslednje veje.

* Pri (108,101,60), (108,100,61), (107,100,62), (106,102,61), (106,100,63) je prvi sloj v 112-kapi. Če bi bil v taki kapi še drugi, bi bilo skupaj 224−a−b≤18 izbrisov in kvečjemu 45 lukenj, po RAZMIK. Potrebujemo jih vsaj 60. Po lemi A ima torej vsaka vrstica drugega sloja r+s≤87. To je pogoj p2.
* Pri (103,102,64) s prvim slojem odd ločimo dva primera. Če je drugi v 112-kapi, ga za račun zamenjamo s prvim in zahtevamo hill. Pri 102 izbrisov še ni dovolj za zamenjavo malega nivoja 22 z velikim ali za znižanje nivoja 36 na 22. Zato isti enačbi za hill še veljata. Sicer po lemi B velja s≤41 ali s=42 in r≤44. To je pogoj p5. Urejeni prečni profili ostanejo v obeh primerih predmet istega seznama izključitev.
* Pri (103,102,64) s prvim slojem one dovolimo v prvi vrstici unijo 33 profilov vseh 18 predstavnikov iz BLIZU, izračunano z naboj.ones iz razredi.txt.

V 44 vejah uporabimo osnovne enačbe iz PREHOD. Oznaka del doda koordinate iz zadnjega dela MEJA za težišča, energiji, posebne smeri ter pare in trojice izbrisov. Oznaka aff doda 20 nenegativno uteženih izrazov iz ZID. Če ji sledi oznaka odd, za vsak oddaljeni sloj x dodamo nenegativno utež za

    1 − 364 [max(x) ≥ 43].

Po DVE je vsota tega izraza po 364 smereh nenegativna. Vsako dovoljeno matriko je treba oceniti strogo negativno. To je nemogoče za dejansko kapo, ker se na njenih 364 matrikah vsi uporabljeni izrazi seštejejo v nič ali v nenegativno vrednost.

[Izpis](rezultati/dvojica.txt) daje 34.863.092 matrik in največjo levo stran −617.685. Vsaka večja kapa bi vsebovala tudi 269 točk. Tako ob navedenih vhodih sledi a(7)≤268.

Prvi izvoz je odvečno označil omejitev odd v veji brez takega sloja. Overitelj je to zavrnil. Popravil sem oznako v certifikatu in celotni pregled ponovil. Numerična pot z vsemi pari velikih rezov bi terjala več izključitev, med njimi splošen par Δ in Δ. Tega v tej fazi nisem dokazal in ga tukaj ne uporabljam.
