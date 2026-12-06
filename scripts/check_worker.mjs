import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
const source=await readFile(new URL('../dist/server/index.js',import.meta.url),'utf8');
const {default:worker}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
const decisions=JSON.parse(await readFile(new URL('../content/migration.json',import.meta.url),'utf8'));
const redirects=JSON.parse(await readFile(new URL('../content/redirects.json',import.meta.url),'utf8'));
const fetch=async(path,method='GET',host='sakkemoto.com')=>worker.fetch(new Request('https://'+host+path,{method}));
assert.equal((await fetch('/')).status,200);
assert.equal((await fetch('/not-a-real-route-qa/')).status,404);
assert.equal((await fetch('/','HEAD')).body,null);
assert.equal((await fetch('/','POST')).status,405);
assert.equal((await fetch('/tools?x=1')).headers.get('Location'),'/tools/?x=1');
assert.equal((await fetch('/index.html')).headers.get('Location'),'/');
assert.equal((await fetch('/guides/index.html?q=budget')).headers.get('Location'),'/guides/?q=budget');
const social=await fetch('/assets/social.png');
assert.equal(social.headers.get('Content-Type'),'image/png');
assert.deepEqual([...new Uint8Array(await social.arrayBuffer()).slice(0,8)],[137,80,78,71,13,10,26,10]);
assert.equal((await fetch('/guides/','GET','www.sakkemoto.com')).headers.get('Location'),'https://sakkemoto.com/guides/');
for(const row of redirects){const r=await fetch(row.source);assert.equal(r.status,301);assert.equal(r.headers.get('Location'),row.destination);}
for(const file of ['clearer-money-plan.pdf','small-offer-workbook.pdf']){const r=await fetch('/downloads/'+file);assert.equal(r.status,200);assert.equal((await r.text()).slice(0,5),'%PDF-');}
const rows=Array.isArray(decisions)?decisions:decisions.routes;
for(const row of rows){const r=await fetch(row.path);assert.equal(r.status,row.expectedStatus,row.path);}
const feed=await fetch('/feed.xml');assert.equal(feed.status,200);assert.equal(((await feed.text()).match(/<item>/g)||[]).length,52);
assert.equal((await fetch('/','GET','sakkemoto-renewal.basicminnow4.chatgpt.site')).headers.get('X-Robots-Tag'),'noindex, nofollow');
console.log('Worker tests passed: redirects, canonical hosts, GET/HEAD, 404, downloads; migration decisions '+(rows?.length||Object.keys(decisions).join(',')));
