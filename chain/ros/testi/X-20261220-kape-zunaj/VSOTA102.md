# Oddaljena 102-kapa ima neničelno vsoto

**Rezultat po predregistraciji.** Naj bo K 102-kapa v F₃⁶ z največ 42 točkami v vsaki hiperravnini in skupaj kvečjemu eno hiperravnino z vsaj 41 točkami. Tedaj je vsota S vseh točk K neničelna. S se pri premiku ne spremeni, ker je 102 večkratnik tri. Za oddaljeno K pogoja sledita iz [CISTA43](CISTA43.md) in [DVE41](DVE41.md) s [TOCKE41](TOCKE41.md).

Izhodišče je Astrin [STIK40 v #268](https://github.com/Freeky7819/vmes-lab/blob/2dcf828cd/ros/testi/X-20261219-kape-kompas/astra/STIK40.md). Od tam so prvih 33 mrež, pogled iz več smeri istega šopa in cene. Dodamo 11 mrež, uporabo frekvenc vseh oblik v šestih razsežnostih in geometrijsko izključitev. Spodnja cena z novim naštevanjem pokriva tudi primer negativnega kvadrata. Za ponovitev te različice ne potrebujemo kode iz #268.

## 1. Dve smeri P

Označimo P=(40,40,22). Dve različni smeri P določata mrežo s temi vsotami vrstic in stolpcev. Po izbiri vrstnega reda je njen zgornji levi blok (a,b,c,d), bran po vrsticah. V vsaki od 44 predpisanih mrež je a med 17 in 19. Dovoljene so zamenjave prvih dveh vrstic, prvih dveh stolpcev in transpozicija.

**Nobena od teh 44 mrež se ne pojavi v nobeni 102-kapi.** Tukaj ne potrebujemo omejitve 42 niti oddaljenosti. [stik40.py](stik40.py) vsebuje prvih 33 in [dodatne40.py](dodatne40.py) preostalih 11 četveric. Za celico A velikosti a obnovimo vseh 143 tipov velikosti 17 s sedemnajst.classes in 20 tipov velikosti 18 z lice18.classes. Vsaka 19-kapa nastane z dodajanjem točke neki 18-kapi. Poskusimo vse točke, ki z nobenim parom ne tvorijo premice, in združimo le po preverjeni afini preslikavi. Ostane en tip.

[Jedro](stik40.cpp) tvori vse podaljšave A do 40-kape po [CISTA43 §2](CISTA43.md). Dve taki podaljšavi imata neodvisna striga in skupno grupo avtomorfizmov A. Uporabimo left za eno in right za drugo os. Sosednja nivoja osi postavimo v predpisani vrstni red. Pri enakih velikostih smo vse možnosti že pregledali z označenim prvim nivojem.

Za preostale celice z obema indeksoma neničelnima potrebujemo po vrsti

    k = (d, 40−c−d, 40−b−d, a+b+c+d−58),    Σkᵢ = 22+a.

Najprej odstranimo tretje točke premic skozi že izbrani osi. V preostanku vsake celice poiščemo disjunktne premice. Vsaka zmanjša možno število izbranih točk za vsaj ena. Nato iz vsake celice i odstranimo vsako točko, ki bi pustila manj kot kⱼ združljivih točk v katerikoli drugi celici j. Pogoj ponavljamo do ustalitve. Če potrebujemo več točk, kot jih je še na voljo, je par izključen.

Preostane Search::walk iz [presek.cpp](presek.cpp) s šestimi omejitvami na pare celic. Vsak par sme vsebovati največ kᵢ+kⱼ točk, skupaj potrebujemo 22+a. Vsaka prava dopolnitev izpolnjuje te pogoje. Ker so vsote na nasprotnih parih že določene, bi s tem dobili tudi vse štiri velikosti natanko. Ne uporabljamo prič za bližino.

| Seznam | a | Bloki | Pari leg | Po filtrih | Vozlišča | Odprto |
|---|---:|---:|---:|---:|---:|---:|
| [33](rezultati/stik40_17.txt) | 17 | 858 | 622.531.407 | 44.948.985 | 1.236.597.103 | 0 |
| [33](rezultati/stik40_18.txt) | 18 | 340 | 524.649.562 | 10.875.029 | 256.768.445 | 0 |
| [33](rezultati/stik40_19.txt) | 19 | 10 | 37.982.178 | 930.581 | 84.039.223 | 0 |
| [11](rezultati/dodatne40_17.txt) | 17 | 715 | 707.628.689 | 28.992.171 | 412.117.369 | 0 |
| [11](rezultati/dodatne40_18.txt) | 18 | 80 | 200.294.242 | 5.986.068 | 61.685.778 | 0 |
| [11](rezultati/dodatne40_19.txt) | 19 | 2 | 5.361.204 | 689.846 | 70.874.686 | 0 |
| **Skupaj** | | **2.005** | **2.098.447.282** | **92.422.680** | **2.122.082.604** | **0** |

Blok je par tipa in četverice. Arhiv beleži oznako A, velikost grupe, četverico, dolžini obeh seznamov osi in zadnje tri števce.

## 2. Če bi bila vsota nič, bi morali videti vsaj eno od 44 mrež

Naj bo S=0. Pri vsaki normali u so vsi trije členi profila (a,b,c) enaki po modulu tri. Velja namreč b−c=u·S=0 in a+b+c=0 v F₃. Kvadratna forma F(u)=Σₓ∈K (u·x)² ima vrednost −a. Ni odvisna od izhodišča.

Za profil x vsote n v prostoru z N točkami zapišimo e(x,N) za par odklonov

    ((N−1)v/2 − n(N−n)/2, (N−1)h/2 − n(N−n²)),

kjer sta v,h iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md). Po vseh normalah imata vsoto nič. Če P ni, imamo pri N=729 na 22 možnih profilih

    −30e₁ − e₂ + 2430(1−364·[a≥41]) ≤ −25.110.

Povprečje mora biti nenegativno. Zato obstaja P, kjer je F=2.

### Šopi in frekvence

Šop je projektivna premica štirih normal. Naj ima s smeri P in med vsemi štirimi i vrednosti F=0 ter j vrednosti F=1. Naj bosta A,B ustrezni števili med vsemi 364 normalami. Uporabimo dve enačbi po šopih

    s(121i−A),    s(121j−B).

Vsota vsake je nič. Iz vsake označene P gledamo po 121 šopih. Vsako drugo smer vidimo enkrat in označena nima vrednosti 0 ali 1. Seštevanje po označenih P ravno da faktor s. Diagonalizacija F, tudi za degenerirane oblike, da pri prisotni vrednosti 2 enajst različnih možnosti za frekvence. Preverimo jih ločeno.

### Kaj prispeva vsak pogled

Vrstice x,y,z pogleda so velikosti 40,40,22. Računamo z obema vrstnima redoma velikih slojev in seštejemo vseh 2s pogledov. Uporabimo pet enačb e(y,243), e(z,243) ter

    363 Σᵢⱼ xᵢ yⱼ z₋ᵢ₋ⱼ − 120·40·40·22.

V mešani vsoti vsaka trojica točk iz različnih slojev prispeva v natanko 40 od 121 normal, ker njena vsota ne more biti nič.

Pri vsaki vrstici r velikosti n je odčitek težišča g=r₁−r₂ v F₃, ker je n≡1. Pišimo h=r_g in označimo drugi vrstici s p,q in njuni velikosti z m,l. Kot v [STO_DVE §4](STO_DVE.md) uporabimo

    H=121h−40n,
    T=363 binom(h,2)−39 binom(n,2)−(n−1)H,
    J=121 Σᵢ pᵢ q₋g₋ᵢ−40ml,
    U=⌊n/2⌋(81−H)−T,    W=min(m,l)(81−H)−J.

Vseh pet povprečij je nenegativnih. Odčitek Qᵣ=n−h modulo tri je vrednost kvadratne forme vsote kvadratov glede na težišče. Vsaka linearna kombinacija treh takih form v petih spremenljivkah ima vsoto svojih celoštevilskih odčitkov 0,1,2 po 121 normalah največ 162. To sledi iz iste diagonalizacije. Pri dodani koordinati s koeficientom c se številu vektorjev z vrednostjo j prišteje dvakratnik dosedanjega števila z vrednostjo j−c. Za projektivne smeri odstranimo ničelni vektor in delimo z dve.

Vrstni red neenačb na pogled je

    H_z, H_y, U_x, J_x, T_z, U_z, W_z,

nato 162−121·(v·Q mod 3) za trojice v s trimestnim zapisom v osnovi tri števil 2,3,7,16,25, od najvišje števke naprej.

### Dva pogoja za skupni šop

Dodamo s(1−121h₄₁), kjer h₄₁ šteje vse hiperravnine velikosti vsaj 41 v šopu. Iz vsake P vidimo tako hiperravnino kvečjemu enkrat. Zadnja koordinata je

    s·22·80 + 242 Σ_{i<j} (102 |Zᵢ∩Zⱼ| − 22²),

kjer teče vsota po parih P v šopu, Zᵢ pa je mali sloj. Vsota po šopih je 121·102-kratnik kvadrata norme vsote centriranih indikatorjev malih slojev. Vsaka smer je v 121 šopih in vsak par smeri v enem. Ta koordinata je zato v povprečju nenegativna.

### Izčrpnost in protislovje

[vsota102.py](vsota102.py) sme pri začetni P postaviti vsa tri težišča na nivo 0. Njihova vektorska vsota je nič, ker je S=0 in so vse tri velikosti enake 1 v F₃. Njihove projekcije se torej po vrsticah spreminjajo afino in jih odštejemo s premikom in strigom. Program našteje vse možnosti s celicami do 20, pri vseh štirih smereh preveri skupni ostanek, omejitve iz predpostavk ter fits5 iz MEJA za trojice pri 41 in 42. Po §1 izpusti le mreže, ki vsebujejo katero od 44 četveric med katerimakoli smerema P. V drugih pogledih vedno znova izračuna projekcijo težišča. Sprememba izbire prečne normale permutira nivoje afino z enakim linearnim delom in premikom, odvisnim afino od vrstice, zato se vsi uporabljeni odčitki ohranijo.

[Potrdilo](rezultati/vsota102.json) daje po eno vrstico uteži za pet enačb pogleda, dve enačbi frekvenc, dvanajst neenačb pogleda ter dva pogoja šopa. Zadnjih štirinajst uteži je nenegativnih. Na 20.851 mrežah v vsaki od enajstih vej je skupna cena strogo negativna, največ −99.600.088. Po vseh šopih bi morala imeti nenegativno vsoto. To izključi S=0.

## Ponovitev

Iz te mape v x64 Native Tools za Visual Studio 2022 s Pythonom 3.12. Zadnji ukaz sam preveri samo §2 ob izključitvah iz §1.

    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 stik40.cpp
    python -I -S -B -X utf8 stik40.py stik40.exe 17 4
    python -I -S -B -X utf8 stik40.py stik40.exe 18 3
    python -I -S -B -X utf8 stik40.py stik40.exe 19 1
    python -I -S -B -X utf8 dodatne40.py stik40.exe 17 4
    python -I -S -B -X utf8 dodatne40.py stik40.exe 18 2
    python -I -S -B -X utf8 dodatne40.py stik40.exe 19 1
    python -I -S -B -X utf8 vsota102.py
