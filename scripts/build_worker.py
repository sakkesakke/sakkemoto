#!/usr/bin/env python3
"""Package checked static output as a dependency-free Worker."""
import base64,json,mimetypes,os,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'dist'
assets={}
for p in sorted(OUT.rglob('*')):
    if not p.is_file() or p.name in ('_headers','_redirects'): continue
    key='/'+p.relative_to(OUT).as_posix()
    raw=p.read_bytes()
    mime=mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
    binary=p.suffix in ('.pdf','.png','.jpg','.webp','.ico')
    assets[key]=[base64.b64encode(raw).decode() if binary else raw.decode(),mime,binary]
redirects={x['source']:x['destination'] for x in json.loads((ROOT/'content/redirects.json').read_text())}
production=os.environ.get('SITE_MODE')=='production'
code='const assets='+json.dumps(assets,separators=(',',':'))+';\nconst redirects='+json.dumps(redirects,separators=(',',':'))+';\nconst production='+str(production).lower()+';\n'
code+='''export default {async fetch(request) {
 const url=new URL(request.url),path=url.pathname;
 const indexable=production&&url.hostname==='sakkemoto.com';
 const headers=new Headers({'X-Content-Type-Options':'nosniff','Referrer-Policy':'strict-origin-when-cross-origin','X-Frame-Options':'SAMEORIGIN','Permissions-Policy':'camera=(), microphone=(), geolocation=()'});
 const redirect=target=>{headers.set('Location',target);return new Response(null,{status:301,headers});};
 if(url.hostname==='www.sakkemoto.com') return redirect('https://sakkemoto.com'+path+url.search);
 if(!['GET','HEAD'].includes(request.method)){headers.set('Allow','GET, HEAD');return new Response(null,{status:405,headers});}
 if(path.endsWith('/index.html')&&assets[path]) return redirect(path.slice(0,-10)+url.search);
 if(redirects[path]) return redirect(redirects[path]+url.search);
 if(!path.endsWith('/')&&assets[path+'/index.html']) return redirect(path+'/'+url.search);
 const key=path.endsWith('/')?path+'index.html':path;
 const found=assets[key],entry=found||assets['/404.html'];
 if(path==='/robots.txt'&&!indexable)return new Response('User-agent: *\\nDisallow: /\\n',{headers:{'Content-Type':'text/plain; charset=utf-8','X-Robots-Tag':'noindex, nofollow'}});
 headers.set('Content-Type',entry[1]+(entry[2]?'':'; charset=utf-8'));
 headers.set('X-Robots-Tag',indexable?(found?'index, follow':'noindex, follow'):'noindex, nofollow');
 headers.set('Cache-Control',key.startsWith('/assets/')?'public, max-age=3600':'public, max-age=300');
 let body=null;
 if(request.method!=='HEAD')body=entry[2]?Uint8Array.from(atob(entry[0]),x=>x.charCodeAt(0)):entry[0];
 return new Response(body,{status:found?200:404,headers});
}};
'''
shutil.rmtree(OUT)
(OUT/'server').mkdir(parents=True)
(OUT/'.openai').mkdir()
(OUT/'server/index.js').write_text(code)
shutil.copyfile(ROOT/'.openai/hosting.json',OUT/'.openai/hosting.json')
print(f'Worker bundled: {len(assets)} assets, {len(redirects)} redirects, {len(code.encode())} bytes')
