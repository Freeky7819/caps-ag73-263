# Za 267 zadošča P103

**Izrek.** Vsaka 268-kapa v F₃⁷ ima šestdimenzionalni afini rez z vsaj 103 točkami, ki ima s prav vsako 112-kapo v istem prostoru največ 83 skupnih točk. Tak rez imenujemo oddaljen. Ob [dopolnitvi od 105](DOPOLNITEV.md) je velikost tega reza 103 ali 104.

Od tod sledi **a(7) ≤ 267 ob P103**, kjer P103 pomeni, da ima vsaka 103-kapa v F₃⁶ s kako 112-kapo vsaj 84 skupnih točk. Iz oddaljenega reza namreč izberemo 103 njegove točke in te so še vedno oddaljene. P103 je odprt. Za samo implikacijo pri 267 ne potrebujemo dopolnitve od 105. V tem delu ne uporabimo nobenega tujega sedemdimenzionalnega sklepa o 268.

[Stara redukcija](PRISILA.md) je pri 268 dopuščala še možnost vsaj 28 smeri z oddaljenimi 102-rezi brez večjega oddaljenega reza. Ta možnost je zdaj odpravljena. V 268-kapi je tako najmanj 103 oddaljenih 102-podkap, saj jih toliko dobimo že z enim izbrisom iz oddaljene 103-podkape. Štejemo podmnožice.

**Nadaljevanje.** Po [SEKANTE](SEKANTE.md) za P103 zadošča pri vsaki 103-kapi najti središče s 35 sekantami. Brez takega središča ima 103-kapa še vedno 41-rez ali večjega.

## Dokaz po največjem profilu

Predpostavimo za protislovje, da so vsi rezi velikosti vsaj 103 **bližnji**, torej se z neko 112-kapo sekajo v vsaj 84 točkah. Uporabimo a(5) = 45, a(6) = 112 in enoličnost 112-kape iz [virov](POROCILO.md). Nadaljnje geometrijske leme so iz prejšnjih faz te mape.

1. Po [PRAG102](PRAG102.md) je največji rez velik vsaj 103. Ta del ne zahteva predpostavke o bližini.
2. Po [PRESEK](PRESEK.md) je bližnji rez velikosti vsaj 104 vsebovan v 112-kapi. Pri 103 je v njej ali ima eno zunanjo točko in deset izbrisov. Za zadnjo možnost je po [BLIZU](BLIZU.md) na voljo 18 afinih razredov.
3. Naj bo (a,b,c) padajoče urejen profil. Če je b ≥ 103, obdržimo v prvih dveh slojih vsaj a−[a=103] in b−[b=103] točk dveh 112-kap. Presežek po potrebi odrežemo. Število izbrisov iz polnih kap je d = 224−a−b+[a=103]+[b=103] ≤ 20. Po [RAZMIK](RAZMIK.md) ostane v komplementu vsote največ 27 mest pri d ≤ 16, nato po vrsti 40, 45, 50 in 56. Vseh 55 profilov zahteva več mest, saj mora biti negativ tretjega sloja v komplementu. To izračuna verify.
4. Izberimo leksikografsko največji profil t = (a,b,c) cele kape. Zdaj je 103 ≤ a ≤ 112 in b ≤ 102. Ostane 225 izbir. Pri 20 profilih z a = 103 ločimo še obe vrsti iz 2. koraka. Noben prečni profil ne sme biti večji od t ali imeti dveh komponent vsaj 103. Tako dobimo 245 vej. Izključitev v posamezni veji velja za **največji** profil ob predpostavki iz prvega odstavka dokaza.

## Kaj preverja cena

Uporabimo mreže (x,y,z) za tri sloje profila t kot v [MEJA](MEJA.md). Vsaka od 364 smeri v slojih daje tri prečne profile. Za vsako od devetih prečnih premic pogledamo tudi posamezno trojico celic. Urejena trojica (r,s,u) z vsoto od 104 mora ustrezati u ≤ 22 ali (r ≤ 40 in s ≤ 36), ker nastane iz (45,45,22) ali (40,36,36) z izbrisi. Pri vsoti 103 zadostujeta u ≤ 23 ali (r ≤ 41 in s ≤ 37) po dodajanju ene točke. Pod 103 omejitve bližine ni.

[Certifikat](nujni103.json) ima za vsako vejo profil, vrsto prvega sloja, način, število preverjanj, največjo levo stran in vektor celih uteži. V eni veji je dodana funkcija na 33 profilih. [Overitelj](nujni103.py) preizkusi pokritje teh vej, nato v [meja.py](meja.py) obnovi mreže in na vsaki zahteva strogo negativnost. Za enačbo je utež prosta, za spodnjo ali zgornjo razliko nenegativna. Na dejanskih 364 mrežah bi bil seštevek nenegativen.

* V 145 vejah extra uporabimo v in h za vsak sloj, število posebnih smeri in vsoto izbrisov na njihovem osrednjem nivoju za prvi sloj, mešani člen za odsotnost prečnih trojic, težiščne višine, energiji drugih dveh slojev v posebnih smereh in omejitve za njune vsote. Nadrobne enačbe in vrstni red so v [MEJA](MEJA.md) in funkciji coefficients. Za vrsto one veljata pravili iz [PRISILA](PRISILA.md), 56 posebnih smeri z minimumom do 23 in vsota 22 minus minimum po njih enaka 90.
* V 93 vejah del uporabimo poleg tega meje za število parov in trojic izbrisanih točk na skupnem nivoju. Pri nejasni permutaciji polnega profila sta v tem načinu dovolj skrajni možnosti iz MEJA.
* Sedem vej lift posebej poveže obe meritvi spodaj.

Pri vrsti one omejimo x na unijo 33 profilov, ki jih [naboj.ones](naboj.py) izračuna iz [18 predstavnikov](razredi.txt). Pri t = (103,102,63) odštejemo še f(x). Za vseh 18 histogramov H preverimo ∑ H(p)f(p) ≤ 0. Zato je skupni odšteti člen nepozitiven pri vsakem dejanskem predstavniku. Prav ta pogoj je v iskanju ločil vejo, ki je z unijo dovoljenih trojic ostala odprta.

## Skupna oznaka v sedmih vejah

Te veje so (106,102,60), (106,99,63), (107,95,66), (107,94,67), (108,96,64), (108,94,66) in (108,93,67). Pri navadni smeri je lahko več možnosti za koordinato središča polne kape. Na primer pri (36,36,36) je mogoče štiri izbrise pripisati kateremukoli nivoju. Ista izbira določi tako lego izbrisov kot nivo, na katerega morajo priti negativi vsot drugih dveh slojev, da zadenejo projekcijo središča.

Za x vzamemo **vsako** permutacijo p enega od polnih profilov z xᵢ ≤ pᵢ. Naj bo dᵢ = pᵢ−xᵢ in j indeks 22 oziroma 40. Vzamemo skupno izbiro za

    Dₖ = ∑ᵢ binom(dᵢ,k),    w = ∑ᵢ yᵢ z₋ⱼ₋ᵢ.

Za k = 2,3 se Dₖ po smereh sešteje v 121 binom(112−a,2) oziroma 40 binom(112−a,3). Različni izbrisan par določa premico, tri izbrisane točke pa ravnino, saj so v kapi. Normal, ki so pravokotne na vse njune razlike, je prav toliko.

V koordinatah s središčem polne kape v izhodišču naj bo R vsota w po vseh smereh, T po posebnih. Naj bo t₀ število parov iz B×C z vsoto nič in u₀ število parov, katerih negativ vsote zadene polno kapo. Slednji lahko zadenejo le izbrise. Po formuli za posebne smeri iz MEJA velja

    R = 121bc + 243t₀,        0 ≤ t₀ ≤ c
    T = 20bc + 36t₀ − 9u₀,   0 ≤ u₀ ≤ (112−a)c
    27T − 4R = 56bc − 243u₀.

Pri zadnji enačbi je lokalni prispevek 23w na posebni in −4w na navadni smeri. Prvih devet uteži je kot pri extra. Sledita uteži za D₂ in D₃, nato preostanek extra ter na koncu štiri nenegativne uteži za spodnjo in zgornjo mejo R in 27T−4R. Funkcija lifted izračuna največjo levo stran po vseh izbirah p. Vse izbire so s tem preverjene, tudi če ne vemo, katera od njih je prava. Pri a ≥ 109 že osnovni izračun loči oznako središča, ker največja komponenta navadnega profila ostane vsaj 37.

## Sklep in obseg overitve

V [izpisu](rezultati/nujni103.txt) je 143.491.142 mrež, ob vseh izbirah p skupaj 144.853.852 preverjanj in največja leva stran −163.569. S tem odpade vsak največji profil. V istem zagonu se ponovi še celoten dokaz PRAG102. Nobena veja ne predpostavlja P103.

    python -I -S -B -X utf8 nujni103.py 8

To je samostojna ponovitev novih korakov ob navedenih starejših lemah. Prejšnje računske dele, vključno s pari, preseki, predstavniki in dopolnitvijo 105, zajame širši ukaz iz [REZULTATI](REZULTATI.md) z možnostjo --razsiritev. Za sklep o velikosti 103 ali 104 uporabimo še tam navedene klasifikacijske vhode za dopolnitev 105.

Po [POVEZAVE](POVEZAVE.md) mora biti v takem rezu skozi vsako od 729 točk največ 43 sekant. Enakovreden cilj za dokaz P103 je izločiti popolne 104-kape in vse popolne 103-kape razen 18 znanih razredov. Morebitno oddaljeno 103-kapo namreč lahko dopolnjujemo do popolne. Vsaka razširitev ostane oddaljena, ker bi sicer po PRESEK že prvotna kapa imela vsaj 102 skupni točki s kako 112-kapo. Pri 105 se vse kape dopolnijo do 112. To je konkretna preostala vrzel v tej poti do rekorda.
