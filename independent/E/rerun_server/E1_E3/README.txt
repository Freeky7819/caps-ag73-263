Ponovitev Astrinega E1 (in E3 od začetka) iz kape_6, na Linuxu z g++.
Koda je Astrina; dodan je samo msvc_compat.h (prevod MSVC ukazov __popcnt64 ipd. za g++).
Zagon:  bash run_e1.sh 32     (32 = število niti OpenMP)
Rezultat: POVZETEK_E1.txt in *.log. ref/ vsebuje Astrine izpise za primerjavo.
OPOMBA: generatorji (five, partial ...) z več nitmi lahko izberejo druge predstavnike in drug vrstni red
(Astra to piše v NAVODILA.md), zato je "RAZLIKA" pri out42/out40 pričakovana. Odločilni so zaključni
izpisi: opt/cache/switch/mid/last/qq (0 odprtih), audit, verify/refine, final3 (open 0), sweep (risks 0).
