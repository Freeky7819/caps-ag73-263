Paket za polno ponovitev verige a(7) <= 263 (vmes-lab, #267 Sence b6731a19, #268 Astra d8ef2787).
To je ponovitev ISTE kode (ali arhivi res nastanejo iz kode), ni neodvisna preverba.

Na najetem strezniku (Linux, npr. Massed Compute, 16-64 jeder):
  sudo apt-get install -y g++ python3      (ce ju se ni)
  tar xzf kape263_paket.tar.gz
  cd kape263_paket
  nohup bash run_all.sh > tek.log 2>&1 &
Na koncu: POVZETEK.txt (vsak korak: izhodna koda, cas, zadnja vrstica, primerjava z arhivom) in mapa logi/.
Nazaj prinesi POVZETEK.txt in mapo logi/ (zip). Ocena: nekaj ur na 16 jedrih; najtezja sta vec40 PP 17 in stik16.
