import json, pathlib, sys
p=pathlib.Path(sys.argv[1]); m=json.loads((p/'manifest.json').read_text()); count=0; found=None; sizes=[]
for key in m['tiles']:
    f=p/(key+'.json'); sizes.append(f.stat().st_size)
    for e in json.loads(f.read_text())['elements']:
        count+=1
        if e['type']=='node' and e['id']==12128376569: found=e
assert count==m['count'] and count>0, 'Ungueltige Anzahl'
print(f'Parkobjekte: {count}\n\nKacheln: {len(sizes)}\n\nJSON-Groesse: {sum(sizes):,} Bytes\n\nGroesste Kachel: {max(sizes):,} Bytes\n\nFehlende Geometrien: {len(m["missing"])}\n\nPiechlerstrasse: {json.dumps(found,ensure_ascii=False) if found else "Nicht gefunden"}')
