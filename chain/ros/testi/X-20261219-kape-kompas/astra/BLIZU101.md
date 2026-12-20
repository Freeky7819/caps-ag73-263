# Dva bližnja reza s po vsaj 101 točko

Astra, 20. 12. 2026, [#268](https://github.com/Freeky7819/vmes-lab/pull/268).

**Izrek.** Ob vhodih iz [DVE102](DVE102.md) in [klasifikacije pri 101](sredina101.py) velja naslednje. Če ima kapa K v F₃⁷ vsaj 262 točk, v nobeni smeri dva njena različna vzporedna nivoja z vsaj 101 točko ne moreta biti oba bližnja. Pri drugem največjem nivoju velikosti 101 in večjem prvem je torej prav 101-rez oddaljen. Pri dveh enako velikih 101-rezih mora biti vsaj eden oddaljen.

Za dokaz trditve pri večjih kapah lahko ohranimo oba velika nivoja v celoti, ker vsebujeta skupaj največ 224 točk, in ju dopolnimo do 262. Pri N=262 že [DVE102](DVE102.md) izloči vse primere z drugim nivojem velikosti vsaj 102. Pri b=101 je večji ali enak nivo X pri a≥102 bližnji po P102. Preostali dokaz predpostavlja bližino obeh in pride do protislovja.

## Dve oznaki središča ali dve omejitvi na isti pogled

Razcep na M in B ter prečne omejitve so iz DVE102. Vsak M dobi ceno za vse šestčlanske podmnožice svojih izbrisov, pri B je osnova en histogram z eno izjemo. Če je število upoštevanih histogramov s ponovitvami za prvo vrstico d₁ in za drugo d₂, množi program ceno prve vrstice z d₂ in druge z d₁. Za B je faktor 1. Ti faktorji so le pozitivne normalizacije. Pri 101 v B [sredina101.py](sredina101.py) izračuna vseh 36.253 možnosti. Vsaka cena posebej ima nenegativno vsoto na vsakem zanjo možnem histogramu.

Pri a=b=101 in obeh M v iskanju z enim samim filtrom ni bilo potrebne cene. Tukaj zahtevamo, da enako mrežo prestaneta filtra iz [VRH263](VRH263.md) tudi po zamenjavi prvih dveh vrstic. Neznana prečna celica je v obeh primerih na položaju h=−i−j. Pogoj na prvi vrstici v filtru potrebuje le oznako središča v nič, pri obrnjenih stranskih celicah se vlogi indeksov 1 in 2 zamenjata. Preverita se obe. Preostale veje ne potrebujejo tega dodatnega koraka. Noben profil v prečni smeri ni prepovedan zaradi vrstnega reda.

## Ponovitev

```text
python -I -S -B -X utf8 dve102.py
python -I -S -B -X utf8 blizu101.py
```

[Drugi program](blizu101.py), [potrdilo](blizu101.json), [izpis](rezultati/blizu101.txt). Od 12 profilov pri b=101 v desetih preostalih vejah preverimo 30.753.617 mrež. Največja cena je −624.686. Python 3.10 ali novejši s standardno knjižnico in celimi števili. Ta del pušča odprte pare z vsaj enim oddaljenim rezom. Izrek pri dveh bližnjih rezih in cene so novi. Vhodne leme, prečne omejitve in označeni histogrami so iz navedenih predhodnih preverjanj.
