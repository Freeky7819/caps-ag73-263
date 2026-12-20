# Naslednja profila s 101 točko v prvem sloju

## Trditev pri 264

Zadržimo predpostavke [TRI264](TRI264.md), z [OD98, §5](https://github.com/Freeky7819/vmes-lab/blob/a5e0cbdf15db9e2e7f479ab1459c6d2f32417a8c/ros/testi/X-20261220-kape-zunaj/OD98.md) Senc. Ločimo dve izjavi.

* Pri vsaki pojavitvi **F=(101,100,63)** je sloj X velikosti 101 oddaljen. Če dodamo še vhod [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/a5e0cbdf15db9e2e7f479ab1459c6d2f32417a8c/ros/testi/X-20261220-kape-zunaj/OZKI101.md) iz PR #267, **F ne more biti prva kritična smer**.
* Če je prva kritična smer **G=(101,99,64)**, je X oddaljen. Že pri navedenih osnovnih vhodih to vodi v protislovje. **G ne more biti prva kritična smer**. Za ta sklep OZKI101 ni potreben. Ne sklepamo, da bi bila oddaljenost X dokazana za poljubni G pri hkrati dovoljenih večjih profilih.

Prva pomeni leksikografsko največjo prisotno kritično smer. Oddaljenost pomeni presek z vsako 112-kapo velik največ 83. Vse izločitve imajo celoštevilske certifikate v tej mapi. Po TRI264 poženemo

    python -I -S -B -X utf8 naslednji.py 100 3
    python -I -S -B -X utf8 naslednji.py 99 3
    python -I -S -B -X utf8 zadnjiFG.py 3

| Certifikat | Vej | Pregledano po filtrih | Največ | Izpis |
|---|---:|---:|---:|---|
| [profilF](profilF.json) | 7 | 19.253.468 dvigov | −696.488 | [F](rezultati/profilF.txt) |
| [profilG](profilG.json) | 6 | 19.596.297 dvigov | −1.574.429 | [G](rezultati/profilG.txt) |
| [zadnjiFG](zadnjiFG.json) | 6 | 15.713.452 mrež | −10.366 | [izločitev](rezultati/zadnjiFG.txt) |

## 1. Zakaj mora biti X oddaljen

Ponovimo razbitje iz [dve101](dve101.py). Če je X blizu, je vsebovan v M ali ima eno izjemo B. Za Y velikosti b∈{99,100} ločimo D, B in M kot v [SIDRO](SIDRO.md). Za tip B pri teh velikostih iz minimuma **ne** razbiramo več oznake posebne smeri. Zanjo uporabimo samo podporo oneY iz SIDRO.

V prečnih smereh z največjim slojem 102 in najmanjšim največ 63 so možni T,U,V,W. Vseh 102 se zato drži pogoj, da je najvišja celica največ 42 in srednja največ 40. V [naslednji.py](naslednji.py) ta pogoj uporabi funkcija pre. Za prvo G v dveh vejah z vsebovanim X ter Y vrste D ali B neposredno prepovemo večje kritične smeri, za preostale štiri veje dopuščamo tudi njihovo prisotnost. V prvi različici izvoza G je bila pri obeh neposrednih vejah pomotoma označena dodatna zahteva namesto odsotnosti te zahteve. Overitelj je zavrnil zapis že pred računom. V objavljenem izvozu ustreza oznaka dejanskemu izračunu.

Pri F je najtežji primer X⊆M in Y oddaljen. V njem dodamo prečni pogoj za 101, kadar je največji sloj največ 102 in najmanjši največ 62. Če se 101 v takem profilu pojavi, je to U ali E. Po TRI264 je oddaljena, zato je srednja celica ≤41, pri največji ≥43 pa ≤39 po STO_ENA. Poleg tega uporabimo [KOREN](KOREN.md) za Y. Če je forma Q povsod nič, zavržemo vsako mrežo z neničelnim odčitkom. V drugi veji uporabimo interval 40 do 202 za število njenih projektivnih ničel. Nobena veja pri F ne prepoveduje T do E.

## 2. Ko je X oddaljen

V [zadnjiFG.py](zadnjiFG.py) preverimo obe možnosti za prvo smer in vsakič vse tri tipe Y. Strogo večji kritični profili so prepovedani, drugi so še dovoljeni. Osnova je sedem momentov iz [MEJA](MEJA.md) in devet odčitkov pripadnosti s po dvema cenama iz [zid.py](zid.py). Zadnja dva koeficienta pri funkciji extend sta nič. Za X uporabimo podporo iz STO_ENA in največ eno hiperravnino 42+ po OD98. Pri F dodamo samo še

    3 − 364·(število celic X z vsaj 41 točkami).

Po OZKI101 ima ta izraz nenegativno vsoto po 364 smereh. Štejemo vsako celico, tudi če sta v isti smeri dve taki. Vhod OZKI101 je geometrijski pregled Senc s C++ in vhodnimi klasifikacijami. Python v tem imeniku preverja uporabo njegovega sklepa. Zakaj iz meje devet na nevzporedni stik sledi tri, se vidi takoj. Štiri take hiperravnine bi pokrile vsaj 4·41−6·9=110 točk. Vzporedni pari imajo prazen presek.

Za oddaljeni Y uporabimo le srednjo celico ≤41 in največ eno hiperravnino 42+. Pri M in B z δ=0 oziroma 1 uporabljamo isti seznam dopustnih trojic kot pri koraku 1. Za pravo posebno smer σ nadkape Y velja

    [max(y)>40+δ] ≤ σ ≤ [min(y)≤22+δ].

Prva neenakost sledi iz navadne trojice (40,36,36), druga iz posebne (45,45,22). Ker je posebnih smeri natanko 56, dobimo dve neenačbi za skupni števili. Pri energijski ceni vsake od vrstic X,Z smemo σ nadomestiti s spodnjim indikatorjem, saj je energija v nenegativna. Zato ima tudi

    2n² + 54n − 364·[max(y)>40+δ]·v

nenegativno vsoto. Vsak od šestih certifikatov da na vseh preostalih mrežah negativen maksimum. S tem je izključena predpostavka, da je F ali G prva.

## Odvisnosti

Novi so prenos iz TRI264, razcep kvadratne forme 100-kape, kombinacija cen in izključitvi. Pri F se zadnja izločitev opira na ločeno delo Senc o dveh prečnih 41-kapah. Pri G je pri Y dovolj geometrija do OD98. Osnovni vhodi vključno s P103 ostajajo kot v [MEJA264](MEJA264.md). Sklep ne uporablja nobene domneve P102 ali P101.
