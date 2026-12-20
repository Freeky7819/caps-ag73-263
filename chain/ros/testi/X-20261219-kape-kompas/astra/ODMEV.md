# Kaj pri Carbonovem predlogu zazna četrti moment

Damjan je poslal Carbonov poskus z dvema paroma opazovalcev. Iz njega prevzemam tri količine za vsak sloj, zamisel o razlikovanju kap po sekantah ter vprašanji o 83 točkah in o pasu od 15 do 34 sekant. Preverjal sem matematične posledice priloženega povzetka. Izvirnega iskanja v C++ in celotnega LP nisem ponovil. Spodnje priče, primerjave in utež za ponovni odčitek sem izračunal v tej mapi. Zgodovinskega prvenstva konstrukcij ne uveljavljam.

    python -I -S -B -X utf8 odmev.py

[Overitelj](odmev.py) potrebuje [certifikat](odmev.json) in osem datotek s točkami. Uporablja le standardno knjižnico in cele številke. [Izpis](rezultati/odmev.txt). Vsaka vrstica podatkov vsebuje šest trojiških števk. Prva določa sloj.

## Dve popolni oddaljeni kapi

| Kapa | Velikosti slojev | Največ sekant | Središča s 15 do 34 sekantami | Presek s katerokoli 112-kapo |
|---|---|---:|---|---:|
| [90 točk](mrzla90.txt) | 0, 45, 45 | 10 | nobeno | ≤66 |
| [94 točk](vmesna94.txt) | 4, 45, 45 | 23 | 23, 23, 21, 16, 16, 16, 16 | ≤79 |

Pri 90 postavimo isti model P iz [stars.py](stars.py) na nivoja 1 in 2. To je produkt dveh kap. Sredine parov znotraj vsakega sloja imajo po pet sekant. Pri sredinah v praznem sloju je vsota dveh točk P predstavljena na en način pri diagonalnem paru in na deset načinov drugje, ker ima vsaka zunanja točka pet neurejenih sekant. Pri 94 sem drugi model zamenjal z linearno sliko in uporabil vsa štiri prosta mesta v tretjem sloju. Med iskanjem sem vzorčil 25.000 sestavov linearnih preslikav. Overitev se opira samo na točke.

Kapi sta popolni v smislu, da nobene ni mogoče razširiti z dodatno točko. Vsaka zunanja točka namreč leži na vsaj eni sekanti. Po [enoličnosti 112-kape in njenem opisu s 56 pari](FAZA.md) ima vsaka 112-kapa M središče p. Od njenih 56 parov vsak prispeva največ eno točko preseka, razen če prispeva cel par. Zato

    |K ∩ M| ≤ 56 + r_K(p) ≤ 56 + max r_K.

Obe priči sta torej oddaljeni v smislu praga 84. Ta sklep ne potrebuje klasifikacije 41-kap. Dokaz za kape s 103 točkami se ne prenese avtomatično na manjše velikosti, zato tu uporabljam neposredno štetje.

Zgornja meja 83 za oddaljene kape z največ 13 sekantami skozi katerokoli točko tako ne velja. Tudi praznina v srednjem pasu pri velikih popolnih kapah odpade. To ne nasprotuje poročilu o tem, kaj je našel določen iskalnik, in ne daje protiprimera P103. Razmerje |K|=r_lim+57 prav tako ni zakon za vse vzorce v priponki, saj je na primer 98 več kot 40+57.

## Tri meritve v eni smeri

Pri slojih X,Y,Z velikosti a,b,n je R(p) število neurejenih različnih parov iz Z s sredino p, H(p) število predstavitev −p=x+y iz X in Y. Za vsako od 121 normal u v petih razsežnostih so x,y,z trojice velikosti nivojev. Pišimo v(z)=∑zᵢ²−∑ᵢ<ⱼ zᵢzⱼ. C₀ je število urejenih četveric, pri katerih imata par iz Z in par iz X,Y enako projicirano vsoto. V paru Z dovolimo ponovitev.

    243(n+4∑R²) = n⁴ + 2∑ᵤ v(z)²
    243∑H²      = a²b² + 2∑ᵤ v(x)v(y)
    162∑RH      = ∑ᵤ C₀ − 40n²ab

Prvi dve enakosti sledita iz Parsevala za konvolucijo. Pri prvi se diagonalni člen pojavi natanko na Z, kjer ni pravih sekant. Pri tretji se vsaki neenaki vsoti po projekciji ujemata 40-krat, enaki pa 121-krat. Dejanska enakost pri diagonalnem paru bi zahtevala prečno sekanto v točki Z, kar odpade. Ostane 81·2∑RH. Overitelj na vsaki kapi preveri vse tri enakosti iz vseh treh izbir Z. Za n=45 velja R=5 zunaj Z, zato je ∑C₀=(40·45²+162·5)ab=81810ab.

**Dve pravi kapi z istimi meritvami.** Primerjajmo [prvo 90-kapo](mrzla90.txt) z [drugo 90-kapo](druga90.txt), v kateri drugi P zamenjamo z −P. Druga je del 112-kape, kar overitelj preveri z dopolnitvijo. V izbrani smeri se ujemajo celo vrednosti v(z) za vsako vrstico za vsako od 121 normal ter vsi trije momenti v vseh treh slojih. Skupna ∑r² je pri obeh 29.745. Maksimum je pri prvi 10 in pri drugi 45. Razlog je izguba predznaka pri v. Sklep velja za navedene meritve v izbrani smeri. Polne označene matrike ali skupno rešljivost vseh smeri lahko ločijo več.

## Koliko lahko skrijejo iste tri številke pri 103

Za naslednje podkape iste 112-kape obdržim točen R za najmanjši sloj in nespremenjene podatke v drugih dveh slojih. Dovolim **navidezni** H na luknjah najmanjšega sloja, celoštevilski in nenegativen, z istimi ∑H, ∑H² in ∑RH. Ohranijo se tudi vsi notranji momenti. Merim najmanjši možni maksimum R+H v tej sprostitvi.

| Velikosti | Dejanski maksimum | Najmanjši maksimum pri teh podatkih | Z utežjo W |
|---|---:|---:|---:|
| [45,45,13](energija103.txt) | 47 | 11 | 47 |
| [44,40,19](energija103_44_40.txt) | 47 | 17 | 47 |
| [43,40,20](energija103_43_40.txt) | 47 | 25 | 47 |
| [42,41,20](energija103_42_41.txt) | 47 | 25 | 47 |
| [42,40,21](energija103_42_40.txt) | 47 | 34 | 47 |

Za vsak primer je na luknjah R enkrat enak k>1 in sicer enak 0 ali 1. Za poskusno mejo b obravnavam vse vrednosti t od 0 do b−k za H na tej posebni točki. Na razredu R=1 mora biti vsota H enaka ∑RH−kt. Na razredu R=0 dobimo vsoto z odštevanjem. Za n mest s predpisano vsoto s=qn+d je najmanjša vsota kvadratov (n−d)q²+d(q+1)², saj zmanjšanje razlike med dvema vrednostma, ki se razlikujeta vsaj za dva, zmanjša vsoto kvadratov. Tako overitelj izključi vse manjše b. Za dosego spodnje meje preveri še pričo po razredih R iz certifikata. Pri iskanju prič sem uporabil tudi SciPy/HiGHS.

Te vrstice veljajo za konkretne meritve na danih kapah. Že pri istih treh velikostih lahko drugačna razporeditev točk spremeni desne strani. Navideznega H ne predstavljam kot realizirano konvolucijo ali rešitev vseh pogojev Carbonovega LP.

## Kaj bi meril poleg tega

Vzemimo W(p)=R(p)(R(p)−1). To je število urejenih izbir dveh različnih notranjih sekant skozi p. Pri projekciji u seštejmo te uteži na posameznem nivoju v wᵤ. Potem velja

    81∑ₚ W(p)H(p) = ∑ᵤ ∑ᵢ,ⱼ wᵤ(−i−j)xᵢyⱼ − 40ab∑ₚ W(p).

Dokaz je isto štetje 121 proti 40 kot zgoraj. Kadar je R≥2 samo pri eni točki, leva stran po deljenju z 81∑W določi prečno število pri tej točki. Pri vseh petih zgledih tako dobim natančno 47. Funkcija recover izračuna desno stran iz Z in projekcij X,Y brez neposrednega branja H. Za več takih točk se dobi uteženo povprečje.

Cena dodatne informacije je bistvena. Potrebujemo projekcije W iz dejanske geometrije Z ali dokazano omejitev zanje. Samo iz treh velikosti nivojev z v eni smeri jih nismo izpeljali. Prav tu je smiselno preizkusiti klasificirane majhne sloje ali omejitve za skupne pare sekant.

## Cenejši preizkus iz samih matrik

**Označene smeri.** Če gre skozi p vsaj k notranjih sekant, se pri vsaki normali u in j=u·p mora iziti

    floor(zⱼ/2) + min(zⱼ₊₁,zⱼ₊₂) ≥ k.                      (1)

Vsak par zasede dve mesti na nivoju j ali eno v vsakem od drugih dveh nivojev. Različni pari skozi p so disjunktni. Nivoju, ki izpolni (1), recimo dopusten. Pri znanih normalah preverimo 243 možnih p.

Naj bo S tisti 22-točkovni sloj, s katerim overitelj dopolni drugo 90-kapo. S je sestavljen iz 11 nasprotnih parov okoli 0. Če Z nastane z d izbrisi, vzemimo k=11−d. Overitelj pri vsakem izboru izbrisov preseka dopustne nivoje vseh 121 normal.

| Velikost Z | Vseh izbir | En sam kandidat | Dva | Šest |
|---:|---:|---:|---:|---:|
| 22 | 1 | 1 | 0 | 0 |
| 21 | 22 | 22 | 0 | 0 |
| 20 | 231 | 231 | 0 | 0 |
| 19 | 1.540 | 1.540 | 0 | 0 |
| 18 | 7.315 | 7.315 | 0 | 0 |
| 17 | 26.334 | 20.790 | 5.412 | 132 |

Pri 19 je že 50 ali 55 normal z enim samim dopustnim nivojem. Pri 18 jih je lahko samo osem, vendar še vedno dobimo enoličen rezultat ob uporabi vseh normal. Pri 17 odpove enoličnost **tega filtra**. Popolne označene projekcije bi sicer z inverzijo določile celoten Z. Izrek velja tudi po afini spremembi koordinat, saj ta permutira normale in preimenuje nivoje.

**Brez oznak smeri.** To je korak za model, ki hrani le pogostosti matrik. Za eno matriko postavimo

    Bⱼ = binom(zⱼ,2) + zⱼ₊₁ zⱼ₊₂
    Gⱼ = ∑ᵢ xᵢ y₋ᵢ₋ⱼ .

Za dejanski j=u·p po vseh u seštejemo notranje in prečne pare. Tako kot prej da vsaka prava sredina 121 ujemanj, ostale 40. Zato je ∑Bⱼ=40 binom(n,2)+81R(p) in ∑Gⱼ=40ab+81H(p). Za poljuben t≥0 in vsako točko z R(p)≥k sledi

    81 H(p) ≥ t(40 binom(n,2)+81k) − 40ab + ∑ᵤ min_{j dopusten} (Gⱼ − t Bⱼ).       (2)

Če že ena matrika nima dopustnega j, take točke ni. Minimum je vnaprej izračunljiv koeficient za število ponovitev matrike. Afinni strig nivojev premakne x,y,z za α,β,γ z α+β+γ=0, zato se B in G preimenujeta skupaj in minimum ostane isti. Pri treh povsem neodvisnih premikih to za G in mešani člen C₀ na splošno odpove.

Pri izbiri t=21, k=n−11 dobimo na zgornjih petih vzorcih po vrsti trivialno mejo, 34, 38, 38 in 37 za H. Pri (44,40,19) je desna stran 2695. Ista množica matrik torej pri R≥8 zahteva **H≥34** tudi po pozabi imen normal. Pri zgolj treh momentih je za isti vzorec možen navidezni skupni maksimum 17. Ob uporabi [vrzeli za prečne pare](STIK.md) bi 34 za pravo kapo pomenilo vsaj 35. Za uporabo v LP v veji z R≥k in H≤25 mora biti desna stran (2) največ 2025. Ostaja potreba po dokazu obstoja takega p z R≥k. Brez tega pogoj ni veljaven za celotno iskanje.

## Kaj velja za celo družino matrik pri 19

Izhodiščne matrike naj nastanejo iz S,P,−P z izbrisom treh točk iz S ter e in 6−e točk iz drugih dveh slojev, 0≤e≤3. Označimo s k število ohranjenih nasprotnih parov v S, torej 8 ali 9. Poglejmo **katerokoli** kapo z isto večkratno množico 121 matrik do afinih strigov in predznaka normale. Za vsako točko v hiperravnini Z z R≥k veljajo naslednje spodnje meje za H, brez uporabe izreka iz STIK.md.

| k | 45,39 | 44,40 | 43,41 | 42,42 |
|---:|---:|---:|---:|---:|
| 8 | 30 | 29 | 28 | 28 |
| 9 | 39 | 38 | 37 | 36 |

**Dokaz.** Središče izhodišča postavimo v 0. Za vseh 1.540 izbir treh izbrisov overitelj preveri, da je B₀ največji med dopustnimi Bⱼ celo pri šibkejšem pragu 8. Vsota teh maksimumov ustreza k parom. Zato v drugi kapi pri R≥k vsaka smer posebej dosega maksimum B. S tem je j določen povsod, kjer ni izenačenja. Pri 1.320 izbirah s k=8 je 7 izenačenj na normalah, kjer ima S profil (4,9,9), in 43 na normalah s profilom (10,6,6). Pri 220 izbirah s k=9 sta števili 0 in 30.

Pred izbrisi ima P v prvem primeru profil (9,18,18) do permutacije in v drugem (15,15,15). Nasprotni sloj −P ima prezrcaljen profil. Zato je G₀−Gⱼ za j≠0 enak 81 oziroma 0. Če iz vektorjev x,y odštejemo vektorja izbrisov, se pri razvoju produkta odštejeta dva mešana člena in prišteje člen iz samih izbrisov. Za prvi profil bi posamezen izbris lahko razliko povečal, če bi zadel nivo z 9 točkami. To možnost je treba upoštevati pri oceni izgube.

Naj bo T množica normal z izenačenjem. Izračun v decode preveri še dve incidenci za vsak T. Vsaka točka P je na nivoju velikosti 9 pri največ c normalah iz T, kjer je c=3 pri k=8 in c=0 pri k=9. Za −P to sledi z zrcaljenjem. Vsak neničeln vektor je pravokoten na največ h normal iz T, kjer je h=25 oziroma 30.

Naj d šteje izbrisane pare x,−x, pri katerih sta odstranjena oba člana. Po izbrisih je v izhodišču H(0)=39+d. Pri vseh normalah skupaj lahko šest posameznih izbrisov poveča razliko za največ 6·9c. Izbrisani par lahko v zadnjem produktnem členu razliko poveča za največ ena in le tam, kjer se njegova vsota projicira v nič. Zato največ h-krat pri neničelni vsoti in največ |T|-krat pri ničelni. Če je m število izenačenj na profilu (4,9,9), dobimo

    81 H(p) ≥ 81(39+d) − 81m − 54c − h(e(6−e)−d) − |T|d
            ≥ 81·39 − 81m − 54c − he(6−e).

Zadnji korak uporablja |T|≤50. Zaokrožitev navzgor da tabelo. Tako se vse štiri delitve pri ohranjenem številu parov ločijo od pogoja H≤25. To je pogojna izločitev za družino podatkov. Ne pomeni, da mora poljubna oddaljena 103-kapa imeti prav te matrike ali ohraniti k parov.

## Projektivna pot

Pri drugi predlagani poti je treba razlikovati med posamezno in sočasno razširljivostjo. Za središče zunaj 103-kape je število zasedenih smeri res 103−r. Pri središču v kapi odštejemo še to točko. Pri r=28 bi morali k D hkrati priključiti 21 izmed 47 enojnih smeri, če želimo na ta način dobiti 49-kapo. Posamezna dopustnost ne odpravi ovir med izbranimi smermi, opisanih v [POVEZAVE](POVEZAVE.md).
