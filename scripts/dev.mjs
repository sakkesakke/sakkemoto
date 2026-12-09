// Preview the same Worker used in production; no application dependencies.
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
const source=await readFile(new URL('../dist/server/index.js',import.meta.url),'utf8');
const {default:worker}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
const portIndex=process.argv.indexOf('--port');
const port=portIndex>=0?process.argv[portIndex+1]:process.env.PORT||3000;
createServer(async(req,res)=>{
  try{
    const response=await worker.fetch(new Request('http://'+req.headers.host+req.url,{method:req.method}));
    res.writeHead(response.status,Object.fromEntries(response.headers));
    res.end(Buffer.from(await response.arrayBuffer()));
  }catch{res.writeHead(500);res.end('Preview unavailable');}
}).listen(Number(port),process.argv.includes('--host')?process.argv[process.argv.indexOf('--host')+1]:'0.0.0.0');
