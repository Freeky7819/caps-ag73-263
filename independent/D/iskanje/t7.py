from d2x import *
for r,s in [(112,101),(108,101),(106,101),(105,101),(104,101),(103,101),(102,101),(101,101),(101,100),(101,99),(100,100)]:
 for k in (['HD'] if r>103 else ['HD','TD'] if r>101 else ['DD']):
  run7(r,s,k,r,101 if r>101 else s,rat=True,skip=[q for q in profiles(264,r) if q[1]>=102])
