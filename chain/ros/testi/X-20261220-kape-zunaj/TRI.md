# Pri 264 je prva kritična smer T, U ali V

Nadaljevanje po predregistraciji. Predpostavimo klasifikacijske in računske vhode obeh vej [#267](https://github.com/Freeky7819/vmes-lab/pull/267) in [#268](https://github.com/Freeky7819/vmes-lab/pull/268) kot v [sestavi za 264](SESTAVA.md) in spodnjih korakih. Številčne zgornje meje 264 pri tem ne uporabljamo.

**Če obstaja 264-kapa K, je v njej prisotna vsaj ena od smeri (102,102,60), (102,101,61), (102,100,62). V vseh teh smereh je vsak sloj velikosti 102 oddaljen.** To še dopušča večji rez v nekritični smeri.

## Od osmih do treh

Prva pomeni leksikografsko največjo prisotno kritično smer. Velikosti v profilih so padajoče. [KOREN](https://github.com/Freeky7819/vmes-lab/blob/c3208931/ros/testi/X-20261219-kape-kompas/astra/KOREN.md) po popravljenem SIDRO omeji seznam na osem. [TRI264](https://github.com/Freeky7819/vmes-lab/blob/c3208931/ros/testi/X-20261219-kape-kompas/astra/TRI264.md) določi oddaljenost v posameznih profilih.

| Vrsta | Profil | Sklep |
|---|---|---|
| T | (102,102,60) | obe 102 oddaljeni |
| U | (102,101,61) | 102 in 101 oddaljeni |
| V | (102,100,62) | 102 oddaljena |
| W | (102,99,63) | [W264](W264.md) z uporabo E264 izključi prvo W |
| E | (101,101,62) | [E264](E264.md) zahteva T, U ali V, tudi če je W dovoljena |
| F | (101,100,63) | [NASLEDNJI](https://github.com/Freeky7819/vmes-lab/blob/c3208931/ros/testi/X-20261219-kape-kompas/astra/NASLEDNJI.md) z [OZKI101](OZKI101.md) izključi prvo F |
| G | (101,99,64) | NASLEDNJI izključi prvo G |
| H | (100,100,64) | [H264](H264.md) izključi prvo H |

Za ponovitev iz Astrine mape pri c3208931 poženemo po vrsti prva264.py, sidro.py, koren.py, tri264.py, stiri264.py, druga264.py, dve101.py, naslednji.py 100, naslednji.py 99 in zadnjiFG.py po navodilih pri posameznih korakih. V tej mapi so poleg predhodnih vhodov potrebni pregledi iz OZKI101 za 16,15,10, nato e264.py, w264.py in h264.py. Pri F je dovolj ista različica OZKI101 z največ tremi hiperravninami velikosti vsaj 41.

## Dodaten pogoj pri neničelni vsoti

Če je prisotna T in je vsota S vseh točk K neničelna, veljajo naslednje spodnje meje.

| Štete smeri | Vsaj | Najmanjša razlika |
|---|---:|---:|
| U,V,F,G | 2 | 5.675.302.914 |
| T,U,V | 36 | 5.919.447.333 |
| Vseh osem | 66 | 1.584.549.472 |

Prva vrstica šteje vse kritične smeri, katerih normala ni pravokotna na S. Pri teh štirih profilih so ostanki členov modulo tri vsi različni, pri ostalih štirih so vsi enaki.

[Overitelj](precne264.py) uporabi iste mreže, cene in argument seštevanja po vseh T kot [KROG264](KROG264.md). Edina sprememba v cenah je meja 34 namesto 37 pri obeh oddaljenih 102 po [ENOJNA](ENOJNA.md). Pri 60 ostane 30. [Potrdilo](rezultati/precne264.json) vsebuje indekse izbranih profilov od nič naprej, prag h in celoštevilske uteži. Na vseh 1.059.713 mrežah preverimo isto strogo neenakost. Število ostalih smeri v skupini je tako večje od h. Pri prvi skupini T ni všteta, pri ostalih dveh začetno T prištejemo.

    python -I -S -B -X utf8 enojna.py
    python -I -S -B -X utf8 precne264.py
