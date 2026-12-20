Si recenzent računalniško podprtega dokaza. Tvoja naloga ni dokazati izrek od začetka, ampak strogo pregledati priloženi argument in kodo in poiskati napako. Odgovarjaj slovensko. Priložen je paket recenzija263_paket.tar.gz (vstop: RECENZIJA_README.txt, nato astra/VERIGA.md §6 in astra/CE102.md). Ne iščeš drugih gradiv na spletu ali v repozitorijih.

FIKSNI DOGOVORI
- F₃ⁿ, kapa = brez treh različnih točk z vsoto 0. Smer v F₃⁷ = neničelna normala do skalarja (1.093 smeri); profil (r,s,t) = padajoče urejene velikosti treh vzporednih slojev.
- Oddaljena kapa v F₃⁶: z vsako 112-kapo ima ≤ 83 skupnih točk; sicer bližnja.
- Kot dokazane vhode SMEŠ privzeti (ni predmet te recenzije): a(4)=20, a(5)=45, a(6)=112 in enoličnost 112-kape; (P102) v F₃⁶ ni oddaljene kape s 102 točkama; vsaka kapa v F₃⁶ s ≥ 104 točkami je v 112-kapi; za vsako 103-kapo X obstaja 112-kapa M z |X ∩ M| ≥ 102; bližnja kapa s ≥ 99 točkami ima zunaj neke 112-kape največ eno točko (PRESEK); (H3) oddaljena 101-kapa s profilom r ≥ 43 v neki smeri ima v tej smeri s ≤ 39; (H4) oddaljena kapa s ≥ 98 točkami ima v vseh smereh skupaj največ eno hiperravnino z ≥ 42 točkami.
- Neodvisno je že dokazano (to NI dokaz, je kontrola, da argument pokrije vse): 264-kapa bi imela v vsaki smeri s ≤ 101 in t ≥ 56; odprtih je ostalo 33 profilov:
  t=56: r 107–108; t=57: r 106–110; t=58: r 105–109; t=59: r 104–108; t=60: r 103–107; t=61: r 102–105; t=62: r 101–104; t=63: r 101–103 (s = 264 − r − t).

TRDITEV R (potrdi ALI ovrzi)
Ob zgornjih vhodih priloženi argument (VERIGA §6: CE102, SIDRO, KOREN, TRI264/dve101, E264, NASLEDNJI/zadnjiFG, H264) pravilno dokaže, da v F₃⁷ ni kape z 264 točkami.

KAJ PREGLEDAŠ (seznam za poročilo, ne metoda)
1. Momentni identiteti (PREHOD) in definicija »kritične smeri« ter »prve kritične smeri« (meja.py): ali obstoj sledi in ali je urejenost pravilno uporabljena.
2. SIDRO in KOREN: ali res sledi, da kritična smer z vrhom ≥ 102 zahteva oddaljeno 102-kapo; ali so seznami vej (59, 23, 8) popolni in ali celoštevilske cene dokazujejo, kar trdijo.
3. Za vsakega od 33 zgoraj naštetih profilov: s katerim korakom argumenta je izključen (ali ni). Navedi eksplicitno.
4. E, F, G, H in dve101, NASLEDNJI, E264, H264: popolnost razcepa in pravilnost cen.
5. Ali ce102.py preveri točno to, kar trdijo dokumenti (ne manj); ali so cene res celoštevilske in vse neenakosti strogo preverjene; ponovi zagon in primerjaj s kontrolnimi točkami v VERIGA §6.
6. Vsaka predpostavka, ki ni na seznamu dovoljenih vhodov zgoraj, je NAPAKA ali VRZEL — navedi jo.

POROČILO: za vsako točko 1–6 izid POTRJENO / NAPAKA / VRZEL z obrazložitvijo in sklicem na datoteko in vrstico. Pri NAPAKI po možnosti konkreten protiprimer (profil, mreža ali vrednost). Na koncu skupna sodba o trditvi R in tabela: korak, izid, kako preverjeno, čas. Vse svoje delo shrani v repo vmes-lab (če ga imaš) ali v mapo pod D:\Projekti, nikoli v koren D:. Priloži seznam datotek.
