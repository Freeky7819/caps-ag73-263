from t100b import *
for r,s in [(100,100),(101,99),(101,100)]:
 for k in (['DD','TD','TT'] if r==s else ['DD','TD','DT','TT']):
  run7(r,s,k,101, r+s-101)
