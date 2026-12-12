#!/usr/bin/env python3
"""Verify own per-u run rows against the E01 2026-12-04 published control table."""
from pathlib import Path
import sys,json
EXPECTED={
2:(168057,497120,22519,687696),3:(222573,875225,35528,1133326),
4:(285430,1424124,52785,1762339),5:(357454,2186023,74888,2618365),
6:(439661,3207424,102439,3749524),7:(533393,4539177,136036,5208606),
8:(640170,6236420,176281,7052871),9:(761850,8358647,223772,9344269),
10:(900100,10969989,279111,12149200),11:(1056360,14139518,342896,15538774),
12:(1232130,17940672,415729,19588531)}
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('execution_rows.jsonl')
D=[json.loads(line) for line in p.read_text().splitlines() if line.strip()]
assert len(D)==11 and {x['u'] for x in D}==set(EXPECTED)
for x in D:
 ref=EXPECTED[x['u']]
 actual=tuple(x[n] for n in ('lowDeficit','affineRays','tiedMinimum','total'))
 assert actual==ref,(x['u'],actual,ref)
 assert x['pairsOfSigns']==6*x['affineRays'],x
 assert sum(actual[:3])==actual[3]
sums={n:sum(x[n] for x in D) for n in ('lowDeficit','affineRays','tiedMinimum','total','pairsOfSigns')}
assert sums=={'lowDeficit':6597178,'affineRays':70374339,'tiedMinimum':1861984,'total':78833501,'pairsOfSigns':422246034}
print(json.dumps({'rows':len(D),'all_rows_match':True,'undecided_rays':0,'sign_inversions':0,'totals':sums},ensure_ascii=False,indent=2))
