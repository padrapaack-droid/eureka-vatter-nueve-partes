#!/usr/bin/env python3
"""Usage: python comparar_claude.py claude.csv
Both CSVs must contain h1,...,h5 with the five ordered highs (not sorted multisets).
Canonicalize by reversal, reject out-of-domain records and record duplicate orbits.
"""
from pathlib import Path
import csv,sys,json
from collections import Counter
base=Path(__file__).resolve().parent

def read(path):
 c=Counter()
 with open(path,newline='') as f:
  reader=csv.DictReader(f)
  for i,r in enumerate(reader,2):
   h=tuple(int(r[f'h{j}']) for j in range(1,6))
   if min(h)!=2 or h.count(2)<2:raise ValueError(f'{path}:{i}: not a tied u=2 host: {h}')
   c[min(h,h[::-1])]+=1
 return c

def write(path,rows):
 with open(path,'w',newline='') as f:
  w=csv.writer(f);w.writerow(['h1','h2','h3','h4','h5']);w.writerows(sorted(rows))

def main(path):
 ref=read(base/'orbitas_u2.csv');other=read(path)
 assert len(ref)==22519 and sum(ref.values())==22519
 missing=set(ref)-set(other);extra=set(other)-set(ref)
 write('solo_E01.csv',missing);write('solo_Claude.csv',extra)
 r={'reference_orbits':len(ref),'claude_orbits':len(other),'claude_rows':sum(other.values()),'claude_duplicate_rows':sum(other.values())-len(other),'only_E01':len(missing),'only_Claude':len(extra),'net_difference':len(ref)-len(other),'symmetric_difference':len(missing)+len(extra)}
 print(json.dumps(r,indent=2));assert len(missing)-len(extra)==r['net_difference']
if __name__=='__main__':
 if len(sys.argv)!=2:sys.exit(__doc__)
 main(sys.argv[1])
