# Od enega ujemanja do 56 smeri

Naj bo K kapa z vsaj 103 točkami v F₃⁶. Pri delitvi na tri vzporedne petrazsežne sloje izberemo dva, A in B, od katerih ima vsaj eden vsaj 41 točk. Za p v tretji hiperravnini štejemo

    h(p; A,B) = #{(x,y) ∈ A×B : x+y+p=0}.

V koordinatah slojev je to število predstavitev določene vsote. Obdelamo vseh 364 smeri normal do predznaka. Smer štejemo enkrat, če je pri vsaj enem takem paru slojev in vsaj enem p rezultat vsaj 26.

**Izrek.** Vrednosti h od 26 do 34 so nemogoče. Število štetih smeri je bodisi 0 bodisi natanko 56. Če je šteta že ena smer, vse štete smeri določijo isto točko p. V vsaki od njih je natanko en ustrezen neurejen par slojev. Prag **35** na zgornji strani vrzeli je dosežen.

Ta izrek uporablja [mejo 25 za prečne pare](SEKANTE.md) in [vrzel pri preseku 84](PRESEK.md). Pri katerikoli kapi velikosti vsaj 103 je zato preizkus bližine mogoče opraviti tudi brez iskanja 112-kap. Oddaljenost je enakovredna odsotnosti štetih smeri. Obstoj oddaljene 103-kape ostaja odprt.

## Dokaz

Če je K oddaljena, je po precni.py pri vsaki izbiri h≤25. Sicer obstaja 112-kapa M, v kateri je vsaj 84 njenih točk. Po PRESEK ima K največ eno točko zunaj M, pri velikosti vsaj 104 pa nobene. V M manjka največ deset točk.

Po enoličnosti 112-kape lahko računamo na modelu iz [PARI](PARI.md) s središčem 0. Zunaj središča ima M skozi posamezno točko največ 10 sekant. Dodatna točka lahko pri vsakem p ustvari največ eno novo sekanto, ker je partner določen. Zato je za 26 ujemanj nujno p=0. To enolično določi oba stranska sloja.

V modelu sta stranska sloja nasprotna. Overitelj na vseh normalah preveri, da obstaja natanko 56 smeri, kjer bi lahko vsaj en stranski sloj dosegel 41 tudi po enem dodatku. V vseh teh smereh je profil modela (22,45,45) s prvim slojem skozi 0. V vsaki ostane vsaj 45−10=35 parov.

Preveriti je treba še pogoj o velikosti vsaj 41. Če manjka kvečjemu devet točk M, ostane v stranskih slojih skupaj vsaj 81 točk. Če manjka deset točk, ima K natanko 103 točke in eno zunanjo y. Kadar je y v stranskem sloju, je skupaj spet vsaj 81 točk. Kadar je y v srednjem, leži na sekanti srednjega 22-reza M. To neposredno preverimo za vseh 12.376 možnosti smeri in y, vključno z izhodiščem. Zato vsaj en izbris leži v srednjem sloju in v stranskih spet ostane vsaj 81 točk. Večji ima najmanj 41 točk.

Enak argument da še za vse sekante bližnje 103-kape izven njenega središča mejo **11**. V središču jih je vsaj 46. Če sprejmemo tudi močnejši rezultat [Senc #256](https://github.com/Freeky7819/vmes-lab/pull/256) za oddaljene kape, pri 103 vrednosti 30 do 45 zato odpadejo za vsako posamezno točko. Tega zunanjega izračuna tukaj ne overjam. Za sam izrek o 56 smereh ga ne potrebujem.

## Priča in ponovitev

    python -I -S -B -X utf8 precni.py 6
    python -I -S -B -X utf8 stik.py

Predhodni dokaz o preseku je v [PRESEK](PRESEK.md). [Overitelj](stik.py) za drugi korak izračuna število smeri in prag iz modela, prebere [kontrolne številke](stik.json) in preveri [103 točke](stik103.txt). Pričo sem sestavil iz modela M tako, da sem izbral zunanjo točko, izbrisal po eno krajišče vsake od desetih sekant skozi njo in jo dodal. Overitelj preveri vse pare točk ter vse izbire smeri, stranskih slojev in sredin s pozitivnim številom prečnih parov.

[Izpis](rezultati/stik.txt) da naslednje število štetih smeri po h.

| h | 35 | 36 | 37 | 38 | 39 | 40 |
|---|---:|---:|---:|---:|---:|---:|
| smeri | 2 | 23 | 13 | 13 | 3 | 2 |

Priča doseže 35 v dveh smereh. Ni protiprimer P103. Gre za bližnjo kapo s 102 skupnima točkama z M.
