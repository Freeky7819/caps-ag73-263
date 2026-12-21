from pathlib import Path
src=Path('grid.cpp').read_text()
src=src.replace('bool inspect(Four c){','''Four witness,pool;
 bool have,stop;
 bool inspect(Four c){
  if(have){
   int outside=0;for(int i=0;i<4;i++)outside+=(c[i]-witness[i]).n();
   if(outside<=18)return false;
  }''')
src=src.replace('int big=0;', '''V e=extend(v,729);
  if(e.size()==10){
   V h=v;h.insert(h.end(),e.begin(),e.end());
   if(cap(h)){
    have=true;witness=c;
    for(int y:e){int j=y/81;if(j%3&&j>=3)witness[(j/3-1)*2+j%3-1].set(y%81);}
    int outside=0;for(int i=0;i<4;i++)outside+=min(goal[i],(pool[i]-witness[i]).n());
    if(outside<=18){stop=true;return true;}
    return false;
   }
  }
  int big=0;''')
src=src.replace('nodes=0;', 'nodes=0;have=false;stop=false;pool=p;')
src=src.replace(' complete ', ' inspected ')
Path('opt.cpp').write_text(src)
