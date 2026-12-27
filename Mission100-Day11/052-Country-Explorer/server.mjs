import http from 'node:http';import {readFileSync} from 'node:fs';import {pathToFileURL} from 'node:url';
export function server(){const rows=JSON.parse(readFileSync(new URL('./sample.json',import.meta.url)));let next=2;return http.createServer(async(req,res)=>{const send=(status,value)=>{res.writeHead(status,{'Content-Type':'application/json'});res.end(JSON.stringify(value))};const url=new URL(req.url,'http://localhost');if(url.pathname!='/api/countries')return send(404,{error:'Not found'});if(url.searchParams.has('fail'))return send(503,{error:'Demo outage'});if(req.method==='GET')return send(200,rows);

return send(405,{error:'Method not allowed'});});}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)server().listen(3001,'127.0.0.1',()=>console.log('API on 3001'));
