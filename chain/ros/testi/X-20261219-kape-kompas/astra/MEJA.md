# Izključevanje velikosti 274, 273 in 272

**Dopolnilo druge faze.** Spodaj je prvotna redukcija na H3. V [LICE](LICE.md) sem nato vse tri implikacije dokazal. Pogojni izračun v tem poglavju s tem daje a(7) ≤ 271. Naslednji korak je v [ZID](ZID.md).

Oznake virov so v POROCILO.md. Vsak večji zgled bi vseboval podkapo izključene velikosti. V nadaljevanju je NC n-kapa v šestih razsežnostih, ki ni vsebovana v nobeni 112-kapi. Če govorimo o dopolnitvi, gre za vsebovanost v kapi največje velikosti v istem prostoru.

## Logika treh preverjanj

| Cilj | Geometrija | Dopolnitev v šestih razsežnostih | Zunanji certifikat |
|---|---|---|---|
| a(7) ≤ 273 | overi, stars, face | sest.json za 107 | klasika.json |
| a(7) ≤ 272 | še devet | d106.json za 106 po [I] | ponovitev.json |
| omejitve za 272-kapo in pogojno a(7) ≤ 271 | kot pri 272 | kot pri 272 | meja.json, zadnjih šest profilov pod H3 |

Vhodni izreki so maksimalne velikosti 20, 45, 112 v dimenzijah 4, 5, 6 in enoličnost teh maksimalnih kap do afine ekvivalence [F, S, P, L]. Uporabimo še naslednje dele starejše klasifikacije.

* [F, lema 3.1(a)] pri 41 v petih razsežnostih izključuje (20,19,2), (20,18,3), (19,19,3), (19,18,4).
* [S, izrek 2.1 in tabela 1, F] v petih razsežnostih je vsaka kapa z vsaj 42 točkami vsebovana v 45-kapi ali je izjemna 42-kapa Δ686. Izjemo v face.py preverimo kot kapo velikosti 42 z 20-rezom. V 45-kapi takega reza ni, zato je po klasifikaciji prava izjema.
* Samo za 106 še [F, lema 2.1(a)] o smeri (9,9,1) za 19-kapo v štirih razsežnostih ter [F, izrek 6.3 in tabela 2] v posebnem primeru 41-kape, opisanem spodaj.

Teh objavljenih klasifikacij ne dokazujem znova. Novejše sedemdimenzionalne meje niso vhod. Končni pregled teče v Pythonu s celimi števili. Uteži, pridobljene z numerično optimizacijo, obravnavam kot predloge.

## Geometrija pred linearnim računom

### A. Dve podmnožici 45-kap

Delamo v F₃⁵. Pri e ≤ 6 skupnih izbrisih iz dveh 45-kap je zunaj vsote največ 13+e točk, razen če je druga premik negativa prve. V tem primeru ostane natančno 22 prostih točk in te tvorijo kapo. To je šibkejši cilj od nekaterih rezultatov v [I, R]. Uporabljam naslednji lastni overitveni postopek v stars.py.

Za model P₀ iz [R] neposredno preverimo 45 točk. Od razlik je nič zastopana 45-krat, 220 vrednosti po devetkrat, 22 manjka. Manjkajoča množica S je simetrična kapa in vsebuje bazo. Z menjavo baze jo postavimo na koordinatne osi v smislu {±eᵢ} ⊂ S. V tem modulu ima prva koordinata težo 1. V zrcalnem primeru zato po največ šestih izbrisih še vedno manjkajo natanko iste razlike do premika.

Preštejemo vse linearne stabilizatorje S. Slike baznih vektorjev so med 22 elementi S, sproti ohranimo neodvisnost in pripadnost S na vsem že zgrajenem podprostoru. Dobimo 15.840 matrik, do globalnega predznaka 7.920. Njihove slike P dajo 22 različnih razredov do premika. Ključ za premike je najmanjša bitna maska vseh P−p, p ∈ P. Dve množici imata isti ključ natanko, ko sta premika druga druge.

Prvo množico S fiksiramo. Za drugo zadošča po ena slika na orbito prvega stabilizatorja. Za vsako peterico slik baze iz okviri.txt preverimo obrnljivost, izračunamo najmanjšo projektivno masko slike S pod vseh 7.920 akcijami ter število njenih doseganj. Slednje je stabilizator v projektivni grupi. Za 3.936 različnih minimumov je vsota dolžin orbit 30.023.136 = |GL(5,3)|/15.840. To je število vseh mogočih slik S. Nato za vsako lego zadošča na obeh straneh preizkusiti 22 razredov P, ker dve matriki z isto sliko S razlikuje element stabilizatorja na strani izvora.

V 1.905.024 parih seštejemo indikatorje premikov v bajtih, največja vrednost je 45. Za vsote z največ šestimi predstavitvami uporabimo razvejanje iz PARI.md s spremenjenim ciljem. Spremenljivka free šteje že dosežene luknje zmanjšane za porabljeni proračun. Pri izbiri vsote z d preostalimi robovi ji dodamo 1−d in še število na novo praznih seznamov. Če d presega razpoložljivi proračun, te vsote ni mogoče izbrati. Ko najdemo disjunktne robove za vse razen r preostalih seznamov, je dodatni presežek največ r. Nobena nezrcalna veja ne doseže 14.

### B. Skupni rez velikosti 20

Če bi pri 104 imeli dva reza velikosti vsaj 42 in bi bil drugi Δ, izberemo v njem smer s profilom (20,16,6). Prvi je X brez d točk, kjer je X polna 45-kapa in d ≤ 3, ali pa X = Δ in d = 0. Za vse profile X in vse razporeditve izbrisov po treh nivojih preizkusimo tri zgornje meje za vsak nivo tretje vrstice. Pri tem vsaka prečna trojica tvori profil petdimenzionalne kape. Uporabimo filter fits5 in skupno mejo 45. Če vsota treh zgornjih mej ne doseže 104−42−|X|+d, ta ureditev odpade. Pri 45 ostane samo (15,15,15), pri Δ pet tipov, navedenih v rezultati/lice.txt.

Pri vsaki preostali smeri v X izpustimo koordinato, katere koeficient je neničeln. S tem dobimo skupne štiridimenzionalne koordinate za vse tri nivoje. Po [F] in klasifikaciji 20-kap zadoščajo vse linearne slike neničelnih ničel forme s koeficienti (1,1,1,−1). Koda preveri ta model in generira njegovo orbito s sosednjimi zamenjavami koordinat, spremembo predznaka in prištevanjem druge koordinate prvi. Ti generatorji po Gaussovi eliminaciji generirajo GL(4,3). Premiki le prevedejo luknje. Za isti 20-rez Y zato zadošča sešteti velikosti komplementov treh vsot Xᵢ+Y po izbrisih. Negativi teh komplementov omejujejo tri različne reze tretje vrstice.

Pri Δ odštejemo še po eno mesto na vsako najdeno disjunktno premico v posameznem komplementu. Pri 45 potrebujemo zgornjo mejo za število lukenj minus d. Vsota z m predstavitvami za m = 1,2,3 dodeli vsakemu svojemu krajišču na strani X po 6/m enot. Nova luknja potrebuje vseh šest. Zato vzemimo do tri največje pozitivne presežke nad šest na posameznih točkah, jih seštejmo in delimo s šest z zaokrožitvijo navzdol. To prištejemo prvotnim luknjam. Kjer ni dovolj, opravimo še natančen pregled vseh izbrisov za vsako razdelitev d. V 555.984 primerih za 45, od tega 180 podrobnih, je dobljena meja 16 namesto potrebnih 17. V 808.704 primerih za Δ dobimo največ 18, potrebovali bi 20.

### C. Posledica za NC in prehod na večje velikosti

Pri NC velikosti 104 ima vsak urejen profil (a,b,c) vrednost b ≤ 41. Sicer po B prva dva reza ležita v 45-kapah. Pri e=90−a−b ≤ 6 potrebujemo c=14+e. Po A sta izhodiščni kapi zrcalni, zato lahko vrnemo izbrisane točke in zapolnimo vseh 22 prostih mest. S tem dobimo 112-kapo.

Vsaka točka zunaj 112-kape je na vsaj desetih njenih sekantah. To preveri overi.py na modelu s štetjem neurejenih parov. Sekante skozi dano zunanjo točko imajo v kapi disjunktna krajišča. Po odstranitvi osmih točk zato nobene zunanje točke ni mogoče dodati. Posledično vsaka kapa, ki vsebuje 104 točke te 112-kape, vsa leži v njej. Omejitev b ≤ 41 prenesemo navzgor z zmanjšanjem na 104 ob ohranitvi prvih dveh rezov. Njuna vsota je največ 90. Iz enakega razloga dokaz dopolnitve pri 107 ali 106 velja za vse večje velikosti.

### D. Skupni rez velikosti 19 za daljšo pot

Pri profilih (45,41,20), (45,40,21), (44,41,21) v šestih razsežnostih drugi rez nima 19- ali 20-reza. Račun sledi [I]. Po [F] ima 19-kapa v štirih razsežnostih smer (9,9,1). Obe devetki lahko neodvisno premaknemo skozi nič, tretji nivo se ustrezno premakne. Funkcija nines našteje vse devetke skozi nič v treh razsežnostih z dodajanjem točk v naraščajočem vrstnem redu in prepovedjo tretje točke vsake določene premice. Od 702² parov jih 6.318 pušča kako mesto, vselej natanko dve. Obe lahko vzamemo hkrati. Zato je 19-kapa vsebovana v 20-kapi.

Za P uporabimo le linearne preslikave, za katere s ključem za premike neposredno preverimo, da P preslikajo v premik P. Njihove dualne akcije pokrijejo vseh 121 smeri s štirimi predstavnicami. Za vsako izmed 8.424 leg Y iz B odstranimo eno točko iz Y v vseh treh vsotah hkrati. Za možnost enega izbrisa na strani P prištejemo največje število enkrat zastopanih vsot, povezanih z isto točko P. Dobimo največ 17 za 45 in 19 za 44. To že izključi potrebnih 20 oziroma 21 mest. Celotni Y je zajet z monotonostjo.


## Matrike in cene

### Dva momenta in izbira smeri

Za velikost n v razsežnosti d označimo q=3ᵈ, D=(q−1)/2. Za profil x=(a,b,c) naj bo

    v(x) = a²+b²+c²−ab−bc−ca,       h(x) = (3a−n)(3b−n)(3c−n).
    V = ∑v = n(q−n)/2,             H = ∑h = n(q−n²).

Za dokaz zapišimo f(u)=∑ω^{u·x} po točkah kape in ω primitivni tretji koren enote. Potem |f(u)|²=v in f(u)³+f(−u)³=h. Ortogonalnost karakterjev da pri kvadratih qn, pri kubih prav tako qn, saj so edine urejene trojice z ničelno vsoto tri enake točke. Odštejemo člena za u=0 in združimo pare ±u.

Z v₀,h₀ označimo vrednosti najbolj enakomerne trojice. Vsaj ena smer je kritična, kar tu pomeni

    v>v₀,      (h−h₀)(V−Dv₀) ≤ (v−v₀)(H−Dh₀).

V vseh rabah je V−Dv₀ pozitiven in v=v₀ določi urejen profil. Če v vsaki neenakomerni smeri velja obrnjena stroga neenakost, dobimo s seštevanjem protislovje. Metoda je iz testa 03 ter [I, Ha].

### Vrstice in prečni profili

Fiksiramo profil t=(a,b,c) v razsežnosti d+1. Za vsako smer v prostoru vrstic F₃ᵈ zapišemo po tri števila v vsaki od vrstic x,y,z. Označimo L=(3ᵈ−1)/2. Za vsak r in i v F₃ mora biti (xᵢ,yᵢ₊ᵣ,zᵢ₋ᵣ) profil kape v razsežnosti d. Vsote teh trojic po treh i dajo profil Pᵣ v razsežnosti d+1. Dobimo vse smeri razen t natanko enkrat, saj normalo z neničelno komponento v vrstičnem prostoru normaliziramo na izbrani predznak, koeficient prve koordinate pa je poljuben.

Skupna afina sprememba oznak stolpcev je poljubna permutacija treh oznak in uredi x padajoče. Prištevanje večkratnika številke vrstice oznaki stolpca omogoča še ciklični premik y. Zato pri treh različnih številih v y zadoščata padajoči in naraščajoči red, sicer en red. Za z pregledamo vse permutacije. Vse uporabljene količine so pri teh preimenovanjih invariantne ali se permutirajo skupaj z nivoji.

Funkcija grids preizkusi vse take možnosti. Maske so množice indeksov vrstic z. Presek devetih mask uveljavi vseh devet testov prečnih trojic. Za Pᵣ tabela po prvih dveh vrednostih zadošča, ker je tretja določena z vsoto. Tabela je izpolnjena le za permutacije dovoljenih profilov. Dodatno uporablja odsotnost že izločenih profilov.

Osnovni vektor G ima v vsaki vrstici najprej Lv−V in Lh−H z velikostjo te vrstice. Na koncu dodamo

    3L ∑ᵢⱼ xᵢ yⱼ z₋ᵢ₋ⱼ − (L−1)abc.

Vsaka koordinata se po L smereh sešteje v nič. Pri zadnji ima vsaka trojica točk iz različnih vrstic neničelno vsoto v prostoru vrstic in jo izniči (L−1)/3 normal. Zato stroga negativnost w·G pri vsaki dovoljeni matriki izključi t.

### Vrste vrstic in dodatne enakosti

* V petih razsežnostih upoštevamo omejitve iz uvoda. Pri podmnožici 45-kape velikosti n ≥ 42, vrsta full, so profili dominirani po komponentah z (18,18,9) ali (15,15,15). Prvi tip je razpoznaven po minimumu ≤ 9. Dodatni koordinati sta 121·[min≤9]−55 in 121·max(0,9−min)−11(45−n). Vsaka točka je v enajstih malih rezih. To preveri face.py. Pri delta dodamo za vsak od osmih tipov p količino 121·[profil=p]−število pojavitev po tabeli DELTA v meja.py.
* V šestih razsežnostih pri podmnožici 112-kape, vrsta hill, sta polna profila (45,45,22) in (40,36,36). Pri uporabljenih velikostih n ≥ 104 je prvi tip razpoznaven po minimumu ≤ 22. Koordinati sta 364·[min≤22]−56 in 364·max(0,22−min)−11(112−n). Tudi tu je vsaka točka v enajstih malih rezih, kar preveri overi.py.
* Vrsta nc uporablja omejitev b ≤ 41 iz C za vsak profil. Vrsta any pusti vse profile z največjo komponento največ 45. Pri krajši poti uporabimo dopolnitev od 107 ter razcep hill ali nc pri 105 in 106. Pri daljši uporabimo dopolnitev od 106 in razcep pri 104 ter 105. V prečnih trojicah zadošča unija dopustnih vrst za njihovo vsoto. Manjše kape namenoma obravnavamo ohlapneje.
* Če sta prva reza v 112-kapah in je a+b ≥ 214, je c > 12 nemogoč po PARI.md. To je oznaka pair. Pri a=b lahko hkrati zamenjamo prva dva reza in njuni vrsti.

### Dopolnitev 107 ali 106

Pri NC velikosti 107 ostanejo trije kritični profili. Za vsakega po vrsti sest.json izključi vse možnosti s strogimi neenačbami za G v razsežnosti vrstic 5. Skupaj je 13.534 matrik. To že zadošča za krajšo pot.

Daljša pot uporabi razcep [I, §4] in nove uteži. Datoteka sest.py pregleda sedem kritičnih profilov pri 106. Pri prvih treh uporabimo D. Pri (45,41,20) in (44,41,21) drugi rez ni v 45-kapi po A in ni v Δ, saj bi ostal 19-rez ali 20-rez. Po [F] je bodisi (18,18,5) odsoten bodisi so števila pojavitev profilov (18,18,5), (18,17,6), (18,16,7) po vrsti ena od trojic

    (4,0,4), (2,7,2), (2,4,6), (1,1,8), (1,1,6).

Dodamo ustrezne centrirane indikatorje. Kjer je treba, pri 41-kapi B uporabimo še vrednosti kvadratne forme ∑_{x∈B} u(x−p)² nad F₃, pri čemer je p vsota točk deljena z 41 v polju. Vrednost v smeri s profilom y je 41−yⱼ modulo 3, kjer je j=2(y₁−y₂) modulo 3. Z izločanjem vektorja neničelne norme lahko formo diagonaliziramo. Če so vse norme nič, je forma nič. Preverba vseh diagonal na 121 projektivnih vektorjih da 11 histogramov. Za vsakega uporabimo centrirana indikatorja vrednosti 1 in 2.

Poleg tega za vse λ ∈ F₃³ z ∑λⱼtⱼ=1 opazujemo afino kombinacijo točk, kjer imajo vse točke vrstice j utež λⱼ. Njena vrstica je i=∑jλⱼtⱼ, njena stolpčna oznaka pa k=∑λⱼ(xⱼ₁−xⱼ₂), kjer xⱼₗ označuje vnos matrike. Vsota xᵢₖ po smereh je med 40tᵢ in 40tᵢ+81, ker se projekcija druge točke ujema v 40 smereh in projekcija iste v 121. Dodamo obe nenegativni razliki s spodnjo in zgornjo mejo kot spodaj. Tako d106.json zadošča v 48 vejah na 205.559 matrikah.

### Cene notranjih profilov

To je dvonivojski postopek iz [I]. Pri nekaterih zunanjih vejah inner ima izbrana vrsta NC tabelo celoštevilskih cen f na svojih dovoljenih profilih. Tabela sledi vrstnemu redu funkcije layer. Iz dveh momentov vemo, da se pojavi kritični profil. Naj bo p prvi prisotni v seznamu kritičnih. Ob preverjanju p zato odstranimo predhodne kritične iz možnih Pᵣ. Notranja neenakost za vsako matriko je

    364 wᵢₙ·G + f(p) + 121 ∑ᵣ f(Pᵣ) < 0.

Po seštevku 121 neenačb ostane 121-kratnik vsote f po vseh 364 smereh. Ta vsota je torej negativna. Zunaj preverimo w·G − ∑ f(profil vrstice) < 0, kjer vsota teče le po vrsticah z ustrezno tabelo. Po 364 smereh dobimo protislovje. Brez tabel je to osnovni test. Program preverja pokritost vej in predznake z dejanskimi celoštevilskimi izrazi, brez predpostavk o kakovosti optimizacije.


## Močnejši test za velikost 272

Tu so dodatki k vektorju G. Če ima skalarna količina u po L smereh vsoto v [l,h], uporabimo koordinati Lu−l in h−Lu z nenegativnima utežema. Po seštevanju sta prispevka nenegativna. Strogo negativna leva stran v vsaki matriki je zato še vedno protislovje. Različica extra uporabi vse naslednje količine razen momentov izbrisov. Različica del doda še te. Pri swap najprej zamenjamo prva dva reza skupaj z njunima vrstama.

### Središča in posebne smeri

Ko 3 ne deli velikosti vrstice s, med tremi oznakami enolično izberemo tisto, pri kateri sta preostala števca skladna modulo 3. Števec na izbranem nivoju je cen. To je nivo skozi vsoto točk deljeno s s v polju. Vsota cen je med 121s in 121s+243. Za celotno kapo velikosti n na treh profilih Pᵣ uporabimo interval [364n−cen(t),364n−cen(t)+729], saj t izvzamemo.

Prvi rez A leži v polni M s središčem nič. Njene posebne smeri S so tiste, kjer ima M v osrednjem nivoju 22 točk. Število smeri S, pravokotnih na v, je

    h_M(v) = 20 + 36·[v=0] − 9·[v∈M].

To sledi iz modela v PARI.md in se ohrani po menjavi koordinat. Za preostala reza B in C posebej uporabimo energijo ∑_{u∈S} v(profil). Če je velikost reza s, je vsota kvadratov treh števcev po posebnih smereh enaka vsoti h_M(x−y) po urejenih parih iz tega reza, torej največ 20s²+36s. Ker je v=(3∑xᵢ²−s²)/2, dobimo zgornjo mejo 2s²+54s za energijo.

Naj bo w=∑ⱼ yⱼ z₋ᵢ₋ⱼ, kjer je i osrednja oznaka za M. V posebnih smereh je to indeks minimuma x. Za b=|B|, c=|C| označimo s t₀ število parov v B×C z vsoto nič in z u₀ število parov z negativom vsote v M. Slednji morajo zadeti eno od 112−a izbrisanih točk, torej u₀ ≤ (112−a) min(b,c). Velja t₀ ≤ min(b,c). Z vsoto h_M po parih dobimo

    T = ∑_{S} w = 20bc+36t₀−9u₀.

Pri a ≥ 109 tudi v navadnih smereh prepoznamo osrednjo oznako kot indeks maksimuma. Tako lahko uporabimo še

    R = ∑_{vse smeri} w = 121bc+243t₀,
    27T−4R = 56bc−243u₀.

Ti računi se naslanjajo na [I]. V vseh primerih meje za spremenljivki t₀,u₀ vstavimo v izraze s pripadajočim predznakom.

### Momenti izbrisanih točk

V isti smeri poglejmo polni profil p, ki dominira x po komponentah. Ne poznamo nujno pravilne permutacije p. Za k=2,3 vseeno izračunamo najmanjšo in največjo možnost za

    uₖ = ∑ᵢ binom(pᵢ−xᵢ,k).

Razlika M ∖ A je sama kapa. Vsak par izbrisov leži na skupnem nivoju v 121 smereh, vsaka trojica v 40, ker ni kolinearna. Zato je prava vsota uₖ enaka Tₖ, kjer T₂=121·binom(112−a,2) in T₃=40·binom(112−a,3). Minimum ima vsoto med nič in Tₖ, maksimum med Tₖ in 364·binom(112−a,k). Če so vse izbire enolične po vrednosti, zadošča enakost. Ta korak je v mojem poskusu odpravil še zadnje težke primere z velikim prvim rezom.

### Ločnica med dokazom in pogojem

V meja.json prvih 198 profilov zajema prav vse urejene trojice velikosti 272 z največjo komponento od 106 do 112. Na tej predponi ni ne H3 ne notranjih cen. Vsaka 272-kapa mora zato imeti vse reze v [62,105].

H3 so naslednje tri implikacije iz [R]. Če ima šestdimenzionalna 104-kapa v kaki smeri enega od profilov

    (45,41,18), (44,41,19), (43,41,20),

je vsebovana v 112-kapi. V prvem poskusu so ostale odprte. Njihova lokalna posledica je, da pri NC velikosti 104 ali 105 ne more nastopiti profil z a ≥ 43 in b = 41. Pri 105 bi odstranili eno točko iz najmanjšega reza in uporabili argument C.

Ob predpostavki te posledice zadošča preostalih šest kritičnih profilov. Za vsakega se pregledajo vse vrste vrstic z dodatnim filtrom samo na NC velikosti 104 ali 105. To da pogojno a(7) ≤ 271. Enakovreden brezpogojni sklep o morebitni 272-kapi je, da mora vsebovati NC velikosti 104 s profilom iz H3. NC pri 105 bi tako pričo vsebovala po izbrisu ene točke. To je zahtevani konkretni protiprimer vsaj eni izmed implikacij, če bi 272-kapa obstajala.


## Koliko prič je prisiljenih

Ta del uporablja okrepljeno različico zadnjih šestih pregledov. Tako lahko H3 obravnavamo kot vprašanje, brez privzetka, da je resnična. Če bi obstajala 272-kapa, bi vsebovala najmanj 17 različnih 104-podkap, ki bi bile protiprimeri H3. Različnost je kot podmnožica v dani kapi. Število afinih razredov s tem ni določeno.

Po odstranitvi prvih 198 profilov ostane natanko teh šest kritičnih profilov, v naslednjem vrstnem redu.

| Zaporedje | Profil | Prispevek J |
|---:|---|---:|
| 1 | (105,105,62) | 30.318.624 |
| 2 | (105,104,63) | 20.847.456 |
| 3 | (105,103,64) | 11.827.296 |
| 4 | (105,102,65) | 3.258.144 |
| 5 | (104,104,64) | 13.116.168 |
| 6 | (104,103,65) | 5.762.016 |

Uporabimo J=−101304(v−1)−1368(h+2). To je premica skozi profila (91,91,90) in (103,103,66). Funkcija many neposredno preveri J ≤ 0 pri vseh nekritičnih profilih z maksimumom do 105. Vsota J je po momentih 439.497.576. Deljenje z največjim prispevkom in zaokrožitev navzgor da vsaj 15 kritičnih smeri. Če manjka prvi profil, dobimo vsaj 22.

Imenujmo kritično smer slabo, če ima vsaj en NC rez velikosti 104 ali 105, ki v kateri svojih smeri dosega a ≥ 43 in b = 41. Vse druge kritične smeri imenujmo dobre. Le za **dobro smer, ki jo trenutno obravnavamo**, velja strožji filter za NC v vrsticah. Pᵣ in prečne trojice ga ne uporabljajo. Pri notranjih cenah je strožji filter dovoljen v vsej izbrani vrstici po definiciji dobre smeri.

1. Predpostavimo največ sedem slabih smeri. Obstaja dobra, izberimo tako z najzgodnejšim profilom v tabeli. Smeri pred njo v tabeli so vse slabe. Naj bo m število njenih prečnih profilov Pᵣ, ki so v tabeli pred izbranim. Prej smo take profile odstranili. Zdaj jih dopustimo in prištejemo λ(7−364m), kjer λ ≥ 0. Prispevek ima nenegativno vsoto po 364 matrikah, saj vsaka druga smer nastopi natanko enkrat. Šest zadnjih blokov v meja.json da strogo neenakost tudi ob tem popravku. Sledi vsaj osem slabih smeri.
2. Predpostavimo, da noben 105-rez ni NC s tako kršitvijo. Prvi profil je tedaj nemogoč po prvem bloku, saj bi bila smer dobra in pred njo ni nobenega profila. Če je slabih smeri največ 16, izberemo prvo dobro kot prej. Prejšnje smeri brez 104-reza so zdaj nemogoče. Za tiste s 104-rezom uporabimo λ(16−364m). To preveri price.json. Torej je v tem primeru vsaj 17 slabih smeri.
3. V slabem 104-rezu imamo neposredno zahtevano 104-kapo. V slabem 105-rezu je profil (a,41,c) s 43 ≤ a ≤ 45. Lahko izbrišemo katerokoli od c točk, pri a ≥ 44 tudi katerokoli od a. Vse tako dobljene podkape so še vedno NC po C in imajo profil iz H3. Dobimo najmanj 21 različnih podkap. Pri dveh različnih smereh so priče različne, ker ima presek dveh šestdimenzionalnih hiperravnin različnih smeri dimenzijo pet in sprejme največ 45 točk kape. Če je med slabimi smermi vsaj ena s tako 105-kršitvijo, dobimo vsaj 21+7 prič. Tudi če je kršitev v nekritični smeri, daje že sama 21 prič. Sicer po točki 2 dobimo vsaj 17.

V zadnjih šestih blokih je λ zadnja utež zunanjega vektorja za inner ter pri zadnjem profilu tudi za del. Pri drugih vejah je nič. Izračun upošteva vse tri Pᵣ z večkratnostjo. Za skupni pregled meja.json in price.json to pomeni 204 profile, 244 vej, 118.054.356 zunanjih in 1.887.850 notranjih matrik. Največja zunanja leva stran je −11.812.
