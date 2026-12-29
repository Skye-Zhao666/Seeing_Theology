"""Offline checks for alternate languages, references, labels and the original lecture."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import base64,re,json,subprocess,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]/'dist'
class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.refs=[]
        self.filtered=[]
    def handle_starttag(self,tag,values):
        attr=dict(values)
        if 'id' in attr:
            assert attr['id'] not in self.ids,(path,attr['id'])
            self.ids.add(attr['id'])
        for name in ('href','src','poster','data-file'):
            href=attr.get(name,'')
            if href.startswith('/'):
                target=urlsplit(href)
                out=root/target.path.strip('/')
                if target.path.endswith('/'):out=out/'index.html'
                assert out.is_file(),(path,href)
                if target.fragment:assert f'id="{target.fragment}"' in out.read_text(encoding='utf8')
            elif href.startswith('#'):self.refs.append(href[1:])
        for name,value in values:
            if name in ['data-st-text','data-st-title','data-st-content','data-st-aria-label','data-st-alt']:self.filtered.append(int(value))
pages=list(root.rglob('index.html'))
for path in pages:
    s=path.read_text(encoding='utf8')
    audit=Audit()
    audit.feed(s)
    audit.close()
    assert all(v in audit.ids for v in audit.refs),set(audit.refs)-audit.ids
    assert not re.search(r'英式英语|British English|en_GB|@@[A-Z]',s)
    assert s.count('<h1')==1
    assert s.count('class="st-lang"')==1
    assert s.count('<link rel="canonical"')==1
    if audit.filtered:
        labels=json.loads(re.search(r'const labels=(.+)',s)[1])
        assert all(len(labels[i])==2 and labels[i][0] and labels[i][1] for i in audit.filtered)
    for script in re.findall('<script>(.*?)</script>',s,re.S):
        subprocess.run(['node','--check','-'],input=script.encode('utf8'),check=True)
    if 'id="lecture"' in s:
        profiles=json.loads(re.search(r'const profiles=(.+)',s)[1])
        assert s.count('class="chapter"')==s.count('class="passage"')==6
        for name,profile in profiles.items():
            folder=root/'methodology'/name
            assert base64.b64decode(profile['init'])==(folder/'init.mp4').read_bytes()
            files=[x for x in (folder/'play.m3u8').read_text().splitlines() if x.endswith('.mp4')]
            assert len(files)==len(profile['times'])
            for i,item in enumerate(files):
                assert item==f'part-{i:02d}.mp4' and (folder/item).stat().st_size>100
    if 'id="viae"' in s:
        assert s.count('class="vi-mode"')==3 and s.count('class="vi-strip"')==2
        for v in ['viae','readout']:
            assert v in audit.ids
for f in (root/'assets').glob('*.svg'):ET.parse(f)
for item in json.loads(Path(__file__).with_name('lectures.json').read_text(encoding='utf8')):
    for prefix in ('','en'):
        assert (root/prefix/item['route'].strip('/')/'index.html').is_file()
print(f'Verified {len(pages)} HTML pages, both language editions, internal URLs, SVG references, scripts and both video streams.')
