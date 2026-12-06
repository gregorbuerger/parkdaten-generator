import argparse, json, math, pathlib, tempfile, subprocess, xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone

def generate(source, output):
    nodes={}; ways={}; relations=[]; parking=[]
    for _, e in ET.iterparse(source, events=('end',)):
        if e.tag not in ('node','way','relation'): continue
        tags={t.attrib['k']:t.attrib['v'] for t in e.findall('tag')}; id=int(e.attrib['id']); kind=e.tag
        if kind=='node': nodes[id]=(float(e.attrib['lat']),float(e.attrib['lon']))
        elif kind=='way': ways[id]=[int(n.attrib['ref']) for n in e.findall('nd')]
        else: relations.append((id,[(m.attrib['type'],int(m.attrib['ref'])) for m in e.findall('member')]))
        if tags.get('amenity') in ('parking','parking_entrance'): parking.append((kind,id,tags))
        e.clear()
    rel=dict(relations)
    def coords(kind,id,seen):
        key=(kind,id)
        if key in seen:return []
        seen.add(key)
        if kind=='node':return [nodes[id]] if id in nodes else []
        if kind=='way':return [nodes[n] for n in ways.get(id,[]) if n in nodes]
        return [p for k,i in rel.get(id,[]) for p in coords(k,i,seen)]
    tiles=defaultdict(list); missing=[]
    for kind,id,tags in parking:
        points=coords(kind,id,set())
        if not points:missing.append(f'{kind}/{id}');continue
        lat=(min(p[0] for p in points)+max(p[0] for p in points))/2; lon=(min(p[1] for p in points)+max(p[1] for p in points))/2
        item=dict(type=kind,id=id,tags=tags)
        if kind=='node':item.update(lat=lat,lon=lon)
        else:item['center']=dict(lat=lat,lon=lon)
        tiles[f'{math.floor(lat*10)}_{math.floor(lon*10)}'].append(item)
    output.mkdir(parents=True,exist_ok=False)
    for key,items in tiles.items(): (output/(key+'.json')).write_text(json.dumps({'elements':items},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    manifest=dict(source='OpenStreetMap contributors',license='ODbL-1.0',generated=datetime.now(timezone.utc).isoformat(),tileDegrees=0.1,count=sum(map(len,tiles.values())),tiles=sorted(tiles),missing=missing)
    (output/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(manifest,ensure_ascii=False))

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args()
    if a.source.suffix=='.pbf':
        with tempfile.TemporaryDirectory() as d:
            xml=pathlib.Path(d)/'parking.osm'
            subprocess.run(['osmium','tags-filter',str(a.source),'nwr/amenity=parking,parking_entrance','-o',str(xml)],check=True)
            generate(xml,a.output)
    else:generate(a.source,a.output)
if __name__=='__main__':main()
