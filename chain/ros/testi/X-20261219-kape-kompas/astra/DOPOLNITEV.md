# Dopolnitev 105 v šestih razsežnostih

Ob navedenih klasifikacijskih vhodih je **vsaka 105-kapa v F₃⁶ vsebovana v 112-kapi**. Ta sklep je že v [R], v arhivu RC2 pod research_2026-11-21-exact/upper/COMPLETION_BRIDGE_REVIEW.md. Tukaj ga dosežem v dveh korakih s svojimi cenami in overiteljem. Pri prvem koraku ne potrebujem celotne priloge za 41-kape. Če v dokaz sprejmemo tudi to prilogo, lahko dokončamo drugi korak in nato [ZID](ZID.md).

## Prvi korak do največjega reza 42

NC označuje kapo brez dopolnitve. Za NC104 in NC105 veljata [MEJA, C](MEJA.md) in [LICE](LICE.md). Če je v smeri največji sloj velik vsaj 43, je drugi velik največ 40. V nobenem od obeh manjših slojev ni štirirazsežnega reza velikosti 18.

Uporabimo matrike iz MEJA.md pri d=5. To omejitev lahko preverimo hkrati v vseh štirih smereh ravnine normal. V vsaki razporeditvi matrike v tri vzporedne premice, kjer ima ena premica vsoto vsaj 43, imata drugi dve vse vnose do 17. To je močnejše od preverjanja treh vsot. Na primer, če ima prva vrstica dve ohranjeni osemnajstici, v nobenem prečnem profilu največji sloj ne sme doseči 43. Osemnajstici bi namreč ležali na dveh različnih premicah.

[prag43.py](prag43.py) prebere [prag43.json](prag43.json) v vrstnem redu izključevanja. Začetne možnosti so urejeni profili z maksimumom do 45 in drugim slojem do 41, ob prvem vsaj 43 do 40. Prečne vsote morajo biti še dovoljeni profili te iste NC-kape. Vsaka posamezna trojica na premici mora prestati fits5. Izmene in osnovne koordinatne enakosti G so enake kot v MEJA.md. V vseh naslednjih enakostih lokalni prispevek pomnožimo s 121 in odštejemo zahtevano vsoto. Pri intervalu dodamo obe razliki z nenegativnima utežema.

### Posebne smeri in izbrisi

Za polno 45-kapo P označimo s Σ njenih 55 smeri s profilom (18,18,9). Vse druge imajo profil (15,15,15). Po odstranitvi do treh točk je članstvo v Σ še vedno enakovredno najmanjšemu nivoju do 9. Označimo z S množico 22 manjkajočih razlik P. Funkcija geometry na modelu iz stars preveri za vseh 243 vektorjev w

    h(w) = #{u v Σ z u·w=0} = 19 + 36[w=0] − 9[w v S].

To je geometrijski vhod iz [R, TWO_OUTSIDE_REVIEW, G333]. Če je v sloju X velikosti n na nivojih profil q, ima njegova energija mejo

    ∑_{u v Σ} v(q) = n² + 54n − 27m(X) ≤ n² + 54n,

kjer m šteje neurejene pare z razliko v S. Vsak par prispeva 3h(w)−55 k vsoti, vsaka točka 55. Uporabimo za oba sosednja sloja. Druga posledica za poljubno točko p v koordinatah X, če je o=[p v X], je

    19n+36o−9·22 ≤ ∑_{u v Σ} q_{u·p} ≤ 19n+36o.

To neposredno sledi iz vsote h(x−p).

Vsota točk P je nič v F₃⁵, ker so vsi nivoji v vsaki smeri večkratniki tri. Težišče 44-kape je izbrisana točka, težišče 43-kape je sredina dveh izbrisanih točk. V obeh primerih težišče manjka. Zato je vsota cen(x) pri teh dveh velikostih natanko 40a. Pri dveh izbrisih njuna razlika ni v S. V 19 posebnih in 21 navadnih smereh imata isti nivo. To preberemo iz razlike med urejenim polnim in dejanskim profilom. Pri dveh izbrisih ne more priti do zamenjave malega in velikega nivoja.

### Afina premica težišč in popravek prejšnjega dokaza

[Carbonova revizija](https://github.com/Freeky7819/vmes-lab/blob/7246f8a9c6559c92a27fa5d446628edc0b3f69fe/ros/testi/X-20261219-kape-kompas/carbon/za_astro/POMOC_ASTRI.md) odkriva napako v različici e3c92eb2. Pri (43,34,28), (44,31,30) in (44,33,28) sem štel neničelne projekcije, ki se lahko spremenijo pri izbiri dviga normale. Konkretna kontrola pri (43,34,28) spremeni število 0 v 79. Stare veje one, four, final umikam. V skupni shemi nadomestim tudi četrto posebno vejo pri (43,35,27). Druge veje uporabljajo le afine kombinacije teže ena na ustrezni vrstici ali velikosti nivojev.

V lokalni matriki X naj bo sᵢ=Xᵢ₁−Xᵢ₂ modulo tri. Ob spremembi koordinat stolpcev l ↦ αl+β+γi se sᵢ spremeni v αsᵢ+tᵢ(β+γi). Za vektor λ·s morata izginiti oba koeficienta pri β in γ. Prejšnji pogoj λ·t=0 je preverjal le prvega.

Po zgledu Carbonovega opazovanja sekant uporabim točke, ki se premikajo skupaj z vrstico. Izberem prvi dve vrstici i,j z neničelno velikostjo modulo tri in njuni težišči oᵢ,oⱼ. V projekciji sta to tᵢsᵢ,tⱼsⱼ. Tretjo točko o_f določa ista afina premica, o_f=−oᵢ−oⱼ. Vektor δ s projekcijo s_f−t_f o_f se pri gornji spremembi pomnoži z α. Na vsaki vrstici i opazujem tri točke oᵢ+kδ. To so dejanske točke prostora, ki so določene pred izbiro posamezne normale. Kontrola shear v kontrole.py preveri 1.944 sprememb koordinat.

Pri eni takih točk naj bo h velikost njenega nivoja v vrstici velikosti n in Y tri prečne vsote skozi to celico. Funkcija fixed izračuna

    H  = 121h − 40n
    R₅ = 363 C(h,2) − 39 C(n,2) − (n−1)H
    R₆ = 121 ∑ᵧ C(y,2) + C(n,2) − 40 C(105,2) − 104H.

Povprečja po 121 normalah so 81-kratniki indikatorja pripadnosti I in števil sekant skozi točko v vrstici ter celoti. V vrstici je par v nivoju skozi točko v 13 smereh, v kolinearnem primeru v 40. V celoti sta ustrezni števili 40 in 121. Kolinearni pari vključujejo še pare, ki vsebujejo opazovano točko. Te odštejeta zadnja člena. Pri celoti prištejemo prvotno smer natanko enkrat.

V povprečju zahtevamo 0 ≤ R₅ ≤ ⌊n/2⌋(81−H), v prvi vrstici namesto ⌊n/2⌋ zadošča 5, kar preveri geometry na P. Razlika R₆−R₅ je v povprečju med 0 in min(tⱼ, tₗ)(81−H) za drugi dve vrstici. Vsaka taka sekanta namreč porabi po eno točko iz obeh. Dodamo še obe meji za posebne smeri iz h(w) zgoraj.

Za tri profile zadošča po ena cena. Pri (44,31,30) imamo 28 cen. Neničelni δ ima 81 neničelnih projekcij in 10 ali 19 ničelnih med posebnimi. Če je δ nič, ohranimo samo matrike z ničelno projekcijo. Za C upoštevamo pogostosti vrednosti 1 in 2 kvadratne forme ∑ₓ(u·(x−o₂))² po [postopku forms](PRAG102.md). Njen lokalni ostanek je 30−X₂,ₒ₂ modulo tri. Vse razen (0,81) izločimo neposredno. Za preostanek razcepimo pripadnosti o₁ in o₂ njunima vrsticama. Pri dveh ničlah uporabimo še enako formo za vseh 105 točk glede na točko v prvi vrstici z lego o₀. Za tako formo je dovolj poljubna fiksna izhodiščna točka. Dodamo prečne smeri in prvotno smer. Vse cene za te veje so na novo izračunane tukaj. Carbonovih numeričnih certifikatov pri tem ne uvažam.


[Izpis](rezultati/prag43.txt) pri 104 izključi (45,40,19), torej ob 45 ostane drugi sloj do 39. Pri 105 izključi vseh 31 preostalih profilov z največjim slojem nad 42. Izračun gre čez 188.167 matrik pred množenjem z vejami.

## Drugi korak s popolnim vhodom za 41-kape

Pri 105 in maksimumu do 42 ostanejo po kriteriju dveh momentov le (42,41,22), (42,40,23), (41,41,23). Izbiramo prvega, ki se dejansko pojavi. Pri vsakem 42-rezu ločimo podmnožico 45 in Δ. Uporabimo G, dodatne enakosti za full ali delta in devet parov mej za točke. V primeru full uporabimo še energijski meji za soseda.

Če je v profilu 41, izberemo en tak sloj, pri dveh prvega. Za vsak histogram h posebej zahtevamo, da njegov lokalni profil q nastopa v h. Za vsako vrednost r v nosilcu h dodamo enakost s koordinato 121[q=r]−h(r). Skupna vsota vsake take koordinate je nič. [dopolni.py](dopolni.py) pregleda [d105.json](d105.json) s 44 + 44 + 1 + 1 + 44 vejami. Tudi pri zadnji dvojici je dovolj poznati le en histogram. Po [izpisu](rezultati/dopolni.txt) je vseh 1.138.818 izračunanih vrednosti strogo negativnih. S tem je izčrpan seznam kritičnih profilov.

## Od kod pride 44 histogramov

Vhod je [Thackeray, izrek 6.3, tabela 2 in pripomba pred izrekom](https://arxiv.org/pdf/2206.09719#page=18) z [izvirno prilogo v1](https://arxiv.org/src/2206.09719v1). Prevzemam popolnost avtorjevega seznama za zadnjo družino. Ne dokazujem pravilnosti njegovega prvotnega iskanja v Javi. [tipi41.py](tipi41.py) končni nabor izračuna na naslednji način.

* Pri podmnožicah P pregleda vseh 148.995 izbir štirih izbrisov, pri Δ vseh 42 enojnih.
* Pri (20,20,1) postavi oba centra dvajsetk v nič z neodvisnima premikoma. Prvo dvajsetko fiksira, drugo pregleda po vsej linearni orbiti iz face.py. Za tretji sloj preveri vsako prosto točko. To da 198 postavitev.
* Za razrede A–E uporabi pet modelov iz [R], datoteka exceptional_capacity/INPUT.txt v research_2026-11-18-upper273 arhiva RC2, oznake 298, 8602, 1476, 2574, 2376. Preveri kapo, popolnost, odsotnost (20,20,1) in vse tri vrednosti iz tabele 2. Ker vsebujejo (18,18,5), po izreku ne morejo biti v zadnji družini. Tabela jih enolično določi. Za F–I uporabi imenovane diagrame iz priloge in enake kontrole. Pri F–I je pomemben izvor diagrama, saj tam sama tabela ne izključi zadnje družine.
* Za zadnjo družino obdrži vseh 18.523 + 15.822 zapisov v datotekah Dim5_41_180617 in Dim5_41_180716 iz priloge. Ponovitve ne škodujejo. Vsako od 34.345 množic preveri po vseh parih in na vseh 121 smereh.

Za neodvisno ponovitev iz surovega vira je na voljo [vir41.py](vir41.py). Razumevanje stolpcev in transformacij sem prevzel iz [dekodirnika v R](https://github.com/petershao666/cap-set-problem-f3-7/blob/main/upper274/workspace/research_2026-09-05-upper274-continuation-r2/compatibility/exceptional41_decode/decode.py) ter [razlage diagramov](https://github.com/petershao666/cap-set-problem-f3-7/blob/main/upper274/workspace/research_2026-09-05-upper274-continuation-r2/hist105106/h9/decode_named.py). Tu uporabljam neposredne operacije na trojicah in izvorni arhiv s SHA-256 5f6aa7b3086bfde22d6942b2eccf74b99caa4a882c1c3c26a87bf0635c04540f. Iz preglednic vzamem številske oznake in koordinate iz stolpcev A in B. Tri manjkajoče zapise preberem kot besedilo iz datoteke 9General. Izbran prvi in drugi prerez se morata ujemati v skupnem 3-rezu tudi po preslikavi. Preostala štiri polja dopolnim po zapisu in preverim celotno matriko velikosti.

V [podatki41.txt](podatki41.txt) so samo številke točk v bazi tri, po en bajt na točko, 41 na zapis, najprej F–I, potem obe tabeli. Kodiranje je zlib in Base64. Overitelj jih prebere lokalno. Dodatni ukaz `python -I -S -B -X utf8 vir41.py POT_DO_ARHIVA` primerja pretvorbo iz izvirne datoteke po vsakem bajtu. [Preverjeno ujemanje](rezultati/vir41.txt). Delovnega arhiva, preglednic in zunanje kode ne prilagam.

Razvrščeni histogrami so se v pilotu ujemali s [CANDIDATE_UNION.json iz R](https://github.com/petershao666/cap-set-problem-f3-7/blob/main/upper274/workspace/research_2026-09-05-upper274-continuation-r2/hist105106/complete41_candidate/CANDIDATE_UNION.json). Ta datoteka ni vhod v končni pregled. Število 44 pomeni število različnih histogramov, brez sklepa o številu afinih razredov.
